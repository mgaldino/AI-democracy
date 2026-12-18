#!/bin/sh
# Na raiz do projeto: sh model/compilar_ia_minimo.sh
# O PDF da figura acompanha o fonte. Para recalculá-lo antes de compilar:
# python3 model/verificar_ia_minimo.py  (Python >=3.10, ReportLab 4)
set -eu
dir=tmp/pdfs/ia_minimo
mkdir -p "$dir" output/pdf
for pass in 1 2; do
    pdflatex -halt-on-error -interaction=nonstopmode -output-directory="$dir" \
        model/ia_modelo_minimo.tex > "$dir/passo$pass.log" || {
        tail -35 "$dir/passo$pass.log"
        exit 1
    }
done
grep -E 'Overfull|Missing character|Warning' "$dir/passo2.log" || true
pdfinfo "$dir/ia_modelo_minimo.pdf" | grep -E 'Pages:|Page size:'
cp "$dir/ia_modelo_minimo.pdf" output/pdf/
pdftoppm -scale-to 1200 -png output/pdf/ia_modelo_minimo.pdf "$dir/pagina"
