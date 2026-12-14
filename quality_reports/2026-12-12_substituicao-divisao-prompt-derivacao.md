# Enunciado para derivação independente: custo de substituição por IA, grupo unido e grupo dividido em equipes

**Data**: 2026-12-12
**Uso**: conferência independente de uma primeira passagem à mão. O enunciado traz só primitivas e resultados já conferidos da economia. Quem deriva não deve ler outros arquivos do repositório.

## Dados da economia (tomar como dados; já conferidos)

Parâmetros: $\alpha \in (0,1)$, $c > 0$, grau de automação $a \in (0,1)$.

- Massa 1 de trabalhadores. Dois setores. Serviços: salário 1 (numerário). Bem $A$: preço 1.
- Cada unidade do bem $A$ exige um contínuo de tarefas, todas necessárias. A IA executa a fração $a$ das tarefas sem custo marginal; as tarefas restantes exigem $1-a$ unidades de trabalho por unidade produzida.
- Renda total $Y = 1/(1-a\alpha)$. Produção do bem $A$: $\alpha Y$ unidades. Emprego em $A$: $L_A = (1-a)\,\alpha Y$. Os demais trabalham em serviços.
- Excedente do setor $A$ (receita menos o custo de oportunidade do trabalho): $\Sigma = \alpha Y - L_A = a\,\alpha Y$.
- Um proprietário, de medida zero, é dono da tecnologia de IA e fica com o lucro do setor $A$.

## Primitiva nova: substituição por IA a um custo

A IA também consegue executar as tarefas restantes, ao custo $\chi > 1$ por unidade de trabalho substituída (em unidades do numerário). Em tempos normais o proprietário usa trabalhadores nessas tarefas. Durante uma paralisação, ele escolhe, a cada instante, o que lhe custa menos: (i) substituir por IA os trabalhadores parados, pagando $\chi$ por unidade no lugar do salário deles; ou (ii) parar a produção, caso em que o excedente do setor é zero e ninguém do setor $A$ recebe salário do proprietário. Trabalhador parado ou dispensado recebe o salário de serviços, 1.

## Parte 1: grupo unido

**Barganha salarial.** Os trabalhadores de $A$ negociam em conjunto com o proprietário, por barganha de Nash simétrica sobre o excedente $\Sigma$. No desacordo, todos os trabalhadores de $A$ param o período inteiro, e o proprietário escolhe entre (i) e (ii) acima. Chame de $w_A$ o salário resultante, de $\Pi$ o lucro do proprietário no acordo e de $D$ a perda do proprietário quando todos param o período inteiro (lucro no acordo menos o que ele obtém no desacordo).

**Eleições.** Com eleições há um imposto proporcional $\tau$ sobre toda a renda e uma transferência uniforme $T = (\tau - \tau^2/2)\,Y$. Sem eleições, $\tau = 0$ e não há transferência. O interesse de um trabalhador de $A$ nas eleições é $V_A(\tau) = T - \tau w_A$. O ganho do proprietário com a restrição das eleições é $G = \tau\Pi$. (A economia é calculada com $\tau = 0$; tomar isso como dado.)

**Jogo político.** A alíquota $\tau > 0$ está dada e o proprietário propôs a restrição. O grupo $A$, agindo como um só jogador, escolhe $e \in [0,1]$, a fração do período em que todos param. O custo é $L_A\,\tfrac{c}{2}\,e^2$, pago qualquer que seja o desfecho. A oposição é $Z = D\,e$. O proprietário implementa a restrição se $G > Z$ e a retira se $G \le Z$. O ganho do grupo é $L_A\,[\,V_A(\tau)\cdot\mathbf 1\{G \le Z\} - \tfrac{c}{2}e^2\,]$. Desempate: o grupo indiferente entre dissuadir e não dissuadir dissuade.

**Pede-se**

1a. $w_A(a)$, $\Pi(a)$, $D(a)$ em forma fechada, com os regimes em $a$ e o limiar entre eles. A fração do excedente que o proprietário preserva no desacordo, em função de $a$.
1b. Como $D(a)$ (a oposição máxima) varia com $a$. Onde atinge o máximo e quanto vale.
1c. A maior alíquota $\bar\tau(a)$ que o grupo defende, em forma fechada, em cada regime. O comportamento quando $a \to 1$.
1d. A condição sobre $(\chi, \alpha)$ para que $w_A(a) < Y(a)$ para todo $a \in (0,1)$. O que acontece quando ela falha.
1e. Qual das duas forças faz $\bar\tau$ variar com $a$ em cada regime: o interesse $V_A$ ou a razão $\Pi/D$.

## Parte 2: grupo dividido em equipes

Mesma economia e mesmos $w_A$, $\Pi$ da parte 1 (a barganha salarial continua conjunta). No jogo político, o grupo $A$ está dividido em $K \ge 2$ equipes de mesma massa $L_A/K$, e cada equipe é um jogador.

- Cada equipe $k$ escolhe, simultaneamente, $e_k \in [0,1]$: ela fica parada no intervalo $[0, e_k)$ do período (todas as paralisações começam no início do período). O custo é $(L_A/K)\,\tfrac{c}{2}\,e_k^2$, pago qualquer que seja o desfecho.
- Num instante em que $n$ equipes estão paradas, o proprietário escolhe o menor entre substituir por IA as equipes paradas, com perda de fluxo $n\,\delta$, onde $\delta = (\chi - w_A)\,L_A/K$, e parar a produção, com perda de fluxo $\Pi$. A perda de fluxo é $\ell(n) = \min\{n\delta,\ \Pi\}$.
- A oposição é $Z = \int_0^1 \ell(n(t))\,dt$, com $n(t)$ o número de equipes paradas no instante $t$.
- O proprietário implementa se $G > Z$ e retira se $G \le Z$, com $G = \tau\Pi$. O ganho da equipe $k$ é $(L_A/K)\,[\,V_A(\tau)\cdot\mathbf 1\{G \le Z\} - \tfrac{c}{2}e_k^2\,]$. Desempate: a equipe indiferente entre dissuadir e não dissuadir dissuade.

**Pede-se**

2a. Conferir se, com todas as equipes paradas o período inteiro, $Z$ coincide com o $D$ da parte 1, nos dois regimes.
2b. O número de equipes que precisam estar paradas ao mesmo tempo para o proprietário preferir parar a produção, em função de $a$, $\chi$ e $K$. O valor de $a$ a partir do qual uma equipe sozinha deixa de bastar.
2c. Todos os equilíbrios de Nash em estratégias puras do jogo das equipes, para cada $(\tau, a)$, com as condições de existência de cada tipo.
2d. A maior alíquota para a qual existe equilíbrio com a restrição retirada, e o conjunto de alíquotas para as quais não existe equilíbrio em estratégias puras com a restrição implementada. Formas fechadas. Comparação com $\bar\tau(a)$ da parte 1.
2e. Como a razão entre as duas fronteiras de 2d varia com $a$, (i) com $K$ fixo e (ii) com equipes de massa fixa $m$, de modo que $K(a) = L_A(a)/m$ (tratar $K$ como real).
2f. Equilíbrios em estratégias mistas que mudem a leitura de 2d, se houver.

## Números (à mão)

$\alpha = 0{,}75$, $c = 1$, $\chi = 2{,}5$, $K = 4$, e $a \in \{0{,}3;\ 0{,}4;\ 0{,}5;\ 0{,}6;\ 0{,}65;\ 0{,}7;\ 0{,}8;\ 0{,}9\}$. Para cada $a$: $Y$, $L_A$, $w_A$, $\Pi$, $D$, $\bar\tau$ da parte 1, as duas fronteiras de 2d e o número de equipes de 2b. Os limiares em $a$ que aparecerem.

## Também

- Apontar hipóteses frágeis, dependência de desempates, resultados que apenas repetem uma hipótese, e qualquer erro ou ambiguidade do enunciado.
- Não rodar código. Contas à mão.
- Gravar a derivação completa em `quality_reports/2026-12-12_substituicao-divisao-verificacao-analitica.md`.
