# China e abertura dos pesos em M1 a M4

15/12/2026. Exercícios sintéticos. Reproduzir da raiz com `Rscript --vanilla model/verificar_china_m1_m4_boxcox.R`.

M2 reúne M1 e M2 sem disputa. M3a, M3b e M3c usam ρ = 1/2 e α igual a 0, 1/4 e 1. Há compra e acordo em ambas as políticas. F mantém os pesos fechados e O publica. Cada coluna de política é condicional à sua implementação.

A distância D é 3 + f(A) − f(HJ), com f(x) = ln(x) se ν = 1 e (x^(1−ν) − 1)/(1−ν) nos demais casos. A e J são investimentos americano e chinês. O caixa chinês é 8 em F e 3 em O, o teto é 14 e os pisos de apoio são 0 e 3. Em M3, C é a concessão esperada integral. O preço desconta αC uma única vez.

## Tabela 1. Preços, investimentos americanos e concessões esperadas

| Caso | Preço F | Preço O | A F | A O | C F | C O |
| --- | --- | --- | --- | --- | --- | --- |
| M2 | 12,000000 | 6,000000 | 10,000000 | 4,000000 | 0,000000 | 0,000000 |
| M3a | 12,000000 | 6,000000 | 10,000000 | 4,000000 | 4,500000 | 3,000000 |
| M3b | 10,875000 | 5,250000 | 8,875000 | 3,250000 | 4,500000 | 3,000000 |
| M3c | 7,500000 | 3,000000 | 5,500000 | 1,000000 | 4,500000 | 3,000000 |

## Tabela 2. Contratos ótimos com H = 1

O valor do governo antes da etapa doméstica é V = −D − s²/9 − C/4. D positivo indica liderança americana.

| Caso | ν | s* F | s* O | J F | J O | D F | D O | V F | V O |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| M2 | 0,000000 | 4,500000 | 4,500000 | 12,500000 | 7,500000 | 0,500000 | -0,500000 | -2,750000 | -1,750000 |
| M3a | 0,000000 | 4,500000 | 4,500000 | 12,500000 | 7,500000 | 0,500000 | -0,500000 | -3,875000 | -2,500000 |
| M3b | 0,000000 | 4,500000 | 4,500000 | 12,500000 | 7,500000 | -0,625000 | -1,250000 | -2,750000 | -1,750000 |
| M3c | 0,000000 | 4,500000 | 4,500000 | 12,500000 | 7,500000 | -4,000000 | -3,500000 | 0,625000 | 0,500000 |
| M2 | 1,000000 | 0,527693 | 3,000000 | 8,527693 | 6,000000 | 3,159266 | 2,594535 | -3,190206 | -3,594535 |
| M3a | 1,000000 | 0,527693 | 3,000000 | 8,527693 | 6,000000 | 3,159266 | 2,594535 | -4,315206 | -4,344535 |
| M3b | 1,000000 | 0,527693 | 3,000000 | 8,527693 | 6,000000 | 3,039920 | 2,386896 | -4,195859 | -4,136896 |
| M3c | 1,000000 | 0,527693 | 3,000000 | 8,527693 | 6,000000 | 2,561429 | 1,208241 | -3,717369 | -2,958241 |
| M2 | 2,000000 | 0,069113 | 3,000000 | 8,069113 | 6,000000 | 3,023929 | 2,916667 | -3,024460 | -3,916667 |
| M3a | 2,000000 | 0,069113 | 3,000000 | 8,069113 | 6,000000 | 3,023929 | 2,916667 | -4,149460 | -4,666667 |
| M3b | 2,000000 | 0,069113 | 3,000000 | 8,069113 | 6,000000 | 3,011253 | 2,858974 | -4,136784 | -4,608974 |
| M3c | 2,000000 | 0,069113 | 3,000000 | 8,069113 | 6,000000 | 2,942111 | 2,166667 | -4,067642 | -3,916667 |

## Tabela 3. Ganho de abrir antes dos custos domésticos

G soma o ganho tecnológico bruto e a concessão evitada ponderada por λ = 1/4, descontando o custo fiscal adicional. O governo fecha em empate.

| Caso | ν | H | D F − D O | Fiscal O − F | Diplomacia | G | Escolha |
| --- | --- | --- | --- | --- | --- | --- | --- |
| M2 | 0,000000 | 1,000000 | 1,000000 | 0,000000 | 0,000000 | 1,000000 | O |
| M3a | 0,000000 | 1,000000 | 1,000000 | 0,000000 | 0,375000 | 1,375000 | O |
| M3b | 0,000000 | 1,000000 | 0,625000 | 0,000000 | 0,375000 | 1,000000 | O |
| M3c | 0,000000 | 1,000000 | -0,500000 | 0,000000 | 0,375000 | -0,125000 | F |
| M2 | 1,000000 | 1,000000 | 0,564731 | 0,969060 | 0,000000 | -0,404329 | F |
| M3a | 1,000000 | 1,000000 | 0,564731 | 0,969060 | 0,375000 | -0,029329 | F |
| M3b | 1,000000 | 1,000000 | 0,653024 | 0,969060 | 0,375000 | 0,058964 | O |
| M3c | 1,000000 | 1,000000 | 1,353189 | 0,969060 | 0,375000 | 0,759129 | O |
| M2 | 2,000000 | 1,000000 | 0,107263 | 0,999469 | 0,000000 | -0,892207 | F |
| M3a | 2,000000 | 1,000000 | 0,107263 | 0,999469 | 0,375000 | -0,517207 | F |
| M3b | 2,000000 | 1,000000 | 0,152279 | 0,999469 | 0,375000 | -0,472190 | F |
| M3c | 2,000000 | 1,000000 | 0,775445 | 0,999469 | 0,375000 | 0,150975 | O |

## Tabela 4. H mínimo para paridade no caso logarítmico

Aos investimentos da tabela 2, o limiar é exp(3) A/J. Com log, mudar H desloca as duas distâncias por −ln(H) sem mudar os subsídios nem o ganho de abrir.

| Caso | H mínimo F | H mínimo O |
| --- | --- | --- |
| M2 | 23,553308 | 13,390358 |
| M3a | 23,553308 | 13,390358 |
| M3b | 20,903561 | 10,879666 |
| M3c | 12,954319 | 3,347589 |

## Tabela 5. Sensibilidade a H em M2 e em M3 com α = 1/4

A tabela 3 contém H = 1. Os contratos são reotimizados.

| Caso | ν | H | D F − D O | Fiscal O − F | Diplomacia | G | Escolha |
| --- | --- | --- | --- | --- | --- | --- | --- |
| M2 | 0,000000 | 0,500000 | 3,875000 | 0,437500 | 0,000000 | 3,437500 | O |
| M3b | 0,000000 | 0,500000 | 3,500000 | 0,437500 | 0,375000 | 3,437500 | O |
| M2 | 1,000000 | 0,500000 | 0,564731 | 0,969060 | 0,000000 | -0,404329 | F |
| M3b | 1,000000 | 0,500000 | 0,653024 | 0,969060 | 0,375000 | 0,058964 | O |
| M2 | 2,000000 | 0,500000 | 0,062489 | 0,997946 | 0,000000 | -0,935457 | F |
| M3b | 2,000000 | 0,500000 | 0,107505 | 0,997946 | 0,375000 | -0,515441 | F |
| M2 | 0,000000 | 2,000000 | 2,000000 | 5,000000 | 0,000000 | -3,000000 | F |
| M3b | 0,000000 | 2,000000 | 1,625000 | 5,000000 | 0,375000 | -3,000000 | F |
| M2 | 1,000000 | 2,000000 | 0,564731 | 0,969060 | 0,000000 | -0,404329 | F |
| M3b | 1,000000 | 2,000000 | 0,653024 | 0,969060 | 0,375000 | 0,058964 | O |
| M2 | 2,000000 | 2,000000 | 0,128896 | 0,999865 | 0,000000 | -0,870969 | F |
| M3b | 2,000000 | 2,000000 | 0,173912 | 0,999865 | 0,375000 | -0,450953 | F |

## Tabela 6. M4 com H = 1 e custo unitário de controle γ

Livre e Piso são perdas adicionais sobre o fechamento, com acesso y ou reduzido a 0,2. O menor custo determina o acesso η sob publicação. V F e V O já incorporam a perda doméstica total. A escolha e os valores usam log e α = 1/4.

| γ | y | Livre | Piso | η | Adicional | V F | V O | G líquido | Escolha |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 7,000000 | 0,300000 | 0,600000 | 0,700000 | 0,300000 | 0,600000 | -6,395859 | -6,936896 | -0,541036 | F |
| 7,000000 | 0,500000 | 1,800000 | 2,100000 | 0,500000 | 1,800000 | -6,395859 | -8,136896 | -1,741036 | F |
| 7,000000 | 0,800000 | 0,300000 | 4,200000 | 0,800000 | 0,300000 | -6,395859 | -6,636896 | -0,241036 | F |
| 7,000000 | 1,000000 | -0,200000 | 5,600000 | 1,000000 | -0,200000 | -6,395859 | -6,136896 | 0,258964 | O |
| 3,000000 | 0,300000 | 0,600000 | 0,300000 | 0,200000 | 0,300000 | -6,395859 | -6,636896 | -0,241036 | F |
| 3,000000 | 0,500000 | 1,800000 | 0,900000 | 0,200000 | 0,900000 | -6,395859 | -7,236896 | -0,841036 | F |
| 3,000000 | 0,800000 | 0,300000 | 1,800000 | 0,800000 | 0,300000 | -6,395859 | -6,636896 | -0,241036 | F |
| 3,000000 | 1,000000 | -0,200000 | 2,400000 | 1,000000 | -0,200000 | -6,395859 | -6,136896 | 0,258964 | O |

## Tabela 7. Ganho líquido em M4 sob outras hipóteses

Nas colunas linear e ν = 2, α = 1/4. A China abre apenas com ganho positivo.

| γ | y | Linear | Log α = 0 | Log α = 1/4 | Log α = 1 | ν = 2 |
| --- | --- | --- | --- | --- | --- | --- |
| 7,000000 | 0,300000 | 0,400000 | -0,629329 | -0,541036 | 0,159129 | -1,072190 |
| 7,000000 | 0,500000 | -0,800000 | -1,829329 | -1,741036 | -1,040871 | -2,272190 |
| 7,000000 | 0,800000 | 0,700000 | -0,329329 | -0,241036 | 0,459129 | -0,772190 |
| 7,000000 | 1,000000 | 1,200000 | 0,170671 | 0,258964 | 0,959129 | -0,272190 |
| 3,000000 | 0,300000 | 0,700000 | -0,329329 | -0,241036 | 0,459129 | -0,772190 |
| 3,000000 | 0,500000 | 0,100000 | -0,929329 | -0,841036 | -0,140871 | -1,372190 |
| 3,000000 | 0,800000 | 0,700000 | -0,329329 | -0,241036 | 0,459129 | -0,772190 |
| 3,000000 | 1,000000 | 1,200000 | 0,170671 | 0,258964 | 0,959129 | -0,272190 |

## Tabela 8. Intervalos de fechamento em M4 sob log e α = 1/4

Sem controle, as raízes são 0,209827 e 0,885362. Incluem-se os extremos. Na última linha só há fechamento no ponto de empate. Abaixo desse γ crítico a China sempre abre.

| γ | Início | Fim |
| --- | --- | --- |
| 7,000000 | 0,209827 | 0,885362 |
| 3,000000 | 0,219655 | 0,885362 |
| 0,086033 | 0,885362 | 0,885362 |

## Tabela 9. Segunda oferta após recusa em M2 sob log e H = 1

A firma compara a abertura com F financiado. O ganho privado futuro é 4 em O e zero em F. O piso passa a 3 + s* F = 3,527693. O ganho líquido de abrir é -0,702770. Escolha F.

| Caso | ν | s* F | s* O | J F | J O | D F | D O | V F | V O |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Segunda | 1,000000 | 0,527693 | 3,527693 | 8,527693 | 6,527693 | 3,159266 | 2,510241 | -3,190206 | -3,892976 |

## Verificações

Em 74 contratos, os maiores desvios entre a raiz projetada e a maximização direta com extremos foram 1,006e-07 no subsídio e 1,776e-15 no valor.

Passaram as verificações de participação, vendas, concessões, caso linear, solução analítica logarítmica, cancelamento de H, decomposição dos ganhos, custos incrementais e empates nos limites de M4. As decisões usam valores sem arredondamento de exibição e tolerância de 10⁻¹⁰ para empate entre políticas.

R version 4.6.1 (2026-06-24)
