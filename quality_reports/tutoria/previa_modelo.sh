#!/bin/sh
# Prévia de leitura apenas da seção em edição.
set -eu
cd "$(dirname "$0")/../.."
mkdir -p tmp/pdfs output/pdf
work=$(mktemp -d tmp/pdfs/previa-modelo.XXXXXX)
sed -n '/^## The model$/,/^## What do American sales reveal about political demands?$/p' ia_diffusion.md > "$work/trecho.md"
grep -q '^## What do American sales reveal about political demands?$' "$work/trecho.md"
sed '$d' "$work/trecho.md" > "$work/modelo.md"
pandoc "$work/modelo.md" --from=markdown --shift-heading-level-by=-1 \
    -V papersize=a4 -V fontsize=11pt -V geometry:margin=26mm \
    -V 'header-includes=\setlength{\emergencystretch}{2em}\clubpenalty=10000\widowpenalty=10000' \
    -M 'pagetitle=AI as a Technological Chokepoint — The model' \
    -o "$work/modelo.pdf"
pdfinfo "$work/modelo.pdf" | grep '^Pages:'
pdftoppm -scale-to 1120 -png "$work/modelo.pdf" "$work/p"
pdftotext "$work/modelo.pdf" "$work/modelo.txt"
grep -q 'Consider again the Brazilian firm' "$work/modelo.txt"
grep -q 'own regime' "$work/modelo.txt"
cp "$work/modelo.pdf" output/pdf/ia_diffusion_the_model.pdf
printf 'Prévias em %s\n' "$work"
