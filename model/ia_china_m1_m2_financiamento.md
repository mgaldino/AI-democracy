# Pode a China alcançar a fronteira financiando a abertura dos pesos?

14/12/2026. Primeira proposta para M1 e M2. Os países representam papéis hipotéticos. Os números são sintéticos. A escolha dos objetivos é do autor. Contratos, tecnologias de investimento e parâmetros são hipóteses de trabalho.

## Exemplo antes do modelo

Uma empresa brasileira valoriza o serviço americano em 16. Sua melhor alternativa vale 4 com o serviço chinês fechado e 10 com pesos abertos que consegue executar. A firma americana conhece esses valores e oferece um preço individual. Sua melhor oferta cai de 12 para 6 quando a China abre. O Brasil continua comprando o serviço americano. Descontado o custo de 2, o lucro que pode financiar o próximo modelo cai de 10 para 4.

A firma chinesa também perde receita. Tinha 8 em caixa e fica com 3 porque perde 5 em licenças em outros mercados. Espera ganhar 4 mais tarde em serviços complementares à abertura. Não consegue antecipar esse recebimento. Cada unidade investida hoje rende duas amanhã, em valor presente, até o limite de 14 unidades investidas. Portanto, a empresa investe todo o caixa disponível até esse limite. A transferência estatal chega hoje.

Se recusar o acordo, a firma mantém os pesos fechados e recebe 16, investindo os 8. Com abertura e uma transferência de 3, investe 6 e recebe 12 mais os 4 futuros. Aceita em empate. **Três bastam para publicar, mas faltam dois para preservar o investimento que faria sem apoio com pesos fechados.**

Os EUA começam três unidades de qualidade à frente. Quando o hardware chinês estiver disponível, cada unidade de investimento acrescentará uma unidade de qualidade em cada país. Uma distância positiva indica liderança americana. A China valoriza cada ponto de posição relativa e paga um custo de mobilizar fundos públicos igual ao quadrado da transferência dividido por 9.

**Tabela 1. Investimento e distância tecnológica ao fim do segundo período.** Cada linha usa a mesma economia. Os investimentos e a transferência estão em unidades monetárias. A última coluna mede a qualidade americana menos a chinesa.

| Política | Transferência | Investimento EUA | Investimento China | Distância final |
|---|---:|---:|---:|---:|
| Fechados, sem apoio | 0 | 10 | 8 | 5 |
| Abertos, sem apoio, se impostos à firma | 0 | 4 | 3 | 4 |
| Abertos, mínimo para aceitar | 3 | 4 | 6 | 1 |
| Abertos, mínimo para alcançar | 4 | 4 | 7 | 0 |
| Fechados, apoio ótimo condicional | 4,5 | 10 | 12,5 | 0,5 |
| Abertos, apoio ótimo condicional | 4,5 | 4 | 7,5 | −0,5 |

A segunda linha é um contrafactual de abertura obrigatória. Com publicação voluntária e sem recursos estatais, a firma recusa e prevalece a primeira linha. Nas duas últimas linhas o governo gasta o mesmo. Abrir reduz o investimento americano em 6 e o chinês em 5. A vantagem líquida de um ponto é suficiente para inverter a liderança. Na solução, a firma chinesa investe menos que os 8 originais, mas alcança uma fronteira que passou a avançar mais devagar.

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

## M2. Hardware, distância e decisão do governo

Seja $d_0>0$ a vantagem inicial americana. A China prepara o investimento agora e precisa esperar o segundo período para usar o novo hardware. Normalize o ganho americano por unidade investida em um. Seja $H>0$ a produtividade do investimento chinês quando o hardware fica disponível. Ao variar $H$, mantém-se fixo o retorno financeiro privado $2I$ para isolar a produtividade tecnológica. A distância final assinada é

$$
d_j(s)=d_0+A_j-HJ(W_j+s).
$$

O momento de disponibilidade e $H$ são exógenos. A distância entre as capacidades das duas firmas resulta do equilíbrio. A idade e a qualidade da versão efetivamente publicada ainda não são escolhas em M2.

Se $d_0+A_j>H\bar I$, alcançar a fronteira é inviável sob $j$ para qualquer transferência. Nos demais casos o financiamento mínimo para alcançar a fronteira com adesão voluntária é

$$
s_j^{alc}=\max\{s_j^{part},(d_0+A_j)/H-W_j\}.
$$

Assim, quando a paridade é tecnicamente viável, o apoio é indispensável para alcançá-la com abertura se $s_O^{alc}>0$. Mesmo com abertura compulsória, a restrição financeira impede a paridade sem apoio quando $H J(W-r)<d_0+A_O$. Essas condições são distintas da decisão de gastar.

O governo maximiza $-d_j(s)-s^2/(2\kappa)$, com $\kappa>0$ medindo a facilidade de mobilizar recursos. O custo fiscal é uma perda de oportunidade reduzida a uma função convexa. Ganhar posição continua valioso após a paridade. Não se adiciona o lucro americano perdido como um segundo benefício. Até atingir o teto de investimento, uma unidade de apoio rende $H$ e custa na margem $s/\kappa$. Depois do teto só aumenta o custo. Logo,

$$
s_j^*=\max\{s_j^{part},\min\{\kappa H,[\bar I-W_j]_+\}\}.
$$

O governo escolhe abrir se, e somente se,

$$
A_F-A_O >
H[J(W+s_F^*)-J(W-r+s_O^*)]
+\frac{(s_O^*)^2-(s_F^*)^2}{2\kappa}.
$$

Em empate mantém fechado. O status quo está incluído no conjunto de contratos fechados. A solução por indução retroativa compara políticas com a mesma oportunidade de apoio industrial. A firma antecipa os retornos privados e o governo internaliza a posição relativa.

**Quando abrir ajuda a alcançar?** Na região em que ambas as políticas têm o mesmo subsídio ótimo interior, o ganho de posição ao abrir é $A_F-A_O-Hr$. A abertura é escolhida se esse valor é positivo. Ela é decisiva para a paridade quando ainda vale $d_O(s_O^*)\le0<d_F(s_F^*)$. A primeira condição, sozinha, só garante menor distância. Se o financiamento externo americano já cobre o investimento desejado sob abertura, $A_F=A_O$. Nesse caso qualquer contrato aberto pode ser igualado ou superado pelo contrato fechado com o mesmo gasto. O governo mantém os pesos fechados.

No exemplo, $H=1$ e $\kappa=4{,}5$. Em ambas as políticas o gasto ótimo é 4,5. Alcançar com pesos fechados exigiria 5, esforço tecnicamente possível que o governo prefere não fazer. Para $3\le\kappa\le6$, com os outros parâmetros mantidos, as transferências ótimas coincidem em $\kappa$. As distâncias são $4-\kappa$ com abertura e $5-\kappa$ com fechamento. Apenas com abertura a China alcança a fronteira para $4\le\kappa<5$.

## Duas condições que podem mudar a escolha

**O governo pode voltar à mesa?** O contrato único exige que uma recusa encerre a rodada de financiamento, por exemplo porque terminou o prazo de investimento. Suponha agora que, após a recusa da abertura, ainda seja possível oferecer o contrato fechado ótimo. Esse segundo contrato é crível, pois a China prefere investir com pesos fechados a perder a rodada. No exemplo a firma passa a comparar o acordo de abertura com $2(8+4{,}5)=25$. Portanto, $2(3+s)+4\ge25$ exige $s\ge7{,}5$. A melhor oferta aberta é então 7,5. Seu valor para o governo é $3{,}5-7{,}5^2/9=-2{,}75$, igual ao do contrato fechado com 4,5. Pelo desempate o governo mantém fechado. O empate é particular aos valores escolhidos. Se apenas o ganho futuro $B$ subir de 4 para 5, a exigência cai para 7, o governo obtém $3-49/9>-2{,}75$ e volta a preferir abrir. A opção de financiar mesmo após uma recusa pode elevar o custo da abertura, sem inviabilizá-la em geral.

**Hardware.** De volta ao contrato único, mantenha $\kappa=4{,}5$. Se $H<1/2$, nem a política aberta consegue alcançar a fronteira, pois $14H<7$. A fechada exigiria $14H\ge13$. Na faixa em que $3\le4{,}5H\le6$, a vantagem de abrir é $6-5H$. Nesse intervalo, uma produtividade acima de $6/5$ inverte a escolha em favor dos pesos fechados. À medida que o hardware rende mais, aumenta o custo tecnológico de cada unidade que a firma chinesa deixa de reinvestir. Isso é uma comparação entre economias, ainda sem uma trajetória temporal de abertura e fechamento.

## Alcance

A economia do exemplo permite estudar o canal de financiamento isoladamente. O governo escolhe financiar inclusive com pesos fechados. A abertura pode valer a pena mesmo sem restaurar todo o investimento chinês, mas precisa reduzir o avanço americano o suficiente para compensar o que se perde na China. Preços de hardware, reação da oferta de crédito e o tempo necessário para desenvolver GPUs alternativas permanecem exógenos. A coerção econômica entra em M3, o custo político doméstico em M4 e a decisão de quais versões divulgar ao longo do tempo em M5. A [nota anterior sobre renovação](ia_abertura_china.md) usa um benefício de adoção dado e serve como comparação.
