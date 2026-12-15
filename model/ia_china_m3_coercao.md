# M3. Coerção econômica e investimento com capacidade logarítmica

15/12/2026. Extensão de [M1 e M2](ia_china_m1_m2_financiamento.md). A empresa importadora compra a licença. O governo importador decide depois se cede à exigência diplomática. Essa separação, escolhida pelo autor, é o caso-base. A [solução linear anterior](linear_2026-12-15/ia_china_m3_coercao.md) é uma referência para $\nu=0$, com comprador unitário em seu primeiro exemplo.

**Resultado.** Uma concessão antecipada reduz o preço da licença na medida em que a compradora paga o custo político. No exemplo, a abertura diminui o investimento americano em menos dólares à medida que a empresa absorve mais desse custo. Ao mesmo tempo, ele cai mais em termos proporcionais. Com a logarítmica, o segundo efeito determina a perda de capacidade relativa dos EUA.

## 1. Exemplo antes da derivação

O serviço americano vale 16. A alternativa líquida vale 4 com pesos chineses fechados ($F$) e 10 com pesos abertos ($O$). Washington exige até 9 quando há disputa, que ocorre com probabilidade $\rho=1/2$. Uma suspensão após recusa lhe rende 1. O governo brasileiro aceita perder até o valor do serviço sobre a alternativa. Cede 9 em $F$ e 6 em $O$. A empresa brasileira suporta uma fração $\alpha$ do custo político. As licenças foram pagas antes da disputa. O custo da firma americana é 2.

**Tabela 1. Preços e investimentos condicionais à política chinesa.** Unidades monetárias e razões entre investimentos. Os três pares de políticas atendem ao mesmo comprador. A incidência de um quarto é hipotética.

| $\alpha$ | Preço F | Preço O | Investimento EUA F | Investimento EUA O | Queda absoluta | Razão F/O |
|---|---:|---:|---:|---:|---:|---:|
| 0 | 12 | 6 | 10 | 4 | 6 | 2,5 |
| 1/4 | 10,875 | 5,25 | 8,875 | 3,25 | 5,625 | 2,731 |
| 1 | 7,5 | 3 | 5,5 | 1 | 4,5 | 5,5 |

O ganho diplomático esperado da China é $0{,}375$ em todas as linhas. O governo evita $4{,}5-3=1{,}5$ unidade de concessão e atribui a cada unidade evitada valor $\lambda=1/4$. Antes de adicionar o custo doméstico de M4, fecha na primeira linha e abre nas duas seguintes. A [verificação em R](../quality_reports/2026-12-15_china-m1-m4-resultados.md) inclui o subsídio ótimo e o valor líquido sob as duas tecnologias.

## 2. Jogo

Todos conhecem os parâmetros. Os termos monetários estão em valor presente. Há neutralidade ao risco. A China escolhe o contrato verificável de M2. A autorização para abrir é estatal. Após recusa do contrato, a firma chinesa permanece fechada sem nova oferta. O governo pode financiar um programa fechado desde o início.

1. A empresa americana faz uma oferta individual à empresa importadora. A compradora escolhe entre a licença americana de preço $p$ e a alternativa líquida $b_j$. O governo importador não veta a compra. A firma incorpora todo o valor de uso. Se compra, paga antecipadamente. O fornecedor incorre no custo irrecuperável $c$. Ambos preferem transacionar em empate.
2. Após a compra e o investimento, há uma disputa com probabilidade $\rho$. Washington pede uma concessão $x\in[0,X]$, que rende $x$ ao governo americano e custa $x$ ao país importador. A empresa compradora suporta $\alpha x$, o restante recai sobre outros atores. Se o governo importador aceita, o serviço é mantido. Se recusa, Washington escolhe entre manter o serviço por zero ou suspendê-lo por $\theta<X$, benefício líquido da suspensão. A licença não é reembolsada e a alternativa $b_j$ continua operacional. Aceita-se a exigência em empate, Washington mantém em empate após recusa e prefere acordo em empate ao escolher a proposta.
3. Sem venda não há pressão via essa licença. Os pagamentos chineses em outros mercados, que entram no financiamento de M2, independem dessa venda. No segundo período os investimentos produzem as novas capacidades.

O governo importador compara o custo integral da concessão à perda total de serviço, pois o preço já é irrecuperável. Os interesses da compradora e da autoridade diplomática podem divergir. Com veto prévio de uma autoridade que internalizasse tudo, o governo poderia rejeitar compras que a empresa aceitaria.

## 3. Solução comercial e diplomática

Sejam $u_j=v-b_j>c$ e $q_j=\min\{X,u_j\}$. A interpretação da ameaça segue do que Washington prefere fazer após uma recusa. Se $\theta\le0$, o país rejeita qualquer exigência positiva e Washington mantém o acesso. Pedir zero é ótimo. Se $\theta>0$, a suspensão é crível. O governo importador cede até $u_j$. Washington compara o maior acordo possível $q_j$ com a suspensão. Quando o corte lhe rende mais, pode induzir recusa pedindo $X$.

| Condição após venda e disputa | Resultado | Perda da compradora $m_j^E$ | Concessão realizada $y_j$ |
|---|---|---:|---:|
| $\theta\le0$ | Acesso sem concessão | 0 | 0 |
| $0<\theta\le q_j$ | Acordo | $\alpha q_j$ | $q_j$ |
| $q_j<\theta<X$ | Suspensão | $u_j$ | 0 |

O maior preço aceito é $\hat p_j=u_j-\rho m_j^E$. A firma americana cobra esse valor se cobrir o custo. Se $\hat p_j<c$, prefere não oferecer. Como em M2, $J(x)=\min\{\bar I,x\}$ e $L$ é o caixa americano independente da licença. Defina a concessão esperada $Y_j$ e o investimento americano $A_j$ por
$$
Y_j=\rho y_j\mathbf1\{\hat p_j\ge c\},\qquad
A_j=J(L+[\hat p_j-c]_+).
$$
A concessão afeta o lucro por meio do preço. Subtraí-la outra vez do caixa duplicaria a perda. Com venda e acordo, $p_j+\alpha Y_j=u_j$. Sem venda, ou com corte em vez de acordo, $Y_j=0$. A concessão política é um dano para a China e não é uma receita da firma americana. Com $\theta\le0$ ou $\rho=0$ recupera-se M2.

Como $u_F>u_O$ e $m_j^E$ depende do resultado da disputa, as condições de venda devem ser verificadas política a política. A venda sob $O$ implica venda sob $F$. Com acordo em ambas, $\hat p$ cresce fracamente com $u$. Com corte nas duas, vale $(1-\rho)u$. Na transição de corte para acordo, a perda da compradora cai ou fica igual no limiar. Como $y_F\ge y_O$, vale $Y_F\ge Y_O$. Isso não exclui suspensão sob $O$ e acordo sob $F$.

## 4. Subsídio e escolha de política

Sejam $N_j=J(W_j+s_j^*)$, $\Delta T=[(s_O^*)^2-(s_F^*)^2]/(2\kappa)$ e $\Gamma=D_F-D_O$, com as capacidades de M2. A China maximiza $-D_j(s)-s^2/(2\kappa)-\lambda Y_j$, com $\lambda\ge0$. O subsídio de hoje só afeta a capacidade futura, portanto a solução para $s_j^*$ de M2 é válida. A vantagem de abrir antes de M4 é
$$
G=\Gamma-\Delta T+\lambda(Y_F-Y_O)
=\beta[f_\nu(A_F)-f_\nu(A_O)]-K_\nu+\lambda(Y_F-Y_O),
$$
$$
K_\nu=\beta[f_\nu(HN_F)-f_\nu(HN_O)]+\Delta T.
$$
A China abre se $G>0$. O desempate favorece $F$. Essas escolhas, a decisão da firma chinesa em M2 e as estratégias de preço, suspensão e concessão descritas acima resolvem o jogo por indução retroativa.

Na base $\nu=1$, temos $K_1=\beta\ln(N_F/N_O)+\Delta T$. O efeito de $H$ cancela. Valores de equilíbrio com investimento zero exigem a regra de continuação de M2 ou um $L>0$ explícito. Para a tabela, $L=0$ e as vendas são estritamente lucrativas sob ambas as políticas para todo $\alpha\in[0,1]$. No exemplo a condição de venda sob ambas é $\alpha\rho\le2/3$, e a fórmula logarítmica com $L=0$ exige desigualdade estrita.

## 5. Quando a incidência muda de sinal

**Proposição.** Com vendas estritamente lucrativas ($\hat p_j>c$), acordos críveis em ambas as políticas ($0<\theta\le q_O$) e investimentos americanos positivos estritamente abaixo do teto,
$$
\frac{\partial G}{\partial\alpha}
=\beta\rho\left(\frac{q_O}{A_O^\nu}-\frac{q_F}{A_F^\nu}\right),\qquad
\frac{\partial G}{\partial\rho}
=\beta\alpha\left(\frac{q_O}{A_O^\nu}-\frac{q_F}{A_F^\nu}\right)+\lambda(q_F-q_O).
$$
Isso decorre de $A_j=L+u_j-c-\alpha\rho q_j$, da derivada $f'_\nu(C)=C^{-\nu}$ e da independência de $K_\nu$ em relação a $\alpha,\rho$. Vale enquanto nenhuma restrição muda de regime. No caso linear $\partial G/\partial\alpha=-\beta\rho(q_F-q_O)$. No log, o sinal depende das concessões relativamente ao caixa que financia investimento.

Com os números da tabela, a diferença $6/A_O-9/A_F$ é $24/(A_FA_O)>0$. Assim, elevar a incidência sobre a compradora **aumenta** o incentivo da China para abrir no modelo logarítmico. A redução adicional do lucro é proporcionalmente maior quando a opção chinesa já comprimiu as margens. Com fundos externos comuns $L$, o numerador vira $24-3L$, desde que nenhum teto vincule. Na tabela, $L>8$ já violaria a condição de interior, de modo que o sinal nessa faixa exigiria rever o teto. O sinal não é uma lei geral. A força do canal pode desaparecer se ambos os investimentos atingirem o teto.

Esta proposição qualifica a interpretação anterior. A diferença entre comprador e governo continua central. A hipótese sobre a produção de capacidade determina como a perda de lucro comercial se traduz em posição tecnológica. Os intervalos de não venda da [referência linear](linear_2026-12-15/ia_china_m3_coercao.md) não devem ser transportados para a log. A aplicação com controle político está em [M4](ia_china_m4_controle.md).
