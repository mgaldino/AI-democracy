#!/bin/sh
# Execute na raiz. Verifica a extração limpa e atualiza o pacote quando todos os testes passam.
set -eu
export LC_ALL=en_US.UTF-8
root=$PWD
base=output/ia_diffusion_98e9edd967b4
report=quality_reports/ressubmissao/ia_diffusion_deep_review_2026-12-19
temp=$(mktemp -d "$root/tmp/pdfs/deep-final.XXXXXX")
echo "$temp"
unzip -p "$base/ia_diffusion_fontes.zip" MANIFEST.sha256 > "$temp/old.sha256"
cut -c67- "$temp/old.sha256" > "$temp/files"
grep -Ev '  (ia_diffusion.Rmd|model/LEIA_IA_DUAS.md|data/difusao_ia/docs/COLLECTION_LOG.md)$' "$temp/old.sha256" > "$temp/unchanged.sha256"
shasum -a 256 -c "$temp/unchanged.sha256" > "$temp/unchanged.log"
xargs shasum -a 256 < "$temp/files" > "$temp/MANIFEST.sha256"
zip -q "$temp/new.zip" -@ < "$temp/files"
(cd "$temp" && zip -q new.zip MANIFEST.sha256 && unzip -q new.zip -d check)
(
cd "$temp/check"
shasum -a 256 -c MANIFEST.sha256 > ../manifest.log
sh model/reproduzir_ia_duas.sh > ../build.log 2>&1
cd data/difusao_ia
shasum -a 256 -c checksums.sha256 > "$temp/data.log"
sh extrair.sh
Rscript --vanilla analise.R >> "$temp/data.log" 2>&1
shasum -a 256 -c derivados.sha256 >> "$temp/data.log"
)
for f in figures/ia_duas_curvas.csv figures/ia_duas_reacao.csv quality_reports/2026-12-18_ia_duas_contas.md quality_reports/2026-12-18_ia_reversao_certificado.md data/difusao_ia/processed/modelos.csv; do
  cmp "$f" "$temp/check/$f"
done
pdftotext -layout output/pdf/ia_diffusion.pdf "$temp/new.txt"
pdftotext -layout "$temp/check/output/pdf/ia_diffusion.pdf" "$temp/test.txt"
cmp "$temp/new.txt" "$temp/test.txt"
mkdir "$temp/one" "$temp/two"
pdftoppm -scale-to 1050 output/pdf/ia_diffusion.pdf "$temp/one/p"
pdftoppm -scale-to 1050 "$temp/check/output/pdf/ia_diffusion.pdf" "$temp/two/p"
diff -qr "$temp/one" "$temp/two"
diff -u -L a/ia_diffusion.Rmd -L b/ia_diffusion.Rmd "$base/ia_diffusion.Rmd" ia_diffusion.Rmd > "$temp/artigo.diff" || test "$?" -eq 1
git apply --reverse --check "$temp/artigo.diff"
sed -n '/^## Appendix/,$p' "$base/ia_diffusion.Rmd" > "$temp/base-appendix"
sed -n '/^## Appendix/,$p' ia_diffusion.Rmd > "$temp/new-appendix"
test -s "$temp/new-appendix"
cmp "$temp/base-appendix" "$temp/new-appendix"
cp "$temp/new.zip" output/ia_diffusion_fontes.zip
cp "$temp/artigo.diff" "$temp/MANIFEST.sha256" "$temp/data.log" "$temp/manifest.log" "$report/"
shasum -a 256 ia_diffusion.Rmd output/pdf/ia_diffusion.pdf output/ia_diffusion_fontes.zip "$report/artigo.diff" "$report/MANIFEST.sha256" > "$report/sha256.txt"
wc -l "$temp/unchanged.log" "$temp/manifest.log"
pdfinfo output/pdf/ia_diffusion.pdf | grep -E 'Pages|File size'
wc -w "$base/ia_diffusion.Rmd" ia_diffusion.Rmd
cat "$report/sha256.txt"
