#!/bin/sh
# A versão para assistir sempre exibe as legendas, inclusive com o player em modo sem legendas.
set -eu
cd "$(dirname "$0")/../../output/video"
filtro="subtitles=ia_difusao.srt:force_style='FontName=Avenir Next,FontSize=13,Bold=1,PrimaryColour=&H00FFFFFF,OutlineColour=&H003D2B1B,BorderStyle=3,Outline=1.5,Shadow=0,Alignment=2,MarginV=16'"
ffmpeg -nostdin -v error -xerror -y -i ia_difusao.mp4 -map 0:v:0 -map 0:a:0 \
  -vf "$filtro" -c:v libx264 -crf 15 -threads 6 -preset veryfast -pix_fmt yuv420p \
  -c:a copy -movflags +faststart -metadata title="Uma abertura, dois efeitos opostos (com legendas)" \
  ia_difusao_legendado.mp4
