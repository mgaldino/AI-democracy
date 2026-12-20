#!/bin/sh
# Reconstrói o caderno local de leitura sem modificar os PDFs originais.
set -eu
cd "$(dirname "$0")/../.."
base="${TUTOR_BASE:-$HOME/.codex/skills/formal-writing-tutor/base}/corpus/pdf"
mkdir -p tmp/pdfs output/pdf
work=$(mktemp -d tmp/pdfs/ordem.XXXXXX)
out=output/pdf/ia_diffusion_exemplos_introducao.pdf
cp "$base/GS26.pdf" "$base/GOL24.pdf" "$base/CM24.pdf" "$base/FP24.pdf" "$work/"
cp quality_reports/tutoria/ordem_introducao.tex "$work/caderno.tex"
(cd "$work" && pdftex -interaction=nonstopmode -halt-on-error caderno.tex)
pdfinfo "$work/caderno.pdf" | grep -E '^Pages: +13$'
check_range() {
    pdftotext -raw -f "$2" -l "$3" "$base/$1.pdf" "$work/original.txt"
    pdftotext -raw -f "$4" -l "$5" "$work/caderno.pdf" "$work/copia.txt"
    cmp "$work/original.txt" "$work/copia.txt"
    printf '%s conferido\n' "$1"
}
check_range GS26 1 3 1 3
check_range GOL24 2 6 4 8
check_range CM24 1 2 9 10
check_range FP24 1 3 11 13
pdftoppm -scale-to 820 -png "$work/caderno.pdf" "$work/p"
cp "$work/caderno.pdf" "$out"
printf 'Caderno em %s, prévias em %s\n' "$out" "$work"
