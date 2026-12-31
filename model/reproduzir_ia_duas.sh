#!/bin/sh
# Run from the root of the source archive. Regenerates only derived files.
set -eu
export LC_ALL=en_US.UTF-8
mkdir -p quality_reports figures output/pdf tmp/pdfs/ia_diffusion
python3 -B model/ia_duas_artigo.py
python3 -B model/ia_reversao_certificado.py
Rscript --vanilla model/figuras_ia_duas.R
Rscript --vanilla model/render_ia_diffusion.R
