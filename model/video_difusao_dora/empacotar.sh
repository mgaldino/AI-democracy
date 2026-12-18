#!/bin/sh
set -eu
cd "$(dirname "$0")/../.."
d=model/video_difusao_dora
f=output/video/ia_difusao_dora_fontes.zip
zip -q -X -FS "$f" "$d"/*.cjs "$d"/*.sh "$d"/*.py "$d"/*.md "$d"/roteiro.json "$d"/build/voz.pcm "$d"/build/tempos.json "$d"/build/pequim.json "$d"/build/legendas.json output/video/ia_difusao_voz_feminina.wav output/video/ia_difusao_dora.srt
unzip -tq "$f"
