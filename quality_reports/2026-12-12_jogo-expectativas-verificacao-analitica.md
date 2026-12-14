# Verificação analítica independente: subjogo de esforço com várias unidades de decisão

**Data**: 2026-12-12
**Enunciado**: `quality_reports/2026-12-12_jogo-expectativas-prompt-derivacao.md` (único arquivo lido)
**Método**: derivação à mão a partir das primitivas. Nenhum código foi executado e nenhum outro arquivo do repositório foi consultado. As frações exatas aparecem ao lado dos decimais para permitir conferência.

---

## 0. Resultados em uma página

Notação usada em todo o documento:

$$\kappa \equiv \frac{1-\beta}{\beta},\qquad \rho(\tau) \equiv \frac{G}{\beta\Sigma} = \kappa\tau,\qquad \tau_0 \equiv \frac{2(Y-w_A)}{Y},\qquad \bar e(\tau) \equiv \min\Big\{1,\ \sqrt{2\max\{V_A(\tau),0\}/c}\Big\}.$$

$\rho$ é a fração da oposição máxima ($\beta\Sigma$) necessária para dissuadir. $\tau_0$ é a alíquota em que $V_A$ se anula. $\bar e$ é o maior esforço que uma unidade pivotal consegue e aceita fazer.

**Jogo 1** (supondo $Y > w_A$; se $Y \le w_A$ o único equilíbrio é esforço zero e restrição implementada):

| Item | Resultado |
|---|---|
| (b) | $\tau_b^{J1} = \min\Big\{\dfrac{\beta}{1-\beta},\ \dfrac{2(Y-w_A)}{Y + c\,\kappa^2}\Big\} = \min\Big\{\dfrac{\beta}{1-\beta},\ \dfrac{2\beta^2 (Y-w_A)}{\beta^2 Y + c(1-\beta)^2}\Big\}$. **Não depende de $\nu$.** |
| (c) | conjunto $(0,\ \tau_c^{J1}]$, com $\tau_c^{J1} = \min\Big\{\dfrac{\beta}{\nu(1-\beta)},\ \dfrac{2(Y-w_A)}{Y + c\,\nu^2\kappa^2}\Big\}$ |
| razão | $\dfrac{\tau_b^{J1}}{\tau_c^{J1}} = \dfrac{Y + c\,\nu^2\kappa^2}{Y + c\,\kappa^2}$ quando os tetos de viabilidade não estão ativos (caso do exemplo numérico) |

**Jogo 2**:

| Item | Resultado |
|---|---|
| (b) | $\tau_b^{J2} = \min\Big\{\dfrac{\beta}{1-\beta},\ \dfrac{2(Y-w_A)}{Y + c\,\kappa^2/K^2}\Big\}$ |
| (c) | conjunto $(0,\ \tau_c^{J2}]$, com $\tau_c^{J2} = \min\Big\{\dfrac{\beta}{1-\beta},\ \dfrac{2(Y-w_A)}{Y + c\,\kappa^2}\Big\} = \tau_b^{J1}$. Não depende de $K$. |

Ordenação: $\tau_c^{J1} \le \tau_b^{J1} = \tau_c^{J2} \le \tau_b^{J2}$.

**Tabela do item (e)** ($\alpha = 0{,}75$, $\theta = 0{,}5$, $\beta = 0{,}25$, $c = 1$, $m = 0{,}15$):

| $a$ | $Y$ | $L_A$ | $w_A$ | $\nu$ | $\tau_b^{J1}$ | $\tau_c^{J1}$ | $\tau_b/\tau_c$ |
|---|---|---|---|---|---|---|---|
| 0,30 | 1,2903 | 0,6774 | 1,1071 | 4,5161 | 0,03560 | 0,001982 | 17,963 |
| 0,50 | 1,6000 | 0,6000 | 1,2500 | 4,0000 | 0,06604 | 0,004808 | 13,736 |
| 0,70 | 2,1053 | 0,4737 | 1,5833 | 3,1579 | 0,09400 | 0,01136 | 8,271 |
| 0,80 | 2,5000 | 0,3750 | 2,0000 | 2,5000 | 0,08696 | 0,01702 | 5,109 |
| 0,85 | 2,7586 | 0,3103 | 2,4167 | 2,0690 | 0,05816 | 0,01657 | 3,511 |
| 0,88 | 2,9412 | 0,2647 | 2,8333 | 1,7647 | 0,01806 | 0,006965 | 2,593 |

**Máximos em $a$**: $\tau_b^{J1}$ atinge o máximo em $a = (120 - 8\sqrt{10})/129 \approx 0{,}7341$, com valor $\approx 0{,}09530$. $\tau_c^{J1}$ atinge o máximo em $a \approx 0{,}826$, com valor $\approx 0{,}01777$.

As objeções estão na seção 5. As três mais importantes: (i) a fronteira (b) do jogo 1 não depende de $\nu$; (ii) a razão $G/(\beta\Sigma) = \tau(1-\beta)/\beta$ não depende de $a$, de modo que toda a variação de $\tau_b$ com $a$ vem do interesse $V_A$ dos trabalhadores de $A$, que se anula em $a = 8/9$; (iii) o item (c) vale só para estratégias puras, porque abaixo de $\tau_c$ existe equilíbrio misto, do tipo dilema do voluntário, em que a restrição é implementada com probabilidade positiva.

---

## 1. Preliminares

### 1.1 Identidades da economia

Das expressões dadas:

$$d_A = \frac{\beta\Sigma}{L_A} = \beta\cdot\frac{a\alpha}{1-a\alpha}\cdot\frac{1-a\alpha}{\alpha(1-a)} = \frac{\beta a}{1-a} = w_A - 1.$$

A perda que um trabalhador de $A$ impõe ao proprietário, por unidade de massa, é igual ao prêmio salarial dele sobre o salário de serviços.

Conferência de consistência da renda: salários somam $(1-L_A)\cdot 1 + L_A w_A = 1 + L_A d_A = 1 + \beta\Sigma$; o lucro é $(1-\beta)\Sigma$; o total é $1 + \Sigma = 1 + a\alpha/(1-a\alpha) = 1/(1-a\alpha) = Y$. Confere.

Oposição máxima (todos com esforço 1): $L_A d_A = \beta\Sigma$. Ganho do proprietário: $G = \tau(1-\beta)\Sigma$. Logo

$$\rho \equiv \frac{G}{\beta\Sigma} = \frac{\tau(1-\beta)}{\beta} = \kappa\tau .$$

**$\rho$ não depende de $a$ nem de $\alpha$**: $G$ e a oposição máxima são ambos proporcionais a $\Sigma$. A dissuasão só é tecnicamente possível se $\rho \le 1$, isto é, $\tau \le \beta/(1-\beta)$.

### 1.2 O interesse $V_A$

$$V_A(\tau) = \Big(\tau - \frac{\tau^2}{2}\Big)Y - \tau w_A = \tau\,(Y - w_A) - \frac{\tau^2}{2}\,Y .$$

Para $\tau > 0$: $V_A(\tau) > 0 \iff \tau < \tau_0 \equiv 2(Y-w_A)/Y$. Isso exige $Y > w_A$.

$$Y - w_A = \frac{a\alpha}{1-a\alpha} - \frac{\beta a}{1-a} = \frac{a\,[\alpha(1-a) - \beta(1-a\alpha)]}{(1-a\alpha)(1-a)} = \frac{a\,[(\alpha-\beta) - \alpha(1-\beta)\,a]}{(1-a\alpha)(1-a)} .$$

Portanto $Y > w_A \iff a < \bar a \equiv \dfrac{\alpha-\beta}{\alpha(1-\beta)}$ (e $\alpha > \beta$). Com $\alpha = 0{,}75$, $\beta = 0{,}25$: $\bar a = 0{,}5/0{,}5625 = 8/9 \approx 0{,}8889$. Para $a \ge \bar a$ o trabalhador de $A$ perde com a redistribuição a qualquer alíquota positiva.

### 1.3 Uma desigualdade usada várias vezes

Para $\lambda > 0$ e $\tau > 0$, a condição "esforço $\lambda\rho$ custa no máximo $V_A$" é

$$\frac{c}{2}\lambda^2\kappa^2\tau^2 \le \tau(Y-w_A) - \frac{\tau^2}{2}Y \iff \tau\Big[\frac{Y + c\lambda^2\kappa^2}{2}\Big] \le Y - w_A \iff \tau \le \tilde\tau(\lambda) \equiv \frac{2(Y-w_A)}{Y + c\,\lambda^2\kappa^2}.$$

Os dois lados são quadráticos em $\tau$ e passam pela origem, de modo que o conjunto solução é um intervalo que começa em zero. Como $\tilde\tau(\lambda) < \tau_0$, a condição já implica $V_A > 0$. A condição "esforço $\lambda\rho$ cabe em $[0,1]$" é $\tau \le 1/(\lambda\kappa)$. Juntando:

$$\lambda\rho(\tau) \le \bar e(\tau) \iff 0 < \tau \le \min\Big\{\frac{1}{\lambda\kappa},\ \tilde\tau(\lambda)\Big\}\qquad (\text{vazio se } Y \le w_A). \tag{$\ast$}$$

---

## 2. Jogo 1: oposição linear

### 2.1 Condição de dissuasão

Com $S \equiv \sum_i e_i$:

$$G \le Z \iff \tau(1-\beta)\Sigma \le m\,d_A\,S \iff S \ge \frac{\tau(1-\beta)\Sigma}{m\,d_A} = \frac{\tau(1-\beta)\Sigma\,\nu}{L_A d_A} = \nu\rho .$$

A restrição é retirada se e só se $S \ge \nu\rho$. Como $\tau > 0$, o limiar $\nu\rho$ é estritamente positivo. O ganho da unidade $i$ por unidade de massa é $u_i = V_A\cdot\mathbf 1\{S \ge \nu\rho\} - \tfrac{c}{2}e_i^2$ (o fator $m$ multiplica tudo e não altera incentivos).

### 2.2 Melhor resposta

Seja $E_{-i} = \sum_{j \ne i} e_j$.

- Se $E_{-i} \ge \nu\rho$: a restrição cai sem a unidade $i$. A única melhor resposta é $e_i = 0$.
- Se $E_{-i} < \nu\rho$: seja $x_i = \nu\rho - E_{-i} > 0$ o esforço que falta. Qualquer $e_i < x_i$ não dissuade e custa; o melhor entre esses é $e_i = 0$, com ganho $0$. Qualquer $e_i \ge x_i$ dissuade; o melhor entre esses é $e_i = x_i$, com ganho $V_A - \tfrac c2 x_i^2$, viável só se $x_i \le 1$. Logo a melhor resposta é $x_i$ se $x_i \le 1$ e $V_A \ge \tfrac c2 x_i^2$ (com a convenção de desempate do enunciado na igualdade), e $0$ caso contrário. Em forma compacta: $e_i = x_i$ se $x_i \le \bar e$, e $e_i = 0$ se $x_i > \bar e$.

Se $V_A \le 0$, então $e_i = 0$ é estritamente dominante: esforço positivo custa e a dissuasão não traz ganho. Nesse caso $\bar e = 0$ e a regra acima continua correta. Com $V_A = 0$ a convenção de desempate não se aplica, porque dissuadir exige esforço positivo e a unidade prefere estritamente não fazê-lo.

### 2.3 Proposição 1 (todos os equilíbrios de Nash em estratégias puras do jogo 1)

Fixe $(\tau, a, \nu)$ com $\tau > 0$ e $\nu \ge 1$ inteiro.

**(N) Restrição implementada.** O único candidato é $e = (0,\dots,0)$. Ele é equilíbrio se e só se $\nu\rho > \bar e(\tau)$.

**(D) Restrição retirada.** O conjunto de equilíbrios é

$$\mathcal D = \Big\{ e \in [0,\bar e(\tau)]^{\nu} : \sum_i e_i = \nu\rho \Big\},$$

não vazio se e só se $\rho \le \bar e(\tau)$.

Não há outros equilíbrios em estratégias puras.

**Prova.**

*Implementada.* Se $S < \nu\rho$ e algum $e_i > 0$, a unidade $i$ ganha $-\tfrac c2 e_i^2 < 0$; desviando para $0$ o desfecho continua "implementada" (reduzir esforço só reduz $Z$) e o ganho sobe para $0$. Logo todo equilíbrio com implementação tem $e = 0$. Em $e = 0$, o único desvio que muda o desfecho é uma unidade cobrir sozinha o limiar, $e_i = \nu\rho$. Esse desvio é viável e (fracamente) lucrativo se e só se $\nu\rho \le 1$ e $V_A \ge \tfrac c2(\nu\rho)^2$, isto é, $\nu\rho \le \bar e$. Com a convenção de desempate, $e = 0$ é equilíbrio se e só se $\nu\rho > \bar e$.

*Retirada.* (i) $S = \nu\rho$ exatamente: se $S > \nu\rho$, alguma unidade tem $e_i > 0$ (pois $\nu\rho > 0$) e pode reduzir um pouco o esforço mantendo $S \ge \nu\rho$, poupando custo. (ii) Com $S = \nu\rho$, toda unidade com $e_i > 0$ é pivotal: qualquer redução leva à implementação, e o melhor desvio para baixo é $e_i = 0$, com ganho $0$. Ela não desvia se e só se $V_A - \tfrac c2 e_i^2 \ge 0$, isto é, $e_i \le \sqrt{2V_A/c}$; além disso $e_i \le 1$. Portanto $e_i \le \bar e$. Como ao menos uma unidade tem $e_i > 0$, é necessário $V_A > 0$. (iii) Desvios para cima custam mais e não mudam o desfecho. Unidades com $e_i = 0$ já recebem $V_A$, o máximo possível. (iv) Reciprocamente, todo perfil com $\sum e_i = \nu\rho$ e $0 \le e_i \le \bar e$ satisfaz (ii) e (iii) e é equilíbrio. (v) O conjunto é não vazio se e só se $\nu\rho \le \nu\bar e$. $\blacksquare$

### 2.4 Tipos de equilíbrio dentro de $\mathcal D$ e suas condições

- **Simétrico**: $e_i = \rho$ para todo $i$. Existe se e só se $\rho \le \bar e$. É o último a desaparecer quando $\tau$ cresce e o que minimiza o custo total (custo convexo).
- **$n$ contribuintes iguais, $\nu - n$ caronas** ($1 \le n \le \nu$): $n$ unidades com $e_i = \nu\rho/n$, as demais com $0$. Existe se e só se $\nu\rho/n \le \bar e$. Por $(\ast)$ com $\lambda = \nu/n$, isso equivale a

$$\tau \le \tau^{(n)} \equiv \min\Big\{\frac{n}{\nu\kappa},\ \frac{2(Y-w_A)}{Y + c\,\kappa^2\nu^2/n^2}\Big\}.$$

  Há $\binom{\nu}{n}$ perfis desse tipo. $\tau^{(1)} = \tau_c$ e $\tau^{(\nu)} = \tau_b$: as duas fronteiras pedidas são os extremos de uma escada de $\nu$ fronteiras.
- **Assimétricos gerais**: qualquer ponto do politopo $\mathcal D$. Para $\nu \ge 2$ e $\rho < \bar e$ há um contínuo de equilíbrios (dimensão $\nu - 1$). Para $\rho = \bar e$ resta só o simétrico. O número mínimo de unidades contribuintes em qualquer equilíbrio de $\mathcal D$ é $\lceil \nu\rho/\bar e \rceil$.
- **Tipos que nunca ocorrem**: implementação com esforço positivo de alguém; retirada com folga ($Z > G$).

### 2.5 Regiões em $\tau$ (para $Y > w_A$)

Como $\nu \ge 1$, vale $\tau_c \le \tau_b < \tau_0$, com $\tau_b$ e $\tau_c$ definidos nas seções 2.6 e 2.7.

| Região | Condição | Equilíbrios puros | Desfecho |
|---|---|---|---|
| I | $0 < \tau \le \tau_c$ (isto é, $\nu\rho \le \bar e$) | só $\mathcal D$, incluindo perfis em que uma única unidade faz tudo | retirada |
| II | $\tau_c < \tau \le \tau_b$ (isto é, $\rho \le \bar e < \nu\rho$) | $\mathcal D$ (com ao menos $\lceil \nu\rho/\bar e\rceil \ge 2$ contribuintes) e $e = 0$ | os dois coexistem |
| III | $\tau > \tau_b$ (isto é, $\rho > \bar e$; inclui $V_A \le 0$) | só $e = 0$ | implementada |

Existe sempre ao menos um equilíbrio puro: se $\nu\rho \le \bar e$ então $\rho \le \bar e$ e $\mathcal D \neq \emptyset$; se $\nu\rho > \bar e$, $e = 0$ é equilíbrio. Para $\nu = 1$ a região II é vazia e o desfecho é único para todo $\tau$. Se $Y \le w_A$ (isto é, $a \ge \bar a$), todo $\tau > 0$ está na região III.

Na região II, todo equilíbrio de $\mathcal D$ domina $e = 0$ no sentido de Pareto entre as unidades (cada uma recebe $V_A - \tfrac c2 e_i^2 \ge 0$).

### 2.6 Item (b)

Existe equilíbrio com retirada se e só se $\rho \le \bar e(\tau)$. Por $(\ast)$ com $\lambda = 1$:

$$\boxed{\ \tau_b^{J1} = \min\Big\{\frac{\beta}{1-\beta},\ \frac{2(Y-w_A)}{Y + c\big(\frac{1-\beta}{\beta}\big)^2}\Big\} = \min\Big\{\frac{\beta}{1-\beta},\ \frac{2\beta^2(Y-w_A)}{\beta^2Y + c(1-\beta)^2}\Big\}\ }$$

O máximo é atingido (em $\tau = \tau_b$ o equilíbrio simétrico existe, com cada unidade indiferente ou no teto $e = 1$). O conjunto de $\tau$ com algum equilíbrio de retirada é $(0, \tau_b^{J1}]$, vazio se $Y \le w_A$.

**$\nu$ não aparece.** A condição de existência do equilíbrio mais favorável é per capita: cada unidade faz $\rho$ e compara $\tfrac c2\rho^2$ com $V_A$. Forma equivalente: $\tau_b^{J1} = \tau_0\big/\big(1 + c\kappa^2/Y\big)$ quando o teto não está ativo.

O primeiro termo do mínimo (teto de viabilidade, $\rho \le 1$) fica ativo quando $c$ é pequeno: $2\kappa(Y - w_A) \ge Y + c\kappa^2$.

### 2.7 Item (c)

Não existe equilíbrio com implementação se e só se $e = 0$ deixa de ser equilíbrio, isto é, $\nu\rho \le \bar e(\tau)$. Por $(\ast)$ com $\lambda = \nu$:

$$\boxed{\ \{\tau > 0 : \text{sem equilíbrio de implementação}\} = (0,\ \tau_c^{J1}],\qquad \tau_c^{J1} = \min\Big\{\frac{\beta}{\nu(1-\beta)},\ \frac{2(Y-w_A)}{Y + c\,\nu^2\big(\frac{1-\beta}{\beta}\big)^2}\Big\}\ }$$

vazio se $Y \le w_A$. Forma equivalente sem o teto: $\tau_c^{J1} = \tau_0\big/\big(1 + c\kappa^2\nu^2/Y\big)$.

O intervalo é fechado em $\tau_c$ por causa da convenção de desempate. Sem a convenção (Nash usual), no ponto $\tau = \tilde\tau(\nu)$ a unidade está indiferente, $e = 0$ é equilíbrio fraco e o conjunto fica $(0, \tau_c)$. Se o termo ativo for o teto $\beta/(\nu(1-\beta))$ com $V_A > c/2$ estrito, o intervalo é fechado com ou sem convenção.

### 2.8 Razão entre as fronteiras

Quando nenhum teto está ativo:

$$\frac{\tau_b^{J1}}{\tau_c^{J1}} = \frac{Y + c\,\nu^2\kappa^2}{Y + c\,\kappa^2} = \frac{\beta^2Y + c\,\nu^2(1-\beta)^2}{\beta^2Y + c(1-\beta)^2}\ \ge 1,$$

com igualdade se e só se $\nu = 1$. Quando $c\kappa^2 \gg Y$ a razão é aproximadamente $\nu^2$: uma unidade sozinha precisa de $\nu$ vezes o esforço per capita e, com custo quadrático, de $\nu^2$ vezes o custo per capita. Se os dois tetos estiverem ativos a razão é $\nu$.

### 2.9 $\nu$ não inteiro

Tome $\lfloor\nu\rfloor$ unidades de massa $m$ e uma unidade residual de massa $L_A - \lfloor\nu\rfloor m < m$. Com massas $m_i$ quaisquer ($\sum m_i = L_A$), a dissuasão exige $\sum_i m_i e_i \ge L_A\rho$ e o ganho por unidade de massa de cada unidade é o mesmo de antes. Repetindo a prova da Proposição 1:

- Equilíbrios de retirada: $\sum m_ie_i = L_A\rho$, $e_i \le \bar e$. Existem se e só se $\rho \le \bar e$. **A fronteira (b) não depende da partição.**
- $e = 0$ deixa de ser equilíbrio se e só se a maior unidade consegue e aceita dissuadir sozinha: $L_A\rho/m_{\max} \le \bar e$. **A fronteira (c) depende só de $L_A/m_{\max}$.**

Com $m_{\max} = m$ (vale sempre que $L_A \ge m$), as fórmulas das seções 2.6 e 2.7 valem exatamente com $\nu = L_A/m$ real, sem arredondar. Se $L_A < m$ há uma única unidade e o $\nu$ efetivo é 1; aplicar a fórmula de (c) com $\nu < 1$ daria $\tau_c > \tau_b$, o que é errado. O $\nu$ correto é $\max\{1, L_A/m\}$. No exemplo numérico, $L_A = m$ só ocorreria em $a = 2{,}4/2{,}55 \approx 0{,}941 > \bar a$, fora da região relevante.

Arredondar $\nu$ para um inteiro (o que equivale a mudar $m$) altera (c) de forma descontínua e não altera (b).

---

## 3. Item (d): variação com $a$ para $m$ fixo

### 3.1 Fronteira (b)

Substituindo $Y - w_A$ (seção 1.2) e $Y + c\kappa^2 = [1 + c\kappa^2(1-a\alpha)]/(1-a\alpha)$:

$$\tau_b^{J1}(a) = \frac{2a\,[(\alpha-\beta) - \alpha(1-\beta)a]}{(1-a)\,[1 + c\kappa^2(1-a\alpha)]}\qquad\text{(teto inativo)}.$$

Não depende de $m$. Vale $0$ em $a \to 0$ e em $a = \bar a$, e é positiva entre os dois. Escrevendo $A = \alpha-\beta$, $B = \alpha(1-\beta)$, $C = 1 + c\kappa^2$, $E = c\kappa^2\alpha$, numerador $N = a(A - Ba)$ e denominador $D = (1-a)(C - Ea)$:

$$N'D - ND' = AC - 2BC\,a + [B(C+E) - AE]\,a^2 .$$

(Conta: $(A - 2Ba)(C - (C+E)a + Ea^2) - (Aa - Ba^2)(-(C+E) + 2Ea)$; os termos em $a^3$ e os termos $\pm A(C+E)a$ se cancelam.) Esse polinômio vale $AC > 0$ em $a = 0$ e, em $a = \bar a = A/B$, vale $(A/B^2)(B-A)(AE - CB) < 0$, porque $B - A = \beta(1-\alpha) > 0$ e $AE - CB = -\alpha[c\kappa^2(1-\alpha) + (1-\beta)] < 0$. Um polinômio de grau 2 que troca de sinal uma vez em $(0,\bar a)$ tem exatamente uma raiz ali. Logo $\tau_b^{J1}(a)$ tem um único pico, em

$$a_b^\ast = \frac{BC - \sqrt{C\,(B-A)\,(BC - AE)}}{B(C+E) - AE}.$$

**Leitura.** Como $\rho$ não depende de $a$ (seção 1.1), a automação afeta $\tau_b$ só por meio de $V_A$, isto é, de $Y - w_A$ e de $Y$. A queda de $\tau_b$ depois do pico acompanha a queda de $Y - w_A$: o salário de $A$ alcança a renda média e o trabalhador de $A$ deixa de ganhar com a redistribuição. A fração da oposição máxima necessária para dissuadir é a mesma em todo $a$.

### 3.2 Fronteira (c)

Com $\nu(a) = L_A(a)/m = \alpha(1-a)/[m(1-a\alpha)]$, decrescente em $a$ (pois $L_A'(a) = -\alpha(1-\alpha)/(1-a\alpha)^2 < 0$):

$$\tau_c^{J1}(a) = \frac{2a\,[(\alpha-\beta) - \alpha(1-\beta)a]\,(1-a\alpha)}{(1-a)\,\big[(1-a\alpha) + c\kappa^2\alpha^2(1-a)^2/m^2\big]}\qquad\text{(teto inativo)}.$$

Também vale $0$ em $a \to 0$ e em $a = \bar a$.

### 3.3 Razão

$$R(a) \equiv \frac{\tau_b^{J1}}{\tau_c^{J1}} = \frac{Y + k\nu^2}{Y + k} = \frac{(1-a\alpha) + c\kappa^2\alpha^2(1-a)^2/m^2}{(1-a\alpha)\,[1 + c\kappa^2(1-a\alpha)]},\qquad k \equiv c\kappa^2 .$$

$$R'(a) = \frac{k\,Y'(1-\nu^2) + 2k\,\nu\nu'\,(Y+k)}{(Y+k)^2} < 0\quad\text{para }\nu \ge 1,$$

pois $Y' > 0$, $\nu' < 0$. A razão cai com $a$: a automação encolhe o grupo $A$, que com $m$ fixo passa a ter menos unidades, e o custo de uma unidade dissuadir sozinha se aproxima do custo per capita.

Consequência: $\tau_c = \tau_b/R$ e $\ln\tau_c = \ln\tau_b - \ln R$, com $-(\ln R)' > 0$. No pico de $\tau_b$ a derivada de $\tau_c$ é estritamente positiva. **O pico de $\tau_c$ fica à direita do pico de $\tau_b$**, em $(a_b^\ast, \bar a)$. Entre os dois picos a fronteira otimista cai e a pessimista sobe.

---

## 4. Item (e): valores numéricos

$\alpha = 3/4$, $\theta = 1/2 \Rightarrow \beta = 1/4$, $\kappa = 3$, $c\kappa^2 = 9$, $m = 3/20$.

Com esses parâmetros $\beta = 1 - \alpha$, o que dá $w_A = 1 + \tfrac{a/4}{1-a} = \dfrac{1 - 3a/4}{1-a} = \dfrac{1-a\alpha}{1-a}$, e

$$Y - w_A = \frac{4}{4-3a} - \frac{4-3a}{4(1-a)} = \frac{16(1-a) - (4-3a)^2}{4(1-a)(4-3a)} = \frac{a(8-9a)}{4(1-a)(4-3a)},\qquad \nu = \frac{20(1-a)}{4-3a}.$$

Fórmulas: $\tau_b = \dfrac{2(Y-w_A)}{Y+9}$, $\tau_c = \dfrac{2(Y-w_A)}{Y+9\nu^2}$. Tetos: $\beta/(1-\beta) = 1/3$ para (b) e $1/(3\nu)$ para (c).

### 4.1 Contas ponto a ponto

**$a = 0{,}3$.** $1 - a\alpha = 0{,}775 = 31/40$. $Y = 40/31 = 1{,}2903$. $L_A = 0{,}525/0{,}775 = 21/31 = 0{,}6774$. $w_A = 1 + 0{,}075/0{,}7 = 31/28 = 1{,}1071$. $\nu = (21/31)/(3/20) = 140/31 = 4{,}5161$.
$Y - w_A = (1120 - 961)/868 = 159/868 = 0{,}18318$.
$Y + 9 = 319/31 = 10{,}2903$. $\tau_b = \dfrac{318/868}{319/31} = \dfrac{318}{28\cdot 319} = \dfrac{318}{8932} = 0{,}035602$.
$\nu^2 = 19600/961 = 20{,}3954$. $Y + 9\nu^2 = (1240 + 176400)/961 = 177640/961 = 184{,}8491$. $\tau_c = \dfrac{318}{868}\cdot\dfrac{961}{177640} = \dfrac{9858}{4973920} = 0{,}0019819$.
Razão: $177640/(31\cdot 319) = 177640/9889 = 17{,}963$.

**$a = 0{,}5$.** $1 - a\alpha = 0{,}625$. $Y = 1{,}6$. $L_A = 0{,}375/0{,}625 = 0{,}6$. $w_A = 1{,}25$. $\nu = 4$.
$Y - w_A = 0{,}35$. $\tau_b = 0{,}7/10{,}6 = 0{,}066038$. $Y + 9\nu^2 = 1{,}6 + 144 = 145{,}6$. $\tau_c = 0{,}7/145{,}6 = 0{,}0048077$. Razão: $145{,}6/10{,}6 = 13{,}736$.

**$a = 0{,}7$.** $1 - a\alpha = 0{,}475 = 19/40$. $Y = 40/19 = 2{,}1053$. $L_A = 0{,}225/0{,}475 = 9/19 = 0{,}4737$. $w_A = 1 + 0{,}175/0{,}3 = 19/12 = 1{,}5833$. $\nu = 60/19 = 3{,}1579$.
$Y - w_A = (480 - 361)/228 = 119/228 = 0{,}52193$.
$Y + 9 = 211/19 = 11{,}1053$. $\tau_b = \dfrac{238/228}{211/19} = \dfrac{238}{2532} = 0{,}093997$.
$\nu^2 = 3600/361 = 9{,}9723$. $Y + 9\nu^2 = (760 + 32400)/361 = 33160/361 = 91{,}8560$. $\tau_c = \dfrac{238}{228}\cdot\dfrac{361}{33160} = \dfrac{4522}{397920} = 0{,}011364$.
Razão: $33160/(19\cdot 211) = 33160/4009 = 8{,}2714$.

**$a = 0{,}8$.** $1 - a\alpha = 0{,}4$. $Y = 2{,}5$. $L_A = 0{,}15/0{,}4 = 0{,}375$. $w_A = 2$. $\nu = 2{,}5$.
$Y - w_A = 0{,}5$. $\tau_b = 1/11{,}5 = 0{,}086957$. $Y + 9\nu^2 = 2{,}5 + 56{,}25 = 58{,}75$. $\tau_c = 1/58{,}75 = 0{,}017021$. Razão: $58{,}75/11{,}5 = 5{,}1087$.

**$a = 0{,}85$.** $1 - a\alpha = 0{,}3625 = 29/80$. $Y = 80/29 = 2{,}7586$. $L_A = 0{,}1125/0{,}3625 = 9/29 = 0{,}3103$. $w_A = 1 + 0{,}2125/0{,}15 = 29/12 = 2{,}4167$. $\nu = 60/29 = 2{,}0690$.
$Y - w_A = (960 - 841)/348 = 119/348 = 0{,}34195$.
$Y + 9 = 341/29 = 11{,}7586$. $\tau_b = \dfrac{238/348}{341/29} = \dfrac{238}{4092} = 0{,}058162$.
$\nu^2 = 3600/841 = 4{,}2806$. $Y + 9\nu^2 = (2320 + 32400)/841 = 34720/841 = 41{,}2842$. $\tau_c = \dfrac{238}{348}\cdot\dfrac{841}{34720} = \dfrac{6902}{416640} = 0{,}016566$.
Razão: $34720/(29\cdot 341) = 34720/9889 = 3{,}5110$.

**$a = 0{,}88$.** $1 - a\alpha = 0{,}34 = 17/50$. $Y = 50/17 = 2{,}9412$. $L_A = 0{,}09/0{,}34 = 9/34 = 0{,}2647$. $w_A = 1 + 0{,}22/0{,}12 = 17/6 = 2{,}8333$. $\nu = (9/34)/(3/20) = 30/17 = 1{,}7647$.
$Y - w_A = (300 - 289)/102 = 11/102 = 0{,}10784$.
$Y + 9 = 203/17 = 11{,}9412$. $\tau_b = \dfrac{22/102}{203/17} = \dfrac{22}{1218} = 0{,}018062$.
$\nu^2 = 900/289 = 3{,}1142$. $Y + 9\nu^2 = (850 + 8100)/289 = 8950/289 = 30{,}9689$. $\tau_c = \dfrac{22}{102}\cdot\dfrac{289}{8950} = \dfrac{374}{53700} = 0{,}0069646$.
Razão: $8950/(17\cdot 203) = 8950/3451 = 2{,}5935$.

### 4.2 Tabela

| $a$ | $Y$ | $L_A$ | $w_A$ | $\nu$ | $Y - w_A$ | $\tau_b^{J1}$ | $\tau_c^{J1}$ | $\tau_b/\tau_c$ | $\tau_c/\tau_b$ | $\tau_0$ |
|---|---|---|---|---|---|---|---|---|---|---|
| 0,30 | 1,2903 | 0,6774 | 1,1071 | 4,5161 | 0,18318 | 0,03560 | 0,001982 | 17,963 | 0,05567 | 0,28393 |
| 0,50 | 1,6000 | 0,6000 | 1,2500 | 4,0000 | 0,35000 | 0,06604 | 0,004808 | 13,736 | 0,07280 | 0,43750 |
| 0,70 | 2,1053 | 0,4737 | 1,5833 | 3,1579 | 0,52193 | 0,09400 | 0,01136 | 8,271 | 0,12090 | 0,49583 |
| 0,80 | 2,5000 | 0,3750 | 2,0000 | 2,5000 | 0,50000 | 0,08696 | 0,01702 | 5,109 | 0,19574 | 0,40000 |
| 0,85 | 2,7586 | 0,3103 | 2,4167 | 2,0690 | 0,34195 | 0,05816 | 0,01657 | 3,511 | 0,28482 | 0,24792 |
| 0,88 | 2,9412 | 0,2647 | 2,8333 | 1,7647 | 0,10784 | 0,01806 | 0,006965 | 2,593 | 0,38559 | 0,07333 |

**Tetos de viabilidade.** Em todos os pontos estão inativos: $\tau_b \le 0{,}094 < 1/3$ e $\tau_c \le 0{,}017 < 1/(3\nu)$ (o menor teto é $1/(3\cdot 4{,}516) = 0{,}0738$). Com $c = 1$, o maior valor que $V_A$ atinge na grade é $\max_\tau V_A = (Y-w_A)^2/(2Y) \approx 0{,}065$ (em $a = 0{,}7$), muito abaixo de $c/2 = 0{,}5$; logo $\bar e = \sqrt{2V_A/c} \le 0{,}36 < 1$ em todos os pontos.

**Esforços na fronteira.** Em $\tau_b$, cada unidade faz $\rho = 3\tau_b$: 0,107; 0,198; 0,282; 0,261; 0,174; 0,054. Em $\tau_c$, a unidade que desvia sozinha faz $\nu\rho = 3\nu\tau_c$: 0,027; 0,058; 0,108; 0,128; 0,103; 0,037.

**Conferência direta em $a = 0{,}5$.** Em $\tau_b = 0{,}0660377$: $\rho = 0{,}198113$, $\tfrac12\rho^2 = 0{,}0196244$; $V_A = 0{,}35\tau - 0{,}8\tau^2 = 0{,}0231132 - 0{,}0034888 = 0{,}0196244$. Igualdade confirmada. Em $\tau_c = 0{,}00480769$: $\nu\rho = 0{,}0576923$, $\tfrac12(\nu\rho)^2 = 0{,}0016642$; $V_A = 0{,}00168269 - 0{,}00001849 = 0{,}0016642$. Igualdade confirmada.

### 4.3 Onde cada fronteira atinge o máximo

**Fronteira (b).** $\tau_b(a) = \dfrac{a(8-9a)}{2(1-a)(40-27a)}$ (conferência em $a = 0{,}5$: $1{,}75/26{,}5 = 0{,}066038$). A condição de primeira ordem da seção 3.1, com $A = 0{,}5$, $B = 0{,}5625$, $C = 10$, $E = 6{,}75$, é $5 - 11{,}25a + 6{,}046875a^2 = 0$, ou, multiplicando por 64,

$$387a^2 - 720a + 320 = 0 \ \Rightarrow\ a = \frac{720 - \sqrt{518400 - 495360}}{774} = \frac{720 - 48\sqrt{10}}{774} = \frac{120 - 8\sqrt{10}}{129} = \frac{120 - 25{,}2982}{129} = 0{,}73412 .$$

(A outra raiz, $1{,}126$, está fora do intervalo.) Valor no pico: numerador $a(8-9a) = 0{,}734122\times 1{,}392902 = 1{,}022560$; denominador $2(1-a)(40-27a) = 2\times 0{,}265878\times 20{,}178706 = 10{,}730148$; $\tau_b^{\max} = 0{,}09530$.

**Fronteira (c).** Com $x = 1 - a$:

$$\tau_c = \frac{a(8-9a)(4-3a)}{8(1-a)\,[(4-3a) + 900(1-a)^2]} = \frac{1}{8}\cdot\frac{(1-x)(9x-1)(1+3x)}{x\,(1+3x+900x^2)} \equiv \frac{g(x)}{8}$$

(conferência em $a = 0{,}5$: $4{,}375/910 = 0{,}0048077$; em $a = 0{,}8$: $1{,}024/60{,}16 = 0{,}017021$). A condição de primeira ordem é um polinômio de grau alto sem raiz simples; localizei o pico por avaliação direta e pela derivada logarítmica.

| $a$ | $g$ | $\tau_c$ |
|---|---|---|
| 0,80 | 0,136170 | 0,017021 |
| 0,81 | 0,139523 | 0,017440 |
| 0,82 | 0,141682 | 0,017710 |
| 0,825 | 0,142117 | 0,017765 |
| 0,8265 | 0,142142 | 0,017768 |
| 0,828 | 0,142113 | 0,017764 |
| 0,83 | 0,141982 | 0,017748 |
| 0,84 | 0,139429 | 0,017429 |
| 0,85 | 0,132527 | 0,016566 |

Derivada logarítmica $\dfrac{d\ln g}{dx} = -\dfrac{1}{1-x} + \dfrac{9}{9x-1} + \dfrac{3}{1+3x} - \dfrac1x - \dfrac{3+1800x}{1+3x+900x^2}$:

- em $x = 0{,}1735$: $-1{,}209921 + 16{,}028495 + 1{,}973033 - 5{,}763689 - 11{,}019650 = +0{,}00827$;
- em $x = 0{,}1740$: $-1{,}210654 + 15{,}901060 + 1{,}971091 - 5{,}747126 - 10{,}990462 = -0{,}07609$.

Interpolação linear: $x^\ast \approx 0{,}1735 + 0{,}0005\times 0{,}00827/0{,}08436 = 0{,}17355$. Logo $a_c^\ast \approx 0{,}8264$ e $\tau_c^{\max} \approx 0{,}01777$.

**Resumo**: pico de $\tau_b$ em $a \approx 0{,}734$ (valor $0{,}0953$); pico de $\tau_c$ em $a \approx 0{,}826$ (valor $0{,}0178$). Entre $0{,}734$ e $0{,}826$ a fronteira (b) cai e a (c) sobe. A razão $R(a)$ cai de $22{,}6$ em $a \to 0$ (conta: $(1+225)/10$) para $7/3 \approx 2{,}33$ em $a = 8/9$ (conta: $\nu = 5/3$, $Y = 3$, $(3+25)/12$).

---

## 5. Jogo 2: paralisação com tarefas complementares

### 5.1 Condição de dissuasão

$$G \le Z \iff \tau(1-\beta)\Sigma \le \beta\Sigma\cdot\min\{1, S\} \iff \rho \le \min\{1, S\},\qquad S = \sum_k e_k .$$

A restrição é retirada se e só se $\rho \le 1$ e $S \ge \rho$. No jogo 1 o limiar sobre a soma dos esforços era $\nu\rho$; aqui é $\rho$, qualquer que seja $K$. Uma equipe sozinha com $e_k = \rho$ dissuade.

O ganho por unidade de massa da equipe $k$ é $V_A\cdot\mathbf 1\{\rho \le \min\{1,S\}\} - \tfrac c2 e_k^2$; a massa $L_A/K$ multiplica tudo e não altera incentivos.

### 5.2 Proposição 2 (todos os equilíbrios de Nash em estratégias puras do jogo 2)

**(N) Implementada.** O único candidato é $e = 0$. É equilíbrio se e só se $\rho > \bar e(\tau)$.

**(D) Retirada.** O conjunto de equilíbrios é $\mathcal D_2 = \{e \in [0,\bar e]^K : \sum_k e_k = \rho\}$, não vazio se e só se $\rho \le 1$ e $\rho \le K\bar e$, o que equivale a $\rho \le 1$ e $\tfrac c2(\rho/K)^2 \le V_A$.

**Prova.** Mesma estrutura da Proposição 1. Implementada: esforço positivo é desperdício, então $e = 0$; o único desvio relevante é uma equipe fazer $e_k = \rho$, viável se $\rho \le 1$ e aceitável se $\tfrac c2\rho^2 \le V_A$, isto é, $\rho \le \bar e$. Retirada: se $S > \rho$ alguma equipe com $e_k > 0$ reduz o esforço sem mudar o desfecho (vale também quando $S > 1$, por causa do $\min$), logo $S = \rho$; cada equipe com $e_k > 0$ é pivotal e fica se e só se $e_k \le \sqrt{2V_A/c}$; $e_k \le 1$ por definição. O máximo de $\sum e_k$ sujeito a $e_k \le \bar e$ é $K\bar e$. Como $\rho \le 1 \le K$, a parte "$\rho \le K\cdot 1$" é redundante e resta $\rho \le K\sqrt{2V_A/c}$. $\blacksquare$

Tipos dentro de $\mathcal D_2$: simétrico ($e_k = \rho/K$); uma equipe faz tudo ($e_k = \rho$, as outras $0$; existe se e só se $\rho \le \bar e$, exatamente a região em que $e = 0$ deixa de ser equilíbrio); $n$ equipes iguais ($e_k = \rho/n$; existe se e só se $\rho/n \le \bar e$); assimétricos gerais (contínuo). Número mínimo de equipes contribuintes: $\lceil\rho/\bar e\rceil$.

### 5.3 Itens (b) e (c)

$$\boxed{\ \tau_b^{J2} = \min\Big\{\frac{\beta}{1-\beta},\ \frac{2(Y-w_A)}{Y + \frac{c}{K^2}\big(\frac{1-\beta}{\beta}\big)^2}\Big\}\ }$$

$$\boxed{\ \{\tau>0: \text{sem equilíbrio de implementação}\} = (0, \tau_c^{J2}],\quad \tau_c^{J2} = \min\Big\{\frac{\beta}{1-\beta},\ \frac{2(Y-w_A)}{Y + c\big(\frac{1-\beta}{\beta}\big)^2}\Big\} = \tau_b^{J1}\ }$$

Regiões (para $Y > w_A$): só retirada em $0 < \tau \le \tau_c^{J2}$; coexistência em $\tau_c^{J2} < \tau \le \tau_b^{J2}$; só implementação em $\tau > \tau_b^{J2}$. A observação sobre fechamento do intervalo em (c) é a mesma da seção 2.7.

### 5.4 Comparação com o jogo 1

$$\tau_c^{J1}\ \le\ \tau_b^{J1}\ =\ \tau_c^{J2}\ \le\ \tau_b^{J2}.$$

- A fronteira pessimista do jogo 2 coincide com a otimista do jogo 1. Todo $\tau$ em que o jogo 1 tem algum equilíbrio de retirada é um $\tau$ em que o jogo 2 só tem equilíbrios (puros) de retirada.
- Multiplicadores do termo de custo $c\kappa^2$ no denominador, na ordem acima: $\nu^2$, $1$, $1$, $1/K^2$.
- $\tau_c^{J2}$ não depende de $K$; $\tau_b^{J2}$ cresce com $K$ e tende a $\min\{\beta/(1-\beta),\ \tau_0\}$ quando $K \to \infty$.
- Razão interna do jogo 2 (tetos inativos): $\tau_b^{J2}/\tau_c^{J2} = (Y + c\kappa^2)/(Y + c\kappa^2/K^2)$, limitada por $1 + c\kappa^2/Y$.
- **Equivalência**: o jogo 2 com $K$ equipes é o jogo 1 com $\nu = K$ unidades e parâmetro de custo $c/K^2$, a menos do teto de esforço (no jogo 2 o teto é $\rho \le 1$ nas duas fronteiras; no jogo 1 é $\rho \le 1$ em (b) e $\nu\rho \le 1$ em (c)). A complementaridade entra só como divisão do esforço exigido por $K$.
- Custo total de dissuadir no equilíbrio simétrico: $L_A\tfrac c2\rho^2$ no jogo 1 e $L_A\tfrac c2\rho^2/K^2$ no jogo 2.
- Com $K = 1 = \nu$ os dois jogos coincidem.

### 5.5 Números do jogo 2 (complementares ao que foi pedido)

$\tau_b^{J2} = \min\{1/3,\ 2(Y-w_A)/(Y + 9/K^2)\}$.

| $a$ | $\tau_c^{J2}$ (qualquer $K$) | $\tau_b^{J2}$, $K=2$ | $\tau_b^{J2}$, $K=4$ | $K\to\infty$ |
|---|---|---|---|---|
| 0,30 | 0,03560 | 0,10348 | 0,19773 | 0,28393 |
| 0,50 | 0,06604 | 0,18182 | 0,32370 | 0,33333 (teto) |
| 0,70 | 0,09400 | 0,23968 | 0,33333 (teto) | 0,33333 (teto) |
| 0,80 | 0,08696 | 0,21053 | 0,32653 | 0,33333 (teto) |
| 0,85 | 0,05816 | 0,13655 | 0,20593 | 0,24792 |
| 0,88 | 0,01806 | 0,04155 | 0,06156 | 0,07333 |

Contas ($K = 2$, denominador $Y + 2{,}25$): $0{,}36636/3{,}54032$; $0{,}7/3{,}85$; $1{,}04386/4{,}35526$; $1/4{,}75$; $0{,}68391/5{,}00862$; $0{,}21569/5{,}19118$. ($K = 4$, denominador $Y + 0{,}5625$): $0{,}36636/1{,}85282$; $0{,}7/2{,}1625$; $1{,}04386/2{,}66776 = 0{,}39129 > 1/3$, teto ativo; $1/3{,}0625$; $0{,}68391/3{,}32112$; $0{,}21569/3{,}50368$. No ponto com teto ativo ($a = 0{,}7$, $K = 4$, $\tau = 1/3$): $\rho = 1$, cada equipe faz $1/4$, custo $1/32 = 0{,}03125$, e $V_A(1/3) = 0{,}17398 - 0{,}11696 = 0{,}05702 \ge 0{,}03125$. Confere.

No jogo 2 o teto de viabilidade $\tau \le \beta/(1-\beta)$ fica ativo para $K \ge 4$ em valores intermediários de $a$, ao contrário do jogo 1.

---

## 6. Objeções, hipóteses frágeis e ambiguidades

### 6.1 Sobre os resultados pedidos

**O1. A fronteira (b) do jogo 1 não depende de $\nu$.** O enunciado pede "forma fechada em $Y$, $w_A$, $c$, $\beta$, $\nu$". O $\nu$ só aparece em (c). Em (b) a condição é per capita e vale para qualquer partição do grupo, inclusive com unidades de massas diferentes (seção 2.9). No item (d), $\tau_b$ varia com $a$ só por $Y$ e $w_A$, e $m$ é irrelevante para ela.

**O2. $\rho = \tau(1-\beta)/\beta$ não depende de $a$.** $G$ e a oposição máxima são ambos proporcionais a $\Sigma$. A automação não altera a fração do esforço máximo necessária para dissuadir. Toda a dependência de $\tau_b$ em relação a $a$ passa por $V_A$. A queda de $\tau_b$ para $a > 0{,}734$ acompanha a perda de interesse do trabalhador de $A$ na redistribuição ($w_A$ alcança $Y$ em $a = 8/9$). Para $a \ge \bar a = (\alpha-\beta)/(\alpha(1-\beta))$, $V_A \le 0$ a qualquer $\tau$: esforço zero é estritamente dominante e o trabalhador de $A$ prefere a restrição. A grade do item (e) termina em $0{,}88$, logo abaixo de $8/9 \approx 0{,}8889$; o último ponto está perto do zero de $V_A$ e é muito sensível ($\tau_b$ cai de $0{,}058$ para $0{,}018$ entre $0{,}85$ e $0{,}88$).

**O3. O item (c) vale só em estratégias puras.** Na região $\tau \le \tau_c$ (com $\nu \ge 2$ e desigualdade estrita) existe um equilíbrio misto simétrico do tipo dilema do voluntário: cada unidade joga $e = \nu\rho$ com probabilidade $p$ e $e = 0$ com probabilidade $1-p$, com $(1-p)^{\nu-1} = q \equiv \tfrac c2(\nu\rho)^2/V_A \in (0,1)$. Conferência: jogar $\nu\rho$ rende $V_A - \tfrac c2(\nu\rho)^2$; jogar $0$ rende $V_A[1 - (1-p)^{\nu-1}]$; a igualdade dá a condição acima; esforços intermediários só acrescentam custo, porque a soma dos demais é $0$ ou já basta. Nesse equilíbrio a restrição é implementada com probabilidade $(1-p)^\nu = q^{\nu/(\nu-1)} > 0$. Exemplo: $a = 0{,}5$, $\tau = 0{,}004 < \tau_c = 0{,}0048$: $\nu\rho = 0{,}048$, $\tfrac12(0{,}048)^2 = 0{,}001152$, $V_A = 0{,}0014 - 0{,}0000128 = 0{,}0013872$, $q = 0{,}8304$, probabilidade de implementação $q^{4/3} \approx 0{,}78$. "Não existe equilíbrio com implementação" abaixo de $\tau_c$ é uma afirmação sobre equilíbrios puros. O mesmo vale para o jogo 2 abaixo de $\tau_c^{J2}$.

**O4. Fio de navalha estrutural em todo equilíbrio de retirada.** Em todo equilíbrio de $\mathcal D$ vale $Z = G$ exatamente: o proprietário está indiferente e toda unidade contribuinte é pivotal. Duas consequências. (i) A regra de desempate do proprietário (retira se $G = Z$) é necessária para a existência: se ele implementasse na igualdade, as unidades precisariam de $Z > G$ estrito, o ínfimo não seria atingido, e não existiria equilíbrio puro com retirada para nenhum $\tau$ (e no interior da região I não existiria equilíbrio puro algum, porque $e = 0$ também admite desvio lucrativo). (ii) Qualquer ruído em $G$ ou em $Z$ (incerteza sobre $\Pi$, sobre o esforço dos demais, sobre a regra do proprietário) desfaz a pivotalidade exata e, com ela, o contínuo de equilíbrios e as duas fronteiras na forma em que estão.

**O5. Multiplicidade e seleção.** As fronteiras (b) e (c) correspondem à seleção mais otimista e à mais pessimista. No exemplo, a região de coexistência $(\tau_c, \tau_b]$ é larga: $\tau_b/\tau_c$ vai de $18{,}0$ a $2{,}6$. Qualquer estática comparativa em $a$ depende de qual seleção se adota, e as duas fronteiras se movem em sentidos opostos entre $a \approx 0{,}734$ e $a \approx 0{,}826$. Dentro de $\mathcal D$ há ainda um contínuo de perfis que diferem em quem paga. O equilíbrio de retirada domina no sentido de Pareto entre as unidades; o enunciado não diz qual critério de seleção vale.

**O6. Convenção de desempate das unidades.** Afeta só pontos de fronteira (medida nula): decide se o conjunto de (c) é $(0,\tau_c]$ ou $(0,\tau_c)$. A fronteira (b) é atingida com ou sem a convenção. Com $V_A = 0$ a convenção não se aplica (seção 2.2).

**O7. Tetos de viabilidade.** As formas fechadas completas são mínimos entre o teto técnico ($\rho \le 1$ ou $\nu\rho \le 1$) e o limite de disposição a pagar. No jogo 1 numérico os tetos nunca estão ativos. No jogo 2 ficam ativos para $K \ge 4$. Uma forma fechada sem o mínimo está errada para $c$ pequeno ou $K$ grande.

### 6.2 Sobre o enunciado

**O8. $\nu$ não é inteiro em cinco dos seis pontos da grade** ($4{,}52$; $4$; $3{,}16$; $2{,}5$; $2{,}07$; $1{,}76$). Com $\lfloor\nu\rfloor$ unidades de massa $m$ e uma residual, as fórmulas valem exatamente com $\nu$ real, porque (b) não depende da partição e (c) depende só da maior unidade (seção 2.9). Para $L_A < m$ o $\nu$ correto é 1. O enunciado deveria dizer qual é a partição quando $L_A/m$ não é inteiro.

**O9. O efeito de $a$ sobre (c) depende de $m$ fixo em massa absoluta.** A subida de $\tau_c$ até $a \approx 0{,}826$ e a queda da razão $\tau_b/\tau_c$ vêm de $\nu(a) = L_A(a)/m$ decrescente: o grupo encolhe e, com unidades de tamanho fixo, fica com menos unidades. Se o número de unidades fosse fixo (massa das unidades proporcional a $L_A$), $\tau_c$ acompanharia $\tau_b$ com razão dependente de $a$ apenas via $Y$. A "concentração" é hipótese sobre organização, sem microfundamento no enunciado.

**O10. Custo afundado e dano condicional.** O custo do esforço é pago "qualquer que seja o desfecho", mas $Z$ só entra na decisão do proprietário como custo de implementar. Isso exige ler $e_i$ como mobilização ou preparação, com o dano realizado só se a restrição for implementada. No jogo 2, $e_k$ é descrito como "a fração do período em que a equipe fica parada", o que sugere paralisação efetiva; nesse caso o dano já ocorreu e não deveria afetar a decisão do proprietário. Se, ao contrário, a paralisação for uma ameaça a executar depois da implementação, o custo não seria pago quando a restrição é retirada e surgiria um problema de credibilidade (executar a ameaça depois do fato custa e não reverte nada, nos termos do enunciado). A hipótese de custo pago em qualquer desfecho é o que cria o dilema; o enunciado deveria fixar a interpretação.

**O11. Perda do proprietário igual a $\beta\Sigma$.** Tomei como dado. Registro a sensibilidade: todo o peso do custo nas fronteiras vem de $\kappa^2 = ((1-\beta)/\beta)^2 = 9$, que é a razão entre o ganho $G$ por unidade de $\tau$ e a oposição máxima. No jogo 2 o texto diz que "a produção para"; se parar a produção o período todo custasse ao proprietário o lucro inteiro $\Pi = (1-\beta)\Sigma$, ter-se-ia $\rho = \tau$, $\kappa = 1$ e, por exemplo em $a = 0{,}5$, $\tau_b^{J1} = 0{,}7/2{,}6 = 0{,}269$ em vez de $0{,}066$.

**O12. Jogo 2: a tecnologia de paralisação já supõe coordenação.** A fração parada $\min\{1, \sum e_k\}$ exige que as equipes parem em momentos que não se sobrepõem. Essa coordenação de calendário é suposta sem custo, enquanto a coordenação de esforço é o objeto do jogo. Com sobreposição total (todas param no início), a fração parada seria $\max_k e_k$, só haveria equilíbrios de retirada com uma única equipe fazendo $\rho$, e as duas fronteiras do jogo 2 colapsariam em $\tau_b^{J1}$. Com horários independentes a fração esperada seria $1 - \prod_k(1-e_k)$, entre os dois casos. A vantagem de $K$ na fronteira (b) do jogo 2 depende inteiramente da não sobreposição.

**O13. Jogo 2: alavancagem independente da massa e limite em $K$.** Uma equipe de massa $L_A/K$ para toda a produção, por menor que seja. O custo total da dissuasão simétrica cai com $1/K^2$ e vai a zero quando $K \to \infty$; $\tau_b^{J2}$ tende a $\min\{\beta/(1-\beta), \tau_0\}$, a alíquota em que $V_A$ se anula. A comparação entre os jogos é uma mudança de escala do custo ($c \to c/K^2$, seção 5.4): o resultado "complementaridade facilita a dissuasão" está embutido na definição de $Z$. Além disso as equipes que não estão paradas, mas cuja produção está interrompida, não arcam com custo algum.

**O14. Unidades e equipes como jogadores unitários.** Benefício e custo são ambos proporcionais à massa da unidade, de modo que não há carona dentro da unidade. Todo o problema de ação coletiva está entre unidades, e $m$ (ou $K$) é um parâmetro livre que mede organização. Os trabalhadores de serviços têm interesse maior nas eleições ($V_S = T - \tau > V_A$, positivo para $\tau < 2a\alpha$) e capacidade nula por hipótese: interesse e capacidade ficam em grupos diferentes.

**O15. Magnitudes e parâmetro $c$.** $c$ não tem escala natural e as fronteiras são aproximadamente proporcionais a $1/c$ quando $c\kappa^2 \gg Y$. Com $c = 1$: $\tau_b \le 0{,}0953$ e $\tau_c \le 0{,}0178$. Para referência, a alíquota que maximiza $V_A$ é $\tau_0/2 = 1 - w_A/Y$ (0,142; 0,219; 0,248; 0,200; 0,124; 0,037 na grade), e $\tau_b \ge \tau_0/2$ exige $c\kappa^2 \le Y$, o que nunca ocorre no exemplo ($9$ contra $Y < 3$). A alíquota preferida de um trabalhador de serviços é $1 - 1/Y = a\alpha$ (de $0{,}225$ a $0{,}66$), acima até do teto técnico $1/3$ a partir de $a = 4/9$. O enunciado trata $\tau$ como dado; se $\tau$ for escolhido por algum desses grupos em outra parte do modelo, no exemplo numérico a dissuasão no jogo 1 falha mesmo na seleção mais otimista. Isso fica fora do que o enunciado pede e deve ser conferido contra o restante do modelo.

**O16. O exemplo numérico tem $\beta = 1 - \alpha$.** Com $\alpha = 0{,}75$ e $\theta = 0{,}5$, $\beta = 0{,}25 = 1 - \alpha$, o que simplifica $w_A$ para $(1-a\alpha)/(1-a) = 1/[Y(1-a)]$. Não encontrei resultado qualitativo que dependa disso (as provas das seções 2 e 3 são gerais), mas convém repetir a tabela com $\beta \ne 1 - \alpha$.

**O17. Expoente do custo.** O fator $\nu^2$ em (c) e $1/K^2$ em (b) do jogo 2 vêm do custo quadrático. Com custo $e^\gamma$ os fatores seriam $\nu^\gamma$ e $K^{-\gamma}$, e as fronteiras deixariam de ter a forma racional simples (a desigualdade da seção 1.3 deixa de ser linear em $\tau$).

**O18. Domínio de $\tau$ e horizonte.** O enunciado não restringe $\tau \le 1$; não afeta os resultados porque $\beta/(1-\beta) \le 1$. $V_A$ mede o ganho fiscal de um período; se a restrição das eleições for duradoura, o interesse relevante seria um valor presente, o que multiplicaria $V_A$ e deslocaria as fronteiras.

---

## 7. Lista de conferência rápida

- $d_A = w_A - 1 = \beta a/(1-a)$; $\rho = \tau(1-\beta)/\beta$, independente de $a$.
- Dissuasão: jogo 1, $\sum e_i \ge \nu\rho$; jogo 2, $\sum e_k \ge \rho$ e $\rho \le 1$.
- Jogo 1: $e = 0$ é equilíbrio sse $\nu\rho > \bar e$; equilíbrios de retirada sse $\rho \le \bar e$, conjunto $\{e \in [0,\bar e]^\nu: \sum e_i = \nu\rho\}$.
- Jogo 2: $e = 0$ é equilíbrio sse $\rho > \bar e$; equilíbrios de retirada sse $\rho \le \min\{1, K\bar e\}$, conjunto $\{e \in [0,\bar e]^K: \sum e_k = \rho\}$.
- $\tau_c^{J1} = \min\{1/(\nu\kappa),\ 2(Y-w_A)/(Y + c\kappa^2\nu^2)\}$; $\tau_b^{J1} = \tau_c^{J2} = \min\{1/\kappa,\ 2(Y-w_A)/(Y + c\kappa^2)\}$; $\tau_b^{J2} = \min\{1/\kappa,\ 2(Y-w_A)/(Y + c\kappa^2/K^2)\}$.
- Exemplo: picos em $a \approx 0{,}734$ (b) e $a \approx 0{,}826$ (c); $V_A$ se anula em $a = 8/9$.
