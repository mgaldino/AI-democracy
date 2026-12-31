#!/bin/sh
# Run in the repository root after model/reproduzir_ia_duas.sh.
# Builds the replication archive, tests it in an isolated folder and only then replaces the old one.
set -eu
export LC_ALL=en_US.UTF-8
root=$PWD
report=quality_reports/ia_diffusion_reescrita_parecer
mkdir -p tmp/pdfs
work=$(mktemp -d "$root/tmp/pdfs/pacote.XXXXXX")
echo "$work"
export XDG_CACHE_HOME="$work/cache"

# The proof file is a literal extract of Appendices A.1 to A.6.
sed -n '/^### A\.1\./,/^### A\.7\./p' ia_diffusion.Rmd | sed '$d' | sed '$d' > model/ia_conjuntos_provas.md
test -s model/ia_conjuntos_provas.md

# Data come unchanged from the archive stored in the previous tag.
git show ia-diffusion-v2.1:output/ia_diffusion_fontes.zip > "$work/base.zip"
unzip -p "$work/base.zip" MANIFEST.sha256 > "$work/base"
{ cut -c67- "$work/base"; printf '%s\n' figures/ia_duas_limiares.csv figures/ia_duas_limiares.pdf; } | sort > "$work/files"
unzip -q "$work/base.zip" 'data/*' -d "$work/pack"
grep '  data/' "$work/base" > "$work/data"
(cd "$work/pack" && shasum -a 256 -c "$work/data") > "$work/checked"
while IFS= read -r file; do
    case "$file" in data/*) continue ;; esac
    mkdir -p "$work/pack/$(dirname "$file")"
    cp "$file" "$work/pack/$file"
done < "$work/files"
(
    cd "$work/pack"
    xargs shasum -a 256 < "$work/files" > MANIFEST.sha256
    zip -q "$work/new.zip" -@ < "$work/files"
    zip -q "$work/new.zip" MANIFEST.sha256
)

# Rebuild from the archive alone, without the distributed outputs.
unzip -q "$work/new.zip" -d "$work/test"
(
    cd "$work/test"
    shasum -a 256 -c MANIFEST.sha256 > "$work/checks"
    mv figures "$work/distributed_figures"
    mv quality_reports "$work/distributed_reports"
    sh model/reproduzir_ia_duas.sh > "$work/render.log" 2>&1
)
for file in figures/ia_duas_curvas.csv figures/ia_duas_reacao.csv figures/ia_duas_limiares.csv \
    quality_reports/2026-12-31_ia_duas_contas.md quality_reports/2026-12-31_ia_reversao_certificado.md; do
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

cp "$work/new.zip" output/ia_diffusion_fontes.zip
cp "$work/pack/MANIFEST.sha256" "$report/MANIFEST.sha256"
cat > "$report/verificacao_pacote.md" <<EOF
# Verificação do pacote de replicação

Gerado por \`sh $report/empacotar.sh\`, na raiz do repositório, depois de \`sh model/reproduzir_ia_duas.sh\`.

- $(awk 'END {print NR}' "$work/checks") arquivos do manifesto conferidos, inclusive $(awk 'END {print NR}' "$work/checked") da pasta de dados, iguais aos do pacote da tag ia-diffusion-v2.1. A regressão do Apêndice A.8 não foi reestimada.
- \`model/ia_conjuntos_provas.md\` regenerado como extrato literal de A.1 a A.6.
- O pacote foi extraído em pasta isolada, sem as figuras e os relatórios distribuídos, e o pipeline rodou inteiro. Três CSVs e dois relatórios foram reproduzidos byte a byte.
- Texto e imagens das $pages páginas do PDF reproduzidos, com a comparação de imagens a 900 pixels no lado maior. Datas e metadados internos do PDF não entram na comparação.
EOF
cat "$report/verificacao_pacote.md"
