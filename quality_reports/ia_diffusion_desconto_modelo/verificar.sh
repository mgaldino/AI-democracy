#!/bin/sh
# Run in the repository root. Build and test the replication archive before replacing it.
set -eu
export LC_ALL=en_US.UTF-8
root=$PWD
report=quality_reports/ia_diffusion_desconto_modelo
mkdir -p tmp/pdfs
work=$(mktemp -d "$root/tmp/pdfs/check_discount.XXXXXX")
echo "$work"
export XDG_CACHE_HOME="$work/cache"
git show ia-diffusion-v1.0:output/ia_diffusion_fontes.zip > "$work/base.zip"
unzip -p "$work/base.zip" MANIFEST.sha256 > "$work/base"
cut -c67- "$work/base" | sed 's|quality_reports/2026-12-18_ia_|quality_reports/2026-12-31_ia_|' > "$work/files"
unzip -q "$work/base.zip" 'data/*' -d "$work/pack"
grep '  data/' "$work/base" > "$work/data"
(cd "$work/pack" && shasum -a 256 -c "$work/data") > "$work/checked"
while IFS= read -r file; do
    case "$file" in data/*) continue ;; esac
    mkdir -p "$work/pack/$(dirname "$file")"
    cp "$file" "$work/pack/$file"
done < "$work/files"
git show ia-diffusion-v1.0:ia_diffusion.Rmd > "$work/old"
for id in 'figure 2' 'table 2' 'table 4'; do
    for src in "$work/old" ia_diffusion.Rmd; do
        awk -v id="$id" 'BEGIN{split(id,x," ")} index($0,"\\begin{" x[1] "}") {n++} n==x[2] {print; if(index($0,"\\end{" x[1] "}"))exit}' "$src" > "$work/$id.$(basename "$src")"
    done
    test -s "$work/$id.old"
    cmp "$work/$id.old" "$work/$id.ia_diffusion.Rmd"
done
sed -n '/^### A\.1\./,/^### A\.7\./p' ia_diffusion.Rmd | sed '$d' | sed '$d' > "$work/proofs"
cmp "$work/proofs" model/ia_conjuntos_provas.md
(
    cd "$work/pack"
    xargs shasum -a 256 < "$work/files" > MANIFEST.sha256
    zip -q "$work/new.zip" -@ < "$work/files"
    zip -q "$work/new.zip" MANIFEST.sha256
)
unzip -q "$work/new.zip" -d "$work/test"
(
    cd "$work/test"
    shasum -a 256 -c MANIFEST.sha256 > "$work/checks"
    mv figures "$work/distributed_figures"
    mv quality_reports "$work/distributed_reports"
    sh model/reproduzir_ia_duas.sh > "$work/render.log" 2>&1
    test -s figures/ia_duas_curvas.pdf && test -s figures/ia_duas_reacao.pdf
)
for file in figures/ia_duas_*.csv quality_reports/2026-12-31_ia_duas_contas.md quality_reports/2026-12-31_ia_reversao_certificado.md; do
    cmp "$file" "$work/test/$file"
done
pdf=output/pdf/ia_diffusion.pdf
mkdir "$work/first" "$work/second"
pdftotext -layout "$pdf" "$work/first/paper.txt"
pdftotext -layout "$work/test/$pdf" "$work/second/paper.txt"
pdftoppm -scale-to 900 -png "$pdf" "$work/first/p"
pdftoppm -scale-to 900 -png "$work/test/$pdf" "$work/second/p"
diff -qr "$work/first" "$work/second"
pages=$(pdfinfo "$pdf" | awk '/^Pages:/ {print $2}')
test "$pages" = 30
cp "$work/new.zip" output/ia_diffusion_fontes.zip
cp "$work/pack/MANIFEST.sha256" "$report/MANIFEST.sha256"
cat > "$report/verificacao.md" <<EOF
# Reprodução local da versão com desconto

O comando sh quality_reports/ia_diffusion_desconto_modelo/verificar.sh passou. Executar após sh model/reproduzir_ia_duas.sh na raiz do projeto com a tag local ia-diffusion-v1.0. O verificador reconstrói o ZIP com os insumos empíricos da tag e testa o pacote em uma pasta vazia. Requer também Git, zip, unzip, shasum e Poppler.

- $(awk 'END {print NR}' "$work/checks") arquivos conferidos pelo manifesto, dos quais $(awk 'END {print NR}' "$work/checked") insumos da pasta de dados preservados da versão anterior.
- Extrato das provas A.1 a A.6 idêntico ao original da versão com desconto. Figura 2 e tabelas 2 e 4 idênticas à versão anterior no fonte. A estimação descritiva da Tabela 4 não foi repetida.
- Duas bases CSV das figuras e dois relatórios de cálculos reproduzidos byte a byte. Antes de executar, o teste retirou as figuras, os CSVs e os relatórios distribuídos da cópia temporária. O pacote regenerou essas saídas e compilou o artigo.
- Texto extraído com layout e imagens de todas as $pages páginas com lado maior de 900 pixels idênticos aos do PDF de trabalho. A comparação ignora datas e outros metadados internos do PDF.

A reprodução testa a consistência dos artefatos. A validade das demonstrações foi examinada em revisão independente.
EOF
cat "$report/verificacao.md"
