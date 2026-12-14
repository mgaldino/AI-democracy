# Exemplo: substituição por IA a um custo, grupo unido e grupo dividido em equipes

**Data**: 2026-12-12
**Status**: primeira passagem à mão do agente, conferida por derivação analítica independente e por solução numérica (seção 8; 1275 comparações sem falha em 14/12/2026). Decisões de desenho da seção 9 não confirmadas pelo autor. A objeção mais séria da conferência atinge o jogo político herdado (seção 6, item 7).
**Origem**: decisão do autor de 12/12/2026 (caminho A e sequência em quatro passos), em `quality_reports/plans/2026-12-12_programa-interesses-materiais.md`. Esta nota cobre os passos 1 (modelo unido) e 2 (divisão dos trabalhadores).
**Base**: `model/exemplo_capacidade_disruptiva.md`, cujas fórmulas conferidas são usadas ponto a ponto.
**Enunciado da derivação independente**: `quality_reports/2026-12-12_substituicao-divisao-prompt-derivacao.md`.

## 1. O que a nota testa

1. Se "a IA cobre as tarefas de quem para" pode ser derivado de uma primitiva da tecnologia, sem impor a fração do excedente que o proprietário preserva numa paralisação.
2. Se, com isso, a capacidade disruptiva agregada sobe e depois cai com a automação (metade do critério (i) do memorando que o exemplo anterior não atendeu).
3. Se o número de equipes que precisam parar juntas sai da tecnologia (critério de abandono do caminho A).

## 2. Economia

A do exemplo conferido, com complementaridade estrita entre as tarefas: $Y = 1/(1-a\alpha)$, produção de $A$ igual a $\alpha Y$, $L_A = (1-a)\alpha Y$, $\Sigma = a\alpha Y$, salário de serviços e preço de $A$ iguais a 1.

**Primitiva nova.** A IA também executa as tarefas restantes, ao custo $\chi > 1$ por unidade de trabalho substituída. Em tempos normais o proprietário usa trabalhadores. Numa paralisação ele escolhe, a cada instante, o mais barato entre substituir os parados por IA e parar a produção. Com $\chi \to \infty$ a nota volta ao exemplo conferido com $\theta = 0$.

## 3. Passo 1: grupo unido

### 3.1 Barganha

No desacordo, todos os trabalhadores de $A$ param. O proprietário obtém $\max\{0,\ \Sigma - (\chi-1)L_A\}$. A fração do excedente que ele preserva é

$$\theta(a) = \max\Big\{0,\ 1 - \frac{(\chi-1)(1-a)}{a}\Big\},$$

nula até $a_\chi = (\chi-1)/\chi$ e crescente depois, com $\theta \to 1$ quando $a \to 1$. É o parâmetro $\theta$ do exemplo conferido, agora derivado. Com barganha de Nash simétrica, $\beta(a) = (1-\theta(a))/2 = \min\{\tfrac12,\ (\chi-1)(1-a)/(2a)\}$, e valem as fórmulas do exemplo ponto a ponto:

| | Regime de gargalo, $a \le a_\chi$ | Regime de substituição, $a > a_\chi$ |
|---|---|---|
| $w_A$ | $1 + \dfrac{a}{2(1-a)}$ | $\bar w = \dfrac{1+\chi}{2}$ |
| $\Pi$ | $\Sigma/2$ | $\Sigma - \tfrac{\chi-1}{2}L_A$ |
| Oposição máxima $D = \beta\Sigma$ | $\Sigma/2 = \tfrac12 a\alpha Y$ | $\tfrac{\chi-1}{2}L_A = \tfrac{\chi-1}{2}(1-a)\alpha Y$ |
| $r = \Pi/D$ | 1 | $\dfrac{2a}{(\chi-1)(1-a)} - 1$ |

- O prêmio salarial cresce com $a$ no regime de gargalo e fica constante em $(\chi-1)/2$ no regime de substituição: o custo de substituir é o teto do salário.
- Nos dois regimes, $D = (w_A - 1)L_A$: com barganha simétrica, a paralisação custa ao proprietário o mesmo que o grupo perde em prêmio salarial.
- **A oposição máxima sobe e depois cai.** $D$ cresce em $a$ até $a_\chi$ e decresce depois, porque $(1-a)/(1-a\alpha)$ é decrescente. O máximo vale $\dfrac{(\chi-1)\alpha}{2\,(\chi - \alpha(\chi-1))}$.
- $r$ é contínuo em $a_\chi$ (vale 1) e tende a infinito quando $a \to 1$.

### 3.2 Jogo político

O do exemplo conferido: o grupo escolhe $e \in [0,1]$, custo $L_A\tfrac{c}{2}e^2$, $Z = De$, $G = \tau\Pi$. O esforço que dissuade é $e = r\tau$. Com $V_A(\tau) = \tau(Y - w_A) - \tfrac12\tau^2 Y$,

$$\bar\tau(a) = \min\Big\{\frac{2(Y - w_A)}{Y + c\,r^2},\ \frac{1}{r}\Big\},\qquad \bar\tau = 0 \text{ se } w_A \ge Y .$$

- No regime de gargalo $r = 1$ e $\bar\tau$ varia com $a$ só pelo interesse $Y - w_A$, como no exemplo conferido.
- No regime de substituição $Y - w_A$ cresce com $a$ (o salário está parado e a renda média sobe) e $r$ cresce de 1 a infinito. Logo depois de $a_\chi$ o interesse domina e $\bar\tau$ sobe; mais adiante $r$ domina, e $\bar\tau \to 0$ quando $a \to 1$, na ordem de $(1-a)^2$.

### 3.3 Quando o grupo mantém o interesse

$w_A(a) < Y(a)$ para todo $a \in (0,1)$ se e só se

$$\chi < \frac{\alpha}{1-\alpha}.$$

- Se vale, o teto salarial chega antes de o salário alcançar a renda média ($a_\chi < a_0 = (2\alpha-1)/\alpha$). O grupo quer redistribuição em todo grau de automação e, quando $a \to 1$, deixa de sustentá-la por falta de capacidade.
- Se falha, o grupo perde o interesse em $a_0$, como no exemplo conferido. O interesse volta em $a' = (\chi-1)/(\alpha(\chi+1))$, se $\chi < (1+\alpha)/(1-\alpha)$, já com a capacidade em queda.

## 4. Passo 2: grupo dividido em equipes

### 4.1 Jogo

$K \ge 2$ equipes de massa $L_A/K$; salários e lucro do passo 1 (a barganha salarial continua conjunta). A equipe $k$ fica parada em $[0, e_k)$, ao custo $(L_A/K)\tfrac{c}{2}e_k^2$. Com $n$ equipes paradas, a perda de fluxo do proprietário é

$$\ell(n) = \min\{n\delta,\ \Pi\},\qquad \delta = (\chi - w_A)\frac{L_A}{K},$$

e $Z = \int_0^1 \ell(n(t))\,dt$. Com todas paradas o período inteiro, $Z = D$ nos dois regimes.

### 4.2 Quantas equipes precisam parar juntas

Seja $s = \Pi/\delta$. O proprietário prefere parar a produção quando há pelo menos $n^* = \lceil s \rceil$ equipes paradas ao mesmo tempo.

- No regime de gargalo, $s = \dfrac{K\,a}{2(\chi-1)(1-a) - a}$, crescente em $a$, igual a $K$ em $a_\chi$.
- $n$ equipes bastam até $a_n = \dfrac{2n(\chi-1)}{K + n(2\chi-1)}$, com $a_K = a_\chi$. Uma equipe sozinha basta até

$$a_1 = \frac{2(\chi-1)}{2\chi + K - 1} < a_\chi .$$

- No regime de substituição, $s = Kr > K$: nem todas juntas fazem o proprietário parar; ele substitui, e a perda é a soma dos custos de substituição.

### 4.3 Equilíbrios em estratégias puras

- *Restrição implementada.* Só $e = 0$. É equilíbrio se nenhuma equipe dissuade sozinha. Sozinha, a equipe impõe $\min\{\delta, \Pi\}$ por unidade de tempo e precisa de $e = \tau\max\{1, s\}$.
- *Restrição retirada.* $Z = G$ exato; no máximo $\min\{K, n^*\}$ equipes com esforço positivo (uma equipe além de $n^*$ não muda a perda de fluxo e deixaria de se esforçar); cada uma com $e_k \le \min\{1, \sqrt{2V_A/c}\}$. Até $a_1$, todo equilíbrio de defesa tem exatamente uma equipe ativa. O perfil em que todas fazem o mesmo esforço só é equilíbrio para $a > a_{K-1}$.

Fronteiras:

$$\text{existe equilíbrio de defesa} \iff \tau \le \bar\tau(a) \quad\text{(a fronteira do grupo unido)},$$

$$\text{todo equilíbrio em estratégias puras é de defesa} \iff \tau < \underline\tau(a) = \min\Big\{\frac{2(Y - w_A)}{Y + c\,\max\{1,s\}^2},\ \frac{1}{\max\{1,s\}}\Big\}.$$

Em $\tau = \underline\tau$ há dois casos. Se vale o primeiro termo do mínimo, a equipe que dissuadiria sozinha está indiferente, e o perfil sem esforço também é equilíbrio. Se vale o teto $1/\max\{1,s\}$, ela dissuade com esforço 1 e ganho estrito, e a equivalência vale também na igualdade.

Três intervalos de automação, com $K$ fixo:

| Intervalo | Tecnologia | $r$ | $\max\{1,s\}$ | Fronteiras |
|---|---|---|---|---|
| $a \le a_1$ | uma equipe parada para a produção | 1 | 1 | $\underline\tau = \bar\tau$ |
| $a_1 < a \le a_\chi$ | uma equipe é substituível; $n^*$ juntas param a produção | 1 | $s \in (1, K]$ | $\underline\tau < \bar\tau$ |
| $a > a_\chi$ | todas substituíveis | $r > 1$ | $Kr$ | $\underline\tau < \bar\tau$, as duas tendem a zero |

- A razão $\underline\tau/\bar\tau$ é $(Y + c)/(Y + cs^2)$ no intervalo do meio e $(Y + cr^2)/(Y + cK^2r^2)$ no último; cai de 1 em $a_1$ para $1/K^2$ quando $a \to 1$.
- **Com equipes de massa fixa $m$** no lugar de $K$ fixo: $s = \Pi/((\chi - w_A)m)$ também cresce com $a$, e existe um limiar análogo a $a_1$, solução de $\Pi = (\chi - w_A)m$. A abertura da faixa não depende de qual das duas hipóteses de organização se adota. Depois disso a razão tem formato de U: cai, atinge o mínimo dentro do regime de substituição e volta a 1 quando sobra uma equipe. Com $m = 3/22$, a razão é 1; 0,75; 0,40; 0,16; 0,13; 0,12; 0,15; 0,35 na grade da seção 5.

### 4.4 Estratégias mistas

- A fronteira superior resiste: esforço acima de $\sqrt{2V_A/c}$ é estritamente dominado, e para $\tau > \bar\tau$ a restrição é implementada em qualquer equilíbrio.
- A fronteira inferior vale só em estratégias puras. Abaixo dela existe um equilíbrio misto simétrico (dilema do voluntário) em que a restrição é implementada com probabilidade $x^{K/(K-1)}$, $x = c\max\{1,s\}^2\tau/(2(Y-w_A)-\tau Y)$. Em $a = 0{,}3$, $\tau = 0{,}05$: $x = 0{,}571$ e a probabilidade é 0,47.
- Para $a \le a_{K-1}$, os equilíbrios de defesa em estratégias puras são assimétricos entre equipes idênticas, e todo equilíbrio simétrico tem probabilidade positiva de implementação.

## 5. Números

$\alpha = 0{,}75$, $c = 1$, $\chi = 2{,}5$, $K = 4$. Limiares: $a_1 = 0{,}375$; $a_2 = 0{,}5$; $a_3 = 0{,}5625$; $a_\chi = a_4 = 0{,}6$; $a_m = 0{,}667$ (o grupo $A$ deixa de ser maioria); $\alpha/(1-\alpha) = 3 > \chi$. Contas à mão, iguais nas duas derivações.

| $a$ | $Y$ | $L_A$ | $w_A$ | $\Pi$ | $D$ | $r$ | $s$ | $n^*$ | $\underline\tau$ | $\bar\tau$ |
|---|---|---|---|---|---|---|---|---|---|---|
| 0,30 | 1,2903 | 0,6774 | 1,2143 | 0,1452 | 0,1452 | 1 | 0,667 | 1 | 0,0664 | 0,0664 |
| 0,40 | 1,4286 | 0,6429 | 1,3333 | 0,2143 | 0,2143 | 1 | 1,143 | 2 | 0,0697 | 0,0784 |
| 0,50 | 1,6000 | 0,6000 | 1,5000 | 0,3000 | 0,3000 | 1 | 2,000 | 2 | 0,0357 | 0,0769 |
| 0,60 | 1,8182 | 0,5455 | 1,7500 | 0,4091 | 0,4091 | 1 | 4,000 | 4 | 0,0077 | 0,0484 |
| 0,65 | 1,9512 | 0,5122 | 1,7500 | 0,5671 | 0,3841 | 1,476 | 5,905 | nenhum | 0,0109 | 0,0974 |
| 0,70 | 2,1053 | 0,4737 | 1,7500 | 0,7500 | 0,3553 | 2,111 | 8,444 | nenhum | 0,0097 | 0,1083 |
| 0,80 | 2,5000 | 0,3750 | 1,7500 | 1,2188 | 0,2813 | 4,333 | 17,33 | nenhum | 0,0050 | 0,0705 |
| 0,90 | 3,0769 | 0,2308 | 1,7500 | 1,9038 | 0,1731 | 11,00 | 44,00 | nenhum | 0,0014 | 0,0214 |

- $\bar\tau$ tem dois picos e um vale: pico em $a = 4/9$ (0,080), vale em $a_\chi$ (0,048), segundo pico em $a \approx 0{,}693$ (0,1086). O vale vem de $\chi$ estar perto de $\alpha/(1-\alpha)$: em $a_\chi$ o salário quase alcança a renda média ($Y - w_A = 0{,}068$).
- Os tetos de viabilidade não restringem em nenhuma linha.
- Dois pontos da grade caem em cima de limiares ($a = 0{,}5 = a_2$ e $a = 0{,}6 = a_\chi$); ali $n^*$ depende de ler "preferir parar" em sentido fraco.

Alíquota de equilíbrio, $\min\{\text{ideal do mediano}, \text{fronteira}\}$, com o mediano no grupo $A$ até $a_m$ (ideal $1 - w_A/Y$) e nos serviços depois (ideal $a\alpha$). Conta do agente, fora do enunciado da derivação independente:

| $a$ | Ideal do mediano | Com expectativa de defesa | Com expectativa contrária |
|---|---|---|---|
| 0,30 | 0,0589 | 0,0589 | 0,0589 |
| 0,40 | 0,0667 | 0,0667 | 0,0667 |
| 0,50 | 0,0625 | 0,0625 | 0,0357 |
| 0,60 | 0,0375 | 0,0375 | 0,0077 |
| 0,65 | 0,1031 | 0,0974 | 0,0109 |
| 0,70 | 0,5250 | 0,1083 | 0,0097 |
| 0,80 | 0,6000 | 0,0705 | 0,0050 |
| 0,90 | 0,6750 | 0,0214 | 0,0014 |

## 6. Leitura do agente (não adjudicada pelo autor)

1. **O modelo unido é o exemplo conferido com $\theta$ derivado.** Um parâmetro, o custo de substituição $\chi$, gera dois regimes. No de gargalo vale o resultado anterior. No de substituição o salário do grupo fica parado, o interesse na redistribuição cresce e a capacidade cai.
2. **A oposição máxima sobe e depois cai**, com máximo em $a_\chi = (\chi-1)/\chi$. É a metade do critério (i) do memorando que faltava, e ela sai da escolha do proprietário entre substituir e parar.
3. **Dois modos de a redistribuição acabar.** Com $\chi \ge \alpha/(1-\alpha)$, o grupo fica rico antes de ficar substituível e deixa de querer (resultado do exemplo conferido). Com $\chi < \alpha/(1-\alpha)$, o grupo fica substituível antes de ficar rico: quer redistribuição em todo grau de automação e deixa de conseguir sustentá-la. O segundo modo é a conjectura do autor na forma "perder a indispensabilidade sem mudar de renda". A nota não constrói a comparação entre duas economias com a mesma distribuição de renda e indispensabilidade diferente.
4. **O número de equipes que precisam parar juntas sai da tecnologia**: $n^* = \lceil Ka/(2(\chi-1)(1-a) - a)\rceil$ no regime de gargalo. O critério de abandono do caminho A não dispara.
5. **A partir de $a_1$ a ausência de defesa passa a ser equilíbrio em estratégias puras** para alíquotas que o grupo unido sustentaria. No exemplo, com expectativa contrária a alíquota cai de 0,067 para 0,008 entre $a = 0{,}4$ e $a = 0{,}6$, enquanto com expectativa de defesa ela continua limitada só pelo ideal do mediano. Antes de $a_1$ a coordenação já tem um papel menor: alguma equipe precisa arcar sozinha com a paralisação, e o equilíbrio simétrico falha com probabilidade positiva (seção 4.4).
6. **Frente ao critério do autor.** O passo não acrescenta agente com trade-off: o grupo compara custo e interesse, o mediano compara o ideal com o que se sustenta, e o proprietário escolhe o menor entre substituir e parar. O que o passo acrescenta são limiares interiores derivados ($a_1$, $a_\chi$ e $\chi = \alpha/(1-\alpha)$) e a separação entre os dois modos do item 3. A derivação independente classifica como mecânicos: $r = 1$ no regime de gargalo, $w_A = (1+\chi)/2$, $D = (w_A-1)L_A$, a ausência de $n^*$ depois de $a_\chi$, $\bar\tau \to 0$ quando $a \to 1$ e a igualdade entre a fronteira superior e a do grupo unido.
7. **A objeção mais séria atinge o jogo político herdado do esboço de novembro**, e vale também para o exemplo conferido. Duas identidades: $D = (w_A-1)L_A$ (a paralisação custa ao grupo, em prêmio salarial perdido, o que custa ao proprietário) e
   $$\Pi - L_A(Y - w_A) = \alpha Y\,\frac{a(1-\alpha)}{1-a\alpha} > 0,$$
   de modo que $G = \tau\Pi > L_A V_A(\tau)$ para toda alíquota. Se o custo da paralisação incluísse o prêmio perdido, impor ao proprietário uma perda igual a $G$ custaria ao grupo mais do que o interesse dele nas eleições, e a dissuasão nunca compensaria. No modelo ela existe porque o custo $\tfrac{c}{2}e^2$ é desvinculado da renda perdida e porque o proprietário recua quando indiferente. É a mesma desigualdade do teste com pagamentos laterais (seção 7 do exemplo conferido). Conta rápida do agente, não conferida: com custo linear igual a uma fração $\psi$ do prêmio perdido, a dissuasão exige $\psi < (Y - w_A)/(r\,(w_A - 1)) < 1$.

## 7. Limites

- $\chi$ é constante em $a$ e igual para todas as tarefas restantes. Num modelo de tarefas completo o custo de substituição varia por tarefa e cai com o avanço da IA.
- A substituição entra como ponto de desacordo (o que o proprietário obtém durante a paralisação). Se entrasse como opção externa (substituição permanente), o salário seria $\min\{1 + a/(2(1-a)),\ \chi\}$, o limiar passaria a $2(\chi-1)/(2\chi-1)$ e a oposição máxima seria nula dali em diante.
- A barganha salarial é conjunta e a ação política é por equipe. Com barganha por equipe, o salário antes de $a_\chi$ mudaria. As equipes dispensadas quando a produção para perdem o prêmio, e isso não entra no ganho delas.
- As paralisações começam todas no início do período, e o grupo unido para todo mundo junto. No regime de gargalo, um grupo unido em rodízio, ou equipes escalonadas, defenderiam alíquotas acima de $\bar\tau$ (a fronteira $\bar\tau_K$ da seção 7.3 do plano anterior). No regime de substituição a hipótese é inócua.
- O proprietário que para a produção não paga as equipes que não pararam.
- $G$ é o ganho de um período, comparado com a perda de um período; a economia é calculada com $\tau = 0$.
- Continuam os limites do exemplo conferido: postos racionados em $A$; $d_S = 0$ só pelo canal direto; perda de peso morto fora do equilíbrio de mercado; custo afundado da paralisação; desempate do proprietário ($Z = G$ exato em todo equilíbrio de defesa); pagamentos laterais do proprietário ao grupo.

## 8. Verificação

- **Derivação analítica independente**: agente Claude distinto, a partir do enunciado, sem acesso a esta nota, ao exemplo conferido nem aos planos, sem código. Arquivo: `quality_reports/2026-12-12_substituicao-divisao-verificacao-analitica.md`.
- **Script**: `model/verificar_exemplo_substituicao_e_divisao.py`, só biblioteca padrão. Resolve a economia, a barganha e os jogos a partir das primitivas (bisseção, seção áurea, varredura de alíquotas, teste de melhor resposta perfil a perfil) e compara com as fórmulas fechadas e com os números feitos à mão. Revisado por agente distinto antes de rodar, em duas rodadas (65/100 e 96/100): `quality_reports/2026-12-14_substituicao-divisao-revisao-python.md`. Entre a segunda rodada e a execução mudaram só um comentário e três frases do cabeçalho do relatório.
- **Resultado** (14/12/2026): 1275 comparações, nenhuma falha. Tabelas em `quality_reports/2026-12-14_substituicao-divisao-resultados.md`. Seis cenários: o painel desta nota, $\chi = 1{,}8$, $\chi = 4$ e três só de verificação ($c \ne 1$, $K \ne 4$, tetos de viabilidade ativos).
- **Alcance**: os dois lados da comparação partem das mesmas hipóteses de modelagem; o script atesta a álgebra a partir delas. O teste perfil a perfil cobre perfis com $j$ equipes de esforço igual e o perfil sem esforço. Pendência menor da revisão: o script não valida mudanças de parâmetros que desalinhem as tabelas transcritas.

### O que os outros custos de substituição mostram

Alíquota sustentada com $K = 4$, $c = 1$ (primeira linha de cada par: expectativa de defesa; segunda: expectativa contrária):

| $\chi$ | $a = 0{,}30$ | 0,40 | 0,50 | 0,60 | 0,65 | 0,70 | 0,80 | 0,90 |
|---|---|---|---|---|---|---|---|---|
| 1,8 | 0,0589 | 0,0667 | 0,1039 | 0,0892 | 0,0724 | 0,0554 | 0,0263 | 0,0072 |
| | 0,0443 | 0,0199 | 0,0106 | 0,0068 | 0,0051 | 0,0038 | 0,0017 | 0,0005 |
| 2,5 | 0,0589 | 0,0667 | 0,0625 | 0,0375 | 0,0974 | 0,1083 | 0,0705 | 0,0214 |
| | 0,0589 | 0,0667 | 0,0357 | 0,0077 | 0,0109 | 0,0097 | 0,0050 | 0,0014 |
| 4,0 | 0,0589 | 0,0667 | 0,0625 | 0,0375 | 0,0116 | 0 | 0 | 0,0411 |
| | 0,0589 | 0,0667 | 0,0625 | 0,0375 | 0,0088 | 0 | 0 | 0,0029 |

- Com $\chi = 1{,}8$ ($a_\chi = 0{,}444$) a alíquota com expectativa de defesa tem, na grade, um só pico, em $a = 0{,}5$, e cai daí em diante. O vale do painel desta nota vem de $\chi = 2{,}5$ estar perto de $\alpha/(1-\alpha) = 3$.
- Com $\chi = 1{,}8$ a faixa entre as duas expectativas abre já em $a = 0{,}30$ ($a_1 = 0{,}242$), e a alíquota com expectativa contrária cai de forma monótona na grade.
- Com $\chi = 4$ o grupo perde o interesse entre $a_0 = 0{,}667$ e $a' = 0{,}8$, como a seção 3.3 prevê, e nenhuma alíquota se sustenta nesse intervalo.

### Comparação

| Item | Situação |
|---|---|
| $\theta(a)$, $a_\chi$, $w_A$, $\Pi$, $D$, $r$ nos dois regimes | Coincide |
| Máximo de $D$ em $a_\chi$ e seu valor | Coincide |
| $\bar\tau(a)$ nos dois regimes; limite quando $a \to 1$ | Coincide; a derivação independente acrescenta a ordem $(1-a)^2$ e os dois picos |
| Condição $\chi < \alpha/(1-\alpha)$ e o intervalo sem interesse quando ela falha | Coincide |
| $Z = D$ com todas as equipes paradas | Coincide |
| $n^*$, $a_1$ | Coincide; a derivação independente acrescenta $a_n$ para todo $n$ |
| Equilíbrios puros do jogo das equipes; fronteiras superior e inferior | Coincide; a derivação independente acrescenta os subtipos por número de equipes ativas |
| Razão entre as fronteiras com $K$ fixo | Coincide |
| Razão com massa fixa | A conta do agente dizia que a razão sobe depois de $a_\chi$; a derivação independente mostra o formato de U com mínimo dentro do regime de substituição. Conferido pelo agente em três pontos; corrigido na seção 4.3 |
| Tabela da seção 5, oito pontos | Coincide em todas as casas reportadas |
| Segundo pico de $\bar\tau$ | A nota trazia 0,1085 em $a \approx 0{,}69$, que é o valor em $a = 0{,}69$; o máximo fica em $a \approx 0{,}693$ e vale 0,1086. Apontado na revisão do script de 14/12/2026 e conferido pelo agente em dois pontos; corrigido na seção 5 |
| Fronteira inferior na igualdade | A nota trazia $\tau \le \underline\tau$; em $\tau = \underline\tau$ o perfil sem esforço também é equilíbrio. Apontado na mesma revisão; corrigido na seção 4.3 |

### Objeções da derivação independente

Conferidas pelo agente contra as primitivas, salvo indicação.

| Objeção | Situação |
|---|---|
| O custo da paralisação omite o prêmio salarial perdido; com ele a dissuasão nunca compensa, porque $G > L_A V_A$ | Confirmada (identidade refeita). Seção 6, item 7. Herdada do jogo de novembro; não resolvida |
| A regra do proprietário é postulada: com a paralisação feita antes da decisão, $Z$ é custo afundado e a racionalidade sequencial manda implementar | Confirmada. Já constava do exemplo conferido como hipótese de solução. Não resolvida |
| Tecnologia de paralisação restritiva (início simultâneo; grupo unido para todo mundo junto) | Confirmada. Seção 7 |
| Multiplicidade sem seleção: a divisão mantém o melhor equilíbrio; "a divisão enfraquece" equivale a escolher o pior | Confirmada. O resultado é enunciado como intervalo |
| A fronteira inferior não garante dissuasão; equilíbrio misto | Confirmada (conta refeita num ponto). Seção 4.4 |
| Todo equilíbrio de defesa tem $Z = G$ exato | Confirmada. Seção 7 |
| Resultados mecânicos ou que repetem hipótese | Confirmada. Seção 6, item 6 |
| $\bar\tau$ não é monótona no regime de substituição | Confirmada. Seções 3.2 e 5 |
| Exemplo numérico perto da fronteira $\chi = \alpha/(1-\alpha)$; pontos da grade sobre limiares | Confirmada. Seção 5. Repetido com $\chi = 1{,}8$ e $\chi = 4$ pelo script (seção 8): o vale some com $\chi = 1{,}8$ |
| Barganha conjunta com ação política dividida | Confirmada. Seção 7 |
| Ponto de desacordo contra opção externa | Confirmada como leitura alternativa. Seções 7 e 9 |
| Magnitudes de bases diferentes ($G$ e $Z$ de um período; economia com $\tau = 0$) | Confirmada. Seção 7 |
| Massa fixa com $K$ real só vale para $K(a) \ge 1$ | Confirmada |

## 9. Decisões de desenho

Escolhas provisórias do agente. O autor não as confirmou.

### Decisão: como a IA cobre as tarefas de quem para
- **Escolha**: custo $\chi > 1$ por unidade de trabalho substituída, constante e igual para todas as tarefas restantes; o proprietário escolhe entre substituir e parar.
- **Alternativas descartadas**:
  - $\theta$ como função livre de $a$: descartada porque o resultado repetiria a função imposta.
  - Faixa de tarefas que a IA cobre sem custo adicional, de largura fixa: descartada porque a fração de trabalhadores cobertos cresceria com $a$ só pela geometria, e a hipótese sobre a largura decidiria o sinal.
  - Custo de substituição crescente na tarefa (modelo de tarefas completo): adiada; daria capacidade diferente por tarefa.

### Decisão: como a substituição entra na barganha
- **Escolha**: como ponto de desacordo, isto é, o que o proprietário obtém enquanto dura a paralisação.
- **Alternativas descartadas**:
  - Como opção externa (substituição permanente, que só limita o salário): não adotada nesta passagem; a restrição $w_A \le \chi$ não chega a valer aqui, porque $w_A \le (1+\chi)/2$. O autor trabalha com essa distinção no paper de produtividade e opções externas e pode preferir outra especificação.

### Decisão: barganha salarial com o grupo dividido
- **Escolha**: conjunta, como no passo 1.
- **Alternativas descartadas**:
  - Barganha por equipe: adiada; muda os salários antes de $a_\chi$ e exige dizer o que cada equipe obtém quando as outras fecham acordo.

### Decisão: calendário das paralisações
- **Escolha**: todas começam no início do período.
- **Alternativas descartadas**:
  - Paralisações escalonadas: adiada; o objeto desta passagem é quantas equipes precisam estar paradas ao mesmo tempo.

### Decisão: organização dos trabalhadores
- **Escolha**: número fixo $K$ de equipes.
- **Alternativas descartadas**:
  - Massa fixa $m$ por equipe: mantida como comparação na seção 4.3.
