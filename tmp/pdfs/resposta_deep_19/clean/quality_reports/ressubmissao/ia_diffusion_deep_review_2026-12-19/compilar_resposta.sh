#!/bin/sh
# Rode na raiz do projeto. Somente os dois documentos da resposta são gerados.
set -eu
export LC_ALL=en_US.UTF-8
src=quality_reports/ressubmissao/ia_diffusion_deep_review_2026-12-19
mkdir -p tmp/pdfs output/pdf
tmp=$(mktemp -d tmp/pdfs/resposta_deep.XXXXXX)
sh "$src/medir_trechos.sh" > "$tmp/trechos.md"
cmp "$src/trechos.md" "$tmp/trechos.md"
for doc in ia_diffusion_response_deep_review ia_diffusion_sugestoes_cortes; do
  pdflatex -halt-on-error -file-line-error -interaction=nonstopmode -output-directory="$tmp" "$src/$doc.tex" > "$tmp/$doc.outlog"
  if grep -E 'Overfull|LaTeX Error|Missing character|Warning:' "$tmp/$doc.outlog"; then exit 1; fi
  pdfinfo "$tmp/$doc.pdf" | grep -E '^Pages: +2$'
  cp "$tmp/$doc.pdf" output/pdf/
done
echo "$tmp"
