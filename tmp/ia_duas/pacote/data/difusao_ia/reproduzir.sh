#!/bin/sh
# Executar a partir de data/difusao_ia.
set -eu
sh coleta.sh
shasum -a 256 -c checksums.sha256
sh extrair.sh
export LC_ALL=en_US.UTF-8
Rscript --vanilla analise.R
shasum -a 256 -c derivados.sha256
mkdir -p ../../output/pdf ../../tmp/pdfs/ia_diffusion
pandoc README.md -V 'header-includes=\DeclareUnicodeCharacter{2212}{\ensuremath{-}}' -V geometry:margin=19mm -V fontsize=11pt -V fontfamily=mathpazo -V colorlinks=true -V urlcolor=teal -V lang=pt-BR -V papersize=a4 -o ../../output/pdf/ia_difusao_paises.pdf
cd ../..
mkdir -p quality_reports
Rscript --vanilla model/figura_ia_reacao.R
Rscript --vanilla model/figura_ia_mu.R
Rscript --vanilla model/verificar_ia_df3.R
Rscript --vanilla model/render_ia_diffusion.R
