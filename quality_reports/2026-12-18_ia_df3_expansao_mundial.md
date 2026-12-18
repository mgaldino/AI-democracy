# Uma publicação mundial, escolhas opostas de fornecedor

**Discussão de DF3 | 18 de dezembro de 2026.** A reação de Washington pode ser indispensável à expansão mundial dos contratos americanos mesmo quando não inverte o sinal da mudança em nenhum país. A demonstração usa a Proposição 2 do [artigo](../ia_diffusion.Rmd), com a tecnologia da Tabela 1 e adoção única. Todos os valores são exemplos teóricos. A participação mede contratos iniciais entre firmas que já usam IA para a tarefa.

## Dois países idênticos, salvo o valor político do alinhamento

Cada país tem massa unitária de compradores. As firmas enfrentam a mesma tecnologia e os mesmos preços. A perda por interrupção com a cópia local é 0,25 em ambos. As médias do valor de alinhamento para Washington são 0,35 e 1,38. O choque eleitoral comum é uniforme em $[-0{,}05,0{,}05]$.

**Tabela 1. Participação americana entre compradores da tarefa.** As duas colunas da direita pressupõem publicação. Na terceira coluna, Washington mantém em cada país a decisão de exigir ou dispensar certificação que tomaria com os pesos fechados. O parceiro ainda escolhe o alinhamento e Washington ainda decide sobre exceções após uma falha.

| Mercado | Pesos fechados | Abertura com decisão mantida | Abertura com escolha ótima |
|----------------------|--------------:|---------------------------:|------------------------:|
| Baixo valor | 62,80% | 56,00% | 56,00% |
| Valor intermediário | 40,00% | 43,64% | 56,00% |
| **Mundo** | **51,40%** | **49,82%** | **56,00%** |

No primeiro país não há exigência a abandonar. A concorrência custa aos fornecedores americanos 6,8 pontos percentuais. No segundo país eles ganham 3,64 pontos mesmo que a exigência continue. Esse ganho é insuficiente para compensar a perda no primeiro. Quando Washington desiste da exigência, o ganho no segundo país sobe para 16 pontos. O saldo mundial passa de $-1{,}58$ para $+4{,}60$ pontos.

## Por que os dois governos preferem a publicação

Pequim paga uma vez pela perda de exclusividade mundial. O custo nacional total é $C=(1+\phi)R=0{,}12$, em unidades da soma dos dois mercados. O ganho político bruto vem do segundo país. Ao evitar 0,24 de alinhamento, Pequim ganha $0{,}60(0{,}24)-0{,}12=0{,}024$ líquidos. O primeiro país recebe acesso à cópia mesmo sem contribuir para o financiamento.

Washington perde 0,068 no primeiro país. No segundo, o valor de poder exigir alinhamento cai de $0{,}24(1{,}38)-0{,}76(0{,}32)=0{,}088$ para zero. Como o acréscimo nas margens sobre contratos iniciais é de 0,16, o ganho do governo nesse país é 0,072. Washington ganha **0,004** na soma. O lucro agregado das empresas americanas varia em $-0{,}068+0{,}3424=0{,}2744$. Esses valores são totais, enquanto a participação mundial usa a média dos dois mercados.

Sob a regra da terceira coluna, a concessão no segundo país seria $a^C=r_O(1-r_O)/2\simeq0{,}123$. O benefício bruto chinês seria aproximadamente $0{,}60(0{,}24-0{,}123)=0{,}0702<C$. Antecipando essa regra, Pequim reteria os pesos. A participação observada sob essa regra seria 51,40%. Os 49,82% isolam a demanda, condicionalmente à publicação.

\newpage

# Como inserir a agregação após a Proposição 2

Uma oferta chinesa e uma publicação indivisível antecedem as decisões de compra. Cada parceiro enfrenta uma decisão americana própria sobre certificação e exceção. Os pagamentos são aditivos. Não há orçamento comum de exceções, custo único de recuar, concessão compartilhada nem informação adicional sobre o custo de recuar antes das decisões locais. Uma eleição comum é compatível com essas hipóteses. Assim, as condições bilaterais de compra, concessão e suspensão continuam válidas. A extensão dispensa nova solução de cada jogo.

## Duas somas e uma condição de expansão

Para países de massa unitária, com parâmetros iguais exceto por $\mu_i$, a China financia e Washington prefere a publicação, respectivamente, quando

$$
v\sum_i (A_{Fi}-A_{Oi})> C,\qquad
m\sum_i(n_{Oi}-n_{Fi})>\sum_i(V_{Fi}-V_{Oi}).
$$

Pequim retém no empate. Washington não tem veto. A renda mundial de exclusividade $R$ é sacrificada uma única vez. Se forem usadas médias em vez de somas, divide-se também $C$ pelo número de países. Distinguir o ganho do governo americano do lucro dos fornecedores evita descontar duas vezes as perdas decorrentes de suspensões.

Agrupe os mercados de adoção única nos três intervalos da Proposição 2. Denote por $w_L,w_M,w_H$ as respectivas frações de compradores mundiais, somando um. Defina $d=b_F-b_O$, $g=r_O-r_F$ e $s=b_O-r_O$. Com a decisão de certificar mantida em cada país, a variação mundial é

$$
\Delta^{\text{mantida}}=-w_Ld+(w_M+w_H)g.
$$

Washington só muda de conduta no grupo intermediário, acrescentando $w_Ms$. Dada a publicação, essa mudança é indispensável à expansão mundial se e somente se

$$
\boxed{(w_M+w_H)g\le w_Ld<(w_M+w_H)g+w_Ms.}
$$

**Prova.** No grupo baixo as participações passam de $b_F$ para $b_O$ sob ambas as regras. Nos demais passam de $r_F$ para $r_O$ se a exigência continuar. Sob escolha ótima o grupo intermediário passa de $r_F$ para $b_O$ e o alto continua em $r_O$. Somar essas variações dá a condição acima por $\Delta^{\text{mantida}}\le0<\Delta^{\text{ótima}}$. A igualdade à esquerda admite estagnação sob a regra imposta. A igualdade à direita impediria expansão estrita.

## Verificação dos limites e do alcance

Para $\ell_O=0{,}25$, os [limites de A.8](2026-12-18_ia_mu_contas.md) dão $K_F\simeq1{,}363278<1{,}38<L_O\simeq2{,}483223$. A unicidade aqui vem da Proposição 2, mesmo sem a condição suficiente da Proposição 1 para todas as previsões. A primeira média está abaixo de $L_F\simeq1{,}063333$. Usando $r_O=0{,}436435674$ da [Figura 2](../figures/ia_reacao.csv) e massas iguais, a condição vale com folga, pois $0{,}036435674<0{,}068<0{,}16$. Todos os sinais persistem para $K_F<\mu_M<(0{,}4032-0{,}068)/0{,}24\simeq1{,}396667$, mantendo o primeiro país fixo. Acima desse limite a expansão dos contratos pode continuar mesmo quando Washington se opõe.

Não se atribuem raízes a países em faixas de multiplicidade. O resultado mais forte usa uma cópia eficaz, para a qual $g>0$. Com $\ell_O=0{,}36$ na Figura 3, $g<0$ e a decisão americana já é indispensável para a expansão local nos mercados intermediários. A distinção entre os dois casos é a mesma do corolário bilateral.
