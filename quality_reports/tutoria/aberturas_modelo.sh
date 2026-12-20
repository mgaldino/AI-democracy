#!/bin/sh
# Reconstrói o caderno local de leitura sem modificar os PDFs originais.
set -eu
cd "$(dirname "$0")/../.."
base="${TUTOR_BASE:-$HOME/.codex/skills/formal-writing-tutor/base}/corpus/pdf"
mkdir -p tmp/pdfs output/pdf
work=$(mktemp -d tmp/pdfs/modelos.XXXXXX)
out=output/pdf/ia_diffusion_aberturas_modelo.pdf
for id in GS26 GOL24 KS25 FP24 CM24 FJS25 RUG26 AT97 RZ98 ESV24; do
    cp "$base/$id.pdf" "$work/"
done
cp quality_reports/tutoria/aberturas_modelo.tex "$work/caderno.tex"
(cd "$work" && pdftex -interaction=nonstopmode -halt-on-error caderno.tex)
pdfinfo "$work/caderno.pdf" | grep -E '^Pages: +23$'
check_range() {
    pdftotext -raw -f "$2" -l "$3" "$base/$1.pdf" "$work/original.txt"
    pdftotext -raw -f "$4" -l "$5" "$work/caderno.pdf" "$work/copia.txt"
    cmp "$work/original.txt" "$work/copia.txt"
    printf '%s conferido\n' "$1"
}
check_range RZ98 6 7 1 2
check_range GS26 4 6 3 5
check_range AT97 6 7 6 7
check_range FJS25 5 6 8 9
check_range GOL24 8 9 10 11
check_range FP24 3 4 12 13
check_range RUG26 5 6 14 15
check_range CM24 3 4 16 17
check_range KS25 3 5 18 20
check_range ESV24 5 7 21 23
pdftoppm -scale-to 820 -png "$work/caderno.pdf" "$work/p"
cp "$work/caderno.pdf" "$out"
printf 'Caderno em %s, prévias em %s\n' "$out" "$work"
