# Enunciado para derivação independente: subjogo de esforço com várias unidades de decisão

**Data**: 2026-12-12
**Uso**: conferência independente da primeira passagem à mão registrada na seção 7 de `quality_reports/plans/2026-12-12_dois-periodos-indispensabilidade.md`. O enunciado traz só primitivas e resultados já conferidos da economia. Quem deriva não deve ler outros arquivos do repositório.

## Dados da economia (tomar como dados; já conferidos)

Parâmetros: $\alpha \in (0,1)$, $\theta \in [0,1)$, $\beta = (1-\theta)/2$, $c > 0$, grau de automação $a \in (0,1)$.

- Massa 1 de trabalhadores. Renda total $Y = 1/(1-a\alpha)$.
- Emprego no setor $A$: $L_A = \alpha(1-a)/(1-a\alpha)$. Os demais trabalham em serviços, com salário 1.
- Excedente do setor $A$: $\Sigma = a\alpha/(1-a\alpha)$.
- Salário no setor $A$: $w_A = 1 + \beta a/(1-a)$. Lucro do proprietário: $\Pi = (1-\beta)\Sigma$.
- Se todos os trabalhadores de $A$ param o período inteiro, o proprietário perde $\beta\Sigma$. Por unidade de massa de trabalhador, $d_A = \beta\Sigma/L_A$.
- Com eleições há um imposto proporcional $\tau$ sobre toda a renda e uma transferência uniforme $T = (\tau - \tau^2/2)\,Y$. Sem eleições, $\tau = 0$ e não há transferência. O interesse de um trabalhador de $A$ na manutenção das eleições, por unidade de massa, é $V_A(\tau) = T - \tau w_A$.
- O ganho do proprietário com a restrição das eleições é $G = \tau\Pi$.

## Jogo 1: oposição linear

A alíquota $\tau > 0$ está dada e o proprietário propôs a restrição. O grupo $A$ está dividido em unidades de decisão idênticas, de massa $m$ cada; há $\nu = L_A/m \ge 1$ unidades (pode supor $\nu$ inteiro e depois comentar o caso geral).

1. Cada unidade $i$ escolhe, simultaneamente, um esforço $e_i \in [0,1]$. O custo é $m\,\tfrac{c}{2}\,e_i^2$, pago qualquer que seja o desfecho.
2. A oposição é $Z = \sum_i m\, d_A\, e_i$.
3. O proprietário implementa a restrição se $G > Z$ e a retira se $G \le Z$.
4. O ganho da unidade $i$ é $m\,[\,V_A(\tau)\cdot\mathbf 1\{G \le Z\} - \tfrac{c}{2}e_i^2\,]$.

Os trabalhadores de serviços não geram oposição. Convenção de desempate, se precisar: a unidade indiferente entre dissuadir e não dissuadir dissuade.

**Pede-se**

a. Todos os equilíbrios de Nash em estratégias puras, para cada $(\tau, a, \nu)$, com as condições de existência de cada tipo.
b. O maior $\tau$ para o qual existe algum equilíbrio em que a restrição é retirada. Forma fechada em $Y$, $w_A$, $c$, $\beta$, $\nu$.
c. O conjunto de valores de $\tau$ para os quais não existe equilíbrio em que a restrição é implementada. Forma fechada.
d. Como as fronteiras de (b) e (c) variam com $a$ quando $m$ é fixo, de modo que $\nu(a) = L_A(a)/m$. A razão entre as duas fronteiras.
e. Valores numéricos, calculados à mão, para $\alpha = 0{,}75$, $\theta = 0{,}5$, $c = 1$, $m = 0{,}15$ e $a \in \{0{,}3;\ 0{,}5;\ 0{,}7;\ 0{,}8;\ 0{,}85;\ 0{,}88\}$: $Y$, $L_A$, $w_A$, $\nu$ e as duas fronteiras. Em que $a$, aproximadamente, cada fronteira atinge o máximo.

## Jogo 2: paralisação com tarefas complementares

Mesma economia. O grupo $A$ está dividido em $K \ge 2$ equipes de mesma massa $L_A/K$, e cada equipe age como um só jogador. A produção para sempre que pelo menos uma equipe está parada. As equipes podem parar em momentos distintos do período, de modo que a fração do período com a produção parada é $\min\{1, \sum_k e_k\}$, e a oposição é $Z = \beta\Sigma\cdot\min\{1, \sum_k e_k\}$, com $e_k \in [0,1]$ a fração do período em que a equipe $k$ fica parada. O custo da equipe $k$ é $(L_A/K)\,\tfrac{c}{2}\,e_k^2$, pago qualquer que seja o desfecho. O ganho da equipe $k$ é $(L_A/K)\,[\,V_A(\tau)\cdot\mathbf 1\{G \le Z\} - \tfrac{c}{2}e_k^2\,]$. O proprietário decide como no jogo 1.

**Pede-se** os itens (a), (b) e (c) para este jogo, e a comparação das fronteiras com as do jogo 1.

## Também

- Apontar hipóteses frágeis, dependência de desempates e qualquer erro ou ambiguidade do enunciado.
- Não rodar código. Contas à mão.
- Gravar a derivação completa em `quality_reports/2026-12-12_jogo-expectativas-verificacao-analitica.md`.
