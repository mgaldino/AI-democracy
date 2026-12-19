# Revisão independente das edições de IA e coerção

**19 de dezembro de 2026 · Aprovado.** As quatro prioridades da [carta inicial](../../2026-12-19_review-formal-model.md) foram atendidas. A nova explicação da Proposição 3 distingue corretamente os incentivos nos dois mercados e preserva o alcance da prova. Não encontrei erro que exija nova revisão. Há uma sugestão opcional de redação ao final.

## O que muda para Pequim

O teste decisivo permite que Washington reaja a toda a variação das vendas como reagiria com os pesos fechados. Em A.4, mesmo que a queda das vendas diminua a frequência das exigências, o parceiro ainda concede o bastante para Pequim preferir reter. A discricionariedade permite abandonar a exigência inclusive com a participação original dos Estados Unidos. Isso torna a publicação atraente para Pequim e a maior receita americana compensa a perda de influência para Washington.

Conferi as linhas 294–317 e 663–746 do [fonte](../../../ia_diffusion.Rmd) por substituição e pelas desigualdades da prova.

- **Referência e contrafactuais.** Uma mesma raiz fechada ancora três previsões abertas admissíveis, que podem diferir. A primeira regra fixa a decisão por eleição na raiz original. A segunda mantém a decisão por eleição em cada participação. Ambas permitem ao parceiro ajustar seu esforço e a Washington decidir sobre exceções. A terceira permite também reavaliar a exigência para uma dada participação. A desigualdade fraca à esquerda na linha 302 respeita a retenção no empate. A proposição prova preferências estritas. Para a possibilidade conjunta, os extremos favoráveis das três previsões abertas precisam ser viáveis com a mesma raiz fechada.
- **Incentivo no mercado de A.4.** Toda reprovação leva à suspensão. O esforço cresce com as vendas porque $\mathcal L'_F=B_F+h-n>0$. Washington também arrisca mais receita. O sinal líquido decorre de $T'_F=c/[2(B_F+h-n/2)^2]-1<0$ nos parâmetros da construção. Assim, a frequência fechada é fracamente crescente. Essa restrição de sinal se refere ao exemplo.
- **Limite sobre todas as raízes.** Na participação fechada de 50%, $T_F=0{,}25$ e o esforço é $2/3$. Sob a decisão congelada, o esforço aberto excede $0{,}40$. Sob a função fechada, cada raiz aberta excede $0{,}40$. Se fosse no máximo $0{,}46$, o risco seria inferior a $0{,}369$, aquém dos $12/31$ necessários mesmo a $0{,}46$. Logo a frequência é pelo menos $31/38$ e o esforço excede $0{,}60$. O alinhamento esperado supera $0{,}48$. A redução fica abaixo de $2/3-0{,}48<0{,}40=C/v$. Sob discricionariedade, até o menor limiar aberto supera $0{,}28$, a maior realização eleitoral. O alinhamento cai a zero, a participação sobe a 52% e o ganho americano é $2/75$. Com o custo menor da linha 744, a prova estabelece pagamento em pelo menos uma raiz da função fechada.
- **Vizinhança.** Cinco margens estritas bastam para as seis comparações porque o benefício líquido positivo para Pequim implica redução de alinhamento. A prova por subsequências admite novas raízes e recalcula a função fechada de cada economia. A continuidade nos cortes relevantes de $Z$ e o controle do primeiro momento absoluto do choque eleitoral justificam a passagem ao limite. A extensão abaixo do mínimo fechado é localmente inócua pelo sinal estrito do resíduo com exigência certa. A prova preserva as seis comparações, sem exigir que persistam unicidade, dissuasão completa ou a monotonicidade observada na construção. A.7 restringe a comparação da Figura 1 à primeira regra e à discricionariedade.

## Confronto com os pedidos da carta

| Pedido | Resultado da leitura |
|---|---|
| 1. Conectar A.4 e A.5 | Atendido nas linhas 307–309. Em A.5, os limiares em ambas as políticas ficam abaixo de $0{,}51$ a 80% e acima de $0{,}61$ a 83%. A mesma regra permite o par 80% e 83%. A raiz fechada de 84% e uma raiz aberta inferior a 80% impedem concluir que há expansão garantida. As linhas 242–246 e 817–831 preservam essa distinção. |
| 2. Definir dissuasão completa | Atendido na linha 311. As probabilidades um e zero são compatíveis com o empate no extremo inferior quando $\mu=L_F$, a escolha ordinária e a massa nula desse ponto. As linhas 390–397 e 772–776 mantêm as condições de fronteira. |
| 3. Explicitar as tarefas | Atendido nas linhas 94 e 548. As oito unidades comuns se cancelam. A fração $1-x$ da nona, descontado o prêmio $1-B_j$, dá $B_j-x$. A experiência comum aos dois regimes continua específica ao fornecedor e a troca continua gratuita. |
| 4. Especificar o condicionamento das inferências | Atendido nas linhas 216 e 242. O pagamento pode acompanhar ambos os sinais entre mercados. Em um mercado conhecido pode eliminar previsões e revelar o sinal, como em $\mu=0{,}70$. A resposta inferior a 80% depende de prever 80% após a abertura. As linhas 22 e 300 incorporam também as duas sugestões opcionais sobre experiência e previsões distintas. |

**Sugestão de baixa gravidade, opcional.** No resumo, linha 22, a ordem de “some administrations” e “at each original equilibrium share” admite uma leitura em que os mesmos governos teriam de mudar de decisão em todas as bases. A proposição permite que sua identidade varie. Antepor a base, como nas linhas 37 e 493, elimina essa ambiguidade. Uma redação possível em português seria “Se os fornecedores ganham clientes em toda comparação de equilíbrios, então, em cada participação inicial de equilíbrio, uma fração positiva dos governos abandona a exigência.”

## Escopo e identificação

Li as 908 linhas do artigo, inclusive A.1–A.7, e o [diff](alteracoes.diff) antes de confrontar a leitura com a carta. Conferi os dois fontes por SHA-256. O conteúdo das alterações coincide com a diferença recalculada entre eles, desconsiderados os dois cabeçalhos de arquivo. O teste de aplicação reversa em modo de verificação passou.

| Arquivo | SHA-256 |
|---|---|
| Fonte da carta | bea28718a2bddfe015f76bac15010061ddedec596fe238df216aa2c776a296ce |
| Fonte examinado | a1ab3eff1467a4d68b55b407fc1ccb555b34658e0f9c521f70b5eda503b2a0c3 |
| Alterações recebidas | 6b10bb1c6ffe649cce4b8275cc84b661dd86de0876d41067cff436f7521373b9 |

Esta é uma revisão analítica das edições, sem nova nota ou painel. Não executei R ou Python, não reestimei dados nem inspecionei a composição visual do PDF. Não avaliei prioridade na literatura ou frequência empírica da região construída.

## Adendo à versão final de 19 de dezembro

**Aprovado sem ressalvas.** A única mudança de conteúdo entre [as alterações anteriores](alteracoes.diff) e [as finais](alteracoes_finais.diff) está na linha 22. O resumo agora fixa cada participação fechada de equilíbrio antes de identificar os governos que desistiriam da exigência. Esses governos podem variar de uma participação para outra, como prevê a Proposição 2. A sugestão opcional foi atendida. Conferi o diff final contra o fonte da carta e o SHA-256 do artigo final, `98e9edd967b45ade6e79834a0ab37381b7b071fc2fac3ef21b6dba4c7ac5b497`.
