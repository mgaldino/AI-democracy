#!/bin/sh
# Na raiz do projeto, conta blocos da versão avaliada, sem reescrever o artigo.
set -eu
export LC_ALL=en_US.UTF-8
source_file=quality_reports/argument_contracts/ia_diffusion/3774ed244a64/ia_diffusion.Rmd
expected=3774ed244a645fe21d7f0d16254f4931865940581a878b6aec1609d6697bf3e1
printf '%s  %s\n' "$expected" "$source_file" | shasum -a 256 -c - >&2
printf '# Extensão dos trechos candidatos\n\nFonte %s, SHA-256 %s.\n\n' "$source_file" "$expected"
printf 'Contagem por wc -w, incluindo equações e marcação. As faixas são disjuntas. São tamanhos atuais, sem desconto do que deve permanecer. Não houve edição, simulação de cortes ou nova paginação.\n\n'
printf '|Bloco|Linhas|Contagem|\n|---|---|---:|\n'
count_passage() {
  size=$(sed -n "$2,$3 p" "$source_file" | wc -w)
  printf '|%s|%s–%s|%d|\n' "$1" "$2" "$3" "$size"
}
count_passage 'Meta de alinhamento' 210 214
count_passage 'Teste operacional da garantia' 250 254
count_passage 'Agregação internacional' 335 341
count_passage 'Números da Tabela 3' 366 366
count_passage 'Magnitude e exemplo' 413 417
count_passage 'Primeira venda' 419 423
count_passage 'Massa eleitoral e três faixas' 435 437
count_passage 'A.1, tecnologia e sequência' 552 554
count_passage 'A.3, efeitos políticos e inferência' 656 665
count_passage 'A.5, bisseção' 837 837
count_passage 'A.6, ofertas' 843 845
printf '\nNo corpo, antes das referências, a mesma contagem dá %d. No fonte inteiro, %d.\n' "$(sed -n '1,/^## References/{ /^## References/!p; }' "$source_file" | wc -w)" "$(wc -w < "$source_file")"
