# M5. Publicação, preparo e duração das cópias

Exercício sintético de 15/12/2026. [Contrato e tabela 2](../model/ia_china_m5_contrato.md). δ = 0,9 e g = 1,6.

V compara a política ótima com o fluxo perpétuo de F em b = 4 e s ótimo estático, mantendo a perda de informação já herdada. A primeira publicação debita 0,3σ/(1 − δ) uma vez. D positivo indica liderança americana.

## Tabela 1. Componentes dos ganhos e requisitos de preparo

B = ln(8,875/3,25) + 0,375. K = ln(N F/6) + ΔT. G = B − K. E é o gasto fiscal adicional de preparar em F menos o ganho de qualidade chinesa no treino.

| B | ΔT | K | G | N F | s preparo | E | H sem custo extra | H mínimo viável |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1,379583 | 0,969060 | 1,320619 | 0,058964 | 8,527693 | 1,808392 | 0,192505 | 1,150181 | 0,700599 |

## Tabela 2. Cópia curta com d = 2,9 e H = 1

Estado (r,z). A geração atende se r = 1. Há publicação anterior se z = 1. Sem publicação anterior, preparar desde r = 0 exige σ < 0,125248. Publicar desde r = 1 exige σ < 0,196546. Os limites são [G − E(1 − δ)/δ]/0,3 e G/0,3. Em empate prevalecem F e a menor transferência.

| σ | Estado | Ação | s | b | D seguinte | Próximo | V |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 0,100000 | 00 | F | 1,808392 | 4,000000 | 2,900000 | 10 | 0,068170 |
| 0,100000 | 01 | F | 1,808392 | 4,000000 | 2,900000 | 11 | 0,338170 |
| 0,100000 | 10 | O | 3,000000 | 10,000000 | 2,386896 | 11 | 0,289639 |
| 0,100000 | 11 | O | 3,000000 | 10,000000 | 2,386896 | 11 | 0,589639 |
| 0,180000 | 00 | F | 0,527693 | 4,000000 | 3,039920 | 00 | 0,000000 |
| 0,180000 | 01 | F | 1,808392 | 4,000000 | 2,900000 | 11 | 0,338170 |
| 0,180000 | 10 | O | 3,000000 | 10,000000 | 2,386896 | 11 | 0,049639 |
| 0,180000 | 11 | O | 3,000000 | 10,000000 | 2,386896 | 11 | 0,589639 |
| 1,000000 | 00 | F | 0,527693 | 4,000000 | 3,039920 | 00 | 0,000000 |
| 1,000000 | 01 | F | 1,808392 | 4,000000 | 2,900000 | 11 | 0,338170 |
| 1,000000 | 10 | F | 0,527693 | 4,000000 | 3,039920 | 00 | 0,000000 |
| 1,000000 | 11 | O | 3,000000 | 10,000000 | 2,386896 | 11 | 0,589639 |

Com H = 0,5, desde r = 0 o teto impede o preparo. Desde r = 1 seria possível preservar aptidão publicando com s = 4,183611, mas a continuação não cobre o custo. Nos três valores de σ, só o estado 11 publica, uma última vez.
## Tabela 3. Duas rodadas com d = 4 e H = 1

Estado (z,k). A cópia anterior atende se k = 1. Desde 00 a entrada exige σ < (G + δB)/[0,3(1 + δ)] = 2,281735, acima de todo σ admissível. A trajetória é 00 → 11 → 10 → 11 e repete as duas últimas fases.

| σ | Estado | Ação | s | b | D seguinte | Próximo | V |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 0,100000 | 00 | O | 3,000000 | 10,000000 | 2,386896 | 11 | 6,545205 |
| 0,100000 | 10 | O | 3,000000 | 10,000000 | 2,386896 | 11 | 6,845205 |
| 0,100000 | 11 | F | 0,527693 | 10,000000 | 2,035336 | 10 | 7,540268 |
| 0,180000 | 00 | O | 3,000000 | 10,000000 | 2,386896 | 11 | 6,305205 |
| 0,180000 | 10 | O | 3,000000 | 10,000000 | 2,386896 | 11 | 6,845205 |
| 0,180000 | 11 | F | 0,527693 | 10,000000 | 2,035336 | 10 | 7,540268 |
| 1,000000 | 00 | O | 3,000000 | 10,000000 | 2,386896 | 11 | 3,845205 |
| 1,000000 | 10 | O | 3,000000 | 10,000000 | 2,386896 | 11 | 6,845205 |
| 1,000000 | 11 | F | 0,527693 | 10,000000 | 2,035336 | 10 | 7,540268 |

## Tabela 4. Distâncias no ciclo de duas rodadas

Distâncias correntes dos EUA à geração chinesa interna e à melhor cópia pública antes e depois de decidir. A primeira entrada, sem cópia anterior, fica fora do ciclo.

| Ação | Interna | Pública antes | Pública depois |
| --- | --- | --- | --- |
| O | 2,035336 | 5,235336 | 2,035336 |
| F | 2,386896 | 3,635336 | 3,635336 |

## Verificações

A distância mínima de uma cópia de idade 1 é 3,139598 e de idade 2 é 4,739598. Em d = 4, a distância máxima da cópia de idade 1 após abrir com N ≥ 6 é 3,986896. Valem as condições iniciais do contrato.

Maior resíduo absoluto de Bellman nos três σ por cenário, na ordem curto, curto com H = 0,5 e duas rodadas, 8,304e-14 / 0,000e+00 / 8,260e-14.

A iteração foi confrontada com as somas descontadas das trajetórias, inclusive nos dois limiares de entrada do caso curto. As ações incluem ausência de oferta e publicação sem melhora comercial. Tolerância de empate de 10⁻¹¹.

Reproduzir da raiz com `LC_ALL=pt_BR.UTF-8 LANG=pt_BR.UTF-8 Rscript --vanilla model/verificar_china_m5.R`.

R version 4.6.1 (2026-06-24)
