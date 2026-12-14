# Verificação numérica: substituição por IA e divisão em equipes (passos 1 e 2)

**Data**: 2026-12-14
**Script**: `model/verificar_exemplo_substituicao_e_divisao.py` (comando: `python3 -I model/verificar_exemplo_substituicao_e_divisao.py`)
**Nota conferida**: `model/exemplo_substituicao_e_divisao.md`
**Parâmetros**: $\alpha = 0,75$; massa fixa $m = 0,1364$; grade de alíquotas logarítmica de 1e-09 a 1 com 400 pontos (60 na varredura com teste de Nash), refinada por bisseção.
**Tolerâncias**: 1e-10 (só bisseção); 1e-06 (dependem da seção áurea); 1e-05 (fronteiras, erro relativo ao valor; equilíbrio misto, erro absoluto); números da nota: 0,51 unidade da última casa escrita.

Cada grandeza é obtida das primitivas por método numérico (bisseção, seção áurea, varredura de alíquotas, teste de melhor resposta) e comparada com a fórmula fechada da nota. No painel da nota, os números também são comparados com os feitos à mão. Os testes perfil a perfil usam uma grade de $a$ fora dos limiares $a_n$.

## Alcance das comparações

- Economia, salário, lucro, $D$, $r$, $a_\chi$, $a_m$, máximo de $D$, interesse e ideal do mediano não dependem de $c$ nem de $K$: são conferidos uma vez por valor de $\chi$. Os limiares $a_n$ são conferidos uma vez por par ($\chi$, $K$). $s$ e $n^*$ são conferidos em todos os cenários, e os do cenário de tetos de viabilidade repetem os do painel da nota.
- $a_K$ não é comparado em separado: a função cuja raiz o define é a mesma de $a_\chi$.
- Tipo "fronteira: condição necessária": coincide por construção com a condição do grupo unido. A fronteira superior do jogo das equipes é conferida pelo tipo "fronteira" na chave `sup_equipes`, obtida do teste de Nash sobre perfis com $j$ equipes de esforço igual.
- Tipo "fronteira nula": zero contra zero, nos pontos em que o grupo não tem interesse.
- Tipo "misto: desvios": passa por construção, salvo erro nos pesos binomiais ou na integral da oposição.
- Tipo "perfil": cobre perfis com $j$ equipes de esforço igual e o perfil sem esforço; perfis de defesa com esforços diferentes não são testados.
- A coluna "Maior erro" do resumo é relativa ao valor no tipo "fronteira"; nos demais tipos de fórmula é dividida por $\max\{1, |\text{referência}|\}$, isto é, absoluta para grandezas menores que 1; é absoluta no tipo "nota" e vale 0 ou 1 nas checagens lógicas.

## Resumo

Comparações: 1275. Falhas: 0.

| Tipo | Comparações | Falhas | Maior erro | Maior tolerância |
|---|---|---|---|---|
| aliquota | 24 | 0 | 1.70e-08 | 1.00e-06 |
| barganha | 144 | 0 | 1.33e-08 | 1.00e-06 |
| economia | 72 | 0 | 1.74e-14 | 1.00e-10 |
| fronteira | 184 | 0 | 3.13e-07 | 1.00e-05 |
| fronteira nula | 10 | 0 | 1.57e-08 | 1.00e-06 |
| fronteira: condição necessária | 46 | 0 | 2.85e-07 | 1.00e-05 |
| interesse | 5 | 0 | 6.11e-09 | 5.00e-01 |
| limiar | 24 | 0 | 5.55e-09 | 1.00e-06 |
| misto | 123 | 0 | 1.31e-07 | 5.00e-01 |
| misto: desvios | 41 | 0 | 0.00e+00 | 5.00e-01 |
| n* | 48 | 0 | 0.00e+00 | 5.00e-01 |
| nota | 144 | 0 | 4.90e-03 | 5.00e-01 |
| perfil | 410 | 0 | 0.00e+00 | 5.00e-01 |

## Cenário: painel da nota ($\chi = 2,50$, $c = 1,00$, $K = 4$)

Limiares (numérico): a_chi = 0,6000; a_1 = 0,3750; a_2 = 0,5000; a_3 = 0,5625; a_m = 0,6667; a_pico_d = 0,6000; d_max = 0,4091.
Menor valor de $Y - w_A$ na grade de $a$: 0,00025 (positivo: o grupo mantém o interesse).

| $a$ | $Y$ | $L_A$ | $w_A$ | $\Pi$ | $D$ | $r$ | $s$ | $n^*$ | $\underline\tau$ | $\bar\tau$ (grupo unido) | $\bar\tau$ (equipes, teste de Nash) | razão, massa fixa |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0,30 | 1,2903 | 0,6774 | 1,2143 | 0,1452 | 0,1452 | 1,000 | 0,667 | 1 | 0,0664 | 0,0664 | 0,0664 | 1,00 |
| 0,40 | 1,4286 | 0,6429 | 1,3333 | 0,2143 | 0,2143 | 1,000 | 1,143 | 2 | 0,0697 | 0,0784 | 0,0784 | 0,75 |
| 0,50 | 1,6000 | 0,6000 | 1,5000 | 0,3000 | 0,3000 | 1,000 | 2,000 | 2 | 0,0357 | 0,0769 | 0,0769 | 0,40 |
| 0,60 | 1,8182 | 0,5455 | 1,7500 | 0,4091 | 0,4091 | 1,000 | 4,000 | 4 | 0,0077 | 0,0484 | 0,0484 | 0,16 |
| 0,65 | 1,9512 | 0,5122 | 1,7500 | 0,5671 | 0,3841 | 1,476 | 5,905 | nenhum | 0,0109 | 0,0974 | 0,0974 | 0,13 |
| 0,70 | 2,1053 | 0,4737 | 1,7500 | 0,7500 | 0,3553 | 2,111 | 8,444 | nenhum | 0,0097 | 0,1083 | 0,1083 | 0,12 |
| 0,80 | 2,5000 | 0,3750 | 1,7500 | 1,2188 | 0,2813 | 4,333 | 17,333 | nenhum | 0,0050 | 0,0705 | 0,0705 | 0,15 |
| 0,90 | 3,0769 | 0,2308 | 1,7500 | 1,9038 | 0,1731 | 11,000 | 44,000 | nenhum | 0,0014 | 0,0214 | 0,0214 | 0,35 |

| $a$ | Mediano | Ideal do mediano | Com expectativa de defesa | Com expectativa contrária |
|---|---|---|---|---|
| 0,30 | A | 0,0589 | 0,0589 | 0,0589 |
| 0,40 | A | 0,0667 | 0,0667 | 0,0667 |
| 0,50 | A | 0,0625 | 0,0625 | 0,0357 |
| 0,60 | A | 0,0375 | 0,0375 | 0,0077 |
| 0,65 | A | 0,1031 | 0,0974 | 0,0109 |
| 0,70 | serviços | 0,5250 | 0,1083 | 0,0097 |
| 0,80 | serviços | 0,6000 | 0,0705 | 0,0050 |
| 0,90 | serviços | 0,6750 | 0,0214 | 0,0014 |

Perfis de defesa testados por melhor resposta em 28 pares ($a$, $\tau$); divergências em relação à seção 4.3 da nota: 0.

Equilíbrio misto simétrico em $\tau = \underline\tau/2$:

| $a$ | $\tau$ | $x$ | Prob. de implementação |
|---|---|---|---|
| 0,30 | 0,03320 | 0,3039 | 0,2043 |
| 0,45 | 0,02669 | 0,3744 | 0,2699 |
| 0,55 | 0,00982 | 0,4494 | 0,3442 |
| 0,58 | 0,00592 | 0,4647 | 0,3599 |
| 0,65 | 0,00547 | 0,4864 | 0,3825 |
| 0,80 | 0,00248 | 0,4979 | 0,3947 |
| 0,90 | 0,00068 | 0,4996 | 0,3964 |

## Cenário: custo de substituição baixo ($\chi = 1,80$, $c = 1,00$, $K = 4$)

Limiares (numérico): a_chi = 0,4444; a_1 = 0,2424; a_2 = 0,3478; a_3 = 0,4068; a_m = 0,6667; a_pico_d = 0,4444; d_max = 0,2500.
Menor valor de $Y - w_A$ na grade de $a$: 0,00025 (positivo: o grupo mantém o interesse).

| $a$ | $Y$ | $L_A$ | $w_A$ | $\Pi$ | $D$ | $r$ | $s$ | $n^*$ | $\underline\tau$ | $\bar\tau$ (grupo unido) | $\bar\tau$ (equipes, teste de Nash) | razão, massa fixa |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0,30 | 1,2903 | 0,6774 | 1,2143 | 0,1452 | 0,1452 | 1,000 | 1,463 | 2 | 0,0443 | 0,0664 | 0,0664 | 0,50 |
| 0,40 | 1,4286 | 0,6429 | 1,3333 | 0,2143 | 0,2143 | 1,000 | 2,857 | 3 | 0,0199 | 0,0784 | 0,0784 | 0,19 |
| 0,50 | 1,6000 | 0,6000 | 1,4000 | 0,3600 | 0,2400 | 1,500 | 6,000 | nenhum | 0,0106 | 0,1039 | 0,1039 | 0,09 |
| 0,60 | 1,8182 | 0,5455 | 1,4000 | 0,6000 | 0,2182 | 2,750 | 11,000 | nenhum | 0,0068 | 0,0892 | 0,0892 | 0,08 |
| 0,65 | 1,9512 | 0,5122 | 1,4000 | 0,7463 | 0,2049 | 3,643 | 14,571 | nenhum | 0,0051 | 0,0724 | 0,0724 | 0,08 |
| 0,70 | 2,1053 | 0,4737 | 1,4000 | 0,9158 | 0,1895 | 4,833 | 19,333 | nenhum | 0,0038 | 0,0554 | 0,0554 | 0,09 |
| 0,80 | 2,5000 | 0,3750 | 1,4000 | 1,3500 | 0,1500 | 9,000 | 36,000 | nenhum | 0,0017 | 0,0263 | 0,0263 | 0,14 |
| 0,90 | 3,0769 | 0,2308 | 1,4000 | 1,9846 | 0,0923 | 21,500 | 86,000 | nenhum | 0,0005 | 0,0072 | 0,0072 | 0,35 |

| $a$ | Mediano | Ideal do mediano | Com expectativa de defesa | Com expectativa contrária |
|---|---|---|---|---|
| 0,30 | A | 0,0589 | 0,0589 | 0,0443 |
| 0,40 | A | 0,0667 | 0,0667 | 0,0199 |
| 0,50 | A | 0,1250 | 0,1039 | 0,0106 |
| 0,60 | A | 0,2300 | 0,0892 | 0,0068 |
| 0,65 | A | 0,2825 | 0,0724 | 0,0051 |
| 0,70 | serviços | 0,5250 | 0,0554 | 0,0038 |
| 0,80 | serviços | 0,6000 | 0,0263 | 0,0017 |
| 0,90 | serviços | 0,6750 | 0,0072 | 0,0005 |

Perfis de defesa testados por melhor resposta em 28 pares ($a$, $\tau$); divergências em relação à seção 4.3 da nota: 0.

Equilíbrio misto simétrico em $\tau = \underline\tau/2$:

| $a$ | $\tau$ | $x$ | Prob. de implementação |
|---|---|---|---|
| 0,30 | 0,02216 | 0,3842 | 0,2793 |
| 0,45 | 0,00576 | 0,4793 | 0,3751 |
| 0,55 | 0,00436 | 0,4938 | 0,3903 |
| 0,58 | 0,00377 | 0,4954 | 0,3920 |
| 0,65 | 0,00257 | 0,4977 | 0,3944 |
| 0,80 | 0,00085 | 0,4995 | 0,3963 |
| 0,90 | 0,00023 | 0,4999 | 0,3967 |

## Cenário: custo de substituição acima de alpha/(1-alpha) ($\chi = 4,00$, $c = 1,00$, $K = 4$)

Limiares (numérico): a_chi = 0,7500; a_1 = 0,5455; a_2 = 0,6667; a_3 = 0,7200; a_m = 0,6667; a_pico_d = 0,7500; d_max = 0,6429.
O grupo perde o interesse em $a_0 = 0,6667$ e o recupera em $a' = 0,8000$.

| $a$ | $Y$ | $L_A$ | $w_A$ | $\Pi$ | $D$ | $r$ | $s$ | $n^*$ | $\underline\tau$ | $\bar\tau$ (grupo unido) | $\bar\tau$ (equipes, teste de Nash) | razão, massa fixa |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0,30 | 1,2903 | 0,6774 | 1,2143 | 0,1452 | 0,1452 | 1,000 | 0,308 | 1 | 0,0664 | 0,0664 | 0,0664 | 1,00 |
| 0,40 | 1,4286 | 0,6429 | 1,3333 | 0,2143 | 0,2143 | 1,000 | 0,500 | 1 | 0,0784 | 0,0784 | 0,0784 | 1,00 |
| 0,50 | 1,6000 | 0,6000 | 1,5000 | 0,3000 | 0,3000 | 1,000 | 0,800 | 1 | 0,0769 | 0,0769 | 0,0769 | 1,00 |
| 0,60 | 1,8182 | 0,5455 | 1,7500 | 0,4091 | 0,4091 | 1,000 | 1,333 | 2 | 0,0379 | 0,0484 | 0,0484 | 0,78 |
| 0,65 | 1,9512 | 0,5122 | 1,9286 | 0,4756 | 0,4756 | 1,000 | 1,793 | 2 | 0,0088 | 0,0153 | 0,0153 | 0,62 |
| 0,70 | 2,1053 | 0,4737 | 2,1667 | 0,5526 | 0,5526 | 1,000 | 2,545 | 3 | 0,0000 | 0,0000 | 0,0000 | n.d. |
| 0,80 | 2,5000 | 0,3750 | 2,5000 | 0,9375 | 0,5625 | 1,667 | 6,667 | nenhum | 0,0000 | 0,0000 | 0,0000 | n.d. |
| 0,90 | 3,0769 | 0,2308 | 2,5000 | 1,7308 | 0,3462 | 5,000 | 20,000 | nenhum | 0,0029 | 0,0411 | 0,0411 | 0,38 |

| $a$ | Mediano | Ideal do mediano | Com expectativa de defesa | Com expectativa contrária |
|---|---|---|---|---|
| 0,30 | A | 0,0589 | 0,0589 | 0,0589 |
| 0,40 | A | 0,0667 | 0,0667 | 0,0667 |
| 0,50 | A | 0,0625 | 0,0625 | 0,0625 |
| 0,60 | A | 0,0375 | 0,0375 | 0,0375 |
| 0,65 | A | 0,0116 | 0,0116 | 0,0088 |
| 0,70 | serviços | 0,5250 | 0,0000 | 0,0000 |
| 0,80 | serviços | 0,6000 | 0,0000 | 0,0000 |
| 0,90 | serviços | 0,6750 | 0,0411 | 0,0029 |

Perfis de defesa testados por melhor resposta em 24 pares ($a$, $\tau$); divergências em relação à seção 4.3 da nota: 0.
Pontos de $a$ pulados nesses testes, porque a fronteira superior é nula: 0,80.

Equilíbrio misto simétrico em $\tau = \underline\tau/2$:

| $a$ | $\tau$ | $x$ | Prob. de implementação |
|---|---|---|---|
| 0,30 | 0,03320 | 0,3039 | 0,2043 |
| 0,45 | 0,03999 | 0,2849 | 0,1875 |
| 0,55 | 0,03311 | 0,2758 | 0,1795 |
| 0,58 | 0,02482 | 0,3089 | 0,2088 |
| 0,65 | 0,00438 | 0,3836 | 0,2787 |
| 0,90 | 0,00143 | 0,4981 | 0,3948 |

## Cenário: só verificação: c = 4, K = 3 ($\chi = 2,50$, $c = 4,00$, $K = 3$)

Limiares (numérico): a_chi = 0,6000; a_1 = 0,4286; a_2 = 0,5455; a_m = 0,6667; a_pico_d = 0,6000; d_max = 0,4091.
Menor valor de $Y - w_A$ na grade de $a$: 0,00025 (positivo: o grupo mantém o interesse).

Perfis de defesa testados por melhor resposta em 28 pares ($a$, $\tau$); divergências em relação à seção 4.3 da nota: 0.

## Cenário: só verificação: c = 0,25, K = 2 ($\chi = 1,80$, $c = 0,25$, $K = 2$)

Limiares (numérico): a_chi = 0,4444; a_1 = 0,3478; a_m = 0,6667; a_pico_d = 0,4444; d_max = 0,2500.
Menor valor de $Y - w_A$ na grade de $a$: 0,00025 (positivo: o grupo mantém o interesse).

Perfis de defesa testados por melhor resposta em 28 pares ($a$, $\tau$); divergências em relação à seção 4.3 da nota: 0.

## Cenário: só verificação: tetos de viabilidade ativos ($\chi = 2,50$, $c = 0,01$, $K = 4$)

Limiares (numérico): a_chi = 0,6000; a_1 = 0,3750; a_2 = 0,5000; a_3 = 0,5625; a_m = 0,6667; a_pico_d = 0,6000; d_max = 0,4091.
Menor valor de $Y - w_A$ na grade de $a$: 0,00025 (positivo: o grupo mantém o interesse).

Perfis de defesa testados por melhor resposta em 28 pares ($a$, $\tau$); divergências em relação à seção 4.3 da nota: 0.

## Itens da nota fora das tabelas

Equilíbrio misto da seção 4.4 da nota ($a = 0,30$, $\tau = 0,05$): $x = 0,5711$, probabilidade de implementação 0,4738.

Extremos locais da fronteira superior na grade de passo 0,02: 2 máximos, 1 mínimo interior.
- primeiro pico: $a = 0,4445$, $\bar\tau = 0,08000$.
- vale: $a = 0,6000$, $\bar\tau = 0,04839$.
- segundo pico: $a = 0,6927$, $\bar\tau = 0,10855$.

