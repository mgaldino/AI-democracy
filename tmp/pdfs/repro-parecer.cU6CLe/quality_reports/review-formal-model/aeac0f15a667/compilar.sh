#!/bin/sh
set -eu
cd "$(dirname "$0")"
root=../../..
out="$root/output/pdf"
mkdir -p "$root/tmp/pdfs" "$out"
dir=$(mktemp -d "$root/tmp/pdfs/difusao-parecer.XXXXXX")
pdflatex -halt-on-error -interaction=batchmode -output-directory="$dir" parecer.tex
pdflatex -halt-on-error -interaction=batchmode -output-directory="$dir" parecer.tex
if grep -E 'Overfull|Missing character|LaTeX Error' "$dir/parecer.log"; then exit 1; fi
cp "$dir/parecer.pdf" "$out/ia_diffusion_parecer_17p.pdf"
pdftoppm -scale-to 1250 -png "$dir/parecer.pdf" "$dir/p"
echo "$dir"
