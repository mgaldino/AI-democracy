# M4. Quando a abertura dos pesos ajuda o governo a controlar seus próprios agentes?

15/12/2026. Extensão de [M3](ia_china_m3_coercao.md) sob capacidade logarítmica. O autor escolheu separar a empresa que compra IA do governo que responde à pressão externa. O jogo de fiscalização é uma hipótese para discussão. Os números são sintéticos. A [versão linear](linear_2026-12-15/ia_china_m4_controle.md) é uma comparação, com outros contratos e limiares.

**Resultado.** A abertura pode facilitar a descoberta de irregularidades sem mudar de imediato a conduta dos agentes locais. Se a exposição pública for especialmente custosa para o governo central, ele pode preferir manter os pesos fechados. Quando a fiscalização independente se torna mais provável, os agentes têm incentivo para cometer menos irregularidades. O mesmo governo pode então preferir publicar os pesos. A comparação é entre ambientes com diferentes condições de uso da IA, mantendo as demais primitivas fixas.

## 1. Exemplo à mão

Uma empresa brasileira compra IA. Se houver uma disputa com Washington, o governo brasileiro decide se faz uma concessão para preservar o serviço. A empresa suporta um quarto do custo dessa concessão. Nos valores de M3, a abertura dos pesos vale **0,058964 ponto** para o governo chinês antes de contabilizar as consequências domésticas. A seção 2 mostra a conta.

Na China, uma associação de empresas pode usar a IA para conferir se uma autoridade local favoreceu um fornecedor em uma licitação. A autoridade sabe quão provável é que a associação tenha condições de verificar o procedimento, mas não sabe se ela poderá fazê-lo naquele caso nem quanto lhe custará. Uma prova torna a irregularidade pública, reverte a adjudicação e gera uma penalidade para o responsável. O centro perde 1 com uma irregularidade encoberta e 7 com uma irregularidade comprovada, já descontado o benefício da correção. Supomos por ora que a repercussão política de uma prova seja alta.

Com pesos fechados, a associação tem meios de verificar 20% dos casos. Com publicação, a capacidade potencial depende do acesso a computação, dados e pessoal qualificado. A tabela varia apenas essa capacidade. A associação ainda escolhe se vale a pena verificar. O custo de restringir a capacidade doméstica é alto neste exemplo.

**Tabela 1. Consequências sob cada política, por oportunidade de favorecimento.** As probabilidades são incondicionais. O ganho de abrir é calculado em relação ao fechamento, nas mesmas unidades de posição tecnológica de M3. As linhas de abertura descrevem o que ocorreria se a China publicasse, inclusive quando prefere fechar.

| Possibilidade de verificar | Irregularidade | Prova pública | Perda do centro | Ganho líquido de abrir | Escolha |
|---|---:|---:|---:|---:|---|
| 20% com pesos fechados | 100% | 20% | 2,2 | Referência | — |
| 20,5% com pesos abertos | 100% | 20,5% | 2,23 | +0,029 | Abre |
| 30% com pesos abertos | 100% | 30% | 2,8 | −0,541 | Fecha |
| 50% com pesos abertos | 100% | 50% | 4,0 | −1,741 | Fecha |
| 80% com pesos abertos | 62,5% | 31,25% | 2,5 | −0,241 | Fecha |
| 100% com pesos abertos | 50% | 25% | 2,0 | +0,259 | Abre |

Na última linha, a abertura produz mais provas que no fechamento (25% contra 20%), mas reduz pela metade as irregularidades e diminui a perda doméstica do centro. A comparação entre 50% e 80% mostra outro efeito. Melhor capacidade de fiscalização pode reduzir o número de escândalos observados. Para que essa comparação ocorra sob abertura efetiva nos dois ambientes, o ganho externo deve bastar para que o governo também abra no primeiro.

## 2. Da empresa compradora ao governo importador

O contrato chinês continua condicionado à política escolhida. Se a empresa chinesa recusar a oferta para publicar, fica com os pesos fechados e sem nova oferta. O governo pode financiar um programa fechado desde o início. O subsídio afeta a qualidade futura. A possibilidade de verificar um ato hoje depende das cópias atuais e não do valor do subsídio.

Na etapa comercial, a empresa importadora controla a compra e recebe o valor do serviço. O governo não pode vetar a contratação e decide sobre a concessão depois do pagamento. A empresa internaliza uma fração $\alpha$ do custo diplomático. A autoridade diplomática considera o custo nacional integral e toda a perda de serviço. O governo americano decide se suspende e a firma americana determina o preço.

Para $j\in\{F,O\}$, fechamento ou abertura, escreva $u_j=v-b_j$ para a vantagem americana sobre a opção chinesa. Seja $\rho$ a probabilidade de disputa, $X$ a exigência máxima e $\theta<X$ o ganho líquido americano de suspender o serviço após recusa. Na disputa, a perda da compradora $m_j^E$ e a concessão efetiva $y_j$ obedecem às seguintes regras, com $q_j=\min\{X,u_j\}$.

| Condição | Resultado após a compra | $m_j^E$ | $y_j$ |
|---|---|---:|---:|
| $\theta\le0$ | Ameaça sem credibilidade | 0 | 0 |
| $0<\theta\le q_j$ | Concessão | $\alpha q_j$ | $q_j$ |
| $q_j<\theta<X$ | Corte | $u_j$ | 0 |

O governo importador cede em empate. A empresa paga o custo integral de perder o serviço se houver corte. A firma americana cobra $p_j=u_j-\rho m_j^E$ se esse preço cobrir o custo $c$, com compra e venda em empate. Senão não vende. A concessão esperada é $C_j=\rho y_j\mathbf1\{p_j\ge c\}$, interpretando $p_j$ como preço máximo mesmo sem venda. O investimento americano é $A_j=\min\{\bar I,L+[p_j-c]_+\}$, com teto $\bar I$ e recursos externos $L$. O custo diplomático não se subtrai novamente do lucro.

Defina o ganho externo líquido de abertura antes do custo doméstico. Sejam $A_j$ o investimento americano e $N_j$ o chinês, $D_j$ a distância, $Y_j=C_j$ a concessão esperada de M3 e $\Delta T=[(s_O^*)^2-(s_F^*)^2]/(2\kappa)$ o gasto fiscal adicional em utilidade. Na base logarítmica,

$$
G=\underbrace{\beta\ln\frac{A_F/A_O}{N_F/N_O}}_{D_F-D_O}
-\Delta T+\lambda(Y_F-Y_O).
$$

Na generalização Box–Cox substitui-se o logaritmo ponderado pela diferença de distâncias de M2. O modelo doméstico precisa apenas do escalar $G$. Não se deve substituir capacidade por investimento bruto. O subsídio já foi reotimizado. Neste jogo o ganho externo e a perda doméstica são separáveis.

Mantêm-se $v=16$, $(b_F,b_O)=(4,10)$, $c=2$, $X=9$, $\theta=1$, $\rho=1/2$, $\lambda=1/4$, $L=0$, $\bar I=14$, $H=\beta=1$, $D_0=3$ e $\kappa=4{,}5$. O valor $\alpha=1/4$ é ilustrativo.

**Tabela 2. Continuação de M3 com empresa e autoridade diplomática separadas.** As distâncias medem a qualidade americana menos a chinesa. Os arredondamentos da tabela não entram nos testes.

| Resultado | Fechamento | Abertura |
|---|---:|---:|
| Preço americano | 10,875 | 5,25 |
| Concessão esperada integral | 4,5 | 3 |
| Investimento americano | 8,875 | 3,25 |
| Subsídio chinês | 0,527693 | 3 |
| Investimento chinês | 8,527693 | 6 |
| Distância final | 3,039920 | 2,386896 |

O benefício tecnológico vale 0,653024 ponto. O custo fiscal adicional vale 0,969060 e o ganho diplomático 0,375. Logo $G\simeq0{,}058964$. A China abre por uma margem pequena antes de contabilizar os efeitos domésticos. Com o mesmo hardware nas duas políticas, o nível de $H$ cancela nesse cálculo logarítmico. Consulte os [resultados em R](../quality_reports/2026-12-15_china-m1-m4-resultados.md).

## 3. Quem vigia a autoridade local?

O jogo acrescenta uma decisão doméstica ao contrato de M3. A [primeira nota de abertura](ia_abertura_china.md) tomava a frequência de falhas como dada. Aqui a própria autoridade escolhe sua conduta em função da probabilidade de verificação.

1. Depois da escolha de política, a capacidade efetiva de verificação $\eta\in[0,1]$ é pública. É a probabilidade de que os meios para conferir um caso estejam disponíveis. Não é a intensidade de IA do modelo sobre preferências de regime.
2. Uma autoridade local decide em segredo entre conduta regular, com retorno zero, e favorecimento indevido. O favorecimento rende $g>0$ sem prova e $-f<0$ com prova.
3. Uma associação doméstica distinta da produtora de IA descobre se tem meios de verificar o ato e observa o custo privado $z$, uniforme em $[0,1]$. Os dois sorteios são independentes entre si e da conduta. A associação não observa a conduta antes de verificar. Se puder, decide se paga $z$ para obter evidência conclusiva. A correção de uma irregularidade comprovada lhe vale 1. Não há falso positivo. Em empate verifica.
4. A prova circula entre os membros da coalizão que sustenta o centro. Por hipótese, isso torna a correção e a punição inevitáveis. Sem prova, o centro não observa a irregularidade a tempo de corrigi-la. Sua perda é zero se o ato for regular, $D>0$ se a irregularidade permanecer encoberta e $R>0$ se comprovada. O parâmetro $R$ incorpora a repercussão da descoberta e o valor da correção. A perda é medida nas mesmas unidades de $G$.

O governo pode condicionar os recursos da produtora ao lançamento, mas controlar todas as cópias depois de uma publicação externa exige recursos adicionais. A etapa local pressupõe que o centro não consiga reproduzir gratuitamente a mesma fiscalização independente dentro de um sistema fechado nem neutralizar sem custo uma prova já difundida. A distinção entre esses poderes é uma hipótese institucional central.

## 4. Equilíbrio da fiscalização

Seja $\mu$ a probabilidade de irregularidade e $\tau=g/(g+f)\in(0,1)$. A associação não recebe sinal sobre a conduta. Sua crença ao ter acesso e observar o custo é $\mu$. Verifica quando $z\le\mu$. A probabilidade de verificação condicional a uma irregularidade é $\eta\mu$. O ganho esperado de cometer a irregularidade é

$$
g-(g+f)\eta\mu.
$$

**Proposição 1.** No equilíbrio bayesiano perfeito, as probabilidades de irregularidade e de prova são

$$
\mu(\eta)=
\begin{cases}
1,&0\le\eta\le\tau,\\
\tau/\eta,&\tau<\eta\le1,
\end{cases}
\qquad
\Pr(\text{prova})=\eta\mu(\eta)^2.
$$

**Demonstração.** Se ninguém favorece, ninguém verifica com probabilidade positiva e desviar é lucrativo. Se $\eta\le\tau$, o favorecimento certo é uma melhor resposta e qualquer probabilidade menor torna o desvio estritamente vantajoso. Em $\eta=\tau$ a autoridade é indiferente, mas apenas $\mu=1$ é consistente. Se $\eta>\tau$, o favorecimento certo é estritamente desvantajoso. A indiferença exige $\eta\mu=\tau$, o que determina a mistura. Em $\eta=0$ a associação não tem como verificar e sua crença após um acesso impossível não afeta o resultado. A probabilidade de prova multiplica a frequência de desvios pela probabilidade condicional de verificação.

**Proposição 2.** A perda doméstica esperada do centro é

$$
\mathcal L(\eta)=\mu[D+(R-D)\eta\mu]=
\begin{cases}
D+(R-D)\eta,&0\le\eta\le\tau,\\
\dfrac{\tau[D+(R-D)\tau]}{\eta},&\tau<\eta\le1.
\end{cases}
$$

Abaixo de $\tau$, a derivada é $R-D$. Acima de $\tau$ é $-\tau[D+(R-D)\tau]/\eta^2<0$. No limiar, a perda é contínua e essas expressões dão as derivadas laterais. Logo a perda tem máximo interior estrito em $\tau$ se $R>D$. Quando $R\le D$, o centro nunca perde ao ampliar a capacidade de verificação. Acima do limiar a proporção de casos verificados é constante em $\tau$. A maior disponibilidade de recursos é compensada pela menor probabilidade de encontrar irregularidade. Tanto a frequência dos desvios quanto a de provas públicas caem.

## 5. Pode a China abrir no exterior e restringir o uso doméstico?

Com fechamento, a capacidade preexistente é $\eta_F$. Com publicação, a capacidade potencial é $y\in[\eta_F,1]$. O centro pode reduzi-la antes da decisão local, de forma observável, a qualquer $\eta\in[\eta_F,y]$. Para isso paga $\gamma(y-\eta)$, com $\gamma\ge0$. A política não afeta a utilidade da cópia no exterior nem o caixa das firmas. O piso $\eta_F$ representa meios que já existiam antes da publicação. Se a firma recusa abrir, vale o mesmo piso do fechamento. Assim a restrição doméstica não afeta a decisão de participação da firma. O custo é separado da despesa de investimento e não partilha um teto orçamentário com ela.

**Proposição 3.** O governo publica os pesos se e somente se

$$
G>
\underbrace{\min\{\mathcal L(y)-\mathcal L(\eta_F),\ \gamma(y-\eta_F)\}}_{\text{custo doméstico incremental mínimo}}.
$$

**Demonstração.** Sob abertura, o centro minimiza $\mathcal L(\eta)+\gamma(y-\eta)$. Até $\tau$ a função é afim. Acima de $\tau$ decresce estritamente. Uma extremidade do intervalo viável é ótima. Removendo a perda de base $\mathcal L(\eta_F)$, os dois valores são o custo de deixar a capacidade chegar a $y$ e o de mantê-la no piso. O centro prefere menos restrição em empate, inclusive se houver um trecho plano. Em empate entre políticas de publicação escolhe fechar. Como a perda doméstica independe do subsídio dentro de cada política, a maximização em $s$ permanece a de M2. A solução junta as melhores respostas internacionais de M3 e o equilíbrio da fiscalização após cada capacidade anunciada.

Se $\gamma=0$, o governo consegue pelo menos reproduzir o controle do caso fechado. Com $G>0$, sempre abre. Se também puder reproduzir gratuitamente qualquer capacidade de fiscalização da abertura mantendo os pesos fechados, a melhor perda doméstica será a mesma sob as duas políticas, desde que ambas permitam escolher o mesmo intervalo a custo zero. O mecanismo depende de uma diferença real de oportunidades entre as políticas.

### Condições para abrir, fechar e voltar a abrir

Considere $G>0$, $R>D$ e $\eta_F<\tau$. Escreva $T=\mathcal L(\eta_F)+G$. Sem restrição doméstica, há um intervalo de fechamento de largura positiva entre duas regiões de abertura se e somente se

$$
\mathcal L(1)<T<\mathcal L(\tau).
$$

As duas raízes de $\mathcal L(y)=T$ são $y_1=\eta_F+G/(R-D)$ e $y_2=\tau\mathcal L(\tau)/T$. Com controle de custo $\gamma>0$, fechar exige também $\gamma(y-\eta_F)\ge G$. Assim o intervalo de fechamento é

$$
\left[\max\{y_1,\eta_F+G/\gamma\},\, y_2\right],
$$

vazio se o limite inferior exceder o superior. Para haver largura positiva exige-se $\gamma>G/(y_2-\eta_F)$. As igualdades selecionam fechamento nos pontos de indiferença. O resultado é estática comparativa na capacidade potencial de uso doméstico, sem mudança de política no tempo dentro de uma mesma partida.

No exemplo, $g=f=D=1$, $R=7$ e $\eta_F=1/5$. A perda vale $1+6\eta$ até $1/2$ e $2/\eta$ depois. Com $G\simeq0{,}058964$, $T\simeq2{,}258964$. Os limites a seguir estão arredondados. As igualdades referem-se às expressões exatas.

**Tabela 3. Decisão do centro conforme o custo de separar os mercados.** O governo abre fora da faixa indicada.

| Custo unitário de restringir o acesso | Faixa de fechamento em $y$ |
|---|---|
| 7 | $[0{,}209827,\ 0{,}885362]$ |
| 3 | $[0{,}219655,\ 0{,}885362]$ |
| $G/(y_2-\eta_F)\simeq0{,}086033$ | Apenas $y_2$, por empate |
| Menor que o custo crítico | Nenhuma |

Em $y=1/2$, preservar o piso custa $0{,}3\gamma$. Com $\gamma=7$, custa 2,1 e expor-se custa 1,8 a mais que no fechamento. Com $\gamma=3$, o controle é preferível se houver publicação, mas ainda custa 0,9. O governo fecha nos dois casos. A conclusão de abertura com controle em $\gamma=3$ pertencia à tecnologia linear. A opção de restringir ainda muda a escolha para $y$ entre os dois limites inferiores da tabela 3.

A incidência importa. Em $y=0{,}3$ e $\gamma=7$, o custo incremental é 0,6. Com $\alpha=1/4$, a China fecha. Com $\alpha=1$, o ganho de M3 é aproximadamente 0,759129 e a China abre. As autoridades diplomáticas continuam respondendo pelo custo integral nos dois casos. A mudança vem da precificação da licença e do retorno tecnológico do investimento.

## 6. A conclusão depende de autoridades locais idênticas?

Substitua o tipo comum por uma autoridade que conhece sua tentação privada $t$, uniforme em $[0,1]$, independente dos demais sorteios. O ganho sem prova é $t$ e o retorno com prova é $-(1-t)$. A associação não observa o tipo. A autoridade comete a irregularidade quando $t>\eta\mu$, com empate irrelevante para as probabilidades. Logo $\mu=1-\eta\mu$ e

$$
\mu(\eta)=\frac1{1+\eta},\qquad
\mathcal L(\eta)=\frac{D+R\eta}{(1+\eta)^2},\qquad
\mathcal L'(\eta)=\frac{R-2D-R\eta}{(1+\eta)^3}.
$$

Agora a dissuasão começa imediatamente. Um máximo interior em $(0,1)$ requer $R>2D$. A substituição também muda a perda de base. É preciso refazer a conta de controle para essa distribuição.

Com $D=1$, $R=7$, $\eta_F=1/5$ e $\gamma=7$, a derivada da perda é no máximo $25/12$ nessa faixa. Restringir nunca compensa. A perda sobe de $5/3$ até $49/24$ em $5/7$ e depois cai para 2 em $y=1$. O custo incremental máximo é $3/8$. No caso logarítmico com $\alpha=1/4$, o ganho externo é menor que $1/3$. Há uma mudança de abertura para fechamento na parte crescente. A China não volta a abrir na parte decrescente.

Para que haja duas inversões estritas, basta $1/3<G<3/8$. Esse intervalo é atingível. Na economia da tabela 2, $G(\alpha)$ cresce continuamente de cerca de $-0{,}029329$ a $0{,}759129$, como mostra M3. Para obter exatamente $G=7/20$, defina $\xi=\exp(K_1-1/40)$ com $K_1$ de M3 e escolha $\alpha=(4\xi-10)/(3\xi-9/2)$. A China fecha entre $(89-6\sqrt{15})/121$ e $(89+6\sqrt{15})/121$, inclusive, e abre fora. O exemplo é uma construção analítica. A derivação dessa variante não faz parte da grade numérica do script.

## 7. Interpretação e limites

- **Controle da firma e controle da informação.** A capacidade de condicionar o subsídio à publicação não resolve se o centro consegue controlar o uso de cópias por outros agentes. A separação entre mercados é uma escolha custosa nesta especificação.
- **Autoridade central e agente local.** Há um problema de delegação. A autoridade central não observa o ato em tempo hábil. A defesa política de divulgar pesos pela dissuasão perde força se o próprio centro puder monitorar os agentes de modo equivalente sem permitir fiscalização independente. A prova pública precisa gerar consequências mesmo quando o centro preferiria ocultá-la. A associação precisa ter interesse em produzi-la. São hipóteses substantivas.
- **Regime.** O jogo identifica incentivos de um governante com poder de condicionar o financiamento. A lógica de exposição e dissuasão também pode operar em democracias. O parâmetro $R$ não é uma medida de autoritarismo. O modelo ainda não compara preferências de regime da mesma elite.
- **Tempo.** A capacidade $y$ é uma oportunidade de uso doméstico hoje. A defasagem tecnológica continua sendo objeto distinto. Em M5 será preciso explicitar como o estoque já divulgado altera a capacidade sob fechamento e o acesso no exterior. Não se pode atribuir ao fechamento de uma nova geração o poder de recolher cópias antigas.
