# Verificação analítica independente: custo de substituição por IA, grupo unido e grupo dividido em equipes

**Data**: 2026-12-12
**Enunciado conferido**: `quality_reports/2026-12-12_substituicao-divisao-prompt-derivacao.md`
**Condições da conferência**: li apenas o enunciado. Nenhum outro arquivo do repositório foi aberto. Nenhum código foi rodado. Todas as contas foram feitas à mão, com frações exatas sempre que possível e pelo menos 4 algarismos significativos nos decimais.

---

## 0. Síntese

1. **Barganha (1a)**. Limiar $a^* = 1 - 1/\chi$. Para $a \le a^*$ o proprietário para a produção no desacordo e $D = \Pi = \Sigma/2$. Para $a > a^*$ ele substitui, $w_A = (1+\chi)/2$ fica constante e $D = (\chi-1)L_A/2 < \Pi$. Forma compacta: $D = \tfrac{\alpha Y}{2}\min\{a,\ (\chi-1)(1-a)\}$, $\Pi = \Sigma - D$, $w_A = 1 + D/L_A$.
2. **Oposição máxima (1b)**. $D(a)$ sobe até $a^*$ e cai depois, com quina em $a^*$ e $D(a^*) = \alpha(\chi-1)/\big(2[\chi - \alpha(\chi-1)]\big)$.
3. **Alíquota máxima (1c)**. $\bar\tau = \min\{D/\Pi,\ 2(Y-w_A)/(Y + c(\Pi/D)^2)\}$. Com os números do enunciado, $\bar\tau(a)$ tem dois picos (0,0800 em $a = 4/9$ e cerca de 0,1085 em $a \approx 0{,}69$) e um vale em $a^*$ (0,0484). Vai a zero como $(1-a)^2$ quando $a \to 1$.
4. **Condição (1d)**. $w_A < Y$ para todo $a$ se e só se $\chi < \alpha/(1-\alpha)$.
5. **Equipes (2c–2d)**. A fronteira superior do jogo das equipes coincide com $\bar\tau(a)$ da parte 1. A fronteira inferior é $\underline\tau(a) = \min\{1/\kappa,\ 2(Y-w_A)/(Y+c\kappa^2)\}$ com $\kappa = \max\{1, \Pi/\delta\}$, igual a $\bar\tau$ para $a \le a_1 = 2(\chi-1)/(K+2\chi-1)$ e menor depois. Entre as duas há equilíbrios com os dois desfechos.
6. **Mistas (2f)**. A fronteira superior resiste a estratégias mistas. A inferior deixa de ser garantia: abaixo dela existe equilíbrio misto simétrico com probabilidade positiva de implementação, e para $a \le a_{K-1}$ todo equilíbrio simétrico tem essa propriedade.
7. **Objeção principal**. O custo da paralisação política, $(c/2)e^2$, deixa de fora o prêmio salarial que o trabalhador parado perde segundo o próprio enunciado. Esse prêmio, somado sobre o grupo, é exatamente $D\,e = Z$. Com ele no custo, a dissuasão nunca compensa, para nenhum $a$ (seção 5, objeção 1).

---

## 1. Notação e identidades de partida

Dados: $Y = 1/(1-a\alpha)$; produção de $A$ igual a $\alpha Y$; $L_A = (1-a)\alpha Y$; $\Sigma = a\alpha Y$.

Duas identidades usadas adiante:

- $\Sigma/L_A = a/(1-a)$.
- Contabilidade da renda: salários de serviços $(1-L_A)$, salários de $A$ $w_A L_A$, lucro $\alpha Y - w_A L_A$. A soma é $1 - L_A + \alpha Y = 1 + a\alpha Y = Y$, o que confere com $Y(1-a\alpha) = 1$. A renda média é $Y$ (massa 1 de trabalhadores, proprietário de medida zero).

Símbolos que introduzo:

| Símbolo | Definição |
|---|---|
| $a^*$ | $1 - 1/\chi$, limiar entre regimes |
| $d$ | lucro do proprietário no desacordo |
| $s(a)$ | $d/\Sigma$, fração do excedente preservada no desacordo |
| $\rho$ | $\Pi/D \ge 1$ |
| $\delta$ | $(\chi - w_A)L_A/K$, perda de fluxo por equipe substituída |
| $q$ | $\Pi/\delta$ |
| $\kappa$ | $\max\{1, q\}$ |
| $\bar n$ | $\min\{\lceil q\rceil, K\}$ |
| $V$ | $V_A(\tau)$ |
| $\bar e$ | $\min\{1, \sqrt{2V/c}\}$, maior paralisação que um jogador aceita para ser decisivo |

Chamo de **regime de parada** o intervalo $a \le a^*$ e de **regime de substituição** o intervalo $a > a^*$.

---

## 2. Parte 1: grupo unido

### 2.1 Barganha salarial (1a)

**Acordo.** Proprietário: $\Pi = \alpha Y - w_A L_A$. Trabalhadores de $A$: $w_A L_A$. Soma: $\alpha Y$.

**Desacordo.** Trabalhadores de $A$: $L_A \cdot 1$. Proprietário: o maior entre substituir e parar.

- Substituir: $\alpha Y - \chi L_A = \Sigma - (\chi-1)L_A$.
- Parar: $0$.

Logo $d = \max\{\Sigma - (\chi-1)L_A,\ 0\}$. Com $\Sigma = a\alpha Y$ e $L_A = (1-a)\alpha Y$:

$$\Sigma - (\chi-1)L_A = \alpha Y\,[a - (\chi-1)(1-a)] = \alpha Y\,[\chi a - (\chi-1)] = \alpha Y \chi\,(a - a^*), \qquad a^* = 1 - \frac{1}{\chi}.$$

Substituir é melhor que parar se e só se $a \ge a^*$. Como $\chi > 1$, $a^* \in (0,1)$ e os dois regimes sempre existem.

**Solução de Nash simétrica.** O ganho conjunto do acordo é $\alpha Y - L_A - d = \Sigma - d$. Cada lado recebe o seu ponto de desacordo mais metade do ganho:

$$(w_A - 1)L_A = \frac{\Sigma - d}{2}, \qquad \Pi = d + \frac{\Sigma - d}{2} = \frac{\Sigma + d}{2}, \qquad D = \Pi - d = \frac{\Sigma - d}{2}.$$

Identidade que vale nos dois regimes e volta nas objeções: $D = (w_A - 1)L_A$. A perda do proprietário quando todos param é igual à renda total que os trabalhadores de $A$ recebem acima do salário de serviços.

**Regime de parada ($a \le a^*$, $d = 0$).**

$$w_A = 1 + \frac{\Sigma}{2L_A} = 1 + \frac{a}{2(1-a)} = \frac{2-a}{2(1-a)}, \qquad \Pi = D = \frac{\Sigma}{2} = \frac{a\alpha}{2(1-a\alpha)}.$$

**Regime de substituição ($a \ge a^*$, $d = \Sigma - (\chi-1)L_A$).**

$$w_A = 1 + \frac{\chi-1}{2} = \frac{1+\chi}{2}, \qquad D = \frac{(\chi-1)L_A}{2} = \frac{(\chi-1)(1-a)\alpha}{2(1-a\alpha)},$$

$$\Pi = \Sigma - \frac{(\chi-1)L_A}{2} = \frac{\alpha\,[(\chi+1)a - (\chi-1)]}{2(1-a\alpha)}.$$

**Continuidade em $a^*$.** $a^*/(1-a^*) = \chi - 1$, então $w_A = 1 + (\chi-1)/2$ nos dois lados. Em $\Pi$: $(\chi+1)a^* - (\chi-1) = (\chi-1)\big[(\chi+1)/\chi - 1\big] = (\chi-1)/\chi = a^*$, então $\Pi = \alpha a^*/(2(1-a^*\alpha))$ nos dois lados. As três funções são contínuas, com quina em $a^*$.

**Forma compacta.**

$$D = \frac{\alpha Y}{2}\min\{a,\ (\chi-1)(1-a)\}, \qquad \Pi = \Sigma - D, \qquad w_A = 1 + \tfrac12\min\Big\{\frac{a}{1-a},\ \chi - 1\Big\}.$$

**Fração do excedente preservada no desacordo.**

$$s(a) = \frac{d}{\Sigma} = \max\Big\{0,\ 1 - \frac{(\chi-1)(1-a)}{a}\Big\} = \max\Big\{0,\ \frac{\chi\,(a - a^*)}{a}\Big\}.$$

Vale 0 até $a^*$, cresce depois e tende a 1 quando $a \to 1$. Em termos de $s$: $D = \Sigma(1-s)/2$, $\Pi = \Sigma(1+s)/2$ e $\rho = \Pi/D = (1+s)/(1-s)$. Em forma fechada, no regime de substituição:

$$\rho(a) = \frac{(\chi+1)a - (\chi-1)}{(\chi-1)(1-a)}.$$

A fração do *lucro* preservada é $d/\Pi = 1 - 1/\rho$.

### 2.2 Como $D$ varia com $a$ (1b)

Regime de parada: $D = a\alpha/(2(1-a\alpha))$, com derivada $\alpha/(2(1-a\alpha)^2) > 0$. Crescente.

Regime de substituição: $D = \tfrac{(\chi-1)\alpha}{2}\cdot\tfrac{1-a}{1-a\alpha}$. A derivada de $(1-a)/(1-a\alpha)$ é

$$\frac{-(1-a\alpha) + \alpha(1-a)}{(1-a\alpha)^2} = -\frac{1-\alpha}{(1-a\alpha)^2} < 0.$$

Decrescente, com $D \to 0$ quando $a \to 1$.

Logo $D$ tem formato de tenda, com máximo na quina $a^* = 1 - 1/\chi$. Como $Y(a^*) = \chi/(\chi - \alpha(\chi-1))$,

$$D(a^*) = \frac{\alpha Y(a^*)\,a^*}{2} = \frac{\alpha(\chi-1)}{2\,[\chi - \alpha(\chi-1)]}.$$

O máximo é o ponto em que o custo de substituir todo o grupo, $(\chi-1)L_A$, iguala o excedente $\Sigma$. Antes dele a oposição cresce porque o excedente em disputa cresce. Depois dele a oposição é proporcional ao emprego em $A$, que encolhe.

### 2.3 Maior alíquota defendida (1c)

Para dissuadir é preciso $D e \ge \tau\Pi$, isto é, $e \ge \tau\rho$. Como o custo cresce com $e$ e o proprietário retira no empate $G = Z$, as únicas escolhas candidatas são $e = 0$ (ganho 0) e $e = \tau\rho$ (ganho $L_A[V - \tfrac{c}{2}\tau^2\rho^2]$). Com o desempate do enunciado, o grupo dissuade se e só se:

- **viabilidade**: $\tau\rho \le 1$, isto é, $\tau \le \tau_F := D/\Pi$;
- **disposição**: $V_A(\tau) \ge \tfrac{c}{2}\tau^2\rho^2$.

Com $V_A(\tau) = \tau(Y - w_A) - \tau^2 Y/2$ e dividindo por $\tau > 0$:

$$Y - w_A \ge \frac{\tau}{2}\,[\,Y + c\rho^2\,] \iff \tau \le \tau_V := \frac{2(Y - w_A)}{Y + c\rho^2}.$$

As duas condições são monótonas em $\tau$, então o conjunto de alíquotas defendidas é o intervalo $(0, \bar\tau]$ com

$$\boxed{\ \bar\tau(a) = \min\Big\{\frac{D}{\Pi},\ \frac{2(Y - w_A)}{Y + c\,(\Pi/D)^2}\Big\}\ } \qquad \text{se } Y > w_A; \text{ vazio se } Y \le w_A.$$

A viabilidade é a restrição ativa se e só se $c\rho^2 - 2(Y-w_A)\rho + Y < 0$, o que exige $(Y - w_A)^2 > cY$.

**Regime de parada** ($\rho = 1$). A viabilidade nunca é ativa: $Y = 1/(1-a\alpha) < 1/(1-a) \le (2-a)/(1-a) = 2w_A$, logo $\tau_V < 2(Y - Y/2)/(Y+c) < 1$. Então

$$\bar\tau(a) = \frac{2(Y-w_A)}{Y+c}.$$

Abrindo: $2(Y - w_A) = \dfrac{2(1-a) - (2-a)(1-a\alpha)}{(1-a)(1-a\alpha)}$ e o numerador é $2 - 2a - 2 + 2a\alpha + a - a^2\alpha = a(2\alpha - 1 - a\alpha)$. Com $Y + c = [1 + c(1-a\alpha)]/(1-a\alpha)$:

$$\bar\tau(a) = \frac{a\,(2\alpha - 1 - a\alpha)}{(1-a)\,[\,1 + c(1-a\alpha)\,]} \qquad (a \le a^*).$$

É positiva se e só se $a < 2 - 1/\alpha$.

**Regime de substituição.** $2(Y - w_A) = [2 - (1+\chi)(1-a\alpha)]/(1-a\alpha)$, então

$$\bar\tau(a) = \min\Big\{\frac{(\chi-1)(1-a)}{(\chi+1)a - (\chi-1)},\ \ \frac{2 - (1+\chi)(1-a\alpha)}{1 + c\,(1-a\alpha)\,\rho(a)^2}\Big\} \qquad (a \ge a^*),$$

ou, com $\rho$ aberto no segundo termo,

$$\tau_V = \frac{[\,2 - (1+\chi)(1-a\alpha)\,]\,(\chi-1)^2(1-a)^2}{(\chi-1)^2(1-a)^2 + c\,(1-a\alpha)\,[(\chi+1)a - (\chi-1)]^2}.$$

**Comportamento quando $a \to 1$.** $\rho \approx 2/((\chi-1)(1-a)) \to \infty$. O termo de viabilidade cai linearmente, $\tau_F \approx (\chi-1)(1-a)/2$. O termo de disposição cai ao quadrado:

$$\tau_V \approx \frac{[\,2 - (1+\chi)(1-\alpha)\,]\,(\chi-1)^2}{4c\,(1-\alpha)}\,(1-a)^2.$$

Perto de $a = 1$ a disposição é a restrição ativa e $\bar\tau \to 0$ à taxa $(1-a)^2$, desde que $1/(1-\alpha) > (1+\chi)/2$ (o que a condição de 1d garante). Com os números do enunciado o coeficiente é $1{,}125 \times 2{,}25 / 1 = 2{,}531$.

**Formato de $\bar\tau(a)$ com os números do enunciado** ($\alpha = 0{,}75$, $c = 1$, $\chi = 2{,}5$). No regime de parada, $\bar\tau = a(0{,}5 - 0{,}75a)/[(1-a)(2 - 0{,}75a)]$. A condição de primeira ordem, feita no caso geral, é

$$(2\alpha-1)(1+c) - 2\alpha(1+c)\,a + \alpha(1 + 2c - c\alpha)\,a^2 = 0,$$

que aqui vira $1 - 3a + 1{,}6875a^2 = 0$, com raiz admissível $a = (3 - 1{,}5)/3{,}375 = 4/9$. Nesse ponto $\bar\tau = \tfrac49\cdot\tfrac16 \big/ \big(\tfrac59\cdot\tfrac53\big) = 2/25 = 0{,}0800$. Depois $\bar\tau$ cai até $3/62 = 0{,}0484$ em $a^* = 0{,}6$.

No regime de substituição $\bar\tau$ volta a subir: 0,0974 em 0,65; 0,1077 em 0,68; 0,1085 em 0,69; 0,1085 em 0,695; 0,1083 em 0,70; 0,1071 em 0,71; 0,1050 em 0,72; 0,0705 em 0,8; 0,0214 em 0,9. O segundo pico fica em $a \approx 0{,}69$, com $\bar\tau \approx 0{,}1085$, acima do primeiro.

A subida logo depois de $a^*$ sai do sinal de $d\tau_V/da$ em $a^{*+}$, que é o sinal de

$$\alpha Y^2 (w_A + c) - \frac{4c\chi^2}{\chi - 1}(Y - w_A)$$

(usei $Y' = \alpha Y^2$ e $\rho'(a^*) = 2\chi^2/(\chi-1)$). Com os números: $6{,}818 - 1{,}136 > 0$. O sinal depende dos parâmetros. Fica positivo sempre que $Y - w_A$ é pequeno em $a^*$, isto é, sempre que $\chi$ está perto de $\alpha/(1-\alpha)$, que é o caso do exemplo.

### 2.4 Condição para $w_A < Y$ em todo $a$ (1d)

Regime de parada: da conta acima, $Y - w_A$ tem o sinal de $2\alpha - 1 - a\alpha$, então $w_A < Y \iff a < 2 - 1/\alpha$. Para valer em todo $a \le a^*$ é preciso $a^* < 2 - 1/\alpha$:

$$1 - \frac1\chi < 2 - \frac1\alpha \iff \frac1\alpha < 1 + \frac1\chi \iff \chi < \frac{\alpha}{1-\alpha}.$$

Regime de substituição: $w_A$ é constante e $Y$ cresce, então o ponto crítico é $a^*$. $Y(a^*) > (1+\chi)/2 \iff (1+\chi)(\chi - \alpha\chi + \alpha) < 2\chi \iff \chi^2(1-\alpha) - \chi + \alpha < 0 \iff (\chi - 1)(\chi(1-\alpha) - \alpha) < 0$. Com $\chi > 1$ isso é $\chi < \alpha/(1-\alpha)$.

$$\boxed{\ w_A(a) < Y(a)\ \ \forall a \in (0,1) \iff \chi < \frac{\alpha}{1-\alpha} \iff \alpha > \frac{\chi}{1+\chi} \iff a^* < 2 - \frac1\alpha\ }$$

A condição implica $\alpha > 1/2$. Com os números: $\alpha/(1-\alpha) = 3 > 2{,}5$. A folga é pequena: em $a^*$, $Y - w_A = 1{,}8182 - 1{,}75 = 0{,}0682$.

**Quando falha** ($\chi \ge \alpha/(1-\alpha)$). Há um intervalo de automação intermediária em que $w_A \ge Y$:

$$a \in [\,a_{lo},\ a_{hi}\,], \qquad a_{lo} = \max\Big\{0,\ 2 - \frac1\alpha\Big\}, \qquad a_{hi} = \min\Big\{1,\ \frac{\chi-1}{\alpha(\chi+1)}\Big\},$$

onde $a_{hi}$ resolve $1/(1-a\alpha) = (1+\chi)/2$. O intervalo contém $a^*$ (confere: $a_{hi} \ge a^* \iff \chi \ge \alpha/(1-\alpha)$). Nesse intervalo $V_A(\tau) = \tau(Y - w_A) - \tau^2Y/2 < 0$ para toda $\tau > 0$: o trabalhador de $A$ paga mais imposto do que recebe de transferência, o grupo não defende alíquota nenhuma ($\bar\tau$ vazio) e passa a ter o mesmo interesse do proprietário na restrição. Se $\alpha \le 1/2$, o intervalo começa em $a = 0$. Se $\chi \ge (1+\alpha)/(1-\alpha)$, vai até $a = 1$. No fio da navalha $\chi = \alpha/(1-\alpha)$, a igualdade $w_A = Y$ ocorre só em $a^*$.

Exemplo de falha: $\alpha = 0{,}75$, $\chi = 4$. $a^* = 0{,}75$, $a_{lo} = 0{,}6667$, $a_{hi} = 3/3{,}75 = 0{,}8$. Em $a = 0{,}75$: $Y = 2{,}2857 < w_A = 2{,}5$.

### 2.5 Qual força move $\bar\tau$ em cada regime (1e)

Escrevo $\tau_V = \dfrac{2(1 - w_A/Y)}{1 + c\rho^2/Y}$. O numerador vem do interesse $V_A$. O denominador carrega a razão $\rho = \Pi/D$.

**Regime de parada.** $\rho \equiv 1$. Toda a variação de $\bar\tau$ com $a$ vem do interesse. $Y - w_A = a\alpha/(1-a\alpha) - a/(2(1-a))$ sobe enquanto $2\alpha(1-a)^2 > (1-a\alpha)^2$, isto é, até $a = (\sqrt{2\alpha}-1)/(\sqrt{2\alpha}-\alpha)$ (0,4734 com $\alpha = 0{,}75$), e cai depois, porque o salário negociado $1 + a/(2(1-a))$ sobe mais depressa que a renda média. A queda de $\bar\tau$ entre $4/9$ e $a^*$ é o grupo ficando rico em relação à média e perdendo interesse na redistribuição. O poder de paralisação do grupo está no máximo nesse trecho ($D = \Pi$).

**Regime de substituição.** $w_A$ é constante e $Y$ cresce, então o interesse $V_A$ cresce com $a$ e empurra $\bar\tau$ para cima. A razão $\Pi/D$ cresce de 1 a infinito e empurra $\bar\tau$ para baixo. A queda de $\bar\tau$ até zero quando $a \to 1$ vem inteiramente de $\Pi/D$. Perto de $a^*$ o interesse pode dominar (domina nos números do enunciado).

Decomposição numérica no regime de substituição: a coluna "só interesse" recalcula $\bar\tau$ com $\rho$ mantido em 1.

| $a$ | $Y - w_A$ | $\rho$ | $2(Y-w_A)/(Y+c)$ (só interesse) | $\bar\tau$ |
|---|---|---|---|---|
| 0,60 | 0,06818 | 1 | 0,04839 | 0,04839 |
| 0,65 | 0,20122 | 1,4762 | 0,13636 | 0,09743 |
| 0,70 | 0,35526 | 2,1111 | 0,22881 | 0,10828 |
| 0,80 | 0,75000 | 4,3333 | 0,42857 | 0,07050 |
| 0,90 | 1,32692 | 11,000 | 0,65094 | 0,02139 |

---

## 3. Parte 2: grupo dividido em equipes

### 3.1 Conferência de $Z = D$ com todas paradas (2a)

Com $n(t) = K$ em todo o período, $Z = \ell(K) = \min\{K\delta, \Pi\}$, com $K\delta = (\chi - w_A)L_A$.

Conta que serve aos dois regimes: $K\delta - \Pi = (\chi - w_A)L_A - (\alpha Y - w_A L_A) = \chi L_A - \alpha Y = -[\Sigma - (\chi-1)L_A]$. O sinal é o oposto do lucro de substituir todo mundo, e não depende de $w_A$.

- Regime de parada: $\Sigma - (\chi-1)L_A \le 0$, então $K\delta \ge \Pi$ e $Z = \Pi = D$. Confere.
- Regime de substituição: $K\delta = (\chi - \tfrac{1+\chi}{2})L_A = (\chi-1)L_A/2 = D \le \Pi$, então $Z = D$. Confere.

Em geral $\min\{K\delta, \Pi\} = D$ e $\Pi/\min\{K\delta,\Pi\} = \max\{1, q/K\} = \rho$. Uso isso em 3.5.

Também confere que $\delta > 0$: no regime de parada $\chi - w_A > 0 \iff a < 2(\chi-1)/(2\chi-1)$, e $a^* = (\chi-1)/\chi < 2(\chi-1)/(2\chi-1)$.

### 3.2 Número de equipes para o proprietário parar a produção (2b)

O proprietário prefere (fracamente) parar quando $n\delta \ge \Pi$, isto é, $n \ge q = \Pi/\delta$.

Regime de parada: $\Pi = \Sigma/2$ e $K\delta = (\chi-1)L_A - \Sigma/2$. Dividindo por $L_A$ e usando $\Sigma/L_A = a/(1-a)$:

$$q(a) = K\,r(a), \qquad r(a) = \frac{\Pi}{K\delta} = \frac{a}{2(\chi-1)(1-a) - a} \qquad (a \le a^*).$$

$r(a)$ é a fração do grupo que precisa estar parada ao mesmo tempo. Depende só de $a$ e $\chi$, cresce com $a$ e vale 1 em $a^*$.

$$n^*(a) = \Big\lceil \frac{K\,a}{2(\chi-1)(1-a) - a} \Big\rceil \quad (a \le a^*); \qquad \text{nenhum } n \le K \text{ basta se } a > a^*.$$

No regime de substituição $q = K\rho > K$: mesmo com todas as equipes paradas, substituir custa menos que parar, e $\ell(n) = n\delta$ para todo $n \le K$.

$n$ equipes bastam se e só se $Ka \le n[2(\chi-1)(1-a) - a]$:

$$a \le a_n := \frac{2n(\chi-1)}{K + n(2\chi - 1)}, \qquad n = 1, \dots, K.$$

Confere $a_K = 2K(\chi-1)/(2K\chi) = a^*$. **Uma equipe sozinha deixa de bastar a partir de**

$$a_1 = \frac{2(\chi-1)}{K + 2\chi - 1}.$$

Com $\chi = 2{,}5$ e $K = 4$: $a_1 = 3/8 = 0{,}375$; $a_2 = 6/12 = 0{,}5$; $a_3 = 9/16 = 0{,}5625$; $a_4 = 12/20 = 0{,}6 = a^*$.

Nos pontos $a = a_n$ vale $n\delta = \Pi$ exato: o proprietário fica indiferente entre substituir $n$ equipes e parar, e a perda é a mesma. Se "preferir" for lido como preferência estrita, o número pedido nesses pontos é $n+1$. A leitura não altera $Z$ nem os equilíbrios.

### 3.3 Representação de $Z$ e equipes que contam

Ordeno as paralisações: $e_{(1)} \ge e_{(2)} \ge \dots \ge e_{(K)}$. Como $\ell(n) = \delta\min\{n, q\}$, defino os pesos

$$\varphi_j = \min\{j, q\} - \min\{j-1, q\}, \qquad j = 1, \dots, K,$$

de modo que $\min\{n,q\} = \sum_{j \le n}\varphi_j$. Como $n(t) \ge j \iff t < e_{(j)}$,

$$Z = \delta\int_0^1 \min\{n(t), q\}\,dt = \delta\sum_{j=1}^K \varphi_j\, e_{(j)}.$$

Os pesos valem $\varphi_j = 1$ para $j \le \lfloor q\rfloor$; $\varphi_{\lfloor q\rfloor+1} = q - \lfloor q\rfloor$ quando $q$ não é inteiro; $\varphi_j = 0$ para $j > \lceil q\rceil$. Somam $\min\{q, K\}$.

Consequências:

- **Só as $\lceil q\rceil$ paralisações mais longas contam.** Uma equipe que para menos tempo do que a $\lceil q\rceil$-ésima só está parada em instantes em que a perda já saturou em $\Pi$, e não acrescenta nada a $Z$.
- **A $\lceil q\rceil$-ésima conta com peso fracionário** $f = q - (\lceil q\rceil - 1) \in (0, 1]$: enquanto ela está parada, a perda é $\Pi = q\delta$, menor que $\lceil q\rceil\delta$.
- **$q \le 1$**: $\varphi_1 = q$ e os demais pesos são zero. $Z = \Pi\cdot\max_k e_k$. Só a paralisação mais longa conta.
- **Regime de substituição** ($q > K$): todos os pesos valem 1 e $Z = \delta\sum_k e_k$. A ordem e a sobreposição das paralisações deixam de importar.

Escrevo $S(e) = \sum_j \varphi_j e_{(j)}$ e $g = G/\delta = \tau q$. Há dissuasão se e só se $S(e) \ge g$.

### 3.4 Melhor resposta

Fixado $e_{-k}$, $S$ é contínua e não decrescente em $e_k$. Seja $\hat e_k$ o menor $e_k \in [0,1]$ com $S \ge g$, quando existe. Qualquer $e_k < \hat e_k$ deixa a restrição passar, e então o melhor é $e_k = 0$. Qualquer $e_k > \hat e_k$ custa mais sem mudar o desfecho. A melhor resposta é $\hat e_k$ se $\hat e_k$ existe e $\tfrac{c}{2}\hat e_k^2 \le V$ (com igualdade, vale o desempate do enunciado), e $0$ nos demais casos.

Se $V \le 0$ nenhuma equipe paga para dissuadir e o único equilíbrio é $e = 0$. Daqui em diante $V > 0$.

### 3.5 Todos os equilíbrios em estratégias puras (2c)

**Tipo N (restrição implementada).** Se $Z < G$ em equilíbrio, toda equipe com $e_k > 0$ ganharia reduzindo a zero (economiza o custo e $Z$ continua abaixo de $G$). O único candidato é $e = (0, \dots, 0)$. Uma equipe que desvia sozinha gera $Z = \min\{\delta, \Pi\}\,e$ e precisa de $e = \tau\Pi/\min\{\delta,\Pi\} = \tau\kappa$. O perfil nulo é equilíbrio se e só se esse desvio é inviável ou não compensa:

$$\text{N existe} \iff \tau\kappa > \bar e \iff \tau\kappa > 1 \ \text{ ou } \ \tfrac{c}{2}\tau^2\kappa^2 > V_A(\tau).$$

A desigualdade da segunda parte é estrita por causa do desempate (equipe indiferente dissuade).

**Tipo D (restrição retirada).** Um perfil com $Z \ge G$ é equilíbrio se e só se valem as três condições:

1. $S(e) = g$, isto é, $Z = G$ exato;
2. o número $m$ de equipes ativas ($e_k > 0$) satisfaz $1 \le m \le \bar n = \min\{\lceil q\rceil, K\}$;
3. $e_k \le \bar e = \min\{1, \sqrt{2V/c}\}$ para toda equipe.

*Necessidade.* (1) Se $Z > G$, uma equipe ativa reduz um pouco $e_k$, mantém $Z \ge G$ por continuidade e economiza custo. (2) Se $m > \lceil q\rceil$, a equipe ativa de menor $e_k$ só está parada em instantes com $n(t) = m \ge \lceil q\rceil + 1$; sem ela, $n(t) - 1 \ge \lceil q\rceil \ge q$ e a perda continua saturada; ela reduz a zero sem alterar $Z$. Isso vale também com empates no menor $e_k$. (3) Uma equipe ativa compara $V - \tfrac{c}{2}e_k^2$ com 0, que é o que obtém desviando para zero.

*Suficiência.* Com $m \le \lceil q\rceil$, toda equipe ativa é decisiva: reduzir $e_k$ em $\varepsilon$ tira uma equipe no intervalo $[e_k - \varepsilon, e_k)$, em que $n(t) \le m \le \lceil q\rceil$, logo $n(t) - 1 < q$ e $\min\{n(t)-1, q\} < \min\{n(t), q\}$. $S$ cai estritamente abaixo de $g$. O melhor desvio para baixo é zero, que rende $0 \le V - \tfrac{c}{2}e_k^2$ por (3). Desvio para cima só custa. Equipe inativa recebe $V$ sem custo.

*Existência.* O maior valor de $S$ com todos os $e_k \le \bar e$ é $\bar e\sum_j\varphi_j = \bar e\min\{q, K\}$. Há equilíbrio D se e só se $\tau q \le \bar e\min\{q,K\}$, isto é, $\tau\max\{1, q/K\} \le \bar e$. Por 3.1, $\max\{1, q/K\} = \rho$:

$$\text{D existe} \iff \tau\rho \le 1 \ \text{ e } \ \tfrac{c}{2}\tau^2\rho^2 \le V_A(\tau) \iff \tau \le \bar\tau(a).$$

É exatamente a condição do grupo unido.

**Subtipos de D.**

- *Com exatamente $m$ ativas.* O maior $S$ com $m$ ativas é $\bar e\min\{m, q\}$. Existem se e só se $m \le \bar n$ e $\tau\kappa_m \le \bar e$, com $\kappa_m = \max\{1, q/m\}$, isto é, $\tau \le \tau_m := \min\{1/\kappa_m,\ 2(Y-w_A)/(Y+c\kappa_m^2)\}$. Tem-se $\tau_1 \le \tau_2 \le \dots \le \tau_{\bar n} = \bar\tau$. Para $m \ge 2$ há um contínuo de perfis (qualquer divisão do esforço com soma ponderada $g$ e cada $e_k \le \bar e$), inclusive com esforços desiguais entre as ativas; quando $q$ não é inteiro e $m = \lceil q\rceil$, o peso fracionário $f$ recai sobre a ativa de menor paralisação.
- *Uma equipe sozinha* ($m = 1$): $e = \tau\kappa$, existe se e só se $\tau \le \tau_1$. São $K$ equilíbrios, um por equipe.
- *$m$ ativas com o mesmo esforço*: $e = \tau\kappa_m$.
- *Totalmente simétrico* (todas as $K$ com o mesmo $e$): exige $\bar n = K$, isto é, $q > K - 1$, isto é, $a > a_{K-1}$. Nesse caso $e = \tau\rho$, o mesmo esforço por trabalhador do grupo unido. Para $a \le a_{K-1}$ não há equilíbrio puro simétrico com dissuasão: pelo menos $K - \lceil q\rceil$ equipes ficam paradas em zero e pegam carona.
- *$q \le 1$* ($a \le a_1$): $\bar n = 1$. Todo equilíbrio D tem exatamente uma equipe ativa, com $e = \tau$.

**Mapa por $(\tau, a)$, com $\underline\tau := \tau_1$.**

| Faixa de $\tau$ | Equilíbrios puros | Desfecho |
|---|---|---|
| $0 < \tau \le \underline\tau(a)$ | só D (com $m$ de 1 a $\bar n$) | retirada |
| $\underline\tau(a) < \tau \le \bar\tau(a)$ | N e D (D com $m \ge m_{\min}(\tau)$, o menor $m$ com $\tau \le \tau_m$) | os dois |
| $\tau > \bar\tau(a)$ | só N | implementada |

Sempre existe equilíbrio puro. Para $a \le a_1$ a faixa do meio é vazia.

**Exemplo conferido à mão** ($a = 0{,}65$, $\tau = 0{,}05$). $V = 0{,}05 \times 0{,}20122 - 0{,}00125 \times 1{,}95122 = 0{,}007622$; $\bar e = \sqrt{0{,}015244} = 0{,}12347$; $g = 0{,}05 \times 5{,}90476 = 0{,}29524$. Uma equipe sozinha precisaria de $e = 0{,}295 > \bar e$, então N existe. Duas ativas alcançam no máximo $0{,}24694 < g$; três alcançam $0{,}37041 \ge g$. Os equilíbrios D têm três ou quatro equipes ativas. Confere com $\tau_2 = 0{,}0377 < 0{,}05 \le \tau_3 = 0{,}0691$.

### 3.6 As duas fronteiras (2d)

**Fronteira superior** (maior alíquota com equilíbrio de restrição retirada):

$$\tau^{\sup}(a) = \bar\tau(a) = \min\Big\{\frac1\rho,\ \frac{2(Y-w_A)}{Y + c\rho^2}\Big\}, \qquad \rho = \frac{\Pi}{D}.$$

Coincide com a parte 1 para todo $a$. A divisão em equipes mantém o melhor equilíbrio do grupo unido.

**Fronteira inferior** (não existe equilíbrio puro com restrição implementada se e só se $\tau \in (0, \underline\tau(a)]$):

$$\underline\tau(a) = \min\Big\{\frac1\kappa,\ \frac{2(Y-w_A)}{Y + c\kappa^2}\Big\}, \qquad \kappa = \max\Big\{1,\ \frac{\Pi}{\delta}\Big\} = \max\Big\{1,\ \frac{K\,\Pi}{(\chi-w_A)L_A}\Big\}.$$

Por trechos:

- $a \le a_1$: $\kappa = 1$ e $\underline\tau = \bar\tau = \dfrac{a(2\alpha-1-a\alpha)}{(1-a)[1+c(1-a\alpha)]}$.
- $a_1 < a \le a^*$: $\kappa = q = \dfrac{Ka}{2(\chi-1)(1-a)-a}$ e $\underline\tau = \min\Big\{\dfrac1q,\ \dfrac{a(2\alpha-1-a\alpha)}{(1-a)[1+c(1-a\alpha)q^2]}\Big\}$.
- $a > a^*$: $\kappa = K\rho$ e $\underline\tau = \min\Big\{\dfrac{1}{K\rho},\ \dfrac{2-(1+\chi)(1-a\alpha)}{1+c(1-a\alpha)K^2\rho^2}\Big\}$, com $\rho = \dfrac{(\chi+1)a-(\chi-1)}{(\chi-1)(1-a)}$.

É contínua em $a_1$ ($q = 1$) e em $a^*$ ($q = K$ dos dois lados).

**Comparação.** Como $\kappa \ge \rho$, $\underline\tau \le \bar\tau$ sempre. Vale a igualdade para $a \le a_1$: enquanto uma equipe sozinha consegue parar a produção, ela impõe ao proprietário a mesma perda de fluxo que o grupo inteiro e paga o mesmo custo por trabalhador. Para $a > a_1$, $\underline\tau < \bar\tau$. Quando $a \to 1$ com $K$ fixo, $\underline\tau \approx \bar\tau/K^2$.

### 3.7 Razão entre as fronteiras (2e)

$R(a) := \underline\tau(a)/\bar\tau(a) \in (0, 1]$. Quando a disposição é a restrição ativa nas duas (caso dos números do enunciado),

$$R(a) = \frac{Y + c\rho^2}{Y + c\kappa^2}.$$

Se a viabilidade for a restrição ativa nas duas, $R = \rho/\kappa$.

**(i) $K$ fixo.**

- $a \le a_1$: $R = 1$.
- $a_1 < a \le a^*$: $R = \dfrac{Y+c}{Y+cq^2} = \dfrac{1 + c(1-a\alpha)}{1 + c(1-a\alpha)q^2}$, estritamente decrescente. Conta: o sinal de $R'$ é o de $\alpha Y^2 c(q^2-1) - 2cqq'(Y+c)$; com $q'/q = 2(\chi-1)/\big(a[2(\chi-1)(1-a)-a]\big)$, basta $\alpha a Y \cdot Y(1-a) < 2(Y+c)$, que vale porque $a\alpha(1-a)/(1-a\alpha) < 1$.
- $a > a^*$: $R = \dfrac{1 + x}{1 + K^2 x}$ com $x = c\rho^2/Y$. $R$ é decrescente em $x$ (derivada com sinal de $1 - K^2$) e $x$ é crescente em $a$ (porque $2\rho'/\rho = 4/\{(1-a)[(\chi+1)a - (\chi-1)]\} \ge 2/(a(1-a)) > \alpha/(1-a\alpha) = Y'/Y$). Logo $R$ é estritamente decrescente, com limite $1/K^2$ quando $a \to 1$ (limite $1/K$ se a viabilidade for a restrição ativa nas duas).

Com $K$ fixo a distância relativa entre as fronteiras só aumenta com $a$ a partir de $a_1$.

**(ii) Equipes de massa fixa $m$, $K(a) = L_A(a)/m$.** Agora $\delta = (\chi - w_A)m$ e

$$q(a) = \frac{\Pi(a)}{m\,(\chi - w_A(a))}.$$

$q$ é crescente em $a$ nos dois regimes ($\Pi$ cresce e $w_A$ não decresce). No regime de substituição $\delta = (\chi-1)m/2$ é constante e

$$q(a) = \frac{2\Pi}{(\chi-1)m} = \frac{\alpha\,[(\chi+1)a - (\chi-1)]}{(\chi-1)\,m\,(1-a\alpha)} \ \xrightarrow{\ a \to 1\ }\ \frac{2\alpha}{(\chi-1)\,m\,(1-\alpha)} < \infty,$$

enquanto $\rho = q/K(a) \to \infty$ porque $K(a) = \alpha(1-a)/(m(1-a\alpha))$ cai a zero.

- Regime de parada: $R = (Y+c)/(Y + c\max\{1,q\}^2)$, igual a 1 até o ponto $a_1(m)$ em que $\Pi = (\chi - w_A)m$, e estritamente decrescente depois (mesma conta de (i), agora com $q'/q \ge 1/a + \alpha Y$).
- Regime de substituição: $R = \dfrac{Y + c\rho^2}{Y + cK(a)^2\rho^2}$. Duas forças opostas: $\rho$ sobe (derruba $R$) e $K(a)$ cai (levanta $R$). Quando $c\rho^2 \gg Y$, $R \approx 1/K(a)^2$, crescente em $a$.
- $R$ volta a 1 quando $K(a) = 1$, em $\bar a_m = (\alpha - m)/(\alpha(1-m))$.

Com massa fixa, $R(a)$ tem formato de U: vale 1 até $a_1(m)$, cai, atinge um mínimo dentro do regime de substituição e sobe de volta a 1 quando o grupo encolhe até caber em uma equipe. A leitura é a seguinte: com massa fixa, o que uma equipe sozinha impõe ao proprietário ($\delta$) fica constante no regime de substituição, e o que desaba com $a$ é a oposição do grupo inteiro ($D = K(a)\delta$). A fronteira superior cai em direção à inferior.

A fórmula só faz sentido enquanto $K(a) \ge 1$ (a rigor $K \ge 2$, pelo enunciado). Para $a > \bar a_m$ ela daria $R > 1$.

*Ilustração à mão* com $m = 3/22 = 0{,}13636$ (que dá $K = 4$ em $a = 0{,}6$) e os demais números do enunciado. $\bar a_m = 0{,}61364/0{,}64773 = 0{,}9474$; $a_1(m) \approx 0{,}338$.

| $a$ | $K(a)$ | $q$ | $R$ com massa fixa | $R$ com $K = 4$ |
|---|---|---|---|---|
| 0,30 | 4,968 | 0,828 | 1 | 1 |
| 0,40 | 4,714 | 1,347 | 0,7489 | 0,8881 |
| 0,50 | 4,400 | 2,200 | 0,4037 | 0,4643 |
| 0,60 | 4,000 | 4,000 | 0,1582 | 0,1582 |
| 0,65 | 3,756 | 5,545 | 0,1263 | 0,1122 |
| 0,70 | 3,474 | 7,333 | 0,1174 | 0,08938 |
| 0,75 | 3,143 | 9,429 | 0,1238 | — |
| 0,80 | 2,750 | 11,917 | 0,1472 | 0,07024 |
| 0,90 | 1,692 | 18,615 | 0,3549 | 0,06399 |

Mínimo perto de $a \approx 0{,}70$.

### 3.8 Estratégias mistas (2f)

**A fronteira superior resiste.** Qualquer $e_k > \sqrt{2V/c}$ é estritamente dominado por $e_k = 0$: rende no máximo $V - \tfrac{c}{2}e_k^2 < 0$, e zero rende pelo menos 0. Em todo equilíbrio, puro ou misto, $e_k \le \bar e$ com probabilidade 1, logo $Z \le \delta\min\{q,K\}\,\bar e = D\,\bar e$. Se $\tau > \bar\tau(a)$, então $D\bar e < \tau\Pi$ e a restrição é implementada com probabilidade 1 em todo equilíbrio.

**A fronteira inferior deixa de ser garantia.** Para todo $\tau < \underline\tau(a)$ (com $\tau\kappa \le 1$) existe o seguinte equilíbrio misto simétrico: cada equipe para $e = \tau\kappa$ (o esforço de quem dissuade sozinha) com probabilidade $p$ e fica em zero com probabilidade $1-p$. Se alguma outra equipe joga $\tau\kappa$, a dissuasão está garantida e o melhor é zero. Se todas as outras jogam zero, só $e = \tau\kappa$ dissuade. Esforços intermediários são inúteis. A indiferença $V - \tfrac{c}{2}\tau^2\kappa^2 = V[1 - (1-p)^{K-1}]$ dá

$$(1-p)^{K-1} = x := \frac{c\,\tau^2\kappa^2}{2V_A(\tau)} = \frac{c\,\kappa^2\,\tau}{2(Y-w_A) - \tau Y} \in (0,1),$$

$$\Pr(\text{restrição implementada}) = (1-p)^K = x^{K/(K-1)} > 0.$$

Essa probabilidade cresce com $\tau$, com $\kappa$ e com $K$, tende a 0 quando $\tau \to 0$ e a 1 quando $\tau \to \underline\tau$ pela restrição de disposição. É a estrutura do dilema do voluntário.

Exemplo à mão: $a = 0{,}3$, $\tau = 0{,}05 < \underline\tau = \bar\tau = 0{,}0664$. $x = 0{,}05/(0{,}152074 - 0{,}064516) = 0{,}5711$ e $x^{4/3} = \exp(\tfrac43 \times (-0{,}5603)) = 0{,}474$. Em estratégias puras a restrição é retirada em todos os equilíbrios; no equilíbrio simétrico ela passa com probabilidade 0,47.

**Todo equilíbrio simétrico falha com probabilidade positiva quando $a \le a_{K-1}$.** Para $q \le K-1$ não há equilíbrio puro simétrico com dissuasão (3.5). Suponha um equilíbrio misto simétrico com dissuasão certa e seja $e_{low}$ o ínfimo do suporte. No perfil em que todas jogam $e_{low}$, $S = q\,e_{low} \ge \tau q$, logo $e_{low} \ge \tau > 0$. Uma equipe que desvia para zero deixa $K-1$ equipes com $e \ge e_{low}$, e $S \ge e_{low}\min\{K-1, q\} = q\,e_{low} \ge g$: a dissuasão continua certa e o desvio economiza custo. Contradição. Logo, para $a \le a_{K-1}$ (0,5625 no exemplo), todo equilíbrio simétrico tem probabilidade positiva de implementação, para qualquer $\tau > 0$.

**Leitura corrigida de 2d.** $(0, \underline\tau]$ é o conjunto em que não há equilíbrio *puro* com a restrição implementada. Os equilíbrios puros com dissuasão nessa faixa exigem que as equipes saibam quem para (para $a \le a_1$, exatamente uma). Sem um modo de coordenar isso, a divisão custa mesmo na faixa em que $\underline\tau = \bar\tau$. Na faixa do meio também há equilíbrios mistos; eles não acrescentam desfechos novos.

Não caracterizei o conjunto completo de equilíbrios mistos para $q > K-1$.

---

## 4. Números

$\alpha = 0{,}75$, $c = 1$, $\chi = 2{,}5$, $K = 4$. Logo $a^* = 0{,}6$, $w_A = 1{,}75$ no regime de substituição, $\alpha/(1-\alpha) = 3$.

### 4.1 Contas por valor de $a$ (frações exatas)

- **$a = 0{,}3$**: $Y = 1/0{,}775 = 40/31$; $L_A = 0{,}525 \cdot 40/31 = 21/31$; $\Sigma = 9/31$; $w_A = 1{,}7/1{,}4 = 17/14$; $\Pi = D = 9/62$; $\bar\tau = 0{,}0825/1{,}2425 = 33/497$; $\delta = (18/14)(21/31)/4 = 27/124$; $q = (9/62)/(27/124) = 2/3$.
- **$a = 0{,}4$**: $Y = 10/7$; $L_A = 9/14$; $\Sigma = 3/7$; $w_A = 4/3$; $\Pi = D = 3/14$; $\bar\tau = 0{,}08/1{,}02 = 4/51$; $\delta = (7/6)(9/14)/4 = 3/16$; $q = 8/7$; $\underline\tau = (4/21)/(134/49) = 14/201$.
- **$a = 0{,}5$**: $Y = 8/5$; $L_A = 3/5$; $\Sigma = 3/5$; $w_A = 3/2$; $\Pi = D = 3/10$; $\bar\tau = 0{,}2/2{,}6 = 1/13$; $\delta = 0{,}15$; $q = 2$; $\underline\tau = 0{,}2/5{,}6 = 1/28$.
- **$a = 0{,}6$**: $Y = 20/11$; $L_A = 6/11$; $\Sigma = 9/11$; $w_A = 7/4$; $\Pi = D = 9/22$; $2(Y - w_A) = 3/22$; $\bar\tau = (3/22)(11/31) = 3/62$; $\delta = 9/88$; $q = 4$; $\underline\tau = (3/22)/(196/11) = 3/392$.
- **$a = 0{,}65$**: $Y = 80/41$; $L_A = 21/41$; $\Sigma = 39/41$; $D = 0{,}75 \cdot 21/41 = 63/164$; $\Pi = 39/41 - 63/164 = 93/164$; $\rho = 31/21$; $2(Y-w_A) = 33/82$; $\bar\tau = (33/82)/(80/41 + 961/441) = 596673/6123842$; $\delta = 63/656$; $q = 124/21$; $\underline\tau = (33/82)/(80/41 + 16 \cdot 961/441) = 596673/54587072$.
- **$a = 0{,}7$**: $Y = 40/19$; $L_A = 9/19$; $\Sigma = 21/19$; $D = 27/76$; $\Pi = 3/4$; $\rho = 19/9$; $2(Y-w_A) = 27/38$; $\bar\tau = (27/38)(1539/10099) = 41553/383762$; $\delta = 27/304$; $q = 76/9$; $\underline\tau = (27/38)(1539/112984) = 41553/4293392$.
- **$a = 0{,}8$**: $Y = 5/2$; $L_A = 3/8$; $\Sigma = 3/2$; $D = 9/32$; $\Pi = 39/32$; $\rho = 13/3$; $\bar\tau = 1{,}5/(2{,}5 + 169/9) = 27/383$; $\delta = 9/128$; $q = 52/3$; $\underline\tau = 1{,}5/(2{,}5 + 2704/9) = 27/5453$.
- **$a = 0{,}9$**: $Y = 40/13$; $L_A = 3/13$; $\Sigma = 27/13$; $D = 9/52$; $\Pi = 99/52$; $\rho = 11$; $2(Y-w_A) = 69/26$; $\bar\tau = (69/26)/(1613/13) = 69/3226$; $\delta = 9/208$; $q = 44$; $\underline\tau = (69/26)/(25208/13) = 69/50416$.

Em todos os pontos a restrição de viabilidade tem folga ($1/\rho$ e $1/\kappa$ ficam acima do termo de disposição), então $\bar\tau = \tau_V$ e $\underline\tau$ é o termo de disposição com $\kappa$.

### 4.2 Tabela principal

| $a$ | $Y$ | $L_A$ | $w_A$ | $\Pi$ | $D$ | $\Pi/D$ | $s = d/\Sigma$ | $\bar\tau$ (parte 1) | fronteira superior | fronteira inferior $\underline\tau$ | $R$ | $q = \Pi/\delta$ | equipes para parar |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0,30 | 1,2903 | 0,6774 | 1,2143 | 0,14516 | 0,14516 | 1 | 0 | 0,06640 | 0,06640 | 0,06640 | 1 | 0,6667 | 1 |
| 0,40 | 1,4286 | 0,6429 | 1,3333 | 0,21429 | 0,21429 | 1 | 0 | 0,07843 | 0,07843 | 0,06965 | 0,8881 | 1,1429 | 2 |
| 0,50 | 1,6000 | 0,6000 | 1,5000 | 0,30000 | 0,30000 | 1 | 0 | 0,07692 | 0,07692 | 0,03571 | 0,4643 | 2,0000 | 2 (empate: $2\delta = \Pi$) |
| 0,60 | 1,8182 | 0,5455 | 1,7500 | 0,40909 | 0,40909 | 1 | 0 | 0,04839 | 0,04839 | 0,007653 | 0,1582 | 4,0000 | 4 (empate: $4\delta = \Pi$) |
| 0,65 | 1,9512 | 0,5122 | 1,7500 | 0,56707 | 0,38415 | 1,4762 | 0,1923 | 0,09743 | 0,09743 | 0,01093 | 0,1122 | 5,9048 | nenhum $n \le 4$ |
| 0,70 | 2,1053 | 0,4737 | 1,7500 | 0,75000 | 0,35526 | 2,1111 | 0,3571 | 0,10828 | 0,10828 | 0,009678 | 0,08938 | 8,4444 | nenhum $n \le 4$ |
| 0,80 | 2,5000 | 0,3750 | 1,7500 | 1,21875 | 0,28125 | 4,3333 | 0,6250 | 0,07050 | 0,07050 | 0,004951 | 0,07024 | 17,333 | nenhum $n \le 4$ |
| 0,90 | 3,0769 | 0,2308 | 1,7500 | 1,90385 | 0,17308 | 11,000 | 0,8333 | 0,02139 | 0,02139 | 0,001369 | 0,06399 | 44,000 | nenhum $n \le 4$ |

$R \to 1/16 = 0{,}0625$ quando $a \to 1$.

### 4.3 Limiares $\tau_m$ por número de equipes ativas (complemento de 2c)

| $a$ | $\bar n$ | $\tau_1 = \underline\tau$ | $\tau_2$ | $\tau_3$ | $\tau_4$ |
|---|---|---|---|---|---|
| 0,30 | 1 | 0,06640 | — | — | — |
| 0,40 | 2 | 0,06965 | 0,07843 | — | — |
| 0,50 | 2 | 0,03571 | 0,07692 | — | — |
| 0,60 | 4 | 0,007653 | 0,02344 | 0,03792 | 0,04839 |
| 0,65 | 4 | 0,01093 | 0,03772 | 0,06909 | 0,09743 |
| 0,70 | 4 | 0,009678 | 0,03565 | 0,07085 | 0,10828 |
| 0,80 | 4 | 0,004951 | 0,01933 | 0,04180 | 0,07050 |
| 0,90 | 4 | 0,001369 | 0,005449 | 0,01216 | 0,02139 |

### 4.4 Limiares em $a$

| Limiar | Fórmula | Valor |
|---|---|---|
| uma equipe deixa de bastar | $a_1 = 2(\chi-1)/(K+2\chi-1)$ | 0,3750 |
| pico de $\bar\tau$ no regime de parada | raiz de $(2\alpha-1)(1+c) - 2\alpha(1+c)a + \alpha(1+2c-c\alpha)a^2$ | 4/9 = 0,4444 ($\bar\tau = 0{,}0800$) |
| pico de $Y - w_A$ no regime de parada | $(\sqrt{2\alpha}-1)/(\sqrt{2\alpha}-\alpha)$ | 0,4734 |
| duas equipes deixam de bastar | $a_2$ | 0,5000 |
| três equipes deixam de bastar; abaixo disso não há equilíbrio puro simétrico com dissuasão | $a_3 = a_{K-1}$ | 0,5625 |
| mudança de regime; máximo de $D$; vale de $\bar\tau$ | $a^* = a_4 = 1 - 1/\chi$ | 0,6000 ($D = 0{,}40909$) |
| $w_A = Y$ na fórmula do regime de parada (fora do regime, não é atingido) | $2 - 1/\alpha$ | 0,6667 |
| segundo pico de $\bar\tau$ | numérico | $\approx 0{,}69$ ($\bar\tau \approx 0{,}1085$) |

---

## 5. Objeções e fragilidades

Em ordem de importância para a leitura substantiva.

**1. O custo da paralisação política omite o prêmio salarial perdido.** O enunciado diz que o trabalhador parado recebe 1 no lugar de $w_A$. Na barganha isso entra (é o que define o ponto de desacordo). No jogo político o custo é só $(c/2)e^2$. O prêmio perdido pelo grupo durante a paralisação é $(w_A - 1)L_A\,e$, e pela identidade de Nash simétrico $(w_A-1)L_A = D$: o grupo perderia exatamente $D\,e = Z$, o mesmo que impõe ao proprietário. Com esse termo no custo, dissuadir exigiria $L_A V_A(\tau) \ge \tau\Pi + \dots$, e isso nunca vale: $L_A V_A(\tau) < \tau L_A (Y - w_A) < \tau\Pi$ para todo $a$, porque $Y - w_A < \Pi/L_A$ nos dois regimes (regime de parada: $Y + 1 < 2w_A \iff 1/(1-a\alpha) < 1/(1-a)$; regime de substituição: $a\alpha/(1-a\alpha) < a/(1-a)$). Em palavras: o ganho do proprietário com a restrição é sempre maior que o interesse agregado do grupo $A$ nas eleições. A dissuasão só existe no modelo porque o custo privado de parar, $(c/2)e^2$, é desvinculado da renda perdida e pode ser muito menor que o dano causado. Isso precisa de justificativa (fundo de greve, paralisação parcial com salário mantido) ou de correção.

**2. A regra de decisão do proprietário é postulada.** O grupo paga o custo "qualquer que seja o desfecho" e o proprietário decide comparando $G$ com $Z$. Se a paralisação ocorre antes da decisão, $Z$ é custo afundado e um proprietário sequencialmente racional implementa sempre. A comparação $G$ contra $Z$ só é ótima se a paralisação for condicional à implementação (uma ameaça com compromisso), caso em que o custo dos trabalhadores também seria condicional.

**3. Tecnologia de paralisação restritiva, com efeito sobre os dois benchmarks.** O grupo unido só pode parar todo mundo ao mesmo tempo, e as equipes começam todas em $t = 0$. No regime de parada a perda satura em $\Pi$ com a fração $r(a) < 1$ do grupo parada. Um grupo unido que parasse só essa fração, em rodízio, causaria a mesma perda com cada trabalhador parado $\tau r$ do período, e defenderia até $2(Y-w_A)/(Y + c\,r^2) > \bar\tau$. Então $\bar\tau$ da parte 1 subestima o que um grupo organizado consegue para $a < a^*$. Do mesmo modo, equipes com paralisações escalonadas (sem sobreposição) seriam todas decisivas; com $q \le 1$ bastaria $e_k = \tau/K$ para cada uma, com fronteira $2(Y-w_A)/(Y + c/K^2)$, acima de $\bar\tau$. A igualdade "fronteira superior = $\bar\tau$" e a carona entre equipes no regime de parada dependem do início simultâneo. No regime de substituição a hipótese é inócua ($Z = \delta\sum e_k$).

**4. Multiplicidade sem critério de seleção.** Entre $\underline\tau$ e $\bar\tau$ os dois desfechos são equilíbrio. A divisão não altera o melhor equilíbrio. Dizer que a divisão enfraquece o grupo é escolher o pior equilíbrio. O resultado de 2e sobre a razão das fronteiras mede o tamanho da região de multiplicidade.

**5. A fronteira inferior não garante a dissuasão** (seção 3.8). Abaixo dela há equilíbrio misto simétrico com falha, e para $a \le a_{K-1}$ todo equilíbrio simétrico falha com probabilidade positiva. Os equilíbrios puros com dissuasão nessa faixa são assimétricos entre equipes idênticas.

**6. Dependência de desempates.** (a) Todo equilíbrio com dissuasão tem $Z = G$ exato, na parte 1 e na parte 2: o desfecho depende de o proprietário retirar na indiferença. Sem isso não há melhor resposta. (b) O desempate das equipes só muda se os intervalos são fechados em $\bar\tau$ e $\underline\tau$.

**7. Resultados que repetem hipótese ou são mecânicos.**
- $\Pi/D = 1$ e $s = 0$ no regime de parada: é a hipótese de que parar a produção zera o excedente.
- $w_A = (1+\chi)/2$: divisão ao meio do custo de substituição $\chi - 1$.
- $D = (w_A-1)L_A$: simetria da solução de Nash.
- 2a: identidade contábil, $K\delta - \Pi = \chi L_A - \alpha Y$, independente de $w_A$.
- "Nenhum número de equipes basta" para $a > a^*$: é a definição do regime.
- $\bar\tau \to 0$ quando $a \to 1$: $D$ é proporcional a $L_A$, que vai a zero, enquanto $\Pi \to \Sigma$. É o encolhimento do emprego em $A$.
- Fronteira superior igual a $\bar\tau$: propriedade conhecida de jogos de limiar com contribuintes decisivos, somada a custos por trabalhador idênticos.

Os resultados que não são mecânicos: a tenda de $D$ com máximo em $a^*$; os dois picos de $\bar\tau$ com vale em $a^*$; $\underline\tau = \bar\tau$ até $a_1$; o formato em U de $R$ com massa fixa; a falha de coordenação em equilíbrio simétrico justamente onde poucas equipes bastam.

**8. $\bar\tau$ não é monótona no regime de substituição.** Logo depois de $a^*$ a substituição *eleva* $\bar\tau$ nos números do enunciado (de 0,048 para 0,108), porque o salário fica travado em $(1+\chi)/2$ e a renda média continua subindo. Quem esperava "substituição reduz a alíquota defendida" precisa qualificar: vale para $a$ alto, e o trecho inicial depende dos parâmetros.

**9. O exemplo numérico está perto da fronteira de 1d e em cima de limiares.** $\chi = 2{,}5$ contra o limite 3; $Y - w_A = 0{,}068$ em $a^*$. O vale de $\bar\tau$ em $a^*$ e a altura relativa dos picos vêm dessa proximidade. Dois pontos da grade caem exatamente em limiares: $a = 0{,}5 = a_2$ e $a = 0{,}6 = a_4 = a^*$ ($q$ inteiro), de modo que o número de equipes ali depende da leitura fraca ou estrita de "preferir".

**10. Barganha conjunta com ação política dividida.** As equipes negociam o salário juntas e agem separadas na política. Se a barganha também fosse por equipe, $w_A$, $\Pi$ e $\delta$ mudariam (no regime de parada cada grupo de $\lceil q\rceil$ equipes consegue parar tudo). Além disso, quando o proprietário para a produção por causa de algumas equipes, as demais são dispensadas e perdem o prêmio; isso não entra no ganho delas.

**11. Ponto de ameaça contra opção externa.** Tratei a substituição como ponto de desacordo, como o enunciado manda. Na leitura alternativa (princípio da opção externa), o proprietário fica com $\max\{\Sigma/2, d\}$: o salário seguiria $1 + a/(2(1-a))$ até $a = 2(\chi-1)/(2\chi-1)$ (0,75 no exemplo) e depois ficaria em $\chi$, com $D = 0$ dali em diante. Os limiares e o formato de $D$ mudam. Vale registrar qual leitura o paper adota e por quê. Na mesma linha: a substituição por outros trabalhadores, ao salário 1, está implicitamente excluída; todo o poder do grupo vem dessa exclusão.

**12. Magnitudes de períodos e bases diferentes.** $G = \tau\Pi$ é ganho por período de uma restrição que presumivelmente dura; $Z$ é perda de um período. $Z$ é medido antes do imposto. A economia é calculada com $\tau = 0$ enquanto $T$ carrega a perda $\tau^2Y/2$. São dados do enunciado, e $\bar\tau$ muda de escala com qualquer um deles.

**13. $\tau$ é exógena.** $\bar\tau$ só ganha sentido contra a alíquota que as eleições produziriam. Referência útil: a alíquota preferida do trabalhador de $A$ é $1 - w_A/Y$, e, quando a restrição de viabilidade tem folga, o grupo a defende se e só se $c\,(\Pi/D)^2 \le Y$ (basta comparar $1 - w_A/Y$ com $\tau_V = 2(1-w_A/Y)/(1 + c\rho^2/Y)$). No exemplo isso vale em $a = 0{,}6$ ($1 \le 1{,}82$) e já falha em $a = 0{,}65$ ($2{,}18 > 1{,}95$).

**14. Massa fixa com $K$ real.** A fórmula de 2e(ii) só vale para $K(a) \ge 1$, isto é, $a \le (\alpha - m)/(\alpha(1-m))$. O formato em U de $R$ nesse caso vem do encolhimento do número de equipes, que é mecânico.

**15. Quando 1d falha**, o grupo $A$ vira pagador líquido e prefere a restrição. A pergunta "até que alíquota o grupo defende as eleições" deixa de se aplicar nesse intervalo de $a$.

**Erros no enunciado.** Não encontrei erro de conta. As ambiguidades são as dos itens 1, 2, 11 e a leitura de "preferir" em 2b.
