#!/bin/sh
# Executar da raiz. Não modifica as mídias de entrada.
set -eu
export LC_ALL=C
base=output/video/ia_mais_mercado_menos_poder
video=$base.mp4
sub=$base.srt
test -s "$video"
test -s "$sub"
dest=quality_reports/2026-12-18_ia_video_verificacao.md
work=tmp/ia_video_qa
mkdir -p "$work"
ffprobe -v error -show_entries stream=codec_type,codec_name,width,height,r_frame_rate,duration:format=duration -of default "$video" > "$work/probe.txt"
duration=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$video")
awk -v seconds="$duration" 'BEGIN {if (!(seconds>0 && seconds<=300)) exit 1}' 
grep -q 'codec_type=video' "$work/probe.txt"
grep -q 'codec_type=audio' "$work/probe.txt"
ffprobe -v error -select_streams v:0 -show_entries stream=width,height -of csv=s=x:p=0 "$video" > "$work/tamanho.txt"
grep -qx '1920x1080' "$work/tamanho.txt"
awk -v total="$duration" '
function stamp(t, a) {split(t,a,/[:,.]/);return a[1]*3600+a[2]*60+a[3]+a[4]/1000}
{ sub(/\r$/,"") }
/ --> / {
  start=stamp($1); stop=stamp($3)
  if (start<last-0.001 || stop<=start || stop>total+0.05) {print "rever cue",NR; exit 1}
  last=stop; n++
}
END {if (!n) exit 1; printf "%d segmentos, último término em %.3f s\n", n,last}' "$sub" > "$work/legendas.txt"
ffmpeg -nostdin -hide_banner -v info -xerror -i "$video" -map 0:v:0 -map 0:a:0 \
 -vf blackdetect=d=0.4:pix_th=0.10 -af 'silencedetect=n=-50dB:d=3,volumedetect' \
 -f null - 2> "$work/decode.log"
{
  printf '# Verificação do vídeo sobre coerção tecnológica\n\n'
  printf 'Arquivo de entrega com duração de %s s. Decodificação integral sem erro pelo FFmpeg. Formato 16 por 9 e duração de até 300 segundos conferidos.\n\n' "$duration"
  printf 'Legendas em ordem, sem sobreposição e dentro da duração do vídeo, com tolerância de 50 ms para o último quadro.\n\n'
  cat "$work/legendas.txt"
  printf '\n## Fluxos e níveis de áudio\n\n~~~\n'
  cat "$work/probe.txt"
  grep -E 'mean_volume|max_volume' "$work/decode.log" | sed 's/^.*] //'
  printf '~~~\n\n## Trechos sinalizados\n\n'
  printf 'Detecção de tela preta a partir de 0,4 s e de silêncio abaixo de -50 dB a partir de 3 s.\n\n'
  grep -E 'black_start:|silence_start:|silence_end:' "$work/decode.log" || printf 'Nenhum trecho sinalizado.\n'
  printf '\n## SHA-256\n\n~~~\n'
  shasum -a 256 "$video" "$sub"
  printf '~~~\n'
} > "$dest"
