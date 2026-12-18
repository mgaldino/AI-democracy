#!/bin/sh
set -eu
export LC_ALL=C
export SOURCE_DATE_EPOCH=1797552000
export FORCE_SOURCE_DATE=1
dir=tmp/pdfs/ia_fronteira
mkdir -p "$dir" output/pdf
for pass in 1 2; do
    pdflatex -halt-on-error -interaction=nonstopmode -output-directory="$dir" \
        model/ia_fronteira.tex > "$dir/passo$pass.log" || {
        tail -35 "$dir/passo$pass.log"
        exit 1
    }
done
grep -E 'Overfull|Missing character|Warning' "$dir/passo2.log" || true
pdfinfo "$dir/ia_fronteira.pdf" | grep -E 'Pages:|Page size:'
cp "$dir/ia_fronteira.pdf" output/pdf/
pdftotext -layout output/pdf/ia_fronteira.pdf "$dir/relatorio.txt"
pdftoppm -scale-to 1200 -png output/pdf/ia_fronteira.pdf "$dir/pagina"
