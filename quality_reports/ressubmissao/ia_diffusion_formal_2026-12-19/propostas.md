# Como responder ao parecer de modelo formal na versão de 29 páginas

**Minha recomendação é concentrar a revisão na inferência que o pagamento permite.** No exemplo com $\mu=0{,}70$, saber que Pequim pagou permite deduzir que os fornecedores americanos ganharam clientes. Antes de observar a decisão, há duas previsões em que Pequim retém os pesos. A passagem de uma pergunta à outra merece aparecer no corpo do artigo. A Proposição 3 ampliada já resolve o pedido central de desenho e as três ressalvas confirmadas na adjudicação também foram atendidas.

Li a [carta e os três pareceres integrais](../../2026-12-18_review-formal-model_ia_diffusion_28p.md) e confrontei a [adjudicação formal](../../review-formal-model/4b58fa9c845b/adjudication.md) com o [fonte de 29 páginas](../../../output/ia_diffusion_4257845e4e2d/ia_diffusion.Rmd) e o [estado da Proposição 3](../../plans/2026-12-19_ia_diffusion_p3_regra_fechada.md#estado). As linhas abaixo remetem a esse fonte. A recomendação de revisão menor e as notas de 8,8 em desenho, 8,8 em apresentação técnica, 8,5 em exposição e 8,7 no conjunto pertencem à [versão de 28 páginas](../../../output/ia_diffusion_4b58fa9c845b/ia_diffusion.Rmd). Esta nota propõe redações para decisão do autor.

## 1. O que eu mudaria primeiro

### RTW-02 e RX03 · Comparar políticas, prever a escolha e aprender com ela

**Linhas 234, 268, 286–294, 627 e 659.** Os testes estão nas linhas certas da Tabela 2. A expressão “given release” admite duas leituras. Proponho especificar qual conjunto de pares responde a cada pergunta sem criar notação.

1. Na linha 234 substituir apenas “For now take release as given.” por “For now, compare release with retention in every pair, including pairs in which Beijing would decline to pay.”
2. Na linha 268 generalizar a definição já presente para incluir as vendas. “To measure what actually changes, compare Beijing’s choice with retention in the same pair. If Beijing retains, both the change in sales and the loss of influence are zero.”
3. Nas linhas 292–294, após o exemplo, tornar explícita a operação. “Once we learn that Beijing paid, we can rule out the two lower open shares. The remaining share, 21%, exceeds the closed share of 20.01%. Proposition 2 asks a stronger question. Would suppliers gain even in the pairs in which Beijing would decline to pay?” Se houver uma nova linha na Tabela 2 sobre pagamento observado, basta a primeira metade desse trecho e uma remissão à linha.
4. Em A.3, linha 627, trocar “Strict expansion conditional on publication” por “Strict expansion under imposed release”. Na linha 659, usar “After observing payment, restrict attention to pairs with $vR_A>C$. If no such pair exists, the model cannot account for the observed payment.” Preservar a advertência de que esse subconjunto pode não ser compacto. Por isso, para inferir expansão após observar o pagamento, verificar $n_O>n_F$ em cada par financiado de um conjunto não vazio. Um ínfimo estritamente positivo seria mais exigente do que essa verificação se o ínfimo zero não fosse atingido.

**Linhas 246–250 e 262.** Completar a comparação de 80%, 83% e 84% que A.5 já demonstra nas linhas 815–829. Depois de “fewer than 80% of buyers”, acrescentar “That shortfall implies another open equilibrium below 80% (Appendix A.5).” A continuidade e o sinal no extremo inferior sustentam a frase. Evitar “the other equilibrium”, que sugeriria uma contagem exata.

Na linha 262 manter 83% como referência aberta enquanto muda a previsão fechada. Sugiro substituir as duas primeiras frases pelo trecho seguinte.

> Hold the open share fixed at 83%, where no administration demands alignment. At a closed share of 80%, every administration makes a demand and the partner concedes 0.50. Release prevents the entire concession, so Beijing pays exactly when $0.50v>C$. At a closed share of 84%, no administration would have made a demand. Beijing retains the weights.

Esse exemplo explica como o mesmo resultado comercial sob abertura pode ser financiado em um par e recusado em outro. O ganho de três pontos percentuais depende do par escolhido para comparação e o jogo não atribui probabilidades aos pares.

### RD-03 · O que o pagamento revela sobre os incentivos chineses

**Linhas 133, 220, 292–294.** A contabilidade já está explícita. No exemplo bastaria substituir “Beijing's threshold of 0.20” por “the 0.20 reduction needed to cover Beijing’s fixed cost” e preservar “above”, pois o empate leva à retenção. Se houver espaço, prefiro a frase mais direta “Here the loss of exclusivity is fixed and Beijing earns no additional hosting profit from a change in market share.” A menção a lucros de hospedagem caracteriza a hipótese do modelo. Não há base para inferir o motivo de um pagamento real sem conhecer os demais retornos comerciais. Evitaria criar receita variável ou recalcular os exemplos.

## 2. Dois lembretes técnicos curtos

**RTW-03 · Linha 435, com A.5 nas linhas 788–811 e 815–829.** Substituir a última frase por “In the example with a uniform electoral density of 10, the necessary inequality fails at 80%, even though 83% is a possible open share.” O limite $\rho=10$ vem do suporte $[0{,}51,0{,}61]$. Na desigualdade estrita de A.5, o lado esquerdo é $0{,}048$ e o direito é $0{,}13775$. A rejeição exclui a garantia naquele exemplo. Ela é compatível com o aumento em um par. Passar no teste tampouco garante expansão. Manter as contas no apêndice.

**RTW-04 · Linhas 313–317, 376, 413–423 e 776–780.** A nova apresentação da Proposição 3 já define $r_F$ para o par em análise. Para a discussão de um limiar comum em $\mu$, abrir a linha 413 com “Under Proposition 4(b), mandatory demands give a unique closed share $r_F$. In any pair with complete deterrence, $R_A=\alpha_F=a_F(r_F)$.” Na linha 419, “For the same class of pairs” basta para retomar a hipótese. Pode haver outras raízes discricionárias. Sem unicidade sob exigência obrigatória, a comparação de bem-estar continua válida para cada par com sua própria referência. Não impor as hipóteses de inversão à Proposição 3.

## 3. Dois ajustes opcionais de exposição

**RD-02 · Linhas 41–43, 129 e 155.** Se o exemplo do porto ficar na introdução, conectar a decisão preexistente à ação adicional já usada no modelo. “Suppose a partner would bar a rival’s warships from a strategic port anyway. How much more would Washington gain from tighter inspections of commercial cargo?” O valor do acesso já negado pode ser alto e o ganho marginal das inspeções baixo. O exemplo preserva a heterogeneidade em $\mu$ e não altera o custo de esforço. Se a introdução for encurtada, basta deixar o exemplo na linha 129.

**RX05 · Linhas 370 e 411.** Prefiro “Which market shares can the political stakes sustain?” A pergunta responde ao que faz a Proposição 4, enquanto as linhas 159–164 já identificam quem exige alinhamento. No painel B, usar “At $\mu=0.70$, only the 21% share justifies payment.” Colocar junto da primeira frase, antes da mudança para 0,69. Se a seção anterior já destacar o resultado no texto e em tabela, dispensar a repetição.

## 4. O que eu preservaria e por quê

| Item | Conferência no fonte vigente | Resposta ao parecer |
|---|---|---|
| RD-01 | Linhas 39, 176–178, 302–311, 497 e 663–744 | Resolvido além da ilustração pedida. A regra anterior congela cada decisão eleitoral em uma base. A função fechada permite resposta às vendas. A discricionariedade permite mudar a decisão para a mesma base. A.4 prova os seis sinais em uma vizinhança relativamente aberta para toda quádrupla admissível com a mesma referência fechada. |
| RX01 | Linhas 31–33 e 300 | Resolvido. O texto permite uma concessão positiva que Washington julga pequena demais para pôr vendas em risco. A concessão de 0,1413 provém da regra anterior no exemplo da Figura 1. |
| RTW-01 e RX02 | Linhas 236–244, 333, 493–495 e 752 | Resolvidos. A probabilidade de exceção é condicional à reprovação. Em cada base fechada de um mercado com garantia, uma massa positiva de governos desiste da exigência. A identidade desses governos pode variar. Uma garantia mundial implica pelo menos um mercado assim. Os dois itens geográficos descrevem a mesma ressalva. |
| RX04 | Linhas 300–306 e 663–677 | Resolvido pela reescrita. A.4 chama $b^P,b^S,b^D$ de benefícios brutos. A comparação com $C$ desconta o custo uma vez. Os ganhos líquidos da Figura 1 permanecem separados. |

**Limite da resposta a RD-01.** Não substituir A.4 pela conta pontual do parecer. O argumento atual cobre possíveis novas raízes sem exigir unicidade persistente. O contraexemplo com $C/v=0{,}09$ nas linhas 742–744 mostra por que reter sob a decisão congelada não implica reter sob a função fechada. Preservar a ressalva das linhas 319 e 888. A Figura 1 e seu certificado em A.7 comparam apenas a regra anterior e a discricionariedade. Também não cabem uma regra de seleção, uma nova data ou a transferência das hipóteses da Proposição 1 para a Proposição 2.

## Conferência e limites

Conferi os hashes SHA-256 do fonte avaliado originalmente (4b58fa9c845bc397db8ab3b95d3c03b4ec4fa5d60ca2008b8d05816248416d70), do fonte no início desta leitura e da cópia arquivada (4257845e4e2d5fd1fa2f035e8d74d97c84103ea9b6f07bbc5d7dcfcb6e2b44bb) e do PDF correspondente (c5834b83b7caf056dc73b22077e42d6b887ff4d76465cda0aac0ce5f5eafe2e7, 29 páginas). A conferência foi textual e analítica, com os valores dos exemplos extraídos do artigo. Não reexecutei scripts nem fiz nova avaliação editorial, certificação das provas ou inspeção visual do PDF. Escrevi apenas esta nota. O fonte em desenvolvimento mudou durante a preparação da nota. As propostas se referem exclusivamente à versão arquivada de 29 páginas, anterior às edições desta rodada.
