# M1–M2. Pode a China alcançar a fronteira financiando a abertura dos pesos?

15/12/2026. O autor adotou capacidade logarítmica como base e Box–Cox como generalização. $H$ mede computação efetiva por dólar na China em relação aos EUA. O contrato estatal condiciona o pagamento à política escolhida. Países e parâmetros são ilustrativos. A [versão linear](linear_2026-12-15/ia_china_m1_m2_financiamento.md) é um caso particular.

**Resultado.** Com a tecnologia logarítmica, importa quanto o investimento de cada lado encolhe proporcionalmente. Uma melhora do hardware chinês reduz a distância tecnológica nas duas políticas. Por si só, ela não muda a escolha de abrir os pesos, mesmo com transferências ótimas.

## 1. Exemplo antes do modelo

Uma empresa brasileira valoriza o serviço americano em 16. A alternativa chinesa líquida vale 4 com pesos fechados e 10 com pesos abertos. O vendedor americano conhece esses valores. O Brasil segue comprando dele, mas o preço cai de 12 para 6. Descontado o custo de 2, o financiamento americano disponível para o próximo modelo cai de 10 para 4.

A empresa chinesa dispõe de 8 se mantiver os pesos fechados e 3 se abrir, porque perde licenças em outros mercados. A publicação gera um retorno futuro de 4 em serviços complementares. A firma não pode antecipá-lo. Cada unidade investida rende duas em valor presente até um teto de 14. Sem acordo, a firma recebe 16 investindo 8. Para aceitar abrir, exige pelo menos 3 de transferência. Então investe 6 e recebe 12 mais 4. Repor integralmente o investimento original exigiria 5.

**Tabela 1. Mesma economia monetária com tecnologias diferentes.** Use $\beta=1$, $H=1$, $D_0=3$, $\kappa=4{,}5$. Cada par mostra fechamento e abertura, nessa ordem. A distância é a capacidade americana menos a chinesa.

| Tecnologia | Subsídio ótimo | Investimento chinês | Distância final | Escolha |
|---|---|---|---|---|
| Linear, comparação | 4,5 e 4,5 | 12,5 e 7,5 | 0,5 e −0,5 | Abre |
| Logarítmica | 0,528 e 3 | 8,528 e 6 | 3,159 e 2,595 | Fecha |

Com os investimentos antigos mantidos fixos, o ganho tecnológico seria $\ln(1{,}5)$. Reotimizando, o governo gastaria mais para abrir do que para fechar. O benefício tecnológico é positivo, porém o custo fiscal adicional o supera. O requisito da firma é vinculante na abertura. O governo escolhe fechar. A escala da capacidade e o intercepto são convenções do exemplo. O contraste não calibra uma unidade de capacidade em nenhuma das tecnologias. Veja as [contas reproduzíveis](../quality_reports/2026-12-15_china-m1-m4-resultados.md).

## M1. Preço e financiamento

Há dois períodos e informação completa. No primeiro, o governo chinês pode manter o status quo ou oferecer um contrato $(j,s)$ com política $j\in\{F,O\}$, pesos fechados ou abertos, e transferência $s\ge0$ contingente à política verificável. A empresa detém os pesos e pode recusar. O governo controla a autorização de publicação. Após recusa, vigora $F$ sem transferência, sem nova oferta. A firma americana observa a política implementada, oferece o preço e o importador escolhe o serviço. Ambas investem após o recebimento das receitas. No segundo período, amadurecem os investimentos e aparecem as novas qualidades. As firmas aceitam os contratos em empate e o importador escolhe o serviço americano em empate.

Para o importador, $v$ é o valor do serviço americano e $b_j$ é a alternativa líquida dos custos de licença, execução e adaptação. Suponha $0\le b_F<b_O<v-c$, com $c$ o custo americano. Os termos da alternativa chinesa são dados nesta etapa. O importador aceita quando $v-p\ge b_j$. A melhor oferta é $p_j=v-b_j$, com lucro $\pi_j=v-c-b_j$. A vantagem da abertura para o usuário independe de trocar de fornecedor.

Cada firma dispõe de caixa $x\ge0$, sem captação adicional além da já incluída no caixa. Pode reter $x-I$ e obter retorno bruto descontado $2I$ com $0\le I\le\min\{\bar I,x\}$. Usa-se o mesmo teto $\bar I>0$ por simplicidade e supõe-se $c\ge0$. O investimento ótimo é $J(x)=\min\{\bar I,x\}$ e o valor privado é $P(x)=x+J(x)$. A tecnologia é uma forma reduzida para projetos rentáveis com escala limitada. Não há competição adicional no período terminal.

- Nos EUA o caixa é $L+\pi_j$, onde $L\ge0$ representa fundos independentes da venda. O investimento é $A_j=J(L+\pi_j)$. Cai estritamente com abertura se $L+\pi_O<\bar I$.
- Na China o caixa é $W_j+s$, com $W_F=W$ e $W_O=W-r\ge0$. A perda $r>0$ vem de licenças em outros mercados, pois no mercado disputado a venda é americana nas duas políticas. A abertura traz também um ganho privado futuro $B\ge0$ que não pode ser dado em garantia. O valor da firma é $P(W_j+s)+B\mathbf1\{j=O\}$. No exemplo $L=0$, $W=8$, $r=5$, $B=4$ e $\bar I=14$.

O financiamento mínimo para a participação da firma é $s_F^{part}=0$ e

$$
s_O^{part}=\min\{s\ge0:P(W-r+s)+B\ge P(W)\}.
$$

Existe porque $P$ é contínua, estritamente crescente e $s=r$ sempre basta. Se $W\le\bar I$, então $s_O^{part}=[r-B/2]_+$, onde $[x]_+=\max\{x,0\}$. Condicional à publicação, o mínimo de caixa adicional para preservar o investimento fechado sem subsídio é $s_O^{rep}=[J(W)-(W-r)]_+$. Com adesão voluntária, o mínimo que atende às duas exigências é $\max\{s_O^{part},s_O^{rep}\}$. Para preservar o investimento fechado com o mesmo subsídio seria necessário que ambos já atingissem o teto, dado $r>0$. Se $B=0$ e $W\le\bar I$, aceitar abrir já exige repor toda a perda de caixa. O retorno futuro não antecipável separa os dois limiares no exemplo.

Em M1, a decisão privada continua sendo determinada pelo retorno monetário do projeto. A capacidade tecnológica em M2 entra na utilidade do governo. A hipótese de retorno privado constante isola o efeito do caixa e pode ser relaxada depois. A importância da distinção entre firma compradora e governo importador aparece em [M3](ia_china_m3_coercao.md).

## M2. Gasto, computação e capacidade

Em uma janela comum de treinamento, normalize o gasto e a computação por unidades de referência fixas. Escreva $A_j=J(L+\pi_j)$ para investimento americano e $N_j(s)=J(W_j+s)$ para investimento chinês. As quantidades de computação efetiva são números adimensionais $C_{US}=A_j$ e $C_{CN}=H N_j(s)$, com $H>0$. Um $H$ menor que 1 significa que um dólar compra menos computação efetiva na China. Para realizar o mesmo treinamento, o país precisa de mais recursos, mais tempo ou ambos. Aqui o tempo é comum. O hardware fica disponível no segundo período, sem escolha endógena de sua data.

Para distinguir curvatura de risco diplomático $\rho$ e interceptos da incidência $\alpha$, use $\nu$ e $a_i$. A capacidade de cada nova geração é um **nível** $Q_i=a_i+\beta f_\nu(C_i)$, com $\beta>0$, $\nu\ge0$ e
$$
f_\nu(C)=
\begin{cases}
\ln C,&\nu=1,\\
(C^{1-\nu}-1)/(1-\nu),&\nu\ne1.
\end{cases}
$$
Com $D_0=a_{US}-a_{CN}>0$, a distância é
$$
D_j(s)=D_0+\beta[f_\nu(A_j)-f_\nu(HN_j(s))].
$$
$D_0$ é a vantagem a igual computação. Não se acrescenta o nível de uma geração à capacidade já acumulada. Para comparar datas em M5, deve-se usar a diferença de níveis ou modelar a evolução dos interceptos. Em $\nu=0$ a constante cancela. As comparações analíticas usam computação estritamente positiva. Se uma firma não investe, conserva um nível anterior $Q_i^{ant}$ dado e finito, sem treinar uma geração. Essa regra completa histórias fora do caminho de equilíbrio, inclusive recusa de uma licença americana. Quando não há treino em equilíbrio, comparar o nível herdado diretamente em vez de extrapolar as fórmulas de razão a zero. Assumimos $W>r$ e, se o lucro americano for zero, exigimos $L>0$ para usar as expressões de treinamento. No exemplo com $L=0$, as vendas de equilíbrio são estritamente lucrativas nas duas políticas. Não substituímos $\ln C$ por $\ln(1+C)$.

### Transferência e opção de recusa

A China maximiza $-D_j(s)-s^2/(2\kappa)$, $\kappa>0$. Ganhar liderança também tem valor. A condição de participação de M1 continua valendo porque o retorno privado foi mantido. Antes do teto, o benefício marginal do gasto é $\beta H^{1-\nu}(W_j+s)^{-\nu}$ e o custo marginal é $s/\kappa$. Acima do teto o benefício marginal é zero. A concavidade estrita pelo custo fiscal dá um ótimo único. Escreva $h_j=[\bar I-W_j]_+$ e $\tilde s_j$ para a raiz positiva de
$$
\tilde s_j(W_j+\tilde s_j)^\nu=\kappa\beta H^{1-\nu}.
$$
O lado esquerdo parte de zero e cresce sem limite. Para cada política,
$$
s_j^*=\max\{s_j^{part},\min\{h_j,\tilde s_j\}\},\qquad
\tilde s_j^{\log}=\frac{\sqrt{W_j^2+4\kappa\beta}-W_j}{2}.
$$
Se o piso exceder o teto de investimento adicional, o governo transfere o piso para obter a adesão. Na solução logarítmica o subsídio não depende de $H$.

Por decisão do autor, a oferta para abrir não é seguida por financiamento fechado após recusa. No contrafactual com segunda oferta, a firma compara o acordo a $P(W+s_F^*)$. Assim substitui-se o piso por $\min\{s\ge0:P(W-r+s)+B\ge P(W+s_F^*)\}$ e repete-se a maximização. No exemplo logarítmico o piso passa a $3+s_F^*$, também vinculante. A China continua preferindo fechar em M2. Não vale o empate do exemplo linear.

### Paridade

Defina $t_j=f_\nu(A_j)+D_0/\beta$. Para alcançar a fronteira é necessário e suficiente que $f_\nu(H\bar I)\ge t_j$ para alguma transferência finita em regime $j$. Quando viável, o mínimo com adesão voluntária é
$$
s_j^{alc}=\max\{s_j^{part}, f_\nu^{-1}(t_j)/H-W_j\}.
$$
A inversa vale $\exp(t)$ na log e $[1+(1-\nu)t]^{1/(1-\nu)}$ para $\nu\ne1$ no interior da imagem. Se $\nu>1$ e $t_j\ge1/(\nu-1)$ nem computação finita arbitrariamente alta basta. Na log, alcançar em equilíbrio exige
$$
H\ge H_j^{alc}=\frac{A_j e^{D_0/\beta}}{N_j(s_j^*)}.
$$
Com $H=1$ no exemplo log, nem investir até o teto permite a paridade. Isso decorre dos parâmetros ilustrativos, sobretudo da relação $D_0/\beta$.

### Benefício tecnológico e valor líquido

Use $N_j=N_j(s_j^*)$ e $\Delta T=[(s_O^*)^2-(s_F^*)^2]/(2\kappa)$. A China abre em M2 se e somente se $\Gamma-\Delta T>0$, com $\Gamma=D_F(s_F^*)-D_O(s_O^*)$. Em empate fecha. Para a log,
$$
D_j=D_0+\beta\ln\frac{A_j}{HN_j},\qquad
\Gamma=\beta\ln\frac{A_F/A_O}{N_F/N_O}.
$$
O benefício tecnológico bruto é positivo se a queda proporcional do investimento americano exceder a chinesa. O termo $\beta\ln H$ na utilidade é comum às políticas. Como os conjuntos factíveis e os retornos privados não mudam com $H$, ele cancela também depois da otimização. A conclusão vale com segunda oferta logarítmica porque o piso de participação também permanece constante em $H$.

Mantendo investimentos fixos na Box–Cox,
$$
\frac{\partial\Gamma}{\partial H}=-\beta H^{-\nu}(N_F^{1-\nu}-N_O^{1-\nu}).
$$
Com oferta única, a mesma expressão é a derivada do **valor líquido otimizado** pelo teorema do envelope. Para o benefício bruto reotimizado, seria preciso incluir as respostas dos investimentos. Com $N_F>N_O$, o sinal é negativo para $\nu<1$, nulo na log e positivo para $\nu>1$. Se $N_F=N_O$, a expressão é zero. Uma segunda oferta com piso que muda com $H$ requer ajustar o envelope.

Logo o corte $H=1{,}2$ do exemplo linear não se aplica à base logarítmica. Em M5, uma eventual mudança de política com a aproximação da fronteira precisa de outro canal, por exemplo uma alternativa comercial que dependa da distância ou um prêmio por alcançar a liderança.

### Escopo da evidência

[Ruan et al., figura 3](https://arxiv.org/html/2405.10938v1#S3) documentam associação da primeira componente de capacidade com o log da computação dentro de famílias comparáveis. [Kaplan et al.](https://openai.com/index/scaling-laws-for-neural-language-models/) estudam a perda de entropia cruzada, outra variável. Consultas em 15/12/2026. Esses trabalhos não identificam o retorno causal de gasto total em pesquisa e desenvolvimento. Não foram usados para calibrar $\beta$.
