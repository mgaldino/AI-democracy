#!/bin/sh
# Executar na raiz com sh notes/compilar_ia_literatura.sh
# Requer Pandoc, pdfLaTeX com português, Poppler e zip.
set -eu
export SOURCE_DATE_EPOCH=1797552000 FORCE_SOURCE_DATE=1
dir=tmp/pdfs/ia_literatura
intro=notes/ia_literatura_leitura_2026-12-18.md
review=notes/ia_lit_review_independente_2026-12-18.md
mkdir -p "$dir" output/pdf
test -s "$intro"
test -s "$review"
pandoc -f markdown -t latex --wrap=none "$intro" -o "$dir/abertura.tex"
pandoc -f markdown -t latex --wrap=none "$review" -o "$dir/entradas.tex"
# Manter o balanço e a estratégia de busca juntos, sem alterar o texto do parecer.
sed -e 's/^\\textbf{15\. /\\newpage\\textbf{15. /' \
    -e 's/^\\subsection{4\. /\\newpage\\subsection{4. /' \
    "$dir/entradas.tex" > "$dir/revisao.tex"
for pass in 1 2; do
  pdflatex -halt-on-error -interaction=nonstopmode -output-directory="$dir" notes/ia_literatura.tex > "$dir/passo$pass.log" || {
    tail -15 "$dir/passo$pass.log" | cut -c1-220
    exit 1
  }
done
grep -E 'Overfull|Missing character|Warning' "$dir/passo2.log" | cut -c1-200 || true
pdfinfo "$dir/ia_literatura.pdf" | grep -E 'Pages:|Page size:'
pdftotext -layout "$dir/ia_literatura.pdf" "$dir/texto.txt"
pdftoppm -scale-to 1100 -png "$dir/ia_literatura.pdf" "$dir/pagina"
cp "$dir/ia_literatura.pdf" output/pdf/ia_literatura.pdf
zip -q -X output/ia_literatura_fontes.zip "$intro" "$review" notes/ia_literatura.tex notes/compilar_ia_literatura.sh
