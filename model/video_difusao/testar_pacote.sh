#!/bin/sh
# Teste independente dos arquivos internos da cópia de trabalho.
set -eu
export LC_ALL=C
cd "$(dirname "$0")/../.."
zip=output/video/ia_difusao_fontes.zip
testdir=$(mktemp -d model/video_difusao/build/reproducao.XXXXXX)
unzip -q "$zip" -d "$testdir"
(cd "$testdir" && sh model/video_difusao/reproduzir.sh)
cmp output/video/ia_difusao.mp4 "$testdir/output/video/ia_difusao.mp4"
cmp output/video/ia_difusao.srt "$testdir/output/video/ia_difusao.srt"
report=quality_reports/2026-12-18_video_difusao_tecnica.md
if ! grep -q '^## Teste do pacote de fontes' "$report"
then
 {
   printf '\n## Teste do pacote de fontes\n\n'
   printf 'O ZIP foi extraído em pasta nova. A reprodução com o áudio incluído passou nos controles técnicos. O MP4 e a legenda externa coincidiram byte a byte com os da entrega no ambiente de produção.\n\n'
   printf '~~~\n'
   shasum -a 256 "$zip"
   printf '~~~\n'
 } >> "$report"
fi
