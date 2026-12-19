#!/bin/sh
# Executar na raiz do projeto a partir do fonte identificado abaixo.
set -eu
export LC_ALL=en_US.UTF-8
base=output/ia_diffusion_b31e34bc5502
dest=quality_reports/ressubmissao/ia_diffusion_final_2026-12-19
letter=quality_reports/ressubmissao/ia_diffusion_deep_review_2026-12-19
work=$(mktemp -d "$PWD/tmp/pdfs/provas-final.XXXXXX")
echo "$work"
test "$(sed '/^## References/,$d' ia_diffusion.Rmd | grep -c '^## ')" -eq 6
printf '%s  %s\n' 1b7adc9af9db10faac15971f0db9ec9f97d8d7e11e6fb4095d54320b9165d710 ia_diffusion.Rmd b31e34bc55025d5024676a35ced1c480ef49f3adb89b22f78f33d2735d851080 "$base/ia_diffusion.Rmd" | shasum -a 256 -c -
unzip -p "$base/ia_diffusion_fontes.zip" MANIFEST.sha256 > "$work/before"
cut -c67- "$work/before" > "$work/files"
grep -Ev '  (ia_diffusion.Rmd|model/ia_conjuntos_provas.md)$' "$work/before" > "$work/preserved"
shasum -a 256 -c "$work/preserved" > "$work/preserved.log"
sed -n '/^### A\.1\./,/^### A\.7\./p' ia_diffusion.Rmd | sed '$d' | sed '$d' > "$work/extract"
cmp "$work/extract" model/ia_conjuntos_provas.md
for file in "$base/ia_diffusion.Rmd" ia_diffusion.Rmd; do
  id=$(basename "$(dirname "$file")")
  sed -n '1,/^Open models may limit/p; /^Consider a hypothetical market/,/^\*\*Equilibrium\./p; /^The Brazilian insurer can switch/,/^The set .*solutions/p; /^## Conclusion/,/^## Appendix/p' "$file" > "$work/fixed-$id"
  sed -n '/^\*\*Proposition 1 (/,/^2\. Under discretion/p; /^\*\*Proposition 2 (/,/^The converse fails/p; /^\*\*Proposition 3 (/p; /^\*\*Corollary 1 (/,/^It is possible if/p; /^\*\*Proposition 4 (/,/^\*(b) Finding all shares/p' "$file" | sed '/^\*(b) Finding all shares/q' > "$work/statements-$id"
  sed -n '/^w_j(n)=/,/^Thus .*max M_F/p' "$file" >> "$work/statements-$id"
  sed -n '/^## Appendix/,/^Under Proposition 1 each fixed/p; /^For given continuations, the reversal/,/^For opposite national effects/p; /^### A\.5\./,$p' "$file" > "$work/proofs-$id"
  sed -n '/^## References/,$p' "$file" | sed '/^## Appendix/,$d' > "$work/refs-$id"
done
for section in fixed statements refs proofs; do
  cmp "$work/$section-ia_diffusion_b31e34bc5502" "$work/$section-."
done
xargs shasum -a 256 < "$work/files" > "$work/MANIFEST.sha256"
zip -q "$work/new.zip" -@ < "$work/files"
(cd "$work" && zip -q new.zip MANIFEST.sha256 && unzip -q new.zip -d check)
(cd "$work/check" && shasum -a 256 -c MANIFEST.sha256 > ../manifest.log && sh model/reproduzir_ia_duas.sh > ../build.log 2>&1)
for f in figures/ia_duas_curvas.csv figures/ia_duas_reacao.csv quality_reports/2026-12-18_ia_duas_contas.md quality_reports/2026-12-18_ia_reversao_certificado.md; do
  cmp "$f" "$work/check/$f"
done
mkdir "$work/a" "$work/b"
pdflatex -halt-on-error -file-line-error -interaction=nonstopmode -output-directory="$work" "$letter/ia_diffusion_response_deep_review.tex" > "$work/letter.log"
for doc in ia_diffusion ia_diffusion_response_deep_review; do
  pdf="output/pdf/$doc.pdf"
  rebuilt="$work/check/$pdf"
  if [ "$doc" = ia_diffusion_response_deep_review ]; then rebuilt="$work/$doc.pdf"; fi
  pdftotext -layout "$pdf" "$work/$doc.txt"
  pdftotext -layout "$rebuilt" "$work/$doc-check.txt"
  cmp "$work/$doc.txt" "$work/$doc-check.txt"
  pdftoppm -scale-to 1050 "$pdf" "$work/a/$doc"
  pdftoppm -scale-to 1050 "$rebuilt" "$work/b/$doc"
done
diff -qr "$work/a" "$work/b"
shasum -a 256 -c "$letter/resposta.sha256" > "$work/letter-check.log"
diff -u -L a/ia_diffusion.Rmd -L b/ia_diffusion.Rmd "$base/ia_diffusion.Rmd" ia_diffusion.Rmd > "$work/artigo.diff" || test "$?" -eq 1
git apply --reverse --check "$work/artigo.diff"
diff -u "$base/ia_diffusion_response_deep_review.md" "$letter/ia_diffusion_response_deep_review.md" > "$work/carta.diff" || test "$?" -eq 1
cp "$work/new.zip" output/ia_diffusion_fontes.zip
cp "$work/artigo.diff" "$work/carta.diff" "$work/MANIFEST.sha256" "$work/manifest.log" "$work/preserved.log" "$dest/"
shasum -a 256 ia_diffusion.Rmd model/ia_conjuntos_provas.md output/pdf/ia_diffusion.pdf output/ia_diffusion_fontes.zip output/pdf/ia_diffusion_response_deep_review.pdf "$letter/ia_diffusion_response_deep_review.md" "$letter/ia_diffusion_response_deep_review.tex" "$dest/artigo.diff" "$dest/carta.diff" "$dest/MANIFEST.sha256" > "$dest/sha256.txt"
{
  printf '# Extensão e reprodução\n\nContagem por espaços no Rmd, incluindo marcação e fórmulas. Corpo até antes do título das referências, apêndice incluindo o título.\n\n'
  printf '|Fonte|Corpo|Apêndice|Total com referências|\n|---|---:|---:|---:|\n'
  for file in "$base/ia_diffusion.Rmd" ia_diffusion.Rmd; do
    printf '|%s|%d|%d|%d|\n' "$file" "$(sed '/^## References/,$d' "$file" | wc -w)" "$(sed -n '/^## Appendix/,$p' "$file" | wc -w)" "$(wc -w < "$file")"
  done
  printf '\nO manifesto conferiu para %d itens, com %d idênticos à versão anterior. O extrato de A.1–A.6 coincide com o artigo. Em diretório limpo, texto e imagens das %d páginas do artigo e da carta coincidiram. Os dois CSVs de figuras, as contas e o certificado foram reproduzidos byte a byte. Os dados da Tabela 4 foram preservados sem reestimação.\n' "$(wc -l < "$work/manifest.log")" "$(wc -l < "$work/preserved.log")" "$(ls "$work/a" | wc -l)"
} > "$dest/reproducao.md"
cat "$dest/reproducao.md"
