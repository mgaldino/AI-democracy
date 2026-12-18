# Parecer matemático independente sobre coerção e abertura

**18 de dezembro de 2026. Primeira leitura.** Revisor independente do agente que derivou e escreveu a solução. Aplicação adversarial de `game-theory-audit`. Objeto congelado em [ia_fechamento_provas.tex](../model/ia_fechamento_provas.tex), SHA-256 `e1cf9b294586450b6906de4b30a5c8bba110fe873a50e54595a1c2a3bd8b66f7`. Confrontei a [especificação e tabelas originais](../model/ia_modelo_minimo.tex), o [escopo](2026-12-18_goal-fechamento-analitico-ia.md), o [estado autoral](plans/2026-12-14_preferencias-marginais-e-abertura.md#estado) e as [contas](2026-12-18_ia_fechamento_contas.md). Revisão analítica e inspeção dos valores impressos, sem executar código numérico, editar a solução ou avaliar visualmente o PDF.

**Veredito inicial.** A reconstrução sustenta os incentivos, as duas faixas de multiplicidade e a classificação das regiões de unicidade. A redação do teste geral de unicidade exige uma precisão de escopo antes da aprovação final. As hipóteses dos resultados aplicados já garantem existência. Não encontrei divergência de sinais ou de arredondamento nas tabelas.

## Método e conceito de equilíbrio

Jogo dinâmico de informação incompleta com uma etapa simultânea de investimentos atomísticos e indução retroativa após a eleição. O tipo privado entra diretamente no excedente. A continuidade e a monotonicidade usadas são as do resíduo de adoção ou da fronteira eleitoral invertida. Não se invoca seleção por sinais privados sobre um fundamental comum. A racionalidade sequencial exige especificar adoção após uma recusa, regra para qualquer massa, resposta do parceiro sob ambas as licenças e decisão sobre a exceção mesmo quando falhar teria probabilidade zero. A restrição a uma continuação por acesso é decisão do autor. Nenhuma oferta recusada serve para trocar a previsão.

## Conferência por resultado

| Resultado e prova | Reconstrução e teste adversarial | Parecer inicial |
|---|---|---|
| Lema 1, 1 | No último nó o ganho da exceção é $mn-Z$. A regra inclui o átomo na igualdade. A curvatura do custo esperado do parceiro é $c>0$. O mínimo é $n\ell_jp/c$ no intervalo permitido, mesmo em seus extremos. Sem ameaça, escolhe zero. | Aprovado |
| Lema 2, 2 | A vantagem da certificação é $(\beta+D)a-D$. Em $a=0$ a licença ordinária vence inclusive com $D=0$. Em $a=1$ não há falha. O corte exige condição, sinal ruim e execução. O tipo no limiar escolhe a licença ordinária. | Aprovado |
| Proposição 1, 3 | $D$ é não decrescente e Lipschitz com constante $m$. Sua derivada onde a cauda é contínua é $mp$. Derivar $\log(n p \pi)$ confirma os três termos. A comparação por produtos continua válida quando o suporte tem lacunas. | Aprovada |
| Corolário 1, 4 | Para $u>0$, $T''=m(\tau^2c/(\ell_j u^3)+\tau)>0$. A região positiva é convexa. Truncar a função côncava de certificação por cima preserva a concavidade nessa região. $\log a$ estritamente côncavo garante o máximo positivo único. A continuidade nas pontas segue da cota por $a$. | Aprovado |
| Proposição 2, 5 | O corte do tipo é interior e gera o ponto fixo pela massa uniforme. Em $p=0$ a cota $q\le p$ basta para continuidade. Nos extremos, o resíduo tem os sinais do teorema do valor intermediário. A diferença estrita garante no máximo um zero. | Precisar a distinção entre existência e unicidade, item A |
| Corolário 2, 6 | Se $T'\le0$, a queda de $\pi Q$ é limitada por $[Q(s)-Q(t)]_+$. A derivada de $Q$ confirma a cota do plano. Em F, $\tau\ell+\ell^2/c=1$. A condição para $T'\le0$ falha nos dois acessos. A alternativa de suporte constante é válida. | Aprovado |
| Exemplo 1, 7 | A massa em $Z=0,7$ reduz $p$ de 1 a 0,7. O lado esquerdo $n+Q$ salta do limite 0,85 para 0,8785 e omite 0,86. As duas retas têm inclinação positiva. | Aprovado, reforça item A |
| Proposição 3, 8 | $n_O=b_O$. Sinal positivo do resíduo F em $b_O$ equivale a $b_O>n_F$ quando o ponto pertence ao intervalo. Abaixo dele o crescimento é impossível. O lucro aumenta também no empate de bases porque $q_F>0=q_O$. | Aprovada |
| Proposição 4, 9 | A firma aceita no piso. Uma oferta insuficiente repete F. Acima do piso, o custo fiscal é não decrescente, com desempate apropriado quando $\phi=0$. O corte entra em $D=mnp+\mathbb E[Z\,1_{\{Z\le mn\}}]$. A soma direta de lucro e benefícios líquidos de diplomacia coincide com $mn+V$. | Aprovada, explicitar colchetes |
| Corolário 3, 10 | Na região com $\pi_F=1$ e $\pi_O=0$, $V_F=a(\mu-T_F)$ e $V_O=0$. A inclinação americana é $-a<0$. O corte só se aplica na interseção da região com os valores de $\mu$ admissíveis. | Aprovado |
| Proposição 5, 11 | $0<-Q'<1$ em ambas as parametrizações. Assim a raiz com probabilidade um limita todas por baixo. O interior exige $w=(b-n)/Q$. Como $w'\ge-1/Q$, a cota da prova vale. Em F, $T'(0,4)>0,78$ contra $0,1/Q(0,628)<0,71$. Em O, $T'(0,41)>2,28$ contra $0,1/Q(0,56)<1,05$. A inversão é estritamente crescente. Só há uma raiz mista no intervalo aberto. Nos extremos somam-se duas distintas, sem contar a raiz coincidente duas vezes. | Aprovada |
| Proposição 6, 12 | Abaixo da primeira faixa, os ganhos americanos são ambos $-0,068$. Entre as duas, $\Pi_F=0,2176$ e $U_F=0,1568+0,24\mu$. O único empate nesse trecho é $1,68$. Acima da segunda, $q_O<0,496$ permite $\Pi_O>0,2176$. A cota superior para $\Delta_U$ tem intercepto negativo e declive negativo. A queda de alinhamento não paga o custo chinês. | Aprovada |
| Corolário 4, 13 | Os extremos em F ficam abaixo de $1,42$ e o ínfimo em O é pelo menos 2. $Q_F(0,56)=0,165792$. As folgas persistem por continuidade em compactos reparametrizados. É legítimo falar em vizinhança relativa, inclusive com $c=\ell_F$ no exemplo. | Aprovado na família uniforme |
| Exemplo 2, 14 | Com $b_O=0,54$ o suporte inferior supera $T_O(0,54)$. A nova raiz está entre 0,41 e 0,414. Logo o risco excede $0,586(7/8)$ e o lucro é menor que 0,2176. O ganho em participação é contrafactual, pois o incentivo chinês é negativo. | Aprovado |
| Proposição 7, 15 | $1,20$ pertence ao primeiro intervalo aberto, abaixo do segundo. Na raiz intermediária $w<1/2$ dá $A_F<0,125$ e o triângulo de ganhos rende $a h w^2$. Logo $U_F<0,56$ e $\Delta_C<0$. A menor raiz é a única que supera $C/v$. | Aprovada |

## Achados e recomendações

**A. Precisão lógica necessária, gravidade média.** Na proposição 2, explicitar que a desigualdade por diferenças isolada implica no máximo uma raiz. Para afirmar exatamente uma, manter a hipótese anterior de continuidade ou já ter demonstrado existência. O exemplo 1 satisfaz o crescimento estrito de $H$ e não possui raiz. A ambiguidade não afeta a classificação das uniformes.

**B. Informação, gravidade baixa.** Explicitar que ninguém conhece o choque eleitoral antes da eleição e que o tipo privado não informa os choques políticos. A independência é a leitura natural da especificação e justifica o risco comum na agregação.

**C. Notação e fronteiras, gravidade baixa.** Na proposição 4, escrever a parte positiva dentro da esperança com delimitadores explícitos, pois tomar a parte positiva da média seria incorreto no ramo misto. O texto e as contas usam a ordem correta. No corolário 3, preferir probabilidade um a unanimidade literal em caso de igualdade no piso do suporte. No exemplo 1, explicitar os dois parâmetros de O em vez de depender da tabela 1. No corolário 4, indicar que a vizinhança é nos parâmetros de ambas as distribuições uniformes.

**D. Extensão expositiva opcional.** Como o relatório encontra também uma segunda faixa de multiplicidade, vale dizer se a decisão chinesa muda entre suas raízes extremas. Isso não exige escolher uma delas e não afeta a tabela de unicidade.

## Conferência de tabelas e viabilidade

As participações reproduzem variações de −6,8 e +16 pontos percentuais. Os níveis de lucro e valor na nota geram os três vetores de diferenças com os sinais publicados. A linha intermediária da tabela 4 é compatível com os níveis e os arredondamentos do arquivo de contas. Na tabela 5 os limites decorrem de $T(r)+h$ e $T(b)-h$, não de mudanças observadas em grade. A tabela 6 exclui ambas as faixas fechadas e inclui o empate americano.

Em Lean, a álgebra de incentivos e o teste de sinal do resíduo são alvos acessíveis. A contagem por inversão requer estabelecer monotonicidade, limites e continuidade. A construção das esperanças e das estratégias desde as primitivas exige trabalho adicional em probabilidade e formalização do jogo. A avaliação detalhada cabe à equipe da entrega. Este parecer não certifica implementação Lean.

## Segunda leitura independente e conclusão

**Aprovadas as provas 1 a 16 e a correspondência matemática com a parte didática e as tabelas 1 a 6. Nenhuma objeção matemática pendente.** Reapliquei a auditoria de incentivos, hipóteses, fronteiras e sinais. Comparei os arquivos identificados abaixo pelo SHA-256, sem alterar os fontes, executar scripts ou certificar o balanço de viabilidade em Lean.

| Objeto conferido | SHA-256 |
|---|---|
| Provas em model/ia_fechamento_provas.tex | 749d239e1e856db797c72dcf0b75319387ec1613bd2a8fe463cad6a07e21ac4e |
| Fonte principal model/ia_fechamento_analitico.tex | 7b5a26b51bdf990accd022d6e7e149771573c6a7930b1c14415050911f9f724d |
| [Níveis, diferenças e fronteiras](2026-12-18_ia_fechamento_contas.md) | 6d633cd6e14c59f1887f7563898219745ffe2d42e2d6447f4e69ce97dd2dcb32 |
| [Empates nas faixas](2026-12-18_ia_fechamento_faixas.md) | 466463d712ba865f9a5a9436eaac33e54ab218e173ccc73f4beacd47d8271027 |

**A resolvido.** A proposição 2 distingue agora “no máximo um” de “exatamente um” sob existência. A continuidade do produto no intervalo inteiro e a cota de sua derivada no interior de cada peça sustentam a versão por partição. O salto do exemplo 1 continua a mostrar o que pode falhar sem continuidade. As provas 6, 8 e 11 permanecem válidas, com continuidade nas uniformes.

**B resolvido.** A cronologia da eleição e a ausência de informação política no tipo privado agora estão explícitas. Mantêm-se as conclusões das provas 1 a 5 sobre exceção, resposta do parceiro, distribuição de certificação e cutoff privado.

**C resolvido.** A esperança da parte positiva na prova 9, o enunciado probabilístico da prova 10, os parâmetros na prova 7 e a vizinhança da prova 13 foram todos precisados. Reexaminei os incentivos em cada nó, as contas das provas 12 e 14 e o intervalo e o triângulo de ganhos da prova 15. No exemplo inicial, com a cópia disponível, a probabilidade de certificação já seria nula com 40% de adoção. Com a nova base, sobe o limiar, como explica a parte didática. As quatro tabelas originais foram transportadas corretamente e as tabelas 5 e 6 separam com exatidão as faixas fechadas de multiplicidade das médias com unicidade.

**D atendido. Proposição 8, prova 16 aprovada.** A fórmula da influência resulta de eliminar a probabilidade de condicionar por meio do ponto fixo, usando $p>0$ e $a<1$ nas raízes consideradas. A derivada de $A$ tem numerador proporcional a $b-2n+2\ell(1-b)n^2$, negativo nos dois intervalos. O lucro cresce porque sua derivada é $1+(2n-b)/\ell>0$. A inversão da prova 11 permite transferir a ordem das bases à ordem de $\mu$ unicamente ao longo do ramo interior.

Na primeira faixa, a cota inferior para a derivada de $U_F$ é positiva porque $Q_F(b_F)>0,14$. Os cruzamentos estão em intervalos de bases disjuntos, com desigualdades estritas nos pontos de teste. Na segunda faixa, para qualquer raiz, $U_O$ é menor que $0,56+0,87/8$ e $U_F$ é superior a $0,1568+0,24(2,48)$. O lucro em O supera o lucro em F já na base mínima. A regra chinesa muda ao cruzar $A_O=0,04$ e prescreve retenção na igualdade. Os quatro empates interiores das contas estão nos intervalos demonstrados e na ordem indicada. A contagem dos extremos não duplica raízes. A análise conserva a alternativa A ao comparar continuações admissíveis, sem atribuir probabilidades ou dinâmica a elas.

Conferi por inspeção a correspondência entre os controles e as fórmulas dos ramos, inclusive a comparação com os pagamentos diretos. A precisão numérica de cada última casa das bisseções é produto dos verificadores. A conclusão matemática independe desses arredondamentos.

## Conferência final dos fontes e do alcance

**Aprovação matemática mantida para os três fontes finais identificados abaixo.** Os arquivos foram lidos pelo revisor, sem alterações à solução.

| Arquivo | SHA-256 final |
|---|---|
| model/ia_fechamento_analitico.tex | 92b584cd5bc60e9d2cb6d8749172d74ac9bbe92e4fb787de6d7b160151eaff04 |
| model/ia_fechamento_provas.tex | 749d239e1e856db797c72dcf0b75319387ec1613bd2a8fe463cad6a07e21ac4e |
| model/ia_fechamento_balanco.tex | 085e89e6d859d75268e9247b97df20ca5ca57c38c2df6550238f48db874f72aa |

Reverter “os compradores” para “eles” apenas no fluxo de leitura da frase sobre o investimento recupera exatamente o hash do principal da segunda leitura. As provas conservaram integralmente o hash daquela leitura.

Na primeira leitura do balanço, a tabela 9 podia sugerir que a influência teria sempre máximo positivo nas uniformes, inclusive sem ameaça. Pedi a precisão “No máximo um pico positivo nas uniformes”. A versão final já a contém. A reversão dessa frase apenas no fluxo de leitura recupera o hash anterior do balanço, 351b7d8daafb542decce99a459ff83ae1fb1ec7d44017f73c0dccaf26a7e756b. Os demais grupos da tabela 9 correspondem às provas e aos pareceres acima.

O balanço preserva a liderança dada, o treino fixo, o mercado bilateral, o caráter sintético dos números, o limite da previsão sob multiplicidade e a razão da última linha da tabela 6. As tabelas 7 e 8 apresentam estimativas de dificuldade. Inspecionei as assinaturas de existência e de no máximo um ponto fixo em SingleCrossing. Elas permitem a separação proposta, sem a hipótese de monotonicidade da resposta exigida pela assinatura conjunta. A conferência do alcance não certifica código Lean. Nenhuma objeção matemática permanece.
