# M5. Contrato do jogo e interfaces de continuação

15/12/2026. Proposta de trabalho. Mantêm-se o titular fixo e a reação dos cidadãos resumida por $\sigma$. As novas hipóteses de duração, demanda e instituições das firmas são exercícios para discussão.

## Primitivas e informação

Horizonte infinito, datas $t=0,1,\ldots$. O governo chinês é o único ator que internaliza a continuação política. A cada data há uma nova firma responsável pela geração de cada país, uma compradora estrangeira e autoridades diplomáticas com mandato de uma rodada. Os direitos da geração seguinte passam a outra equipe. As firmas recebem somente os retornos privados descontados de [M1–M2](ia_china_m1_m2_financiamento.md), incluindo o valor do projeto que financiam. Sem promoção futura ou renda por participação em outra safra. O titular chinês não se compromete com as próximas decisões. Equilíbrio perfeito em subjogos com política de Markov. Informação completa, ações públicas e sequenciais, sem tipos privados. Os sorteios de disputa e controle social são independentes entre si e no tempo. Nenhum deles altera o estado futuro.

**Tabela 1. Ações e observações em cada rodada.** Cada nó de decisão observa toda a história até ele. As transferências e licenças são executadas na rodada corrente.

| Ordem | Quem decide | Opções e consequência |
|---|---|---|
| 1 | Governo chinês | Sem oferta ou contrato verificável $(j,s)$, $j=F$ retém a versão corrente, $j=O$ a publica, $s\ge0$. Uma versão retida sai do conjunto de lançamentos possíveis na rodada seguinte. |
| 2 | Firma chinesa | Aceitar ou recusar. Recusa e ausência de oferta dão $F,0$. Sem segunda oferta. Aceita em empate. Uma publicação é irrevogável. |
| 3 | Firma americana e compradora | Preço individual $p\ge2$ ou ausência de oferta. Sem caixa externo, a receita deve cobrir o serviço. A compradora compara com $b$. Pagamento irrecuperável. Ambas transacionam no empate. |
| 4 | Firmas | Investimentos de M1, EUA primeiro. Teto 14. O caixa chinês depende da publicação corrente em outros mercados, inclusive se os pesos antigos ainda funcionam no exterior. |
| 5 | Natureza e governos | Se houver venda, disputa com probabilidade $1/2$. Washington exige até 9, o governo importador aceita ou recusa e Washington decide se corta após recusa. Valem os custos e desempates de [M3](ia_china_m3_coercao.md), $\theta=1$, $\alpha=1/4$. |
| 6 | Titular e cidadãos | Oportunidade de abuso, reação com probabilidade $\eta\sigma$ se tentar. Regra e desempate de [M4](ia_china_m4_controle.md). Sem instrumento adicional de censura. |
| 7 | Atualização | Amadurece o treino e a próxima geração passa à nova firma. O estoque público inclui todas as publicações. |

## Estado, tecnologia e remuneração

$U_t,C_t$ são as melhores capacidades americana e chinesa, $P_t$ a maior capacidade publicada antes da decisão, com $P_t=-\infty$ se nenhuma. O estado público é $(t,U_t,C_t,P_t)$, incluindo a trajetória conhecida de hardware. Não há outros estoques, dívidas, promessas ou informação privada. Com $O$, $P_t^+=C_t$, com $F$, $P_t^+=P_t$. A alternativa líquida é 10 se $U_t-P_t^+\le d$ e 4 caso contrário. A tolerância $d$ é uma exigência do comprador. Um conjunto de tarefas pode ser executado se a versão pública atingir o padrão mínimo relativo ao serviço americano. A vantagem líquida dessas tarefas é 6. O valor americano permanece 16 e o custo 2 em cada mercado. Internamente, $\eta=0{,}2+0{,}3\,\mathbf1\{P_t^+>-\infty\}$. Basta a primeira cópia para a tarefa doméstica. $R=1$. A próxima rodada herda $P_{t+1}=P_t^+$.

Com investimentos $A,N$ e hardware $H_t$ disponível para o treino iniciado em $t$,

$$
U_{t+1}=\max\{U_t,3+g(t+1)+f_\nu(A)\},\qquad
C_{t+1}=\max\{C_t,g(t+1)+f_\nu(H_tN)\}.
$$

A segunda opção desaparece com treino zero. Mesmo se o treino falhar ou for omitido, a nova equipe tem os direitos sobre uma edição corrente com a capacidade herdada. Não há escolha de edições de arquivo. $f_\nu$ é a Box–Cox de M2, log na base, $\beta=1$. O progresso comum $g$ desloca os interceptos. Em cada data o governo avalia a posição contratada para a geração seguinte em valor da data corrente, como em M2. Retirando a constante doméstica $R(1-0{,}2\sigma)$, o fluxo esperado é

$$
u_t=-(U_{t+1}-C_{t+1})-s^2/9-Y/4-0{,}3\sigma\,\mathbf1\{P_t^+>-\infty\}.
$$

$Y$ é a concessão esperada de M3. O governo maximiza a soma desses fluxos descontados por $\delta^t$, $0<\delta<1$. Empate entre políticas favorece $F$, entre transferências da mesma política a menor, entre ausência de oferta e contrato equivalente a ausência de oferta. A comparação eleitoral permanece separada.

## Interface local congelada

**Tabela 2. Saídas da rodada em unidades da própria data.** Fórmulas e demonstrações nos três arquivos de entrada. Vale para qualquer história com o mesmo $b$, sem desconto adicional.

| $b$ | Preço | Concessão dada disputa | $Y$ | $A$ |
|---|---:|---:|---:|---:|
| 4 | 10,875 | 9 | 4,5 | 8,875 |
| 10 | 5,25 | 6 | 3 | 3,25 |

Seja $x=\min(9,16-b)$. Após recusa Washington corta. O importador aceita até $16-b$. O acordo por $x$ rende mais que o corte. A compradora aceita até $16-b-\alpha Y$, fica com $b$ e o restante do país suporta $(1-\alpha)Y$. Washington recebe $Y$ em expectativa. Sem licença não há disputa. As firmas recebem $P(x_f)=x_f+\min(14,x_f)$ sobre o próprio caixa $x_f$, mais 4 para a chinesa se publicar. A firma americana investe o lucro disponível. Com $W_F=8,W_O=3$, a chinesa exige $s\ge0$ em $F$ e $s\ge3$ em $O$, investe $N=\min(14,W_j+s)$ e recebe 16 se recusar. O titular tenta o abuso se $\eta\sigma<1$. A parte residual do governo é o problema recursivo, sem reutilizar a transferência ótima estática como decisão obrigatória.

## Domínio da solução proposta

Nos exemplos logarítmicos, $g=1{,}6$, $\delta=0{,}9$. O hardware é constante em 1 ou 0,5 ou passa de 0,5 para 1 em data conhecida $T$. As capacidades iniciais respeitam os tetos de treino com interceptos da data. Nos dois casos, cópias herdadas têm pelo menos uma geração, $P_0\le\min\{C_0,-g+\ln14\}$. No caso curto, $d=2{,}9$. No caso de duas rodadas, $d=4$ e $H=1$. Na trajetória inicial ilustrada, o estoque é vazio, $U_0=3+\ln(8{,}875)$ e $C_0=\ln[H_{-1}(8+s_F^*)]$, onde $s_F^*$ é a transferência estática de M2 e $H_{-1}$ a eficiência inicial. A análise é condicional a esses parâmetros. Outros valores podem exigir um estado mais rico.
