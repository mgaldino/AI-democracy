#!/bin/sh
set -eu
export LC_ALL=en_US.UTF-8
dir=tmp/pdfs/ajustes4
new=$(mktemp -d "$dir/extraido.XXXXXX")
cp "$dir/antes/ia_diffusion_fontes.zip" "$new/fontes.zip"
zip -q "$new/fontes.zip" ia_diffusion.Rmd
unzip -tq "$new/fontes.zip"
unzip -q "$new/fontes.zip" -d "$new"
cmp ia_diffusion.Rmd "$new/ia_diffusion.Rmd"
cmp model/render_ia_diffusion.R "$new/model/render_ia_diffusion.R"
cmp figures/ia_mu.pdf "$new/figures/ia_mu.pdf"
cmp figures/ia_reacao.pdf "$new/figures/ia_reacao.pdf"
(cd "$new" && mkdir -p output/pdf tmp/pdfs/ia_diffusion && Rscript --vanilla model/render_ia_diffusion.R && pdftotext -layout output/pdf/ia_diffusion.pdf texto.txt && pdftoppm -scale-to 1250 -png output/pdf/ia_diffusion.pdf p)
cmp "$dir/texto.txt" "$new/texto.txt"
for img in "$dir"/atual/p-*.png; do cmp "$img" "$new/$(basename "$img")"; done
cmp ia_diffusion.Rmd "$new/ia_diffusion.Rmd"
cp "$new/fontes.zip" output/ia_diffusion_fontes.zip
printf 'Reprodução integral do texto e das imagens verificada em %s\n' "$new"
shasum -a 256 ia_diffusion.Rmd output/pdf/ia_diffusion.pdf output/ia_diffusion_fontes.zip
