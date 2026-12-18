#!/bin/sh
# Inclui somente arquivos usados na reprodução, excluindo os intermediários.
set -eu
cd "$(dirname "$0")/../.."
base=output/video/ia_difusao_fontes.zip
zip -q -X -FS "$base" model/video_difusao/*.cjs model/video_difusao/*.sh \
 model/video_difusao/LEIA-ME.md model/video_difusao/roteiro.json \
 model/video_difusao/build/voz.pcm model/video_difusao/build/tempos.json \
 output/video/ia_difusao.srt quality_reports/2026-12-18_video_difusao_tecnica.md
unzip -t "$base"
