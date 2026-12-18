#!/bin/sh
# Imagens extraídas da transição final da versão narrada de 18/12/2026.
set -eu
cd "$(dirname "$0")"
for t in 276.1 276.5 276.95 277.36 277.55 277.9
do
 ffmpeg -hide_banner -y -v error -ss "$t" -i ../../output/video/ia_difusao.mp4 -frames:v 1 -s 960x540 "build/transicao-$t.png"
done
