# Comparação dos formatos de parecer Edmans

**Neste manuscrito, o leitor único chegou à mesma recomendação editorial com menos tokens.** Houve ganho qualitativo nos dois sentidos. O trio isolou a contribuição da queda do risco à expansão comercial e o leitor único propôs um critério mais geral de comparação das participações. O teste não sustenta uma escolha universal de formato.

## Desenho e verificação

Em 18/12/2026, quatro leitores com contexto novo conferiram o mesmo [manuscrito](../../../ia_diffusion.Rmd), SHA-256 `1ec1213c2f4552c295851a0d9b2b5a724311b70f1696eddad4eb9a32a6fae085`, e as dez páginas incluindo A.1–A.6. Três receberam uma rubrica cada. O [quarto](parecer_unico.md) recebeu as mesmas três rubricas. Mesmo escopo, sem periódico definido, buscas externas, consulta aos demais pareceres ou meta de extensão. O quarto leitor iniciou após a liberação de uma vaga, sem receber os achados anteriores. A [carta editorial](../carta_editorial.md) consolida apenas os três pareceres padrão.

Dois revisores independentes examinaram os achados contra o artigo, um por formato. A [adjudicação](../../../quality_reports/adjudication/ia_diffusion/1ec1213c2f45/adjudication_round1.md) conserva todos os IDs, inclusive críticas parcialmente procedentes. O [JSON](../../../quality_reports/adjudication/ia_diffusion/1ec1213c2f45/adjudication_round1.json) passou no validador com o Rmd como artefato, sem contrato formal exigido. A classificação envolve julgamento editorial. A validação confere estrutura, hash e contagens.

| Medida | Três leitores | Um leitor |
|---|---:|---:|
| Contribuição / Execução / Exposição | 7 / 8 / 8 | 7 / 7,5 / 8 |
| Achados com ID | 16 | 11 |
| Confirmados integralmente | 8 | 6 |
| Parciais, considerada só a parcela procedente | 8 | 5 |
| Refutados ou sem decisão | 0 | 0 |
| Temas após reunir sobreposições, incluindo parciais | 11 | 11 |
| Tokens de entrada e saída | 1.108.135 | 419.827 |
| Tokens de entrada sem cache mais saída | 106.311 | 38.121 |

Uma confirmação pode corresponder a uma melhoria facultativa de exposição ou a uma extensão válida. A contagem não representa erros de prova. Não foi detectado erro que invalide o resultado central nas hipóteses declaradas. O leitor único e o trio recomendaram revisão substantiva. A comparação não examinou prioridade intelectual na literatura.

## Correspondência temática

Agrupei IDs que pedem intervenção na mesma passagem pelo mesmo motivo substantivo, incluindo apenas a parte procedente de cada crítica parcial. A codificação é posterior às leituras. Cada ID entra uma vez. O agrupamento é deliberadamente mais amplo que a concordância sobre a solução.

| Questão de revisão | Trio | Único |
|---|---|---|
| Quem paga pela proteção e por que a posição de Washington importa diante dos antecedentes | C1, X7 | U1 |
| Escopo bilateral e tarefa já atendida por IA | C3, X1 | U2 |
| Interpretação da renda de exclusividade e das margens chinesas | C4 | U3 |
| Condições conjuntas para o resultado político e comercial | X4 | U4 |
| Reconstrução das amostras dos mapas | E4, X6 | U8 |
| Assistência individual e risco compartilhado pelos controles | E3 | U9 |
| Linhas da tabela 1 em que Pequim financiaria a abertura | X2 | U10 |
| Decomposição do ganho tomando o risco inicial como referência | C2, E1 | — |
| Valor da cópia na compra inicial e na contingência | E2 | — |
| Probabilidade de corte se a exigência persiste | X3 | — |
| Finalidade da associação com distância diplomática e ordem das ressalvas | C5, X5 | — |
| Extensão do teste de participação com probabilidades interiores | — | U5 |
| Custo de preparar uma cópia operacional para a firma marginal | — | U6 |
| Interpretação da falha de certificação após a concessão | — | U7 |
| Precisão do nome dos dois indicadores no resumo e na tabela 2 | — | U11 |

Sete temas aparecem nos dois formatos e quatro aparecem apenas em cada um. Há proximidade entre E2 e U6, mas justificar valores distintos da cópia em dois momentos não equivale a justificar o preparo da cópia pela firma marginal. C5 e X5 tratam da pergunta empírica, enquanto U11 pede nomes mais específicos para as medidas. Outra granularidade alteraria as contagens.

## O que cada leitura acrescentou

**Trio.** Nas duas últimas linhas da tabela 1, fixar primeiro o risco em 0,456 deixa um ganho líquido de 4,6 pontos percentuais. A queda do risco acrescenta 11,4 pontos nessa ordem. Essa decomposição é contábil. Na adjudicação de C2, o revisor também verificou que, se apenas a vantagem americana sob abertura cair de 0,56 para 0,50 no exemplo de valor estratégico 1,50, a comparação a risco fixo fica em −1,4 ponto e a de equilíbrio em +10 pontos. Pequim ainda paga, mas a concordância de Washington não é necessária para o exemplo. Esse contraste adicional é do adjudicador e não entra como achado extra do trio.

**Leitor único.** U5 mostra que, se a função de adoção fechada for contínua e tiver uma única raiz, pode-se avaliar a demanda fechada na participação aberta mesmo quando só parte das administrações exige certificação. O critério compara parcelas de mercado. As conclusões sobre concessões, financiamento e lucro continuam exigindo condições próprias.

## Consumo e limites

O [registro por leitor](tokens.md) foi gerado pelo [script local](medir_tokens.mjs) com os quatro arquivos de execução na ordem informada. O último total acumulado de cada leitor inclui entrada em cache uma vez e inclui raciocínio na saída. A razão trio/único foi 2,64 no total e 2,79 excluindo entrada em cache. O denominador de cada razão é o consumo do leitor único. Os totais abrangem a leitura, as chamadas de ferramentas e a produção dos pareceres pelos leitores. Excluem coordenação, adjudicação, carta editorial, edição e compilação. Não são custos monetários.

Há um único paper, sem repetição ou sorteio da ordem. A profundidade e extensão dos textos também diferem. Revisores de adjudicação distintos podem aplicar graus de exigência diferentes. Uma leitura única parece econômica para triagem. A decomposição encontrada pelo trio tem valor suficiente para justificar leituras independentes numa revisão substantiva deste artigo. Não alterei o procedimento padrão.
