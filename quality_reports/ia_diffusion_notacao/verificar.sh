#!/bin/sh
# Run in the repository root. Build and test the replication archive before replacing it.
set -eu
export LC_ALL=en_US.UTF-8
root=$PWD
report=quality_reports/ia_diffusion_notacao
mkdir -p tmp/pdfs
work=$(mktemp -d "$root/tmp/pdfs/check_notation.XXXXXX")
echo "$work"
export XDG_CACHE_HOME="$work/cache"
ruby "$report/equivalencia.rb" > "$work/comparacao.md"
git show ia-diffusion-v2.0:output/ia_diffusion_fontes.zip > "$work/base.zip"
unzip -p "$work/base.zip" MANIFEST.sha256 > "$work/base"
cut -c67- "$work/base" > "$work/files"
unzip -q "$work/base.zip" 'data/*' -d "$work/pack"
grep '  data/' "$work/base" > "$work/data"
(cd "$work/pack" && shasum -a 256 -c "$work/data") > "$work/checked"
while IFS= read -r file; do
    case "$file" in data/*) continue ;; esac
    mkdir -p "$work/pack/$(dirname "$file")"
    cp "$file" "$work/pack/$file"
done < "$work/files"
git show ia-diffusion-v2.0:ia_diffusion.Rmd > "$work/old"
for id in 'figure 2' 'table 1' 'table 3' 'table 4'; do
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
{
    cat <<'EOF'
# Verificação da revisão de notação

A execução de `sh quality_reports/ia_diffusion_notacao/verificar.sh` passou na raiz do repositório após a geração do artigo. A comparação usa a tag local ia-diffusion-v2.0 e requer Git, Ruby 2.7 ou posterior, zip, unzip, shasum e Poppler, além das dependências descritas no guia de reprodução.

## Invariância dos resultados

EOF
    cat "$work/comparacao.md"
    cat <<EOF

Os dois vetores de coeficientes racionais são idênticos byte a byte. O teste do certificado trata separadamente o fator 2 da identidade de M acrescentada à legenda. O teste preserva os sinais e as casas decimais das quantidades comparadas. A conferência matemática dos enunciados e provas foi feita separadamente.

## Reprodução do pacote

- $(awk 'END {print NR}' "$work/checks") arquivos do manifesto conferidos, inclusive $(awk 'END {print NR}' "$work/checked") insumos preservados da pasta de dados. Sem reestimação da Tabela 4.
- Extrato de A.1 a A.6 idêntico ao manuscrito. Os cálculos foram repetidos em pasta isolada sem as saídas distribuídas. Os dois CSVs e os dois relatórios foram reproduzidos byte a byte.
- Texto e imagens das $pages páginas do PDF reproduzidos, com a comparação de imagens a 900 pixels no lado maior. Datas e metadados internos do PDF não entram na comparação.
EOF
} > "$report/verificacao.md"
cat "$report/verificacao.md"
