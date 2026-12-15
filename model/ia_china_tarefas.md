# Quem ganha com a abertura dos pesos?

**Competição por tarefas e financiamento de uma geração de IA**  
Nota de trabalho de 15 de dezembro de 2026

## 1. Quanto vale uma cópia antiga?

Uma firma americana executa dez tarefas, uma chinesa executa nove e uma cópia pública já executa oito. Para quem pode usar a cópia, a americana vende duas tarefas adicionais e a chinesa vende uma. Se a China publicar seus pesos, a décima tarefa continuará exclusiva dos EUA. O vendedor americano perderá parte da receita porque agora precisará convencer o cliente a pagar apenas pela décima tarefa.

Inverta a liderança. Se a China publicar o modelo que executa as dez tarefas, qualquer concorrente poderá oferecê-las. A China abdica da receita de todas as tarefas que só ela vendia e entrega ao rival a melhor tecnologia disponível. Mesmo assim, há um motivo para verificar a decisão de fechar em equilíbrio. A empresa americana também perde a receita que financiaria seu próximo treino.

Esta nota resolve primeiro os preços, depois a escolha do contrato para uma janela de treino. A primeira publicação e a renovação são comparáveis a partir de diferentes estoques públicos iniciais. Todos os exemplos são sintéticos. Não há coerção diplomática, resposta política doméstica ou escolha de uma sequência de publicações nesta etapa.

## 2. Competição pelas licenças

Sejam $U$ e $C$ as capacidades americana e chinesa disponíveis antes da decisão. As tarefas são aninhadas. Capacidade mede o valor acumulado das tarefas ao alcance do modelo em unidades comuns. A melhor cópia pública tem capacidade $P\ge0$, com zero representando a opção de não consumir. Pode-se começar com tecnologias próprias inferiores a $P$ e substituí-las pelo máximo com $P$. Assim $U,C\ge P$.

A China retém a geração corrente ($F$) ou a publica ($O$). Os EUA retêm a sua. O estoque após a decisão é $P_F=P$ ou $P_O=C$. Ambas as firmas podem incorporar a cópia instantaneamente. Cada uma vende uma licença para o conjunto completo de tarefas, com preço uniforme não negativo escolhido simultaneamente. A massa $M>0$ de compradores tem tipos $\theta$ uniformes em $[0,1]$. Cada um escolhe no máximo uma licença ou a cópia gratuita. A utilidade é $\theta q-p$ para uma capacidade $q$ e preço $p$. Custos comuns de execução foram descontados e o custo marginal da licença é zero. Empates favorecem a cópia e, entre licenças, dividem a demanda igualmente.

Subtraindo $\theta P_j$ de todas as opções, as qualidades relevantes são
$$
h=\max\{U,C\}-P_j,\qquad
l=[\min\{U,C\}-P_j]_+,\qquad d=h-l.
$$
Aqui $[x]_+=\max\{x,0\}$. Os índices $H,L$ nas receitas denotam a líder e a seguidora. Compradores de baixo tipo usam a cópia, tipos intermediários compram da seguidora e tipos altos compram da líder quando ambas vendem.

**Proposição 1.** Para $h>l>0$ o equilíbrio de Nash em preços puros é único. Com $p_H,p_L$ na ordem líder e seguidora,
$$
p_H=\frac{2hd}{4h-l},\quad p_L=\frac{ld}{4h-l},\qquad
\pi_H=\frac{4Mh^2d}{(4h-l)^2},\quad
\pi_L=\frac{Mhld}{(4h-l)^2}.
$$

**Demonstração.** Os cortes entre cópia e seguidora e entre seguidora e líder são $a=p_L/l$ e $b=(p_H-p_L)/d$. Com vendas interiores, as demandas por unidade de massa são $b-a$ e $1-b$. A líder sempre pode lucrar oferecendo um preço entre zero e $d$, mesmo contra uma seguidora gratuita. Contra qualquer preço positivo da líder, a seguidora pode vender com lucro escolhendo um preço positivo suficientemente baixo. Portanto ambas vendem com preços positivos em equilíbrio, o que requer $0<a<b<1$. As condições de primeira ordem são $2p_H=d+p_L$ e $2hp_L=lp_H$. A solução dá $a=d/(4h-l)$ e $b=(2h-l)/(4h-l)$, ambos interiores e ordenados.

Para verificar desvios globais, a demanda da líder é a parte positiva do mínimo entre $1-p_H/h$ e $1-(p_H-p_L)/d$. Para a seguidora é a parte positiva do mínimo entre $1-p_L/l$ e $(p_H-p_L)/d-p_L/l$. No intervalo de vendas positivas de cada uma, a receita é o mínimo de duas quadráticas estritamente côncavas, logo estritamente côncava. Fora dele a receita é zero. As condições interiores bastam. Multiplicar cada preço pela quantidade respectiva dá os lucros acima.

Se $h>l=0$, só a líder vende algo adicional. Seu preço é $h/2$ e seu lucro é $Mh/4$. Qualquer preço do produto redundante rende zero. Se $h=l>0$, a concorrência em bens idênticos leva a preços zero. Um preço comum positivo com vendas admite subcotação. Se o menor preço é positivo e alguma firma não vende, ela pode cobrar menos que esse preço e que $h$ para lucrar. Uma única firma a preço zero poderia elevar seu preço contra uma rival cara. Se $h=l=0$, todos os preços dão lucro zero. Nos casos de indiferença selecionamos preço zero do produto redundante.

## 3. Quem perde renda quando a China publica?

Use agora $h,l$ **antes** da publicação, $h>l>0$, e escreva $r=l/h$. Chamamos $\pi_i^j$ à receita do país $i$ sob a política $j$.

**China atrás.** Se publicar, a capacidade adicional americana cai para $d$ e os lucros passam a $Md/4$ e zero. Logo
$$
\frac{\pi_{US}^F-\pi_{US}^O}{\pi_{CN}^F-\pi_{CN}^O}
=\frac{4Md/(4-r)^2-Md/4}{Mdr/(4-r)^2}
=2-\frac r4\in(7/4,2).
$$
Cada unidade de receita sacrificada pela China elimina mais de uma unidade americana. A perda proporcional da receita de licenças é maior para a China, que perde tudo. O efeito sobre o investimento depende do restante do caixa.

**China à frente.** A publicação zera ambas as receitas. A razão entre a perda chinesa e a americana é $4/r>4$. A capacidade americana disponível sobe imediatamente de $U$ para $C$. Isso estabelece a paridade no momento da publicação, sem determinar a posição após novo treino.

**Efeito das cópias antigas.** Mantidas as capacidades correntes e $d>0$, uma cópia melhor reduz $r=(\min\{U,C\}-P)/(\max\{U,C\}-P)$, pois sua derivada em $P$ é $-d/h^2$. As receitas fechadas $4Md/(4-r)^2$ e $Mdr/(4-r)^2$ crescem em $r$. As receitas após publicação independem de $P$. Assim, uma cópia melhor reduz as perdas absolutas de ambas as firmas ao publicar. Quando $P=C<U$, renovar a mesma tecnologia nada muda. Quando $P=U<C$, a China perderia o monopólio sobre a diferença e os EUA já não têm renda de licenças a perder. As razões acima não se aplicam a denominadores nulos.

**Aproximação da fronteira.** Se $C$ sobe até $U$ com $P<U$ fixo, $r$ cresce, mas $d$ cai até zero. Por isso as perdas absolutas da abertura pela seguidora se anulam tanto em $C=P$ quanto em $C=U$ e são positivas entre os extremos. A abertura tem maior impacto sobre a receita americana em algum ponto intermediário. A comparação das razões não implica um incentivo crescente a abrir até a paridade.

## 4. Quanto o governo precisa pagar?

No exemplo inicial, com massa de compradores $M=24{,}5$, a firma chinesa ganha 1 retendo os pesos e zero publicando. Sem outro benefício privado da abertura, exigir publicação voluntária custa pelo menos 1. Sem a cópia antiga, a mesma firma poderia ganhar 2,2945 retendo os pesos. Nesse caso o governo precisa pagar mais que o dobro para que aceite abrir.

**Sequência.** Com informação completa, o governo oferece um contrato verificável $(j,s)$, $s\ge0$, ou não faz oferta. A firma chinesa aceita em empate. Recusa ou ausência de oferta implica $(F,0)$ sem segunda oferta. Empresas precificam simultaneamente, compradores escolhem e as firmas investem o caixa disponível até o teto. A transferência depende da publicação ou retenção pactuada, sem depender do preço. O critério é equilíbrio perfeito em subjogos com preços puros. O governo retém em empate e prefere a menor transferência para a mesma política.

Os caixas independentes das licenças são $L$ nos EUA e $W$ na China, não negativos. Escreva $J(x)=\min\{x,\bar I\}$, com teto $\bar I>0$. Como em M1, investir $I$ custa $I$ e rende $2I$ em valor presente até o teto. Com caixa $x$, o investimento ótimo é $J(x)$ e o valor privado é $V(x)=x+J(x)$. O benefício privado complementar da publicação $B\ge0$ não financia o treino. Como $V$ cresce estritamente no caixa, as firmas maximizam receita ao precificar, inclusive após contratos fora do caminho. A receita de licenças desta seção substitui a receita exógena anterior.

$$
A_j=J(L+\pi_{US}^j),\qquad w_j=W+\pi_{CN}^j,\qquad
N_j(s)=J(w_j+s).
$$

$A$ e $N$ são investimentos dos EUA e da China. A transferência mínima para adesão é $m_F=0$ e
$$
m_O=[V^{-1}(V(w_F)-B)-w_O]_+,
\qquad
V^{-1}(v)=\begin{cases}
[v]_+/2 & v\le 2\bar I,\\
v-\bar I & v>2\bar I.
\end{cases}
$$
A inversa acima é estendida por zero para metas negativas. Se $B=0$, então $m_O=\pi_{CN}^F$, inclusive acima do teto. Compensar a perda privada pode custar mais que repor o investimento.

## 5. Quem fica à frente depois do treino?

A regra nova é que a capacidade acessível antes do treino determina a base de cada projeto. Escreva $b_j=\max\{U,P_j\}$ para os EUA. A base chinesa é $C$ em ambas as políticas. Para uma janela comum, com computação efetiva $x$, defina
$$
T(q,x)=q+z(x),\qquad
z(x)=\begin{cases}
\max\{0,g+\beta\ln x\},&x>0,\\
0,&x=0.
\end{cases}
$$
O projeto entrega um nível com intercepto $q+g$, onde $g$ é comum, $\beta>0$ e $x$ é medido em unidades fixas. Preserva-se a melhor tecnologia acessível se o treino não a supera. Esta é uma hipótese sobre como o acesso aos pesos afeta o próximo projeto, além da cópia imediata. A comparação cobre uma janela. Não se soma repetidamente o mesmo nível de capacidade da trajetória de M5.

A China obtém $H>0$ unidades de computação por unidade de gasto, relativamente aos EUA. Assim
$$
U'_j=b_j+z(A_j),\qquad C'_j(s)=C+z(HN_j(s)).
$$
A ultrapassagem exige $C'_j>U'_j$ **antes de uma eventual decisão de publicar a próxima geração**. Se a China começa atrás, $b_j=U$ e, para qualquer contrato aceito, a condição exata é
$$
HN_j(s)>\exp\{(U-C+z(A_j)-g)/\beta\}.
$$
A igualdade dá paridade. Substituir $N_j$ pelo teto verifica se alguma transferência pode produzir liderança. Se ambos os projetos melhoram os níveis, o teste se reduz a
$$
HN_j(s)> A_j\exp\{(U-C)/\beta\}.
$$
Portanto a China pode ultrapassar com hardware inferior se investir o suficiente relativamente aos EUA. Para a extensão Box–Cox, basta substituir $\ln x$ por $f_\nu(x)=(x^{1-\nu}-1)/(1-\nu)$ para $\nu\ne1$, mantendo $z(0)=0$. Use a desigualdade de níveis diretamente. Os cancelamentos logarítmicos a seguir são específicos da base.

## 6. Quando vale a pena financiar a abertura?

O governo valoriza a posição relativa contínua da China e paga um custo fiscal convexo, como em M2. Não há prêmio discreto de liderança nem valor direto atribuído à renda da firma. A receita financia o investimento e determina a adesão.
$$
D_j(s)=C'_j(s)-U'_j,\qquad
G_j=\max_{s\ge m_j}\left\{D_j(s)-\frac{s^2}{2\kappa}\right\},
\quad \kappa>0.
$$
Nesta nota $D$ positivo significa vantagem chinesa. $\kappa$ maior torna menos custosa uma mesma transferência.

**Proposição 2.** Para obter $s_j^*$, compare o piso de adesão $m_j$ com
$$
\widehat s_j=\max\left\{m_j,\min\left\{[\bar I-w_j]_+,
\frac{\sqrt{w_j^2+4\kappa\beta}-w_j}{2}\right\}\right\}.
$$
Escolha o de maior valor para o governo. A China publica se e somente se $G_O>G_F$. A ultrapassagem em equilíbrio ocorre se $D_j(s_j^*)>0$ na política escolhida.

**Prova.** O objetivo é o máximo de duas funções, uma por conservar a tecnologia e outra por utilizar o novo treino. A primeira é máxima no piso. Antes do teto, a segunda tem derivada $\beta/(w_j+s)-s/\kappa$ e é estritamente côncava. Acima do teto só cresce o custo. A solução truncada é $\widehat s_j$. Se o caixa é zero, o ramo logarítmico nesse ponto é tomado como menos infinito. O máximo entre os dois ramos é atingido em um dos dois candidatos. Ofertas recusadas rendem o mesmo que $(F,0)$, já disponível. Para Box–Cox com $\nu\ge0$, a raiz interior satisfaz $s(w_j+s)^\nu=\kappa\beta H^{1-\nu}$, com a mesma comparação de ramos.

**Decomposição.** Escreva $Z_j=\max_{s\ge m_j}\{z(HN_j(s))-s^2/(2\kappa)\}$ e $K_C=Z_F-Z_O$. Então
$$
\boxed{G_O-G_F=z(A_F)-z(A_O)-[C-U]_+-K_C.}
$$
O custo chinês $K_C$ é não negativo. O programa fechado pode usar a mesma transferência, dispõe de ao menos tanto caixa e não tem piso obrigatório. Assim, abrir compensa se a perda americana de progresso supera a vantagem entregue pela cópia e o custo chinês de abrir. Nenhum termo de receita deve ser somado uma segunda vez.

**Corolário para a seguidora.** Quando os quatro treinos melhoram seus níveis, com $N_j=N_j(s_j^*)$,
$$
K_C=\beta\ln(N_F/N_O)+\frac{(s_O^*)^2-(s_F^*)^2}{2\kappa}.
$$
A China escolhe abrir e só ultrapassa sob abertura, comparando os dois contratos ótimos, exatamente quando
$$
\beta\ln(A_F/A_O)>K_C,\qquad
e^{(U-C)/\beta}\frac{A_O}{N_O}<H\le
e^{(U-C)/\beta}\frac{A_F}{N_F}.
$$
Acima do limite superior também ultrapassaria com o contrato fechado ótimo. Abaixo ou no limite inferior não ultrapassa abrindo. A escolha de abrir pode persistir mesmo assim. Se a conservação do nível anterior for vinculante, deve-se voltar à proposição 2.

Se o teto americano não vincula e $K_C>0$, a primeira condição equivale a
$$
L<\frac{\pi_{US}^F-e^{K_C/\beta}\pi_{US}^O}{e^{K_C/\beta}-1}.
$$
O numerador precisa ser positivo. Com ambos os investimentos americanos no teto, não há ganho por esse canal. Com apenas um no teto use $J$ diretamente.

**Corolário para a líder.** Ao abrir, a China anula a vantagem corrente $C-U$. Se $z(A_F)-z(A_O)\le C-U$, reter é ótimo mesmo sem considerar $K_C$. Em geral, abrir como líder requer $z(A_F)-z(A_O)>C-U+K_C$. A cópia perfeita impõe empate imediato, mas não impede uma nova vantagem após investimentos assimétricos. Concluir que a líder sempre fecha exigiria uma restrição adicional.

## 7. O que muda o resultado?

Fixe $U=10$, $C=9$, $M=24{,}5$, $L=1$, $W=9$, $H=1$, $\beta=4$, $\bar I=14$ e $B=g=0$. A tabela varia a cópia herdada e o custo de financiamento. Em cada política o governo escolhe o subsídio ótimo. O valor é a vantagem tecnológica menos o custo fiscal. Um valor negativo pode vencer porque a alternativa também tem custo.

**Tabela 1. Contratos e posição chinesa após uma janela de treino.** Os valores de $s$ estão em unidades de caixa e os de $D$ em unidades de capacidade. A última coluna indica a política escolhida.

| $P$ | $\kappa$ | $s_F$ | $s_O$ | $D_F$ | $D_O$ | $G_F$ | $G_O$ | Escolha |
|---:|---:|---:|---:|---:|---:|---:|---:|:---|
| 0 | 1 | 0,344 | 2,294 | −0,846 | 0,843 | −0,905 | −1,790 | Reter |
| 0 | 3 | 0,978 | 2,294 | −0,633 | 0,843 | −0,793 | −0,035 | Abrir |
| 8 | 1 | 0,385 | 1,000 | −0,427 | 0,356 | −0,502 | −0,144 | Abrir |
| 8,9 | 1 | 0,418 | 0,424 | 0,019 | 0,119 | −0,068 | 0,029 | Abrir |
| 9 | 1 | 0,424 | 0,424 | 0,119 | 0,119 | 0,029 | 0,029 | Reter |

**Primeira abertura.** Sem cópia, a China pode pagar o piso de adesão (aproximadamente 2,294) para ultrapassar, mas prefere ficar atrás quando $\kappa=1$. Se o custo fiscal do mesmo gasto cai a um terço, ele financia a primeira publicação. O investimento americano cai de 11,198 para 7,125. O chinês cai de 12,272 para 11,294. A queda proporcional americana basta para inverter a liderança.

**Renovação.** Com $P=8$ e $\kappa=1$, a perda de receita chinesa cai para 1. A americana cai para 1,875. O governo publica mesmo com menor efeito sobre a receita americana. O custo de compensar a firma chinesa caiu o suficiente para inverter a decisão. Esta diferença entre iniciar e renovar é puramente econômica. Não utiliza persistência do controle social. São comparações entre estados dados, sem supor que uma das linhas produziu a outra.

**Hardware e caixa.** Nesse caso de renovação, a ultrapassagem ocorre apenas com o programa aberto ótimo para $0{,}914868<H\le1{,}112763$ (limites arredondados). Com $H=0{,}9$ a China publica, mas permanece atrás. Fixando $H=1$, o ganho líquido de abrir se anula em $L\simeq5{,}958366$. A partir daí a redução do treino americano é insuficiente. Com caixa americano que já cobre o teto, a publicação deixa de afetar esse treino.

**Teste da liderança.** Inverta as capacidades para $C=10$, $U=9$, mantendo $P=8$. A firma chinesa exige 8 para publicar e já investe no teto sob as duas políticas. Com $\kappa=1$ o governo fecha. Alterando apenas $\kappa$ para 100, o governo abre. A cópia eleva a capacidade americana de 9 a 10, mas o investimento americano cai de 2 para 1. Os EUA terminam com 10 em vez de 11,773. Assim o governo pode aceitar perder a liderança hoje para terminar a próxima janela mais à frente. Esse exemplo extremo testa a generalidade da afirmação sobre fechar.

**Alcance.** O exercício mostra quando a próxima geração chinesa lidera. A melhor cópia pública continuará disponível. Se a China decidir publicar sua nova vantagem, os EUA alcançarão imediatamente o mesmo nível de uso. Resolver essa próxima escolha de maneira antecipada exigirá uma continuação dinâmica. A alternância política e a preferência marginal pelo regime permanecem fora desta comparação.

Os resultados completos, a rotina em R e as verificações acompanham a nota. Os dados são construídos para identificar os mecanismos e não estimam parâmetros chineses ou americanos.
