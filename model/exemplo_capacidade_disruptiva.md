# Exemplo numérico: capacidade disruptiva derivada da produção

**Data**: 2026-12-11
**Atualizado em**: 2026-12-12
**Status**: esboço do agente, com fórmulas conferidas por derivação independente e por solução numérica (seção 9). Decisões de desenho da seção 10 não confirmadas pelo autor. Leitura frente aos critérios na seção 8: o exemplo estático, sozinho, não passa no critério do autor.
**Origem**: decisão do autor de 11/12/2026 ("Caminhos 1 e 2"), em `quality_reports/2026-12-11_caminhos-modelo-pergunta-certa.md`.
**Script**: `model/verificar_exemplo_capacidade_disruptiva.py` (rodar com `python3 -I`).
**Tabelas**: `quality_reports/2026-12-11_exemplo-capacidade-disruptiva-resultados.md`.

## 1. O que o exemplo testa

Os três critérios de abandono do memorando:

1. A capacidade menor dos serviços ($b_S < b_A$) e a subida seguida de queda da capacidade agregada saem da tecnologia, sem serem impostas.
2. O ponto em que o grupo que detém a capacidade deixa de defender as eleições é interior ($0 < a < 1$) num conjunto aberto de parâmetros.
3. A previsão difere da de um modelo em que só o emprego importa.

## 2. Economia

- Massa 1 de trabalhadores, uma unidade de trabalho cada. Um proprietário da tecnologia de IA, de medida zero entre os eleitores. No exemplo, o governante é o proprietário.
- Dois produtos. Serviços: uma unidade de trabalho produz uma unidade, em concorrência. O salário de serviços é o numerário: $w_S = p_S = 1$.
- Bem $A$: cada unidade exige um contínuo de tarefas complementares (todas necessárias). A IA executa a fração $a \in [0,1)$ sem custo marginal; restam $1-a$ unidades de trabalho por unidade produzida. Existe uma tecnologia tradicional, pública, que usa uma unidade de trabalho por unidade produzida. O proprietário vende ao preço-limite $p_A = 1$.
- Preferências Cobb-Douglas idênticas: gasto em $A$ igual a $\alpha Y$, onde $Y$ é a renda total.

O equilíbrio de mercado dá, com $L_A$ o emprego em $A$ e $s = 1 - L_A$ o emprego em serviços,

$$Y = \frac{1}{1-a\alpha},\qquad L_A = \frac{\alpha(1-a)}{1-a\alpha},\qquad s = \frac{1-\alpha}{1-a\alpha}.$$

O emprego total é 1 para todo $a$. O excedente do setor $A$ (receita menos o custo de oportunidade do trabalho) é

$$\Sigma = \alpha Y - L_A = \frac{a\alpha}{1-a\alpha}.$$

## 3. Barganha e capacidade disruptiva

Os trabalhadores de $A$ negociam em conjunto com o proprietário. Se param, a produção com IA para, porque as tarefas são complementares. O parâmetro $\theta \in [0,1)$ é a fração do excedente que o proprietário preserva durante a paralisação: $\theta = 0$ corresponde à complementaridade estrita; $\theta > 0$, a uma IA capaz de cobrir parte das tarefas dos grevistas. Durante a paralisação os trabalhadores recebem o salário de serviços.

Com barganha de Nash simétrica, os trabalhadores ficam com $\beta\Sigma$, com $\beta = (1-\theta)/2$:

$$w_A = 1 + \frac{\beta a}{1-a},\qquad \Pi = (1-\beta)\Sigma .$$

A perda do proprietário se os trabalhadores de $A$ param o período inteiro é $\Pi - \theta\Sigma = \beta\Sigma$. Por trabalhador,

$$d_A = \frac{\beta\Sigma}{L_A} = w_A - 1 .$$

A capacidade disruptiva por trabalhador de $A$ é o prêmio salarial. Um trabalhador de serviços que para interrompe o próprio produto, consumido por outras famílias, e impõe perda zero ao proprietário: $d_S = 0$. Na notação de novembro, $b_j = d_j^2/c$, com $c$ o custo de coordenação, igual nos dois setores:

$$b_A = \frac{(w_A-1)^2}{c} > b_S = 0 \quad (a>0),\qquad M_A = L_A b_A = \frac{\beta^2 a^2\alpha}{c\,(1-a)(1-a\alpha)} .$$

$M_A$ cresce com $a$ em todo o intervalo $[0,1)$ e tende a infinito quando $a \to 1$. A oposição máxima que cabe no período, $L_A d_A = \beta\Sigma$, também cresce com $a$ e é limitada por $\beta\alpha/(1-\alpha)$. Em $a = 1$ não resta trabalhador em $A$.

O lucro é proporcional à oposição máxima: $\Pi = \dfrac{1-\beta}{\beta}\, L_A d_A$, para todo $a$.

## 4. Eleições e imposto

Sob eleições competitivas, o grupo majoritário entre os trabalhadores escolhe uma alíquota proporcional $\tau$ sobre toda a renda, com transferência uniforme $T = (\tau - \tau^2/2)Y$ (custo quadrático da tributação). Um eleitor com renda $y$ prefere $\tau(y) = \max\{0,\, 1 - y/Y\}$. Sob competição restrita, $\tau = 0$.

- O grupo $A$ é maioria enquanto $L_A > 1/2$, isto é, para $a < a_m = (2\alpha-1)/\alpha$.
- O interesse de um trabalhador do grupo $j$ nas eleições é $V_j(\tau) = T - \tau y_j$.
- O ganho do proprietário com a restrição é o imposto que deixa de pagar: $G = \tau\Pi$.

## 5. Jogo político

A sequência é a do esboço de novembro. O governante mantém as regras ou propõe a restrição. Havendo proposta, cada grupo escolhe o esforço por trabalhador $e_j \in [0,1]$, ao custo $\tfrac12 L_j c\, e_j^2$, e gera oposição $Z = \sum_j L_j d_j e_j$. O governante implementa se $G > Z$ e retira a proposta caso contrário. Os grupos não fazem transferências entre si, e não há pagamentos do proprietário aos grupos (a seção 7 relaxa isso).

Como $d_S = 0$, só o grupo $A$ gera oposição. Ele defende a alíquota $\tau$ se o seu interesse cobre o custo mínimo de dissuadir e se a dissuasão cabe no período:

$$L_A V_A(\tau) \ \ge\ \frac{G^2}{2M_A} \qquad\text{e}\qquad G \le L_A d_A .$$

Escrevendo $\rho = \big((1-\beta)/\beta\big)^2$, as duas condições equivalem a

$$\tau \ \le\ \bar\tau(a) = \min\left\{ \frac{2\,(Y - w_A)}{Y + c\rho},\ \frac{\beta}{1-\beta} \right\}, \qquad \text{com } \bar\tau = 0 \text{ se } w_A \ge Y .$$

O esforço mínimo que dissuade o proprietário é $e = G/(L_A d_A) = \tau\,(1-\beta)/\beta$, que independe de $a$: como o lucro é proporcional à oposição máxima, o custo por trabalhador de defender uma dada alíquota, $\tfrac{c}{2}\rho\,\tau^2$, é o mesmo para todo $a$. A automação desloca $\bar\tau$ só pelo interesse $V_A$, isto é, pela distância entre o salário de $A$ e a renda média.

O eleitor mediano, antecipando o jogo, escolhe a maior alíquota que não passa nem do seu ideal nem de $\bar\tau$. A alíquota de equilíbrio é $\tau^* = \min\{\tau_{\text{mediano}},\ \bar\tau\}$.

Três hipóteses de solução do jogo, todas do agente:

- O custo do esforço é pago no estágio 3, antes da decisão do proprietário. Se fosse pago só em caso de execução da ameaça, a ameaça precisaria de compromisso para ter crédito.
- O proprietário indiferente (dissuasão certa) mantém as regras, e o esforço fica fora da trajetória de equilíbrio. Se ele propusesse e recuasse, o grupo pagaria o custo em equilíbrio, e um mediano do grupo $A$ escolheria $(Y - w_A)/(Y + c\rho)$, metade do primeiro termo de $\bar\tau$.
- O grupo indiferente entre dissuadir e ceder dissuade. Com grupos que agem como um só e $d_S = 0$, o subjogo de esforço tem equilíbrio único fora desse ponto de indiferença.

**Comparação: federação única.** Se uma federação somasse o interesse de todos os trabalhadores, como no esboço de novembro, a condição seria $L_A V_A + sV_S \ge G^2/(2M_A)$, isto é,

$$\tau \ \le\ \bar\tau_U(a) = \min\left\{ \frac{2\,\Pi}{Y + L_A c\rho},\ \frac{\beta}{1-\beta} \right\}.$$

## 6. Resultados

1. **O salário de $A$ alcança a renda média em** $a_0 = \dfrac{\alpha - \beta}{\alpha(1-\beta)}$, que está em $(0,1)$ sempre que $\beta < \alpha$. A partir daí $\bar\tau = 0$: o grupo que detém a capacidade perde com qualquer alíquota positiva e deixa de defendê-la.
2. **A alíquota de equilíbrio sobe e depois cai a zero em $a_0 < 1$**, enquanto a alíquota desejada pelo trabalhador de serviços, $a\alpha$, cresce com $a$. A origem do formato depende de $\theta$. Com $\theta = 0$ e $c = 1$, a dissuasão não restringe: a alíquota é o ideal do mediano do grupo $A$, $1 - w_A/Y$, que tem esse formato por si só. Com $\theta = 0{,}5$, a dissuasão restringe em todo o intervalo, e a alíquota é $\bar\tau(a)$.
3. **Com a federação única, o teto $\bar\tau_U$ cresce com $a$.** A alíquota de equilíbrio é $\min\{\tau_{\text{mediano}}, \bar\tau_U\}$: enquanto o grupo $A$ é maioria e o ideal dele restringe, ela coincide com a do caso de três grupos; quando os serviços viram maioria, salta para $\min\{a\alpha, \bar\tau_U\}$ e cresce. A diferença entre as duas previsões vem de separar quem detém a capacidade de quem tem interesse.
4. **Com complementaridade estrita** ($\theta = 0$, $\beta = 1/2$), $a_0 = a_m$: o grupo $A$ deixa de ter interesse na redistribuição no mesmo ponto em que deixa de ser maioria. Isso decorre da identidade $Y - 1 = 2L_A(w_A - 1)$, válida para $\beta = 1/2$.
5. **O emprego total é constante.** Um modelo em que só o emprego importa não prevê mudança alguma.

Os números estão em `quality_reports/2026-12-11_exemplo-capacidade-disruptiva-resultados.md`, para $\alpha = 0{,}75$, $c = 1$ e $\theta \in \{0;\ 0{,}5\}$. Extrato (alíquotas de equilíbrio; $a_m = 0{,}667$ nos dois painéis):

| $a$ | Mediano | Ideal do mediano | Três grupos, $\theta = 0$ | Federação única, $\theta = 0$ | Três grupos, $\theta = 0{,}5$ | Federação única, $\theta = 0{,}5$ |
|---|---|---|---|---|---|---|
| 0,30 | A | 0,059 ($\theta = 0$); 0,142 ($\theta = 0{,}5$) | 0,059 | 0,059 | 0,036 | 0,059 |
| 0,50 | A | 0,063; 0,219 | 0,063 | 0,063 | 0,066 | 0,129 |
| 0,70 | S | 0,525 | 0,000 | 0,429 | 0,094 | 0,260 |
| 0,80 | S | 0,600 | 0,000 | 0,522 | 0,087 | 0,333 |
| 0,90 | S | 0,675 | 0,000 | 0,628 | 0,000 | 0,333 |

Com $\theta = 0$, $a_0 = a_m = 0{,}667$; com $\theta = 0{,}5$, $a_0 = 0{,}889$. A capacidade $M_A$ vai de 0,031 ($a = 0{,}3$) a 4,673 ($a = 0{,}9$) no painel $\theta = 0$.

O desfecho medido no exemplo é a alíquota que as eleições sustentam. Para obter restrição da competição eleitoral como desfecho, falta um ganho do governante que independa do imposto ($G_0 > 0$) e um valor das eleições que independa da transferência ($V_0$), como no esboço de novembro. Não calculei essa versão.

## 7. Teste com pagamentos laterais

Suponha que o proprietário possa pagar ao grupo $A$ para não defender as eleições. O preço é o interesse de $A$, $L_A V_A(\tau)$. O proprietário poupa $\tau\Pi$. Como

$$\tau\Pi - \big(L_A V_A + sV_S\big) = \frac{\tau^2 Y}{2} > 0 \quad\text{e}\quad V_S > 0 \text{ para } 0 < \tau < 2a\alpha,$$

intervalo que contém toda alíquota até o ideal do trabalhador de serviços, $a\alpha$, o proprietário sempre ganha comprando $A$, para todo $a \in (0,1)$. Diretamente: $\tau\Pi - L_A V_A = \tau s\Sigma + \tau^2 L_A Y/2 > 0$, para todo $\theta$.

- Se só os trabalhadores de serviços puderem pagar a $A$, o resultado é o teto da federação única, $\bar\tau_U$.
- Se os dois lados puderem pagar, o lance máximo dos trabalhadores de serviços somado ao interesse de $A$ fica abaixo do lance máximo do proprietário pela perda de peso morto $\tau^2Y/2$, e ainda falta cobrir o custo do esforço.

Com pagamentos do proprietário ao grupo $A$, nenhuma alíquota positiva se sustenta no modelo estático. A ausência desses pagamentos é necessária para todos os resultados das seções 5 e 6.

## 8. Leitura frente aos três critérios

- **Critério 1**: atendido pela metade.
  - $d_A = w_A - 1$ sai da barganha. A derivação supõe $\theta$ constante em $a$ e que o proprietário não substitui os trabalhadores de $A$ por trabalhadores de serviços ao salário 1.
  - $d_S = 0$ vale para a perda direta de produção do proprietário. O exemplo não calcula o efeito de uma paralisação dos serviços sobre a demanda e os preços relativos, que também pode reduzir o lucro real do proprietário.
  - A subida seguida de queda da capacidade agregada não ocorre. Com tarefas complementares, $M_A$ e a oposição máxima $L_A d_A$ crescem com $a$ em todo o intervalo: a automação concentra a capacidade disruptiva num grupo cada vez menor e mais bem pago.
  - A capacidade não participa da estática comparativa em $a$. O lucro é proporcional à oposição máxima, e o esforço que dissuade independe de $a$ (seção 5). O que leva $\bar\tau$ a zero é o interesse do grupo $A$: o salário dele alcança a renda média.
- **Critério 2**: atendido na versão sem pagamentos laterais ($a_0$ interior para todo $\beta < \alpha$). A existência de $a_0$ depende de $\theta$ constante: a parcela do grupo no excedente se mantém enquanto o grupo encolhe, e o salário por trabalhador cresce sem limite. Não atendido na versão com pagamentos laterais: o grupo $A$ aceita o acordo em separado para todo $a$.
- **Critério 3**: atendido. Emprego constante; a previsão também difere da regra do eleitor mediano sem o jogo de dissuasão (alíquota $a\alpha$, crescente) e da federação única (teto crescente).

**Leitura do agente.** O exemplo estático entrega um resultado de aristocracia operária: o grupo que consegue vetar a restrição das eleições deixa de querer redistribuição quando enriquece. A capacidade derivada da produção define quem tem o veto; o sinal do resultado vem da renda desse grupo, que por sua vez vem da hipótese de parcela constante no excedente. Pela letra do critério 1 do memorando, a metade "subida seguida de queda" falha. O que o exemplo acrescenta é a separação entre quem detém a capacidade e quem tem interesse na redistribuição, com três previsões que diferem das do eleitor mediano e da federação única.

**Consequência.** O ponto interior depende do que as eleições dão ao grupo $A$ que um acordo privado com o proprietário não dá. Esse é o problema de compromisso do caminho 2: o acordo privado vale enquanto o grupo for indispensável; uma transferência decidida por eleição pode continuar depois. Os caminhos 1 e 2 são um modelo só, e o exemplo estático, sozinho, não passa no critério do autor de 11/12/2026.

## 9. Verificação

- Revisão do script (`review-python`, agente distinto, sem executar o script): `quality_reports/2026-12-11_exemplo-capacidade-disruptiva-revisao-python.md`. Primeira rodada: 82/100, sem erro crítico, com dois problemas de cobertura da verificação. Segunda rodada, depois da reescrita: 97/100, grau A, "PODE RODAR".
- Execução. A versão revisada (SHA-256 `41f5b3c7…`) rodou em 12/12/2026: 840 comparações entre solução numérica e fórmula fechada, nenhuma fora da tolerância; nenhum dos testes sem fórmula fechada falhou; as contagens por tipo coincidem com as que o revisor previu à mão. Depois disso o agente aplicou as correções menores da segunda rodada (rótulo "ideal nulo", apêndice com as tabelas dos cenários de verificação, teste direto da segunda desigualdade da seção 7, texto do resumo). Essa versão final (SHA-256 `0a8dcffd…`) não passou por nova revisão; rodou com as mesmas 840 comparações e as mesmas tabelas dos dois painéis.
- A solução numérica e as fórmulas fechadas partem das mesmas condições de equilíbrio (preço-limite, gasto $\alpha Y$, base do imposto). A comparação detecta erro de álgebra; erro nessas condições passaria.
- Derivação analítica independente (agente Claude distinto, esforço xhigh, a partir do enunciado em `quality_reports/2026-12-11_exemplo-capacidade-disruptiva-prompt-derivacao.md`, sem acesso a esta nota nem ao script): `quality_reports/2026-12-11_exemplo-capacidade-disruptiva-verificacao-analitica.md`.
- O autor pediu a derivação no Codex com o modelo `gpt-6.3-astra` em esforço xhigh. A chamada foi recusada ("model is not supported when using Codex with a ChatGPT account"). Essa conferência não foi feita.

### Comparação com a derivação independente

Coincidem todas as fórmulas das seções 2 a 5 e 7: $Y$, $L_A$, $s$, $\Sigma$, $w_A$, $\Pi$, $d_A$, alíquota ideal, $a_m$, $a_0$, $\bar\tau$, $\bar\tau_U$, $M_A$ e as duas identidades dos pagamentos laterais. A derivação independente usa $\kappa = (1+\theta)/(1-\theta)$, igual a $(1-\beta)/\beta$, de modo que $\rho = \kappa^2$. Coincidem também os valores calculados à mão por ela em $a \in \{0{,}3;\ 0{,}5;\ 0{,}7;\ 0{,}85;\ 0{,}9\}$ para $\theta \in \{0;\ 0{,}5\}$.

### Objeções da derivação independente e situação de cada uma

Conferidas pelo agente contra as primitivas.

| Objeção | Situação |
|---|---|
| O lucro é proporcional à oposição máxima; a capacidade se cancela no esforço mínimo, e $\bar\tau$ depende de $a$ só pelo interesse $V_A$ | Confirmada. Incorporada às seções 3, 5 e 8 |
| $a_0$ existe porque $\theta$ é constante em $a$; $a_0 = a_m$ em $\theta = 0$ é propriedade da barganha simétrica | Confirmada. Seção 8 |
| A queda de $L_A$, e portanto $a_m$, vem do preço-limite sem repasse ao consumidor; com preço competitivo, $L_A = \alpha$ | Confirmada. Seção 11 |
| $\theta > 0$ conflita com "todas as tarefas são necessárias", a menos que a IA ou substitutos cubram parte das tarefas; nesse caso $\theta$ deveria depender de $a$ | Confirmada em parte: a seção 3 dá essa interpretação a $\theta > 0$; a dependência em $a$ não está modelada. Seção 11 |
| A perda de peso morto reduz a renda disponível para $Y(1-\tau^2/2)$, e a economia é resolvida como se a renda gasta fosse $Y$ | Confirmada. Seção 11 |
| Dois custos para a mesma ação: na barganha a paralisação custa o prêmio salarial; no jogo político custa $\tfrac{c}{2}e^2$ | Confirmada. Já registrada na seção 10 como alternativa adiada |
| $d_S = 0$ ignora o canal de demanda: o lucro é proporcional à renda, que inclui a dos serviços | Confirmada na direção; magnitude não derivada (depende do ajuste de preços no período). Seções 8 e 11 |
| A barganha trata $Y$ como fixo durante a paralisação | Confirmada. Seção 11 |
| O prêmio salarial exige que os postos em $A$ sejam racionados (o proprietário não contrata trabalhadores de serviços ao salário 1) | Confirmada. Seção 11 |
| Para $a > a_0$, a federação única faz os trabalhadores de $A$ pagarem esforço por um imposto que os prejudica | Confirmada. A federação é só termo de comparação |
| Desempates e custo afundado do esforço | Confirmadas. Seção 5 |

## 10. Decisões de desenho do exemplo

Escolhas provisórias do agente para o exemplo. O autor não as confirmou.

### Decisão: fonte da capacidade disruptiva
- **Escolha**: $d_j$ é a perda que o proprietário sofre, por trabalhador, quando o grupo $j$ para. Com barganha de Nash simétrica, $d_A = w_A - 1$.
- **Alternativas descartadas**:
  - $d_j$ como parâmetro livre (esboço de novembro): descartada porque o resultado repetia a hipótese.
  - Custo da paralisação igual ao salário perdido, no lugar do custo quadrático $c$: descartada nesta rodada porque a decisão de defender vira uma comparação entre razões (interesse sobre salário contra ganho sobre lucro), com desfechos de fio de navalha. Fica como teste de robustez.

### Decisão: demanda
- **Escolha**: Cobb-Douglas, para obter formas fechadas.
- **Alternativas descartadas**:
  - Demanda não homotética de novembro (Comin, Lashkari e Mestieri): adiada. Ela antecipa $a_m$, o ponto em que os serviços viram maioria, e entra depois de o exemplo passar nos critérios.

### Decisão: de onde vem a renda disputada
- **Escolha**: tecnologia de IA proprietária, com preço-limite dado por uma tecnologia tradicional pública.
- **Alternativas descartadas**:
  - Concorrência com IA gratuita (novembro): descartada porque o lucro é zero e não há renda a disputar.
  - Monopólio sem franja concorrencial: descartada porque, com elasticidade unitária, não há preço ótimo interior.

### Decisão: governante
- **Escolha**: o governante é o proprietário; o ganho com a restrição é o imposto poupado, $G = \tau\Pi$.
- **Alternativas descartadas**:
  - Governante separado com ganho exógeno $G$ (novembro): adiada; volta como $G_0$ quando o desfecho for o regime.

### Decisão: quem defende as eleições
- **Escolha**: dois grupos de trabalhadores, cada um agindo como um só, sem transferências entre si; quando a dissuasão é viável, ela ocorre.
- **Alternativas descartadas**:
  - Federação única (novembro): mantida só como termo de comparação, porque soma interesses de grupos que divergem.

### Decisão: limite do esforço
- **Escolha**: $e_j \le 1$, porque $d_j$ mede a perda de um período.
- **Alternativas descartadas**:
  - Esforço ilimitado (novembro): descartada porque permitiria impor perda maior do que o lucro do período.

## 11. Limites

- Simetria do esforço dentro do grupo: com tarefas complementares, um subgrupo de $A$ já pararia a produção, e a dissuasão custaria muito menos. O exemplo supõe que o grupo age como um só e que a oposição é linear no esforço.
- $M_A \to \infty$ quando $a \to 1$ por causa do custo quadrático por trabalhador combinado com o prêmio salarial ilimitado do último trabalhador. A oposição que cabe no período é limitada.
- $\theta$ constante em $a$. Se a IA cobre parte das tarefas dos grevistas, a fração preservada deveria crescer com $a$; a existência de $a_0$ e o crescimento de $M_A$ dependem dessa constância.
- Postos racionados em $A$: o prêmio salarial supõe que o proprietário não contrata trabalhadores de serviços ao salário 1.
- $d_S = 0$ só pelo canal direto. O efeito de uma paralisação dos serviços sobre a demanda pelo bem $A$ e sobre os preços relativos não foi calculado.
- A barganha trata a renda total como fixa durante a paralisação.
- A perda de peso morto do imposto não entra no equilíbrio de mercado: $Y$, $L_A$ e $\Pi$ são calculados com $\tau = 0$.
- Um período; a alíquota é escolhida uma vez e o mediano se compromete com ela antes do jogo.
- O interesse nas eleições é só a transferência; para $a \ge a_0$ os trabalhadores de $A$ preferem a restrição.
- O efeito da IA sobre o preço do bem $A$ está desligado (preço-limite constante); o ganho de produtividade aparece como lucro, prêmio salarial e realocação de trabalho. A queda de $L_A$ com $a$ vem daí: com repasse integral ao preço, $L_A = \alpha$.
