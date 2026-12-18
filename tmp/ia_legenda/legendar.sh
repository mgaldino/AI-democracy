#!/bin/sh
set -eu
src=output/video/ia_mais_mercado_menos_poder
dir=tmp/ia_legenda
cat > "$dir/pt.ass" <<'ASS'
[Script Info]
ScriptType: v4.00+
PlayResX: 1920
PlayResY: 1080
WrapStyle: 2
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Legenda,Arial,56,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,0,0,1,0,0,5,30,30,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
ASS
awk 'BEGIN{RS="";FS="\n"}
function ts(t) {gsub(/,/, ".", t);return substr(t,2,10)}
{split($2,times," --> ");txt=$3;for(i=4;i<=NF;i++)txt=txt "\\N" $i;
printf "Dialogue: 0,%s,%s,Legenda,,0,0,0,,{\\pos(960,1008)}%s\n",ts(times[1]),ts(times[2]),txt}' "$src.srt" >> "$dir/pt.ass"
vf="scale=1664:936:flags=lanczos,pad=1920:1080:128:0:color=0xF9F6EE,drawbox=x=0:y=936:w=1920:h=144:color=0x1B2B3D:t=fill,ass=$dir/pt.ass"
ffmpeg -loglevel error -y -i "$src.mp4" -vf "$vf" -map 0:v:0 -map 0:a:0 -c:v libx264 -preset veryfast -threads 6 -crf 16 -pix_fmt yuv420p -c:a copy -movflags +faststart "$dir/pronto.mp4"
