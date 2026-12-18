# Verificação numérica da reação de Washington

Cenários sintéticos de uma geração e um parceiro por vez. Valores em fração ou unidades de pagamento do modelo.

Fonte de cálculo em `model/verificar_ia_reacao_indispensavel.R`. Ver a nota para a prova dos limites.

Fechado: n = 0.40000000, a = 0.24000000, q = 0.45600000, max T = 1.41327802, V = 0.11680000, U = 0.51680000.

| Medida | Dois parâmetros | Um parâmetro |
|---|---:|---:|
| Vantagem b | 0.530000000 | 0.560000000 |
| Perda se houver corte | 0.300000000 | 0.360000000 |
| Participação a risco fixo | 0.393200000 | 0.395840000 |
| Participação com exigência mantida | 0.366394885 | 0.371920244 |
| Alinhamento com exigência mantida | 0.139289804 | 0.168188815 |
| Risco com exigência mantida | 0.545350383 | 0.522443766 |
| Participação com abertura ótima | 0.530000000 | 0.560000000 |
| Ganho de Pequim | 0.024000000 | 0.024000000 |
| Ganho de Washington | 0.013200000 | 0.043200000 |
| Variação de lucro americano | 0.312400000 | 0.342400000 |
| Ganho de Pequim se a exigência persistisse | -0.059573882 | -0.076913289 |
| Limiar algébrico da média, condicionado aos padrões políticos | 1.555000000 | 1.680000000 |

Mínimo de T aberto no exemplo principal = 1.712034416. Limites estritos de b para ganho americano e queda a risco fixo = 0.5168 e 0.5368.

Limites para excluir raízes no exemplo de um parâmetro = 0.54567080, 0.54857183, 0.46242624. T em 0,43 = 1.57521803.

Exemplo principal com média 1,80, limites = 0.52545792, 0.38618730. T em 0,37 = 1.85453466. Ganho de Washington = -0.05880000.

Todas as verificações passaram.

R version 4.6.1 (2026-06-24)

## Figura 2

221 pontos no intervalo fechado [0,25; 0,36]. Fronteira com exigência mantida = 0.313989617. Fronteira a risco fixo = 0.350877193.

Participação se a exigência continuar no início e no fim = 0.436435674 e 0.371920244.

Versão de ggplot2 4.0.3.
