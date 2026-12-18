# Proposição 2 e Figura 3

Exercício teórico sem estimação. Parâmetros de A.7, com perda de 0,36 na figura.
Rodar model/figura_ia_reacao.R e model/figura_ia_mu.R a partir da raiz.

| Regime | Perda | r | L | K | Cota inferior para a derivada de M |
|---|---:|---:|---:|---:|---:|
| F | 0.50 | 0.4000000000 | 1.0633333333 | 1.3632780215 | 0.08736797 |
| O | 0.25 | 0.4364356738 | 2.4832227091 | 2.8195272727 | 1.54817506 |
| O | 0.36 | 0.3719202442 | 1.5473493710 | 1.8195272727 | 0.36483817 |

Perda crítica no regime de alta valoração = 0.3139896168.
Em cada regime há duas raízes nos extremos de [L,K] e três no interior. Ver a prova A.8.

| Média | Fechado | Aberto | Variação em pontos percentuais | Benefício bruto chinês | Washington |
|---|---:|---:|---:|---:|---:|
| 0.35 | 0.628000000 | 0.560000000 | -6.800000 | 0.000000000 | -0.068000000 |
| 1.50 | 0.400000000 | 0.560000000 | +16.000000 | 0.144000000 | +0.043200000 |
| 2.00 | 0.400000000 | 0.371920244 | -2.807976 | 0.043086711 | -0.180339542 |

Média com 82 e 18 mercados, custo mundial por mercado de 0.12. Participação 0.400000000 para 0.526145644. Ganhos de Pequim +0.005835608 e Washington +0.002962882.
Contribuição dos 82 mercados por unidade do total = 0.11808000.
Contraste privado idealizado a risco zero = -0.0680. Diferença entre mercados com e sem abertura na linha intermediária = 0.1600.

Verificados 301 pontos por regime para F e para cada uma das 221 perdas de O. A prova contínua usa desigualdades independentes da grade.
A coluna fim do último intervalo em figures/ia_mu.csv é infinita por construção.
R version 4.6.1 (2026-06-24)
ggplot2 4.0.3
