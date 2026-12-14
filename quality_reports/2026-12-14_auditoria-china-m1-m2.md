# Auditoria independente de M1 e M2 sobre abertura e financiamento

**Veredicto de 14/12/2026.** A solução por indução retroativa e os valores da nota conferem. No exemplo, a China escolhe abrir com uma transferência de 4,5 e termina meio ponto à frente. A possibilidade de financiar os pesos fechados depois de uma recusa muda a escolha para fechamento com \(B=4\). Com \(B=5\), volta a vencer a abertura. A versão final distingue corretamente o caixa necessário para investir do incentivo para aceitar.

Examinei exclusivamente `model/ia_china_m1_m2_financiamento.md`, SHA-256 `2a401997cda45b6ec612e0c231cb63fec494161e37205241058a04a2312863d2`, obtido com `shasum -a 256`. As referências de linha correspondem a essa versão. Conferência manual de álgebra, desvios, empates e contas. Sem simulações, formalização em Lean ou validação empírica.

## M1. Incentivos após cada história

O jogo tem informação completa e decisões sequenciais. O conceito pertinente é equilíbrio perfeito em subjogos. A solução usa a verificabilidade da política, a autorização pública para abrir e o fim da rodada após recusa. A alternativa de segunda oferta é outro jogo.

1. **Investimento, linhas 34–37.** A riqueza terminal descontada é \(x-I+2I=x+I\), acrescida de \(B\) na política aberta chinesa. Logo, \(J(x)=\min\{x,\bar I\}\) é o único ótimo e \(P(x)=x+J(x)\) é estritamente crescente mesmo acima do teto. O ganho futuro não empenhável eleva a participação sem financiar o investimento. Para a firma americana, a variação de investimento é estrita se e somente se \(L+\pi_O<\bar I\), pois \(\pi_F>\pi_O\).
2. **Preço, linhas 30–32.** O importador aceita até \(v-b_j\), inclusive. Um preço superior perde a venda, enquanto um preço menor reduz o caixa e o valor privado. A condição \(b_O<v-c\) garante margem positiva nas duas políticas. Os preços são 12 e 6. A utilidade do comprador sobe de 4 para 10. Os lucros americanos são 10 e 4 e, com \(L=0\), esses também são os investimentos. A queda de 6 no lucro e o ganho de 6 do comprador provêm da mesma mudança de preço. O objetivo público usa apenas o efeito sobre a posição tecnológica.
3. **Participação, linhas 39–45.** Em uma única rodada, recusar deixa \(P(W)\). A função \(P\) tem inclinação 2 até o teto e 1 depois. A transferência \(r\) sempre basta. Para \(W\le\bar I\), toda oferta entre 0 e \(r\) mantém o caixa até o teto, logo o mínimo é \([r-B/2]_+\). Em geral, escrevendo \(y=[P(W)-B]_+\), o mínimo é \([P^{-1}(y)-(W-r)]_+\), com inversa \(y/2\) até \(2\bar I\) e \(y-\bar I\) depois. O empate implementa o contrato. Um acordo fechado com transferência não negativa é aceito. Uma oferta rejeitada replica o status quo, já disponível ao governo.

No exemplo, recusar vale \(P(8)=16\). Abrir vale \(10+2s\) para \(0\le s\le11\) e \(21+s\) acima de 11. A participação exige 3, a reposição do investimento fechado sem ajuda exige 5 e a reposição dos 12,5 investidos sob o contrato fechado ótimo exige 9,5. Comparando contratos com a mesma transferência, os investimentos só se igualam quando \(s\ge11\), pois ambos atingem 14.

## M2. Otimização e desvios

Defina \(D_j=d_0+A_j\) e \(u_j(s)=-D_j+HJ(W_j+s)-s^2/(2\kappa)\). Alcançar ou ultrapassar os EUA equivale a \(d_j(s)\le0\). A condição de viabilidade é \(D_j\le H\bar I\). Quando vale, o mínimo voluntário é \(\max\{s_j^{part},D_j/H-W_j\}\). O máximo já incorpora a não negatividade da transferência. Paridade exata pode ser impossível se a menor oferta aceita já gerar liderança chinesa.

A função \(u_j\) é estritamente côncava. Antes da saturação, sua inclinação é \(H-s/\kappa\). Depois, é \(-s/\kappa\). Isso confirma

\[
s_j^*=\max\{s_j^{part},\min\{\kappa H,[\bar I-W_j]_+\}\}.
\]

A fórmula cobre o caso em que a participação exige pagar além do teto produtivo. A diferença \(u_O(s_O^*)-u_F(s_F^*)\) é o ganho \(A_F-A_O\) menos a perda chinesa de qualidade e o custo fiscal diferencial da linha 76. Em empate vence \(F\). Se \(A_F=A_O\), qualquer contrato aberto aceito tem contrapartida fechada aceita com investimento chinês pelo menos igual e mesmo gasto. Quando ambos os ótimos estão no trecho interior, a diferença reduz-se a \(A_F-A_O-Hr\).

### Tabela 1. Conferência das políticas com \(H=1\) e \(\kappa=4{,}5\)

As transferências e investimentos estão em unidades monetárias. A distância é a qualidade americana menos a chinesa. A última coluna usa a utilidade do governo, incluindo o custo fiscal \(s^2/9\).

| Contrato | \(s\) | Investimento EUA | Investimento China | Distância | Utilidade pública |
|---|---:|---:|---:|---:|---:|
| Fechado sem apoio | 0 | 10 | 8 | 5 | −5 |
| Aberto compulsório | 0 | 4 | 3 | 4 | −4 |
| Aberto com adesão mínima | 3 | 4 | 6 | 1 | −2 |
| Aberto com paridade | 4 | 4 | 7 | 0 | −16/9 |
| Fechado ótimo | 4,5 | 10 | 12,5 | 0,5 | −11/4 |
| Aberto ótimo | 4,5 | 4 | 7,5 | −0,5 | −7/4 |
| Fechado com paridade | 5 | 10 | 13 | 0 | −25/9 |

A linha compulsória é inviável sob publicação voluntária sem apoio. O contrato fechado de paridade perde para o fechado ótimo por \(1/36\). O ganho da abertura sobre o fechado ótimo é um ponto, apesar de a China investir cinco unidades a menos. O avanço americano diminui seis.

## Comparações de parâmetros

**Facilidade de financiamento.** No exemplo com \(H=1\), as transferências condicionais são \(\min\{\kappa,6\}\) e \(\max\{3,\min\{\kappa,11\}\}\). Para \(3\le\kappa\le6\) as distâncias são \(5-\kappa\) e \(4-\kappa\). Apenas o ótimo aberto alcança ou ultrapassa os EUA em \(4\le\kappa<5\). Com \(\kappa<3\), o ganho de abrir é \(4-\kappa/2-9/(2\kappa)\). A raiz pertinente é \(4-\sqrt{7}\), com fechamento na igualdade. Acima de 6, a política aberta pode reproduzir a vantagem de um ponto do subsídio comum de 6 ou escolher uma oferta ainda melhor. Assim a abertura vence exatamente quando \(\kappa>4-\sqrt{7}\).

**Segunda rodada, linha 87.** Depois de uma recusa, o melhor contrato fechado de 4,5 rende ao governo \(-11/4>-5\), portanto é crível. A firma recebe 25. A oferta aberta exige \(2(3+s)+B\ge25\) no intervalo relevante. Com \(B=4\), o mínimo de 7,5 supera o ótimo sem essa restrição. A distância é −3,5 e a utilidade \(3{,}5-56{,}25/9=-11/4\). O governo seleciona fechamento. Com \(B=5\), o mínimo de 7 gera distância −3 e utilidade \(3-49/9=-22/9\), superior ao fechamento por \(11/36\). Nos dois casos a participação vincula. A conclusão exige que a segunda oferta seja fechada e encerre a negociação.

**Hardware, linha 89.** Sob contrato único, a viabilidade técnica exige \(H\ge1/2\) em \(O\) e \(H\ge13/14\) em \(F\). As transferências mínimas correspondentes são \(\max\{3,7/H-3\}\) e \(\max\{0,13/H-8\}\). Se \(H=1/2\), a abertura exige 11 para alcançar, embora o governo com \(\kappa=4{,}5\) ofereça apenas 3. No intervalo \(2/3\le H\le4/3\), ambos os subsídios ótimos são \(4{,}5H\) e a vantagem de abrir é \(6-5H\). O governo já escolhe \(F\) em \(H=6/5\) pelo desempate.

Como verificação adicional, fora desse intervalo a vantagem com \(\kappa=4{,}5\) é \(5-2H-9H^2/4\) abaixo de \(2/3\), \(10-11H+9H^2/4\) entre \(4/3\) e \(22/9\), e \(-31/9\) a partir de \(22/9\). A primeira expressão é positiva e as duas últimas negativas nos respectivos domínios. A mudança em \(6/5\) é única para esses parâmetros.

## Ressalvas e alcance

**Críticas ou médias.** Nenhuma falha de solução nas hipóteses escritas. Não há identificação empírica de comportamento de países ou de empresas.

**Esclarecimentos conferidos e limites de interpretação.**

- Na linha 45, \(s_O^{rep}\) é a exigência física de caixa para preservar \(J(W)\). Com adesão voluntária, o mínimo para publicar e preservar é \(\max\{s_O^{part},s_O^{rep}\}\). Por exemplo, com \(W=16,r=5,\bar I=14,B=0\), bastam 3 para repor o investimento, mas a empresa exige 5 para publicar. No exemplo principal a reposição de 5 já assegura a adesão.
- As linhas 34 e 49 explicitam \(\bar I>0\), \(c\ge0\) e o retorno privado de \(2I\) constante ao variar \(H\). A produtividade tecnológica chinesa afeta a posição relativa, enquanto a firma mantém a mesma rentabilidade privada. Se o hardware alterasse essa rentabilidade, seria preciso rever também a participação.
- A proposta individual, a ausência de crédito adicional e os mercados distintos que geram \(r\) são premissas relevantes. A tarifa menor reduz os fundos americanos apenas quando a venda financia investimento ainda abaixo do teto após a abertura. O exercício mantém exógenos o acesso ao hardware, o valor da alternativa e as opções de financiamento.

**Viabilidade em Lean.** Os limiares de participação, os domínios do investimento, as diferenças de valores e as contas racionais podem ser formalizados por casos. A maximização quadrática pode usar completamento de quadrados e comparação com as extremidades. Uma prova de perfeição em subjogos exigiria representar as histórias de recusa e as ofertas de continuação nos dois protocolos.
