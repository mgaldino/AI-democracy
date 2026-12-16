# Abertura chinesa e confiança no fornecimento americano

Nota para discussão • 16/12/2026

**Resultado.** Para a instituição de licença condicional e exceção de urgência, o mesmo país pode ter três níveis de adoção americana com expectativas corretas. Em um exemplo, a abertura chinesa elimina os dois níveis mais baixos. O nível que resta é superior à antiga adoção baixa e inferior à antiga adoção alta. A mudança do conjunto de equilíbrios independe de uma regra de seleção. O sinal da variação observada depende do ponto de partida.

## 1. Da decisão de Washington à adoção

Uma massa unitária de empresas atomísticas escolhe a tecnologia antes da eleição. A vantagem privada do serviço americano no funcionamento normal é $b-x$, com $x$ uniforme em $[0,1]$. A perda individual adicional durante uma suspensão é $\ell$. Ambos podem variar com a abertura chinesa. A base instalada $n$ permanece fixa durante a relação diplomática. O parceiro perde $n\ell$ se o serviço é suspenso. Washington perde a margem líquida $nm$.

Depois da eleição, o governo conhece o valor $\beta$ de uma unidade de alinhamento adicional. Pode manter a autorização ordinária ou sujeitá-la à certificação pública. O parceiro escolhe alinhamento $a$ a custo $ca^2/2$. Com probabilidade $1-a$ o sinal é ruim. Se a autorização for condicional, o serviço expira, salvo uma intervenção urgente que desloca outra decisão de valor $Z$, revelado nesse momento. Não há outra via gratuita de exceção, transferências ou nova negociação nesse prazo. A análise é de uma rodada ou de repetição com estratégias de Markov sem novos estados.

Washington concede a exceção se $Z\le nm$. Com $Z$ uniforme em $[0,1]$, $m=1$, $c=1/2$ e $0<\ell\le1/2$, seguem

$$
p(n)=1-n,\quad D(n)=E[\min(Z,n)]=n-n^2/2,\quad a(n)=2\ell n(1-n).
$$

$p$ é a probabilidade de suspensão dado regime condicional e sinal ruim. $a$ minimiza $ca^2/2+(1-a)n\ell p$. Washington condiciona se $\beta a>(1-a)D$, com desempate pela autorização ordinária. Para $0<n<1$, seja $T(n)=(1-a)D/a$ e $\pi(n)=\Pr(\beta>T(n))$. A probabilidade efetiva de suspensão é $\pi(1-a)p$. A perda esperada individual é essa probabilidade vezes $\ell$.

Adote $\beta$ uniforme em $[1{,}2,1{,}5]$, independente de $Z$. Escrevendo $u=1-n$ e $h=1/(2\ell)$, obtemos

$$
T=\tfrac12(h/u+h-1+u^2),\quad
\pi=\min\{1,\max\{0,(1{,}5-T)/0{,}3\}\},\quad
R=\ell u(1-2\ell u+2\ell u^2).
$$

$R$ é a perda privada esperada **condicional à escolha do regime condicional**. A resposta agregada à adoção esperada $n$ é $B(n)=b-\pi(n)R(n)$. Nos exemplos $0<\ell<b<1$, portanto os extremos não são pontos fixos. A equação de equilíbrio é

$$
S(n)\equiv n+\pi(n)R(n)=b .
$$

## 2. Como contar todas as soluções

Para cada um dos dois valores de $\ell$ abaixo, defina $n_1$ por $T(n_1)=1{,}2$ e $n_2$ por $T(n_2)=1{,}5$. São únicos porque $T(0^+)=h<1{,}2$, $T'=h/(2u^2)-u$ muda de negativo para positivo uma vez e $T(1^-)=+\infty$.

1. Até $n_1$, $\pi=1$ e $S$ é estritamente crescente. De fato $-R'=\ell(1-4\ell u+6\ell u^2)$ está entre zero e um no interior.
2. Entre $n_1$ e $n_2$, $S$ é estritamente decrescente para as duas parametrizações, como verificado abaixo.
3. A partir de $n_2$, $\pi=0$ e $S=n$.

Portanto há exatamente três equilíbrios se $n_2<b<n_1+R(n_1)$. Se $b>n_1+R(n_1)$ resta apenas o equilíbrio superior $n=b$. Se $b<n_2$ resta apenas o inferior. Em cada igualdade há dois níveis distintos.

**Qual decisão gera a multiplicidade?** Se a probabilidade de escolher a licença condicional fosse fixa em qualquer $\pi\in[0,1]$, teríamos $S'=1+\pi R'>0$ no interior, mesmo que Washington continuasse decidindo sobre exceções e o parceiro respondesse ao risco. Nestas parametrizações, a queda da probabilidade de corte após sinal ruim reforça a confiança, mas os três equilíbrios dependem da reação da própria escolha do regime de licença à base instalada.

**Verificação do trecho central.** Basta provar $T'R+0{,}3\pi(-R')>0{,}3$, pois $S'=1+\pi R'-T'R/0{,}3$. Vale a identidade

$$
T'R=[1/(4u)-\ell u^2][1-2\ell u(1-u)].
$$

- Para $\ell=0{,}50$, $T(0{,}54)<1{,}2$, logo $u<0{,}46$ no trecho central. Assim $T'R\ge[1/(4\cdot0{,}46)-0{,}50(0{,}46)^2]0{,}75>0{,}3$.
- Para $\ell=0{,}45$, $T(0{,}435)<1{,}2$, logo $u<0{,}565$. Com $u\le0{,}5$, $T'R\ge(0{,}5-0{,}45/4)0{,}775>0{,}3$. Com $0{,}5<u<0{,}565$, $T'R>0{,}231$, $\pi\ge\pi(0{,}5)>0{,}69$ e $-R'\ge0{,}45(0{,}775)$. A soma excede $0{,}231+0{,}3(0{,}69)(0{,}45)(0{,}775)>0{,}3$.

## 3. Abertura e desaparecimento da baixa confiança

**Pesos fechados.** No exemplo encaminhado pelo autor, $(b_F,\ell_F)=(0{,}6875,0{,}50)$. Em $n=0{,}50$, $T=1{,}125$, $\pi=1$, $R=0{,}1875$ e $S=b_F$. Em $n=b_F$, $T\simeq1{,}649$ e $\pi=0$. Ambas são raízes interiores aos respectivos trechos. A terceira está em $(0{,}597,0{,}598)$, pois $S(0{,}597)>b_F>S(0{,}598)$. A prova de monotonicidade exclui outras raízes.

**Pesos abertos.** Proposta sintética, sem calibração. Melhorar em 0,05 o valor da alternativa chinesa tanto na comparação comercial quanto na contingência de suspensão. Assim $(b_O,\ell_O)=(0{,}6375,0{,}45)$. As demais primitivas ficam fixas. Como $T(0{,}44)>1{,}2$, $n_1<0{,}44$. Pela monotonicidade de $n+R(n)$,

$$
S(n_1)<0{,}44+0{,}45(0{,}56)[1-0{,}9(0{,}44)(0{,}56)]
=0{,}63611648<0{,}6375.
$$

Logo os dois primeiros trechos não contêm equilíbrio. No último, só $n=0{,}6375$ é solução. O efeito sobre o uso americano é de +13,75 pontos percentuais a partir do equilíbrio inferior e de −5 pontos a partir do superior. A vulnerabilidade do parceiro cresce de 0,25 para 0,286875 no primeiro contraste, mas o risco efetivo cai de 37,5% a zero e o alinhamento induzido de 0,25 a zero.

**Controle.** Se só $b$ cair para 0,6375 mantendo $\ell=0{,}50$, então $T(0{,}6375)<1{,}5$, logo $b<n_2$. Resta apenas o equilíbrio inferior, abaixo de 50%. Com $\ell=0{,}45$, qualquer $b_O$ no intervalo $(0{,}63611648;0{,}6875)$ é suficiente para preservar os dois sinais a partir dos extremos antigos. O limite inferior aqui é uma cota, não o valor exato da bifurcação.

## 4. Seleção e persistência

Sob a hipótese adicional de revisão de expectativas $n_{t+1}=B(n_t)$, $B$ é crescente em sentido fraco nos exemplos sobre $(0,1]$ e leva as previsões ao intervalo invariante $[b-\ell,b]$. Excluímos a previsão exatamente zero porque o desempate americano nesse ponto pode tornar $B$ descontínua na origem. Nos dois pontos extremos antes da abertura $B'$ vale 0,375 e zero. No intermediário $B'>1$. O ponto intermediário separa as duas bacias. Sob abertura, $B(n)>n$ abaixo da raiz única e $B(n)<n$ acima. A monotonicidade e a continuidade dão convergência a partir de toda previsão positiva nesse ajuste hipotético. O jogo de adoção irreversível por si só não fornece essa dinâmica.

A escolha americana após observar $n$ é determinada pelos incentivos institucionais em ambos os casos. A multiplicidade é de adoção privada. A mudança do conjunto de equilíbrios dispensa seleção após a abertura. O ponto de partida de um país antes dela continua a requerer explicação. Nenhum efeito agregado entre países decorre de escolher arbitrariamente raízes distintas para países idênticos.

## 5. Dois países com equilíbrio único antes e depois

Para isolar a heterogeneidade bilateral, faça uma segunda comparação. Use nos dois países $b_F=0{,}65$ e $b_O=0{,}6375$, mantendo as perdas anteriores. A única diferença entre países é a média de $\beta$, com o mesmo choque uniforme em $[-0{,}15;0{,}15]$.

- Com média 1,35, $T_F(0{,}65)<1{,}5$. Pelo controle da seção 3, $b_F<n_2$ e há uma única raiz baixa. Ela está abaixo de 50%, pois $S_F(0{,}50)=0{,}6875>0{,}65$. Sob abertura a única raiz é 63,75%.
- Com média 0,35, $\beta\le0{,}50$ e $T_j(n)>0{,}50$ em ambos os regimes, pois $h\ge1$ e $1/u+u^2>1$. A adoção cai de 65% para 63,75% sem risco de corte em nenhum dos regimes.

Portanto, efeitos opostos entre parceiros podem ocorrer mesmo sem multiplicidade. Essa segunda comparação reduz a vantagem comercial americana em 0,0125 e a perda individual em 0,05. Não é o mesmo choque da seção 3.
