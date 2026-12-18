#!/bin/sh
# Executar na raiz após a compilação e as contas.
set -eu
export LC_ALL=C
root=$PWD
testdir=$(mktemp -d "$root/tmp/pdfs/ia_fechamento/repro.XXXXXX")
manifest=quality_reports/2026-12-18_ia_fechamento_sha256.txt
archive=output/ia_fechamento_analitico_fontes.zip
set -- model/ia_fechamento_analitico.tex model/ia_fechamento_provas.tex model/ia_fechamento_balanco.tex \
 model/verificar_ia_fechamento.py model/verificar_ia_faixas.py \
 model/compilar_ia_fechamento.sh model/empacotar_ia_fechamento.sh \
 model/ia_modelo_minimo.tex notes/ia_custo_politico_excecao.md \
 quality_reports/2026-12-16_ia_minimo_contas.md \
 quality_reports/2026-12-18_ia_fechamento_contas.md quality_reports/2026-12-18_ia_fechamento_faixas.md \
 quality_reports/2026-12-18_ia_fechamento_parecer.md quality_reports/2026-12-18_ia_fechamento_python.md \
 quality_reports/2026-12-18_ia_fechamento_respostas.md quality_reports/2026-12-18_ia_fechamento_reproducao.md \
 quality_reports/2026-12-18_goal-fechamento-analitico-ia.md \
 quality_reports/plans/2026-12-18_fechamento-analitico.md quality_reports/plans/2026-12-14_preferencias-marginais-e-abertura.md
shasum -a 256 "$@" > "$manifest"
zip -q -X "$testdir/fontes.zip" "$@" "$manifest"
unzip -tq "$testdir/fontes.zip"
unzip -q "$testdir/fontes.zip" -d "$testdir/isolation"
(
  cd "$testdir/isolation"
  shasum -a 256 -c "$manifest"
  python3 -B model/verificar_ia_faixas.py
  shasum -a 256 -c "$manifest"
  sh model/compilar_ia_fechamento.sh
  pages=tmp/pdfs/ia_fechamento
  cmp "$pages/relatorio.txt" "$root/$pages/relatorio.txt"
  for num in 01 02 03 04 05 06 07 08 09 10 11 12 13 14 15 16; do
    cmp "$pages/pagina-$num.png" "$root/$pages/pagina-$num.png"
  done
  if grep -aE 'Overfull|Missing character|Warning' "$pages/passo2.log"; then exit 1; fi
  pdfinfo output/pdf/ia_fechamento_analitico.pdf | grep -E '^Pages: +16$'
  shasum -a 256 output/pdf/ia_fechamento_analitico.pdf
)
cp "$testdir/fontes.zip" "$archive"
printf 'Texto e 16 PNG idênticos. Extração em %s\n' "$testdir/isolation"
shasum -a 256 "$archive" output/pdf/ia_fechamento_analitico.pdf
