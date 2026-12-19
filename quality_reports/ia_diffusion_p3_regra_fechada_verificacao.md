# Proposição 3 com a função fechada de decisões

**Conclusão.** Há uma vizinhança relativamente aberta da construção de A.4 em que todas as cinco comparações da Proposição 3 valem e Pequim também prefere estritamente reter quando Washington pode ajustar sua exigência à base de clientes segundo toda a função fechada. O resultado vale para todas as continuações. Nessa vizinhança a forma de completar a regra abaixo de $B_F-h$ é irrelevante até para a existência de uma raiz. A afirmação é local. Ao fim mostro por que os cinco sinais originais, por si sós, não implicam o sexto.

Verificação analítica de [RD-01](review-formal-model/4b58fa9c845b/design.md) contra o [fonte de 28 páginas](../ia_diffusion.Rmd), especialmente A.1, A.2, A.4 e A.5. SHA-256 do fonte 4b58fa9c845bc397db8ab3b95d3c03b4ec4fa5d60ca2008b8d05816248416d70. Todos os limites abaixo decorrem de substituição e desigualdades, sem busca numérica.

## Intervenção e quantificadores

Fixem-se as primitivas. Em $I_F=[B_F-h,B_F]$ a decisão fechada é exigir se e somente se $\beta>T_F(n)$. A intervenção mantém essa decisão para cada eleição e cada base no domínio, inclusive após a abertura. A frequência é $\lambda(n)=\pi_F(n)$ na interseção com $I_O=[B_O-h,B_O]$. O parceiro reage sob O e Washington decide otimamente sobre exceções sob O. Impõe-se apenas a decisão de exigir certificação, antes de Pequim se mover. Para cada economia perturbada, usa-se sua própria função fechada.

Em $I_O\setminus I_F$ pode-se usar a decisão de $B_F-h$, como em A.5. Essa convenção dá uma frequência contínua em $I_O$ e garante existência em geral por A.1. Não é preciso identificá-la com a otimização em histórias inesperadas de F, nas quais a massa de recompradores pode diferir da base inicial. Abaixo provamos que perto da construção serve qualquer complemento por decisões eleitorais com probabilidade bem definida, mesmo sem continuidade fora da interseção.

Escreva $w$ para uma raiz aberta sob a função fechada, isto é,
$$
S_O^\lambda(w)=B_O-hf\big(\lambda(w) Q_O(w)\big)-w=0.
$$
Sejam $n_F\in E_F$, $u\in E_O^{\pi_F(n_F)}$ sob a frequência congelada e $n_O\in E_O$ sob discrição. A raiz $w$ não depende da referência escolhida. O conjunto fechado de previsões continua sendo $E_F$ pois nada muda em $I_F$. Para cada quádrupla admissível $(n_F,u,w,n_O)$, com o mesmo $n_F$ nos três exercícios, a desigualdade adicional é
$$
C>b^H(n_F,w):=v[A_F(n_F)-\lambda(w)a_O(w)].
$$
Ela acompanha $C>b^P(n_F,u)$, $b^D(n_F,n_O)>C$, $n_O>n_F$, $A_F(n_F)>A_O(n_O)$ e $U_O(n_O)>U_F(n_F)$, na notação de A.4. Comparam-se as continuações após publicação inclusive quando Pequim recusaria financiá-la. Não há seleção de raízes.

## Na construção de A.4

Temos $I_O=[0{,}27,0{,}52]$, $I_F=[0{,}30,0{,}55]$, $p=1$, $D=n$, $c=0{,}4125$ e $\beta$ uniforme em $[0{,}26,0{,}28]$. Sob O,
$$
a_O(n)=n(0{,}77-n/2)/0{,}4125
$$
cresce em $I_O$ e seu mínimo excede $0{,}40$. Para toda frequência em $[0,1]$ o risco é inferior a $0{,}60$. Assim qualquer raiz aberta satisfaz
$$
w>0{,}52-\tfrac14 f(0{,}60)=0{,}52-\tfrac14(3/7)>0{,}40.
$$
Em particular, no intervalo de $0{,}27$ a $0{,}30$ até o resíduo com exigência certa é estritamente positivo. Em $[0{,}30,0{,}52]$ o resíduo da função fechada é contínuo, positivo na esquerda e não positivo na direita. Existe ao menos uma raiz.

Na interseção, $T_F(n)=0{,}4125/(0{,}80-n/2)-n$ decresce estritamente por A.4. Logo $\lambda$ não decresce. Em $0{,}46$,
$$
T_F=0{,}4125/0{,}57-0{,}46,\qquad
\lambda=(0{,}28-T_F)/0{,}02=31/38.
$$
Como $w>0{,}40$, temos $a_O(w)>a_O(0{,}40)>0{,}55$. Se $w\le 0{,}46$, então
$$
\lambda(w)Q_O(w)<0{,}82(0{,}45)=0{,}369
<\frac{12}{31}
=\frac{2(0{,}52-0{,}46)}{0{,}25+0{,}52-0{,}46}.
$$
O último número é o risco que reproduz $0{,}46$. Com risco menor a adoção excede $0{,}46$, uma contradição. Portanto, para **toda** raiz,
$$
\lambda(w)a_O(w)\ge (31/38)a_O(0{,}46)>0{,}80(0{,}60)=0{,}48.
$$
A.4 dá $n_F=1/2$, $A_F=2/3$ e $C/v=0{,}40$. Como $2/3-0{,}48<0{,}40$, temos $b^H<C$. A prova dispensa unicidade sob a função imposta. A via de RD-01 por unicidade também funciona no ponto. Na interseção a razão efetiva de A.2 é não crescente em cada argumento quando se fixa o outro. Como $\lambda(n)$ não decresce, a razão efetiva não cresce ao longo da regra e a razão requerida cresce estritamente.

## Vizinhança e novas raízes

Use exatamente a topologia de A.4, relativa às primitivas admissíveis. Os parâmetros escalares têm a topologia usual. As duas leis convergem fracamente, com convergência também do primeiro momento absoluto do choque eleitoral. Essa topologia é metrizável, por exemplo somando às métricas de convergência fraca e às distâncias escalares a diferença absoluta dos primeiros momentos absolutos.

**Domínio e existência.** Localmente $B_O>B_F-h$. Em uma vizinhança vale
$$
S_O^1(n)>0\qquad (B_O-h\le n\le B_F-h).
$$
Do contrário haveria uma sequência de economias tendendo à construção com pontos nessa faixa e resíduos não positivos. Por subsequência, os pontos convergiriam a um $n\in[0{,}27,0{,}30]$. Nos cortes móveis $m_2n$ a lei limite de $Z$ não tem átomo, logo $p$ converge para um e $a_O,Q_O,S_O^1$ convergem aos valores da construção. O resíduo limite é positivo, uma contradição. Como $S_O^\lambda\ge S_O^1$ para toda frequência, nenhuma extensão cria uma raiz nessa faixa. Em $[B_F-h,B_O]$ a frequência fechada é contínua por A.1 e os sinais nas duas pontas garantem existência. Todas as raízes estão nessa interseção e formam um conjunto compacto.

**Persistência do sinal.** Se a margem extra falhasse arbitrariamente perto, poderíamos escolher economias convergindo à construção e pares $(n_F,w)$ com $C-b^H\le0$. Por subsequência os pares convergem em $[0,1]^2$. Pelo passo anterior, $w$ sempre pertence a ambos os intervalos móveis, e seu limite pertence à interseção limite. Tanto em $n_F$ quanto em $w$ os cortes de exceção convergem a pontos sem átomo. Os custos truncados convergem por truncamento limitado e pela propriedade de Lipschitz no corte. Como no limite $p>0$ e $0<a_j<1$ nos domínios relevantes, convergem os limiares. A continuidade da distribuição eleitoral limite garante a convergência de $\pi_F$ nos dois argumentos móveis. Assim os dois resíduos convergem a zero, o par limite é admissível na construção e $C-b^H$ converge à sua margem estritamente positiva. Contradição.

Interseccione essa vizinhança com a de A.4 para os cinco sinais originais. A interseção contém a construção, é relativamente aberta e dá as seis comparações simultâneas para toda quádrupla. A hipótese de momento eleitoral de A.4 mantém a convergência dos valores de opção no argumento original. Não se impõem localmente a razão de P1, monotonicidade de $\pi_F$, dissuasão completa ou unicidade. Nenhuma nova raiz pode violar o resultado.

## Limite lógico da extensão

Os cinco sinais de P3 não bastam para deduzir o sexto em toda economia. Mantenha A.4 e mude apenas $R$ para $0{,}0225$, de modo que $C/v=0{,}09$. Isso preserva as previsões sob cada intervenção. Sob exigência certa em O, $a_O(0{,}44)>0{,}58$, logo $S_O^1(0{,}44)>0{,}08-\tfrac14f(0{,}42)>0$. Pela unicidade de A.2, $r_O>0{,}44$. Assim $2/3-a_O(r_O)<2/3-0{,}58<0{,}09$. Pequim retém sob a frequência congelada e publica sob discrição. Os demais sinais originais independem de $R$.

Sob a função fechada, em $n=0{,}466$ a substituição dá
$$
0{,}92<\lambda(n)=\frac{0{,}28+0{,}466-0{,}4125/0{,}567}{0{,}02}<0{,}93,
\qquad a_O(n)=0{,}466(0{,}537)/0{,}4125<0{,}61.
$$
O risco supera $0{,}92(0{,}39)>27/76$, o risco que reproduz $0{,}466$. O resíduo é negativo ali e positivo em $0{,}30$. Existe uma raiz menor, com alinhamento inferior a $0{,}93(0{,}61)$ pela monotonicidade dos dois fatores. Assim $2/3-\lambda(w)a_O(w)>0{,}09$ nessa raiz e Pequim publica também sob a função fechada. Isso já refuta uma implicação universal. Uma função comum arbitrária também mudaria potencialmente as previsões em F, comprometendo a comparação com a mesma referência.
