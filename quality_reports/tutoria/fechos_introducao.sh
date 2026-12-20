#!/bin/sh
# Reconstrói o caderno local de leitura sem modificar os PDFs originais.
set -eu
cd "$(dirname "$0")/../.."
base="${TUTOR_BASE:-$HOME/.codex/skills/formal-writing-tutor/base}/corpus/pdf"
mkdir -p tmp/pdfs output/pdf
work=$(mktemp -d tmp/pdfs/fechos.XXXXXX)
out=output/pdf/ia_diffusion_fechos_introducao.pdf
for id in GS26 GOL24 KS25 FP24 CM24 FJS25 RUG26 AT97 RZ98 ESV24; do
    cp "$base/$id.pdf" "$work/"
done
cp quality_reports/tutoria/fechos_introducao.tex "$work/caderno.tex"
(cd "$work" && pdftex -interaction=nonstopmode -halt-on-error caderno.tex)
pdfinfo "$work/caderno.pdf" | grep -E '^Pages: +12$'
check_range() {
    pdftotext -raw -f "$2" -l "$3" "$base/$1.pdf" "$work/original.txt"
    pdftotext -raw -f "$4" -l "$5" "$work/caderno.pdf" "$work/copia.txt"
    cmp "$work/original.txt" "$work/copia.txt"
    printf '%s conferido\n' "$1"
}
check_range GS26 3 3 1 1
check_range GOL24 6 6 2 2
check_range KS25 3 3 3 3
check_range FP24 2 2 4 4
check_range CM24 3 3 5 5
check_range FJS25 4 4 6 6
check_range RUG26 4 4 7 7
check_range AT97 5 6 8 9
check_range RZ98 6 6 10 10
check_range ESV24 3 4 11 12
pdftoppm -scale-to 820 -png "$work/caderno.pdf" "$work/p"
cp "$work/caderno.pdf" "$out"
printf 'Caderno em %s, prévias em %s\n' "$out" "$work"
