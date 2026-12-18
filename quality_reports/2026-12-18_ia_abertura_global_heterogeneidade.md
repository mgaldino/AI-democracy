# A mesma abertura pode deslocar contratos em sentidos opostos

**Exploração para decisão de Manoel, 18/12/2026.** Nesta ilustração, a China só publica porque a abertura reduz concessões também em mercados onde os fornecedores americanos perdem clientes. Washington prefere a publicação porque o ganho no outro grupo compensa essa perda. Só Pequim decide, mas os dois governos preferem a abertura. O exemplo é sintético e fica fora do manuscrito.

Base de comparação em [The model e A.4–A.7](../ia_diffusion.Rmd), versão 691216d4c439, e [contas da Figura 2, coluna de um parâmetro](2026-12-18_ia_reacao_contas.md). A álgebra abaixo usa os limites e a raiz já arquivados. A [exploração geral](2026-12-18_ia_abertura_global_exploracao.md) trata das condições de agregação.

## Uma publicação, decisões políticas por parceiro

Pequim escolhe entre reter e financiar uma única publicação, antes das compras e da eleição. O desenvolvedor perde a receita mundial de exclusividade $R$ uma vez. Se houver publicação recebe $t=R$. O custo nacional $C=(1+\phi)R$ entra uma vez. Considero mercados com a mesma massa de compradores e os mesmos parâmetros, exceto pela média $\mu_i$ do valor que Washington atribui ao alinhamento local. Cada tipo de país pode representar um conjunto de mercados. Os pesos são frações do número de mercados. Pagamentos globais e o custo total de publicação estão em unidades por mercado do universo fixo. Equivalentemente, com 100 mercados de uma unidade cada, a perda total antes da normalização é 10 e o custo total é 12. Esta normalização é uma escolha de escala para a ilustração, sem estimativa de custo mundial.

Washington pode impor e dispensar exigências separadamente. Não há restrição conjunta nem efeitos cruzados dos demais mercados sobre a tecnologia, as sanções ou as concessões. Os valores esperados são aditivos. Uma eleição comum é compatível com a soma mesmo com choques correlacionados, desde que se conservem as distribuições marginais e a informação relevante a cada escolha. Em particular, nenhuma decisão anterior em outro mercado revela o custo de recuar antes da exigência local. Admite-se a mesma informação do jogo bilateral. O conjunto de oportunidades de escolha é comum sob cada regime. Não há publicação seletiva país a país.

Escreva $g_i=v(A_{Fi}-A_{Oi})$ e $h_i=m(n_{Oi}-n_{Fi})+V_{Oi}-V_{Fi}$ por mercado. Para pesos $w_i$ que somam um, Pequim financia se $\sum_i w_i g_i>C$ e Washington prefere a publicação se $\sum_i w_i h_i>0$. Pequim retém no empate. Washington não tem veto. A comparação cabe a cada par de vetores de continuações, aqui únicos. Lucro dos fornecedores americanos é outro objeto, $\Pi_{ji}=mn_{ji}(1-q_{ji})$.

## Um parâmetro político basta

Tome o ponto da direita da Figura 2. Use $b_F=0.628$, $\ell_F=0.50$, $b_O=0.56$, $\ell_O=0.36$, $c=0.50$, $m=\bar z=1$, $Z$ uniforme, $\varepsilon$ uniforme em $[-0.05,0.05]$, $v=0.60$ e $C=0.12$. Mantenha os demais elementos de A.7. As colunas de ganho abaixo são por mercado antes do custo comum.

**Tabela 1. Escolhas em cada mercado com pesos fechados e abertos, nessa ordem.** As participações medem a fração de firmas que contrata o serviço americano para a tarefa. O alinhamento é o acréscimo esperado de concessões.

| Média | Exigência | Participação | Alinhamento | $g_i$ | $h_i$ |
|-------|------------------|-----------------|-----------------|----------:|-----------:|
| 0,35 | Nunca, nunca | 62,8% → 56% | 0 → 0 | 0 | −0,0680 |
| 1,50 | Sempre, nunca | 40% → 56% | 0,24 → 0 | 0,1440 | +0,0432 |
| 2,00 | Sempre, sempre | 40% → 37,19% | 0,24 → 0,16819 | 0,04309 | −0,18034 |

Na linha baixa, A.5 dá $T_F>0.50$. Para a alternativa aberta, $T_O$ cresce no intervalo $[0.20,0.56]$ por A.7 e $T_O(0.20)>1.38$. O maior valor eleitoral é 0,40. Logo não há exigência e ambas as escolhas de fornecedor são únicas em agregado. A linha intermediária é A.7.

\newpage

Na linha alta, o menor valor eleitoral é 1,95. A.5 dá $\max T_F<1.42$. A.7 dá

$$
\max T_O=T_O(0.56)=\frac{(1-0.177408)0.4032}{0.177408}<1.87.
$$

Logo toda administração prefere exigir alinhamento em ambos os regimes, em qualquer previsão admissível. A raiz de 37,19% que no mercado intermediário requeria impor uma restrição agora decorre da escolha ótima de Washington. A unicidade decorre da monotonicidade de $n+Q$ em A.5 e A.7. Sob abertura $0.37192<n_H<0.37193$, $a_H=0.72n_H(1-n_H)\simeq0.16819$ e $q_H\simeq0.52244$. O parceiro concede menos e a menor base de clientes torna o corte menos custoso para Washington. Assim, aumentam tanto a chance de falhar na certificação quanto a de sofrer um corte após a falha. A proteção direta não basta para compensar a concorrência. Na linha alta

$$
g_H=0.60(0.24-a_H),\quad
h_H=n_H+2a_H-(1-a_H)(n_H-n_H^2/2)-[0.40+2(0.24)-0.76(0.32)].
$$

Assim $0.0430<g_H<0.0432$ e $-0.181<h_H<-0.180$. A parcela de firmas que troca o serviço americano pela alternativa chinesa é a massa de tipos entre $n_H$ e 0,40. No grupo intermediário, tipos entre 0,40 e 0,56 fazem a troca oposta, sob os mesmos tipos nas duas políticas. A demanda pela opção chinesa inclui o serviço hospedado. O jogo não determina quantos dos que a escolhem executam a cópia localmente.

## Exemplo mundial com dois grupos

Suponha 82 mercados intermediários e 18 de valor alto. O grupo de valor baixo acima serve apenas de comparação. A parcela mundial de contratos americanos passa de 40% para $0.82(0.56)+0.18n_H\simeq52.61\%$. Sob abertura a exigência persiste nos 18 mercados de alta valoração. Em cada um deles a participação americana cai.

* **Pequim.** Os intermediários contribuem $0.82(0.144)=0.11808<0.12$. O outro grupo acrescenta $0.18g_H\simeq0.00776$. Ganho líquido mundial de cerca de 0,00584. Sem a redução das concessões no grupo de alta valoração o financiamento não ocorreria, mantendo os demais termos e o custo mundial fixos. O grupo intermediário também é indispensável.
* **Washington.** Os intermediários contribuem $0.82(0.0432)=0.035424$. O outro grupo subtrai aproximadamente 0,03246. Ganho líquido mundial de cerca de 0,00296, estritamente positivo mesmo pelo limite inferior $0.035424-0.18(0.181)>0$. Só os intermediários fornecem ganhos a Washington.

Para peso intermediário $w$ e peso alto $1-w$, ambos preferem estritamente a abertura se e somente se

$$
w>\max\left\{\frac{0.12-g_H}{0.144-g_H},\frac{-h_H}{0.0432-h_H}\right\}.
$$

Para que o ganho político nos mercados de alta valoração seja indispensável ao financiamento, acrescente $0.144w\le 0.12$, isto é, $w\le5/6$. Os limites estritos no exemplo garantem uma vizinhança com a mesma conclusão. O exercício mantém o custo total e o universo fixos. Desligar a contribuição de um grupo não equivale a recalcular o custo de uma publicação parcial.

## Limites para a interpretação

As linhas da Tabela 1 original usam outra tecnologia, $\ell_O=0.25$. Elas são comparações bilaterais com o custo já deduzido na última coluna. A análise acima parte das funções de pagamento, sem somar os ganhos líquidos bilaterais. A Figura 2 usa $\ell_O=0.36$ no extremo que permite a inversão da demanda com alta valoração. A diferença entre os mercados desse exemplo é apenas política. A ordenação por $\mu_i$ não identifica países concretos nem autoriza selecionar equilíbrios. As três linhas são exemplos de regimes com unicidade, sem pretensão de classificar todas as médias intermediárias.
