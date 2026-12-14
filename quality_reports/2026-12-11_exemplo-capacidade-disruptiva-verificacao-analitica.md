# Exemplo de capacidade disruptiva: verificação analítica independente

**Data**: 2026-12-11

Derivação independente a partir das primitivas; o autor desta derivação não leu as fórmulas da nota do modelo.

**Fonte do enunciado**: `quality_reports/2026-12-11_exemplo-capacidade-disruptiva-prompt-derivacao.md` (único arquivo do projeto lido).

**Aritmética da tarefa 7**: feita à mão, em frações exatas. Nenhum código foi executado nem salvo.

**Status**: as dez tarefas foram concluídas. As leituras adotadas nos pontos em que o enunciado é ambíguo estão na seção 2.5 e na seção 6.2.

---

## 1. Fórmulas finais (tarefas 1 a 6)

Notação auxiliar: $\kappa \equiv \dfrac{1+\theta}{1-\theta}$. A barganha de Nash simétrica implica $\Pi = \kappa\, L_A d_A$ (seção 2.2).

| Tarefa | Objeto | Forma fechada |
|---|---|---|
| 1 | $Y$ | $\dfrac{1}{1-\alpha a}$ |
| 1 | $L_A$ | $\dfrac{\alpha(1-a)}{1-\alpha a}$ |
| 1 | $s$ | $\dfrac{1-\alpha}{1-\alpha a}$ |
| 1 | $\Sigma$ | $\dfrac{\alpha a}{1-\alpha a} = Y-1$ |
| 2 | $w_A$ | $1+\dfrac{(1-\theta)\,a}{2(1-a)} = \dfrac{2-(1+\theta)a}{2(1-a)}$ |
| 2 | $\Pi$ | $\dfrac{(1+\theta)\,\alpha a}{2(1-\alpha a)}$ |
| 2 | $d_A$ | $\dfrac{(1-\theta)\,a}{2(1-a)} = w_A - 1$ |
| 3 | Imposto ideal de quem tem renda $y$ | $\tau^{o}(y)=\max\{0,\ 1-y/Y\}$ |
| 3 | Ideal do trabalhador S | $\tau_S = \alpha a$ |
| 3 | Ideal do trabalhador A | $\tau_A=\max\left\{0,\ \dfrac{\alpha(1+\theta)\,a\,(a_0-a)}{2(1-a)}\right\}$ |
| 3 | $a_m$ | $\dfrac{2\alpha-1}{\alpha}=2-\dfrac{1}{\alpha}$; está em $(0,1)$ se e só se $\alpha>1/2$ |
| 4 | $\bar\tau(a)$, três grupos | $\max\left\{0,\ \min\left\{\dfrac{1-\theta}{1+\theta},\ \dfrac{\alpha(1+\theta)\,a\,(a_0-a)}{(1-a)\left[1+c\kappa^2(1-\alpha a)\right]}\right\}\right\}$ |
| 5 | $\bar\tau_U(a)$, federação | $\min\left\{\dfrac{1-\theta}{1+\theta},\ \dfrac{(1+\theta)\,\alpha a}{1+c\kappa^2\alpha(1-a)}\right\}$ |
| 6 | $a_0$ | $\dfrac{2\alpha-1+\theta}{\alpha(1+\theta)}$; está em $(0,1)$ se e só se $2\alpha+\theta>1$ |
| 6 | Relação entre $a_0$ e $a_m$ | $a_0=a_m+\dfrac{2\theta(1-\alpha)}{\alpha(1+\theta)}$; com $\theta=0$, $a_0=a_m$ |

Formas equivalentes úteis para comparação:

- $\bar\tau(a)$: o segundo argumento do mínimo é $\dfrac{2(Y-w_A)}{Y+c\kappa^2}=\dfrac{2\,\tau_A}{1+c\kappa^2(1-\alpha a)}$.
- $\bar\tau_U(a)$: o segundo argumento do mínimo é $\dfrac{2\Pi}{Y+c\kappa^2 L_A}$.
- $Y-w_A=\dfrac{\alpha(1+\theta)\,a\,(a_0-a)}{2(1-a)(1-\alpha a)}$.

---

## 2. Derivações

### 2.1 Tarefa 1: economia

Preços: $p_S=w_S=1$ e $p_A=1$ (preço-limite).

1. Mercado de serviços. O gasto em serviços é $(1-\alpha)Y$ e cada trabalhador produz uma unidade ao preço 1. Logo $s=(1-\alpha)Y$.
2. Mercado de A. A receita é $\alpha Y$ e, com $p_A=1$, a quantidade é $q_A=\alpha Y$. Cada unidade exige $(1-a)$ de trabalho: $L_A=(1-a)\alpha Y$.
3. Pleno emprego: $L_A+s=1 \Rightarrow (1-a)\alpha Y+(1-\alpha)Y=1 \Rightarrow Y(1-\alpha a)=1$.

$$Y=\frac{1}{1-\alpha a},\qquad L_A=\frac{\alpha(1-a)}{1-\alpha a},\qquad s=\frac{1-\alpha}{1-\alpha a}.$$

4. Excedente: $\Sigma=\alpha Y-L_A=\alpha Y-(1-a)\alpha Y=a\,\alpha Y=\dfrac{\alpha a}{1-\alpha a}$.

Conferência contábil: renda total $=$ salários em serviços $+$ receita de A $= s+\alpha Y = (1-\alpha)Y+\alpha Y = Y$. Além disso $Y=1+\Sigma$: toda a renda acima do produto do trabalho ao salário 1 é o excedente de A.

Monotonicidade: $\dfrac{dL_A}{da}=-\dfrac{\alpha(1-\alpha)}{(1-\alpha a)^2}<0$; $Y$, $s$ e $\Sigma$ crescem em $a$.

### 2.2 Tarefa 2: barganha

Sejam $\Pi$ o lucro e $R=\Sigma-\Pi$ a renda total dos trabalhadores A acima do salário de serviços. Pontos de desacordo: $\theta\Sigma$ para o proprietário e $0$ para os trabalhadores. Nash simétrico:

$$\max_{\Pi}\ (\Pi-\theta\Sigma)(\Sigma-\Pi)\ \Rightarrow\ \Pi-\theta\Sigma=\Sigma-\Pi\ \Rightarrow\ \Pi=\frac{1+\theta}{2}\Sigma,\qquad R=\frac{1-\theta}{2}\Sigma.$$

Salário: $w_A=1+\dfrac{R}{L_A}$. Como $\dfrac{\Sigma}{L_A}=\dfrac{a}{1-a}$,

$$w_A=1+\frac{(1-\theta)a}{2(1-a)}.$$

Lucro: $\Pi=\dfrac{(1+\theta)\alpha a}{2(1-\alpha a)}$.

Perda do proprietário por trabalhador A em greve integral:

$$d_A=\frac{\Pi-\theta\Sigma}{L_A}=\frac{(1-\theta)\Sigma}{2L_A}=\frac{(1-\theta)a}{2(1-a)}=w_A-1.$$

Duas identidades que organizam o resto da derivação:

- $L_A d_A=R=\dfrac{1-\theta}{2}\Sigma$: a perda máxima que o grupo A impõe ao proprietário é igual à renda total do próprio grupo acima do salário de serviços.
- $\dfrac{\Pi}{L_A d_A}=\dfrac{1+\theta}{1-\theta}=\kappa$, constante em $a$ e em $\alpha$.

Conferência contábil: $s+L_A w_A+\Pi=s+L_A+R+\Pi=1+\Sigma=Y$.

Viabilidade do preço-limite com salário barganhado: o custo unitário do proprietário é $(1-a)w_A=1-\dfrac{(1+\theta)a}{2}<1$ para todo $a>0$, de modo que vender a $p_A=1$ é viável. Com demanda de elasticidade unitária, a receita $\alpha Y$ independe do preço e o custo cai com o preço mais alto, então o preço-limite é a escolha ótima do proprietário.

### 2.3 Tarefa 3: imposto ideal e $a_m$

Renda líquida de quem tem renda $y$: $(1-\tau)y+(\tau-\tau^2/2)Y$. Condição de primeira ordem: $-y+(1-\tau)Y=0$; a segunda derivada é $-Y<0$. Com a restrição $\tau\in[0,1]$:

$$\tau^{o}(y)=\max\{0,\ 1-y/Y\}.$$

O valor máximo do interesse $V(\tau)=\tau(Y-y)-\tau^2Y/2$ é $\dfrac{(Y-y)^2}{2Y}$ quando $y<Y$.

- Trabalhador S ($y=1$): $\tau_S=1-\dfrac1Y=\alpha a$.
- Trabalhador A ($y=w_A$): 

$$1-\frac{w_A}{Y}=\frac{2(1-a)-[2-(1+\theta)a](1-\alpha a)}{2(1-a)}=\frac{a\left[(2\alpha-1+\theta)-\alpha(1+\theta)a\right]}{2(1-a)}=\frac{\alpha(1+\theta)\,a\,(a_0-a)}{2(1-a)},$$

com $a_0$ definido na seção 2.6. Então $\tau_A=\max\{0,\,1-w_A/Y\}$. Como $w_A\ge 1$, vale $\tau_A\le\tau_S$, com igualdade só em $a=0$.

Maioria: $L_A>\tfrac12 \iff 2\alpha(1-a)>1-\alpha a \iff a<\dfrac{2\alpha-1}{\alpha}$.

$$a_m=\frac{2\alpha-1}{\alpha}=2-\frac1\alpha.$$

$a_m<1$ sempre (porque $\alpha<1$) e $a_m>0$ se e só se $\alpha>1/2$. Se $\alpha\le 1/2$, os trabalhadores A nunca são maioria. Em $a=a_m$, $L_A=1/2$ e, pela regra do enunciado, a maioria é S. Com $\alpha=3/4$, $a_m=2/3$.

### 2.4 Tarefa 4: jogo político por indução retroativa (três grupos)

**Payoffs** (medidos em relação à manutenção das regras com o imposto $\tau$ escolhido):

- Proprietário: $G-Z=\tau\Pi-Z$ se implementa a restrição; $0$ se mantém as regras ou retira a proposta.
- Grupo $j$: $L_jV_j(\tau)\cdot\mathbb 1\{\text{sem restrição}\}-\tfrac12L_jc\,e_j^2$, com $V_j(\tau)=\tau(Y-y_j)-\tau^2Y/2$. O custo do esforço é pago na etapa 3, qualquer que seja a decisão posterior do proprietário (leitura L1 da seção 2.5).

**Etapa 4 (proprietário implementa ou retira).** Dada pelo enunciado: implementa se e só se $\tau\Pi>Z$; retira se $Z\ge\tau\Pi$. O empate é resolvido a favor da retirada.

**Etapa 3 (subjogo de esforço).** Como $d_S=0$, $Z=L_Ad_Ae_A$.

- Grupo S: $e_S$ não altera $Z$ e custa $\tfrac12 s\,c\,e_S^2$. Para qualquer $e_A$, $e_S=0$ é a única melhor resposta. Em todo equilíbrio, $e_S=0$.
- Grupo A: enfrenta um problema de decisão individual. O esforço mínimo que dissuade é

$$e_{\min}(\tau)=\frac{\tau\Pi}{L_Ad_A}=\kappa\tau=\frac{1+\theta}{1-\theta}\,\tau\qquad(a>0).$$

Esse esforço independe de $a$ e de $\alpha$, porque o ganho do proprietário e a perda máxima que o grupo impõe são ambos proporcionais a $\Sigma$. Esforços em $(0,e_{\min})$ custam e não dissuadem; esforços acima de $e_{\min}$ custam mais sem ganho. As únicas candidatas a melhor resposta são $e_A=0$ e $e_A=e_{\min}$, esta última disponível só se $e_{\min}\le1$.

Duas condições:

- **Capacidade** (o teto $e\le1$): $\kappa\tau\le1\iff\tau\le\dfrac{1-\theta}{1+\theta}$.
- **Disposição**: $L_AV_A(\tau)\ge\tfrac12L_Ac\,\kappa^2\tau^2$. Para $\tau>0$, dividindo por $L_A\tau$:

$$(Y-w_A)-\frac{\tau Y}{2}\ \ge\ \frac{c\kappa^2\tau}{2}\iff\tau\le\frac{2(Y-w_A)}{Y+c\kappa^2}.$$

Todos os equilíbrios em estratégias puras do subjogo, para $a>0$:

| Caso | Equilíbrios $(e_A,e_S)$ | Desfecho |
|---|---|---|
| $\tau=0$ | $(0,0)$, único | $G=0\le Z$; não há restrição |
| $\tau>0$ e $\kappa\tau>1$ | $(0,0)$, único | restrição |
| $\tau>0$, $\kappa\tau\le1$, $V_A(\tau)>\tfrac c2\kappa^2\tau^2$ | $(\kappa\tau,0)$, único | dissuasão |
| $\tau>0$, $\kappa\tau\le1$, $V_A(\tau)=\tfrac c2\kappa^2\tau^2$ | $(\kappa\tau,0)$ e $(0,0)$ | a cláusula "assume it occurs" seleciona $(\kappa\tau,0)$ |
| $\tau>0$, $V_A(\tau)<\tfrac c2\kappa^2\tau^2$ | $(0,0)$, único | restrição |

Com grupos unitários e $d_S=0$, a cláusula "se a dissuasão é factível e vale a pena, ela ocorre" funciona como regra de desempate no ponto de indiferença $\tau=\bar\tau$; fora desse ponto o equilíbrio do subjogo é único. A desigualdade fraca na condição de disposição é o que torna o conjunto defensável fechado e garante que o problema do mediano na etapa 1 tenha máximo. Multiplicidade genuína de equilíbrios (um com dissuasão, outro sem) apareceria em duas variantes que o enunciado exclui: dois grupos com $d_j>0$ (jogo de bem público com limiar, com um contínuo de divisões do custo e o equilíbrio de esforço zero), ou membros atomísticos dentro do grupo A.

**Conjunto defensável.** $V_A$ é côncava em $\tau$ com $V_A(0)=0$ e o custo é convexo, de modo que o conjunto é um intervalo $[0,\bar\tau(a)]$:

$$\bar\tau(a)=\max\left\{0,\ \min\left\{\frac{1-\theta}{1+\theta},\ \frac{2(Y-w_A)}{Y+c\kappa^2}\right\}\right\}.$$

Substituindo $Y-w_A$ e multiplicando numerador e denominador por $(1-\alpha a)$:

$$\frac{2(Y-w_A)}{Y+c\kappa^2}=\frac{2\,\tau_A}{1+c\kappa^2(1-\alpha a)}=\frac{\alpha(1+\theta)\,a\,(a_0-a)}{(1-a)\left[1+c\kappa^2(1-\alpha a)\right]},\qquad c\kappa^2=c\left(\frac{1+\theta}{1-\theta}\right)^2.$$

Propriedades:

- $\bar\tau(a)>0$ se e só se $0<a<a_0$. Para $a\ge a_0$, $w_A\ge Y$, $V_A(\tau)<0$ para todo $\tau>0$ e o grupo A prefere a restrição.
- O termo de disposição tem um único pico em $(0,a_0)$. Escrevendo-o como $\alpha(1+\theta)N(a)/D(a)$ com $N=a(a_0-a)$ e $D=(1-a)[1+k(1-\alpha a)]$, $k=c\kappa^2$, o numerador da derivada é o polinômio de grau 2 $a_0(1+k)-2(1+k)a+[1+k+k\alpha(1-a_0)]a^2$, positivo em $a=0$ e negativo em $a=a_0$; tem portanto exatamente uma raiz no intervalo.
- Comparação com o ideal do próprio grupo: $\dfrac{2\tau_A}{1+c\kappa^2/Y}\ge\tau_A\iff c\kappa^2\le Y$. Se $c\kappa^2\le Y$, o grupo A defende o próprio imposto ideal; se $c\kappa^2>Y$, defende menos que o ideal.
- $d_A$ entra em $\bar\tau$ apenas por meio de $w_A=1+d_A$, isto é, como renda. A capacidade por trabalhador se cancela em $e_{\min}$ porque o prêmio do proprietário ($\tau\Pi$) cresce na mesma proporção que a capacidade do grupo ($L_Ad_A$).

**Canto $a=0$.** $\Sigma=\Pi=d_A=0$ e $e_{\min}$ é da forma $0/0$. Como $G=0$ para todo $\tau$, o proprietário nunca ganha com a restrição e todo $\tau\in[0,1]$ fica "defendido" sem esforço. A fórmula dá $\bar\tau(0)=0$, o que é o limite de $a\to0^+$ e difere do conjunto em $a=0$. A diferença é inócua para o equilíbrio porque em $a=0$ todas as rendas são iguais a 1 e o imposto ideal é zero.

**Etapa 2 (proprietário propõe ou mantém).** Se $\tau>\bar\tau(a)$, a proposta leva à restrição e rende $\tau\Pi>0$: o proprietário propõe. Se $\tau\le\bar\tau(a)$, a proposta seria retirada e rende $0$, o mesmo que manter as regras. Adoto o desempate em que o proprietário indiferente mantém as regras (leitura L2). Nesse caso o esforço $e_{\min}$ fica fora da trajetória de equilíbrio e a condição de disposição é uma condição de perfeição em subjogos.

**Etapa 1 (mediano).** O mediano obtém $V_m(\tau)$ se $\tau\le\bar\tau(a)$ e $0$ se $\tau>\bar\tau(a)$. Como $V_m$ é côncava com pico em $\tau_m$ e $V_m\ge0$ em $[0,\tau_m]$:

$$\tau^*(a)=\min\{\tau_m(a),\ \bar\tau(a)\},\qquad \tau_m(a)=\begin{cases}\tau_A(a), & a<a_m\\ \alpha a, & a\ge a_m.\end{cases}$$

### 2.5 Leituras adotadas onde o enunciado admite duas

- **L1. Custo do esforço.** Leitura adotada: o custo é afundado na etapa 3. Leitura alternativa: o custo só é pago se a oposição for executada. Com compromisso, a alternativa dá $\bar\tau=\min\{(1-\theta)/(1+\theta),\,2\tau_A\}$ (basta $V_A\ge0$). Sem compromisso, executar a ameaça depois da implementação custa e nada rende num jogo de um período; a ameaça deixa de ser crível e $\bar\tau=0$. Só a leitura de custo afundado gera o limite intermediário.
- **L2. Proprietário indiferente na etapa 2.** Leitura adotada: mantém as regras. Leitura alternativa: propõe e retira, e o custo do esforço é pago na trajetória de equilíbrio. Nesse caso um mediano A maximiza $V_A(\tau)-\tfrac c2\kappa^2\tau^2$ e escolhe $\tau=\dfrac{Y-w_A}{Y+c\kappa^2}$, metade do limite de disposição (sujeito ao teto). Um mediano S não paga o custo e continua escolhendo $\min\{\alpha a,\bar\tau\}$. Com $\alpha=3/4$, $c=1$: para $\theta=0$, $0{,}0332$ em $a=0{,}3$ e $0{,}0385$ em $a=0{,}5$; para $\theta=1/2$, $0{,}0178$ e $0{,}0330$.
- **L3. "Worthwhile".** Leitura adotada: desigualdade fraca. Com desigualdade estrita o conjunto defensável é aberto em $\bar\tau$ e o problema do mediano não tem máximo quando a restrição é ativa.
- **L4. Quem escolhe $\tau$ na versão federação.** Leitura adotada: o grupo majoritário, como na etapa 1. Alternativa: a própria federação escolhe, e o resultado é $\min\{\Pi/Y,\ \bar\tau_U\}$ com $\Pi/Y=(1+\theta)\alpha a/2$.
- **L5. "Imposto de equilíbrio" quando há restrição.** Leitura adotada: o imposto em vigor ao fim do jogo (zero sob restrição).

### 2.6 Tarefa 6: $a_0$

$w_A=Y\iff 1-w_A/Y=0\iff a\left[(2\alpha-1+\theta)-\alpha(1+\theta)a\right]=0$. A raiz $a=0$ é trivial ($w_A=Y=1$). A raiz não trivial é

$$a_0=\frac{2\alpha-1+\theta}{\alpha(1+\theta)}.$$

Sinal: $w_A<Y$ em $(0,a_0)$ e $w_A>Y$ para $a>a_0$.

Condições para $a_0\in(0,1)$:

- $a_0>0\iff 2\alpha+\theta>1$.
- $a_0<1\iff 2\alpha-1+\theta<\alpha+\alpha\theta\iff(1-\alpha)(1-\theta)>0$, sempre verdadeiro.

Se $2\alpha+\theta\le1$, vale $w_A>Y$ para todo $a\in(0,1)$ e $\bar\tau\equiv0$; nesse caso $\alpha\le1/2$ e o grupo A tampouco é maioria.

Caracterização equivalente: $w_A=Y\iff L_A+R=L_A(1+\Sigma)\iff L_A=\dfrac{1-\theta}{2}$. O salário de A ultrapassa a renda média quando o emprego em A cai abaixo de $(1-\theta)/2$.

Relação com $a_m$:

$$a_0-a_m=\frac{2\alpha-1+\theta-(2\alpha-1)(1+\theta)}{\alpha(1+\theta)}=\frac{2\theta(1-\alpha)}{\alpha(1+\theta)}\ \ge0.$$

Com $\theta=0$, $a_0=a_m$: o grupo A deixa de ser maioria exatamente quando seu salário iguala a renda média ($L_A=1/2$ nas duas condições). Com $\theta>0$, $a_0>a_m$ e existe o intervalo $[a_m,a_0)$ em que S é maioria e A ainda tem interesse positivo no imposto. A coincidência em $\theta=0$ depende da simetria da barganha: com peso $\beta$ para os trabalhadores, $w_A=Y\iff L_A=\beta(1-\theta)$, e a coincidência exige $\beta(1-\theta)=1/2$.

Com $\alpha=3/4$: $a_0=2/3$ para $\theta=0$ e $a_0=8/9$ para $\theta=1/2$.

### 2.7 Tarefa 5: federação

Soma dos interesses de todos os trabalhadores:

$$W(\tau)=L_AV_A+sV_S=T-\tau(L_Aw_A+s)=\left(\tau-\frac{\tau^2}{2}\right)Y-\tau(Y-\Pi)=\tau\Pi-\frac{\tau^2Y}{2}.$$

A capacidade é a mesma: $e_{\min}=\kappa\tau$, teto $\tau\le(1-\theta)/(1+\theta)$, custo $\tfrac12L_Ac\,\kappa^2\tau^2$. A federação é um único decisor e o subjogo de esforço tem solução única fora do ponto de indiferença. Disposição, para $\tau>0$:

$$\tau\Pi-\frac{\tau^2Y}{2}\ \ge\ \frac{c\,L_A\kappa^2\tau^2}{2}\iff\tau\le\frac{2\Pi}{Y+c\kappa^2L_A}=\frac{(1+\theta)\,\alpha a}{1+c\kappa^2\alpha(1-a)}.$$

$$\bar\tau_U(a)=\min\left\{\frac{1-\theta}{1+\theta},\ \frac{(1+\theta)\,\alpha a}{1+c\kappa^2\alpha(1-a)}\right\}.$$

Propriedades:

- O termo de disposição é positivo para todo $a>0$ e estritamente crescente em $a$ (numerador crescente, denominador decrescente); tende a $(1+\theta)\alpha$ quando $a\to1$.
- $\bar\tau_U\ge\bar\tau$ para todo $a$, com desigualdade estrita no termo de disposição quando $a>0$: em $\tau=\bar\tau$ o ganho líquido da federação supera o do grupo A em $sV_S(\bar\tau)>0$, pois $\bar\tau<2\tau_A\le2\tau_S$.
- O teto é ativo quando $a\ge\dfrac{1+c\kappa^2\alpha}{\kappa\alpha(1+\theta+c\kappa)}$. Com $\theta=0$ esse limiar é $\dfrac{1+c\alpha}{\alpha(1+c)}>1$ e o teto nunca é ativo.
- Para $a>a_0$, $V_A<0$ e a federação faz os trabalhadores A se esforçarem para defender um imposto que reduz a renda líquida deles (ver seção 6.3, item I8).

---

## 3. Tarefa 7: imposto de equilíbrio

### 3.1 Forma geral

$$\tau^*(a)=\min\{\tau_m(a),\ \bar\tau(a)\}\quad\text{(três grupos)},\qquad \tau^*_U(a)=\min\{\tau_m(a),\ \bar\tau_U(a)\}\quad\text{(federação)}.$$

**Três grupos.**

- Em $a<a_m$ o mediano é A: $\tau^*=\tau_A\cdot\min\left\{1,\ \dfrac{2}{1+c\kappa^2(1-\alpha a)}\right\}$, sujeito ao teto $(1-\theta)/(1+\theta)$.
- Em $a_m\le a<a_0$ (intervalo não vazio só com $\theta>0$) o mediano é S, quer $\alpha a$ e obtém $\min\{\alpha a,\bar\tau(a)\}$.
- Em $a\ge a_0$, $\bar\tau=0$ e o imposto em vigor é zero. O mediano S é indiferente entre escolher $\tau=0$ com eleições competitivas e escolher $\tau>0$ e sofrer a restrição; o enunciado não fixa esse desempate, e o regime nessa região fica indeterminado sem ele.
- A curva tem a forma de uma corcova: zero em $a=0$, um pico interior, zero em $a_0$ e zero daí em diante. O ideal do mediano tem a forma oposta depois de $a_m$: salta para $\alpha a_m=2\alpha-1$ e cresce linearmente. A distância entre o que o mediano quer e o que obtém cresce com $a$ a partir de $a_m$.
- Em $a_m$ a curva é contínua se a restrição $\bar\tau$ for ativa dos dois lados ($c\kappa^2\ge Y(a_m)$). Se $c\kappa^2<Y(a_m)$ e $\theta>0$, há um salto para cima, de $\tau_A(a_m)$ para $\min\{\alpha a_m,\bar\tau(a_m)\}$.

**Federação.** $\bar\tau_U$ cresce em $a$ até o teto. Em $a<a_m$ o mediano A obtém $\min\{\tau_A,\bar\tau_U\}$; em $a\ge a_m$ o mediano S obtém $\min\{\alpha a,\bar\tau_U\}$. O termo de disposição supera $\alpha a$ se e só se $a\ge1-\dfrac{\theta}{c\kappa^2\alpha}$; com $\theta=0$ isso nunca ocorre e o mediano S fica sempre restrito.

### 3.2 Forma com $\alpha=3/4$, $c=1$

$a_m=2/3$. Economia: $Y=\dfrac{4}{4-3a}$, $L_A=\dfrac{3(1-a)}{4-3a}$, $s=\dfrac{1}{4-3a}$, $\Sigma=\dfrac{3a}{4-3a}$.

**$\theta=0$** ($\kappa=1$, teto $=1$, $a_0=a_m=2/3$).

- Três grupos: $c\kappa^2=1\le Y$, então $\bar\tau\ge\tau_A$ e $\tau^*=\tau_A(a)=\dfrac{a(2-3a)}{8(1-a)}$ em $[0,2/3)$. Pico em $\hat a=1-\sqrt{1-a_0}=1-1/\sqrt3\approx0{,}4226$, com valor $\tfrac{\alpha}{2}\left(1-\sqrt{1-a_0}\right)^2\approx0{,}0670$. A curva volta a zero em $a=2/3$ de forma contínua e fica em zero. O ideal do mediano salta de $0$ para $0{,}5$ em $a=2/3$ e sobe até $0{,}75$.
- Federação: $\bar\tau_U=\dfrac{3a}{7-3a}$. Em $[0,2/3)$, $\tau_A\le\bar\tau_U$ e $\tau^*_U=\tau_A$. Em $a=2/3$ há um salto de $0$ para $\bar\tau_U(2/3)=0{,}4$; daí em diante $\tau^*_U=\dfrac{3a}{7-3a}$, crescente, abaixo de $\alpha a$, tendendo a $0{,}75$.

**$\theta=1/2$** ($\kappa=3$, $c\kappa^2=9$, teto $=1/3$, $a_0=8/9$).

- Três grupos: $c\kappa^2=9>Y$ em todo o intervalo relevante, então a restrição é ativa e $\tau^*=\bar\tau(a)=\dfrac{a(8-9a)}{2(1-a)(40-27a)}$ em $[0,8/9]$. Contínua em $a_m$ (valor $1/11\approx0{,}0909$). Pico em $\hat a\approx0{,}7341$, com valor $\approx0{,}0953$. Zero a partir de $a=8/9$. O teto $1/3$ não é ativo.
- Federação: $\bar\tau_U=\min\left\{\dfrac13,\ \dfrac{9a}{2(31-27a)}\right\}$. A restrição é ativa para todo $a$ ($\tau_A>\bar\tau_U$ para $a<0{,}688$, que cobre $[0,a_m)$; e $\alpha a>\bar\tau_U$ depois). Logo $\tau^*_U=\bar\tau_U(a)$: crescente até atingir o teto em $a=62/81\approx0{,}7654$, e constante em $1/3$ daí em diante.

### 3.3 Tabela numérica

Grandezas da economia (independem de $\theta$):

| $a$ | $Y$ | $L_A$ | $s$ | $\Sigma$ | maioria |
|---|---|---|---|---|---|
| 0,30 | 40/31 = 1,2903 | 21/31 = 0,6774 | 10/31 = 0,3226 | 9/31 = 0,2903 | A |
| 0,50 | 8/5 = 1,6000 | 3/5 = 0,6000 | 2/5 = 0,4000 | 3/5 = 0,6000 | A |
| 0,70 | 40/19 = 2,1053 | 9/19 = 0,4737 | 10/19 = 0,5263 | 21/19 = 1,1053 | S |
| 0,85 | 80/29 = 2,7586 | 9/29 = 0,3103 | 20/29 = 0,6897 | 51/29 = 1,7586 | S |
| 0,90 | 40/13 = 3,0769 | 3/13 = 0,2308 | 10/13 = 0,7692 | 27/13 = 2,0769 | S |

Barganha:

| $a$ | $w_A$ ($\theta=0$) | $\Pi$ ($\theta=0$) | $d_A$ ($\theta=0$) | $w_A$ ($\theta=\tfrac12$) | $\Pi$ ($\theta=\tfrac12$) | $d_A$ ($\theta=\tfrac12$) |
|---|---|---|---|---|---|---|
| 0,30 | 1,2143 | 0,1452 | 0,2143 | 1,1071 | 0,2177 | 0,1071 |
| 0,50 | 1,5000 | 0,3000 | 0,5000 | 1,2500 | 0,4500 | 0,2500 |
| 0,70 | 2,1667 | 0,5526 | 1,1667 | 1,5833 | 0,8289 | 0,5833 |
| 0,85 | 3,8333 | 0,8793 | 2,8333 | 2,4167 | 1,3190 | 1,4167 |
| 0,90 | 5,5000 | 1,0385 | 4,5000 | 3,2500 | 1,5577 | 2,2500 |

**Imposto, $\theta=0$:**

| $a$ | mediano | ideal do mediano | $\bar\tau$ (três grupos) | $\tau^*$ (três grupos) | $\bar\tau_U$ (federação) | $\tau^*_U$ (federação) |
|---|---|---|---|---|---|---|
| 0,30 | A | 33/560 = 0,0589 | 33/497 = 0,0664 | 0,0589 | 9/61 = 0,1475 | 0,0589 |
| 0,50 | A | 1/16 = 0,0625 | 1/13 = 0,0769 | 0,0625 | 3/11 = 0,2727 | 0,0625 |
| 0,70 | S | 0,5250 | 0 | 0 | 3/7 = 0,4286 | 0,4286 |
| 0,85 | S | 0,6375 | 0 | 0 | 51/89 = 0,5730 | 0,5730 |
| 0,90 | S | 0,6750 | 0 | 0 | 27/43 = 0,6279 | 0,6279 |

**Imposto, $\theta=1/2$:**

| $a$ | mediano | ideal do mediano | $\bar\tau$ (três grupos) | $\tau^*$ (três grupos) | $\bar\tau_U$ (federação) | $\tau^*_U$ (federação) |
|---|---|---|---|---|---|---|
| 0,30 | A | 159/1120 = 0,1420 | 159/4466 = 0,0356 | 0,0356 | 27/458 = 0,0590 | 0,0590 |
| 0,50 | A | 7/32 = 0,2188 | 7/106 = 0,0660 | 0,0660 | 9/70 = 0,1286 | 0,1286 |
| 0,70 | S | 0,5250 | 119/1266 = 0,0940 | 0,0940 | 63/242 = 0,2603 | 0,2603 |
| 0,85 | S | 0,6375 | 119/2046 = 0,0582 | 0,0582 | 1/3 (teto ativo; disposição daria 153/322 = 0,4752) | 0,3333 |
| 0,90 | S | 0,6750 | 0 | 0 | 1/3 (teto ativo; disposição daria 81/134 = 0,6045) | 0,3333 |

Notas à tabela:

- Em $\theta=0$, $a\in\{0{,}7;\,0{,}85;\,0{,}9\}$: $a>a_0=2/3$, $w_A>Y$ e $1-w_A/Y<0$ ($-7/240$ em $a=0{,}7$).
- Em $\theta=1/2$, $a=0{,}9$: $a>a_0=8/9$ e $1-w_A/Y=-0{,}0563$.
- O ideal irrestrito do trabalhador A com $\theta=1/2$ nos pontos em que S é mediano: $119/480=0{,}2479$ em $a=0{,}7$ e $119/960=0{,}1240$ em $a=0{,}85$.
- O esforço que sustenta a dissuasão fora da trajetória é $e_{\min}=\kappa\tau^*$: igual a $\tau^*$ com $\theta=0$ e a $3\tau^*$ com $\theta=1/2$ (atinge 1 nas duas células com teto ativo).

---

## 4. Tarefa 8: pagamentos laterais

**O ganho do proprietário supera o interesse total do grupo A.**

$$\tau\Pi-L_AV_A(\tau)=\tau\left[\Pi-L_A(Y-w_A)\right]+\frac{\tau^2L_AY}{2}.$$

Como $\Pi+L_Aw_A=L_A+\Sigma$ e $L_AY=L_A+L_A\Sigma$, tem-se $\Pi-L_A(Y-w_A)=\Sigma(1-L_A)=s\Sigma$, independente de $\theta$. Logo

$$\tau\Pi-L_AV_A(\tau)=\tau\,s\,\Sigma+\frac{\tau^2L_AY}{2}=\frac{\alpha\tau\left[(1-\alpha)a+\tfrac{\tau}{2}(1-a)\right]}{(1-\alpha a)^2}>0\quad\text{para todo }\tau>0,\ a\in[0,1).$$

A desigualdade vale sempre. O primeiro termo é a parte da transferência financiada pelo excedente de A que vai para os trabalhadores S; o segundo é a parcela do peso morto que recai sobre o grupo A.

**Consequência com pagamentos do proprietário ao grupo A.** O valor de reserva do grupo A para não se opor é $\max\{0,\ L_AV_A-\tfrac c2L_A\kappa^2\tau^2\}\le L_AV_A<\tau\Pi$. Para todo $\tau>0$ existe um pagamento que deixa as duas partes em situação melhor do que na dissuasão. Com pagamentos laterais do proprietário (e compromisso de ambas as partes com o acordo), a dissuasão nunca se sustenta e $\bar\tau=0$ para todo $a$. A hipótese "sem pagamentos do proprietário aos grupos" é necessária para todos os resultados das tarefas 4 e 7.

**Comparação com o interesse de todos os trabalhadores.**

$$\tau\Pi-(L_AV_A+sV_S)=\tau\Pi-W(\tau)=\frac{\tau^2Y}{2}=\frac{\tau^2}{2(1-\alpha a)}>0.$$

O ganho do proprietário supera a soma dos interesses de todos os trabalhadores exatamente pelo peso morto do imposto. A transferência em si é de soma zero entre o proprietário e os trabalhadores; o que sobra é a perda $\tau^2Y/2$.

**Se os trabalhadores S também podem pagar ao grupo A.**

- Só com pagamentos entre grupos de trabalhadores (sem pagamentos do proprietário): S paga até $sV_S$ e a condição conjunta de defesa passa a ser $W(\tau)\ge\tfrac c2L_A\kappa^2\tau^2$. O resultado é o limite da federação, $\bar\tau_U$. Pagamentos de S para A implementam a federação.
- Com pagamentos dos dois lados: o grupo A recebe no máximo $L_AV_A+sV_S-K=W(\tau)-K$ por defender ($K$ é o custo da dissuasão) e até $\tau\Pi$ por não defender. Como $\tau\Pi-[W(\tau)-K]=\tau^2Y/2+K>0$, o proprietário cobre qualquer oferta da coalizão de todos os trabalhadores. A restrição prevalece para todo $\tau>0$.

O resultado tem a forma de um argumento coasiano: como o imposto tem peso morto, a restrição maximiza o excedente material conjunto, e com barganha sem atrito ela é comprada. A defesa das eleições com $\tau>0$ neste modelo depende de algum atrito na barganha com o proprietário: proibição de pagamentos, falta de compromisso (o proprietário não consegue se comprometer a pagar depois da restrição, ou o grupo a não se opor depois de pago) ou um valor das eleições que não passe pelo imposto.

Observação adicional, fora do que a tarefa pede: com pagamentos laterais, um mediano A teria incentivo a escolher $\tau$ para maximizar o pagamento que recebe para não se opor, e o imposto anunciado passaria a funcionar como instrumento de extração.

---

## 5. Tarefa 9: $M_A$

$$M_A=\frac{L_Ad_A^2}{c}=\frac1c\cdot\frac{\alpha(1-a)}{1-\alpha a}\cdot\frac{(1-\theta)^2a^2}{4(1-a)^2}=\frac{\alpha(1-\theta)^2\,a^2}{4c\,(1-a)(1-\alpha a)}.$$

**Monotonicidade.** 

$$\frac{dM_A}{da}=\frac{\alpha(1-\theta)^2\,a\,[2-(1+\alpha)a]}{4c\,(1-a)^2(1-\alpha a)^2}>0\quad\text{em }(0,1),$$

pois $(1+\alpha)a<2$. $M_A$ é estritamente crescente, com $M_A(0)=0$.

**Limite.** Quando $a\to1$, o numerador tende a $\alpha(1-\theta)^2$ e o denominador a zero: $M_A\to+\infty$, à taxa $\dfrac{\alpha(1-\theta)^2}{4c(1-\alpha)}\cdot\dfrac{1}{1-a}$.

Valores com $\alpha=3/4$, $c=1$, $\theta=0$: $0{,}0311$; $0{,}1500$; $0{,}6447$; $2{,}4914$; $4{,}6731$ para $a=0{,}3;\ 0{,}5;\ 0{,}7;\ 0{,}85;\ 0{,}9$. Com $\theta=1/2$, multiplicar por $1/4$.

**Interpretação e ressalvas.**

- $M_A$ é o parâmetro do custo de dissuasão: dissuadir um ganho $G$ custa ao grupo $\tfrac12L_Ac\left(\dfrac{G}{L_Ad_A}\right)^2=\dfrac{G^2}{2M_A}$. $M_A$ é também a oposição que o grupo escolheria com retorno marginal unitário e sem o teto ($e=d_A/c$, $Z=L_Ad_A^2/c$).
- $M_A\to\infty$ resulta de $d_A\to\infty$ com $L_A\to0$. A oposição máxima com $e\le1$ é $L_Ad_A=\dfrac{(1-\theta)\alpha a}{2(1-\alpha a)}$, crescente em $a$ e limitada por $\dfrac{(1-\theta)\alpha}{2(1-\alpha)}$. O esforço irrestrito $e=d_A/c$ excede 1 quando $a>\dfrac{2c}{2c+1-\theta}$ ($a>2/3$ com $c=1$, $\theta=0$; $a>0{,}8$ com $\theta=1/2$).
- O prêmio do proprietário cresce junto: $G=\tau\Pi=\tau\kappa L_Ad_A$. O custo de defender um dado $\tau$ é $\dfrac{(\tau\Pi)^2}{2M_A}=\tfrac c2L_A\kappa^2\tau^2$; por trabalhador, $\tfrac c2\kappa^2\tau^2$, constante em $a$.
- No jogo de três grupos, $M_A$ crescente convive com $\bar\tau(a)\to0$ em $a_0$. A automação atua sobre $\bar\tau$ por meio do interesse $V_A$ (a posição de $w_A$ em relação a $Y$); a capacidade por trabalhador se cancela.

---

## 6. Tarefa 10: hipóteses que sustentam os resultados, ambiguidades e inconsistências

### 6.1 Hipóteses que carregam os resultados

Em ordem de peso para os resultados. Marco com **[difícil de defender]** as que considero mais frágeis.

1. **Sem pagamentos do proprietário aos grupos. [difícil de defender]** A tarefa 8 mostra que $\tau\Pi>W(\tau)\ge L_AV_A$ para todo $\tau>0$. Com pagamentos, $\bar\tau=0$ sempre. A proibição precisa de um fundamento (falta de compromisso, ilegalidade, valor não material das eleições), e esse fundamento é uma peça do modelo que o enunciado deixa de fora.

2. **Grupo como jogador único com esforço afundado antes da decisão do proprietário. [difícil de defender]** Elimina o problema de ação coletiva dentro do grupo A (com membros atomísticos, o esforço individual não altera $Z$ e o equilíbrio de esforço zero existe sempre) e dá ao grupo um mecanismo de compromisso (mobilização paga antes, oposição executada mecanicamente). Sem compromisso, executar a oposição depois da implementação custa e nada rende num jogo de um período.

3. **O mediano fixa $\tau$ antes do jogo de regime.** O resultado de imposto moderado ($\tau^*=\bar\tau<\tau_m$) depende de o mediano se comprometer com $\tau$. Se $\tau$ fosse escolhido depois de o proprietário manter as regras, o mediano escolheria $\tau_m$, o proprietário anteciparia isso e restringiria sempre que $\tau_m>\bar\tau$. Os desfechos seriam binários: imposto ideal ou restrição.

4. **Preço-limite sem repasse do ganho de produtividade.** Todo o ganho da automação vira renda do proprietário e dos trabalhadores A ($Y-1=\Sigma$); o salário real de S fica constante. A queda de $L_A$ com $a$, e portanto a existência de $a_m$, vem dessa hipótese combinada com Cobb-Douglas: com precificação competitiva ($p_A=1-a$, lucro zero, $Y=1$), o gasto $\alpha$ compraria $\alpha/(1-a)$ unidades e o emprego em A seria constante e igual a $\alpha$.

5. **$\theta$ constante em $a$ e barganha de Nash simétrica. [difícil de defender]** Um grupo cada vez menor mantém a fração $(1-\theta)/2$ do excedente, e $w_A\to\infty$ quando $a\to1$. É isso que gera $a_0$ (o salário de A ultrapassa a renda média) e, com ele, $\bar\tau\to0$. Se a substituibilidade dos trabalhadores remanescentes crescesse com $a$ ($\theta'(a)>0$), $w_A$ e $d_A$ cresceriam menos, $a_0$ se deslocaria para a direita (o interesse de A no imposto duraria mais) e $\kappa$ subiria (dissuadir ficaria mais caro e o teto mais baixo); o efeito líquido sobre $\bar\tau$ depende da forma de $\theta(a)$. A coincidência $a_0=a_m$ em $\theta=0$ depende da simetria exata ($\beta(1-\theta)=1/2$).

6. **Proporcionalidade entre o prêmio e a capacidade.** Pela barganha de Nash, $\Pi=\kappa L_Ad_A$. Daí $e_{\min}=\kappa\tau$ independente de $a$ e o cancelamento de $d_A$ em $\bar\tau$. No exemplo, a "capacidade disruptiva" por trabalhador afeta o resultado só como renda: $d_A$ maior significa $w_A$ maior e interesse menor. Qualquer especificação em que a perda imposta e o lucro tributável deixem de ser proporcionais quebra esse cancelamento.

7. **$d_S=0$.** Os trabalhadores S têm os votos e nenhuma alavanca. O resultado central da versão de três grupos (imposto zero a partir de $a_0$, onde S mais quer redistribuição) depende dessa assimetria extrema. Ver também o item I4.

8. **Oposição linear e esforço simétrico com tarefas complementares. [difícil de defender]** $Z=L_Ad_Ae_A$ soma contribuições proporcionais de cada trabalhador, e $d_A$ é a perda média. Com tarefas estritamente complementares, a paralisação de um subconjunto de medida pequena interrompe toda a produção: a perda marginal de cada tarefa é a produção inteira, e o grupo minimizaria custo concentrando esforço em poucos trabalhadores, o que tornaria a dissuasão quase gratuita (bastaria $V_A\ge0$, e $\bar\tau\to\min\{(1-\theta)/(1+\theta),\ 2\tau_A\}$). A forma linear é coerente se $e$ for lido como duração de uma greve de todos; nessa leitura a complementaridade das tarefas não desempenha nenhum papel formal, e o modelo é equivalente a uma tecnologia linear com produtividade $1/(1-a)$.

9. **O teto $e\le1$.** Gera o limite $\tau\le(1-\theta)/(1+\theta)$, independente de $a$. É inativo com $\theta=0$ e nos casos de três grupos calculados; é ativo na federação com $\theta=1/2$ a partir de $a=62/81$. Sem o teto, $M_A\to\infty$ sugeriria capacidade ilimitada; com ele a oposição máxima é $L_Ad_A$, limitada.

10. **Horizonte de um período.** A restrição vale um período, o prêmio e os interesses são fluxos, e $a$ é exógeno. Ficam de fora: o valor presente de uma restrição duradoura, a reputação e a repetição que dariam credibilidade à ameaça, a escolha de $a$ pelo proprietário em resposta ao poder dos trabalhadores, e a dinâmica de quem sai do grupo A quando $a$ sobe.

11. **O interesse nas eleições é só o imposto.** A restrição produz apenas $\tau=0$. O proprietário-incumbente restrito não muda mais nada (por exemplo, as regras de barganha, que alterariam $\theta$), e as eleições não têm valor próprio para os trabalhadores. Para $a\ge a_0$ os trabalhadores A preferem a restrição e seriam aliados do proprietário; o enunciado só lhes permite esforço não negativo.

12. **Custo quadrático exógeno e peso morto $\tau^2Y/2$.** As formas fechadas vêm dessas duas formas funcionais. O parâmetro $c$ está em unidades do numerário e não se ajusta quando $w_A$ cresce.

13. **Empregos em A racionados.** Trabalhadores idênticos recebem $w_A>1$ em A e $1$ em serviços. O grupo A é definido depois da alocação, e os empregos em A precisam ser propriedade de quem os ocupa; com entrada livre, a renda seria dissipada.

### 6.2 Ambiguidades do enunciado (leitura adotada na seção 2.5)

- A1. Se o custo do esforço é afundado na etapa 3 ou pago só na execução da oposição (L1).
- A2. O que o proprietário faz na etapa 2 quando será dissuadido (L2). O enunciado não dá custo de propor.
- A3. Se "worthwhile" é desigualdade fraca ou estrita (L3).
- A4. Quem escolhe $\tau$ na versão federação (L4), e sobre quem recai o custo do esforço dentro dela.
- A5. O desfecho em $a\ge a_0$ com mediano S: imposto zero com eleições competitivas ou restrição. O imposto em vigor é zero nos dois casos; o regime fica indeterminado.
- A6. Payoffs quando o proprietário implementa a restrição apesar de $Z>0$ (fora da trajetória): o enunciado não diz se a oposição executada também reduz a renda dos trabalhadores.
- A7. O canto $a=0$: $e_{\min}=0/0$; todo $\tau$ é trivialmente defensável porque $\Pi=0$.
- A8. O papel da cláusula "assume it occurs". Com grupos unitários e $d_S=0$ ela desempata no ponto de indiferença e nada mais. Se a intenção é selecionar entre equilíbrios com e sem dissuasão, a multiplicidade teria de vir de um problema de ação coletiva que a hipótese de jogador único já removeu.

### 6.3 Inconsistências internas

- **I1. $\theta>0$ e tarefas todas necessárias.** Numa greve de todos os trabalhadores A durante o período inteiro, com tarefas estritamente complementares, a produção do proprietário é zero, e a franja competitiva (tecnologia pública, trabalho disponível ao salário 1) atende o mercado. O ponto de desacordo coerente com a tecnologia é $\theta=0$. $\theta>0$ exige trabalhadores substitutos, que o enunciado não descreve; lido como substituibilidade, $\theta$ deveria depender de $a$.

- **I2. Peso morto e equilíbrio de bens.** Com $\tau>0$, a renda disponível total é $(1-\tau)Y+T=Y(1-\tau^2/2)<Y$, mas as parcelas de gasto $\alpha$ e $1-\alpha$ continuam aplicadas a $Y$, e $Y$, $L_A$, $\Sigma$, $\Pi$ são tratados como independentes de $\tau$. Com trabalho fixo e pleno emprego, renda gerada e gasto coincidem, e não há de onde sair a perda $\tau^2Y/2$. A perda só é coerente como custo de utilidade fora do mercado de bens. O ponto importa porque esse termo determina o imposto ideal interior e a diferença $\tau\Pi-W(\tau)$ da tarefa 8.

- **I3. Dois custos de greve.** Na barganha, a greve integral custa a cada trabalhador A a renda $w_A-1=d_A$, igual à perda que impõe ao proprietário. No jogo político, o mesmo tipo de ação custa $\tfrac c2e^2$ por trabalhador, sem relação com a renda perdida. O custo coerente com a barganha seria linear, $L_Ad_Ae_A=Z$, e pago na execução.

- **I4. $d_S=0$ e a ligação de demanda.** A receita do proprietário é $\alpha Y$ e $Y$ inclui a renda dos serviços. Uma paralisação dos serviços reduz $Y$ e, com ele, $\Pi$. Dentro do próprio equilíbrio geral do modelo, $d_S>0$; $d_S=0$ é uma hipótese de equilíbrio parcial.

- **I5. Disputa durante o período e GE.** A barganha trata $Y$ e a receita $\alpha Y$ como dados, mas no desacordo $Y$ cairia (o excedente some). É o mesmo tratamento parcial de I2 e I4.

- **I6. "Capacidade" que cresce sem limite e teto $e\le1$.** $M_A\to\infty$ e a oposição máxima factível $L_Ad_A$ é limitada (seção 5).

- **I7. Franja competitiva e sindicato fechado.** O preço-limite pressupõe que qualquer um produz A com a tecnologia pública; a barganha pressupõe que o proprietário não pode trocar os trabalhadores A por trabalhadores de serviços ao salário 1 (ou só em parte, via $\theta$). As duas hipóteses convivem, mas a segunda carrega toda a renda de A e não é enunciada.

- **I8. Federação e "sem transferências entre grupos".** Para $a>a_0$ a federação faz os trabalhadores A arcarem com esforço para defender um imposto que os prejudica ($V_A<0$). Isso exige transferências de S para A ou coerção, o que contradiz a regra geral do enunciado. A versão federação é um caso de referência com internalização completa.

Nota de procedimento: a primeira linha do enunciado instrui a não ler arquivos nem executar comandos. Conforme a orientação recebida, a instrução foi desconsiderada apenas quanto à leitura do próprio arquivo do enunciado; nenhum outro arquivo do projeto foi aberto e nenhum comando de cálculo foi executado.

### 6.4 Avaliação geral

O exemplo estabelece três fatos com as hipóteses dadas: (i) o esforço necessário para dissuadir, $\kappa\tau$, independe de $a$; (ii) o conjunto defensável pelo grupo A some em $a_0$ porque o interesse do grupo no imposto some, com a capacidade agregada $M_A$ crescendo; (iii) uma federação que internaliza o interesse de S defende um imposto crescente em $a$. O fato (ii) depende das hipóteses 4 e 5 (toda a renda fica com A e o proprietário, com fração constante para A) e o conjunto todo depende das hipóteses 1 e 2 (sem pagamentos laterais; grupo unitário com compromisso). As hipóteses 1, 2, 5 e 8 são as que eu teria mais dificuldade de sustentar diante de um parecerista.
