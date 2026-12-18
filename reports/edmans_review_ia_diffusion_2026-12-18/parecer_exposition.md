# Parecer de Exposition (Framework Edmans)

## Score — 8/10

O leitor entende na primeira página por que uma seguradora brasileira pode preferir o serviço americano quando consegue executar um modelo chinês. O que exige mais trabalho é descobrir **quando Pequim quer pagar para produzir esse resultado**. A única proposição em destaque compara duas políticas de acesso. A escolha política que dá interesse ao artigo aparece na página seguinte, em duas desigualdades separadas. Eu daria a essa escolha a mesma visibilidade que o texto já dá à decisão das empresas.

**Escopo da leitura.** Li integralmente as linhas 1–344 de `ia_diffusion.Rmd` e o texto extraído das dez páginas de `output/pdf/ia_diffusion.pdf`, incluindo as duas tabelas, a cronologia da Figura 1, as referências e as provas A.1–A.6. Conferi os dois arquivos por SHA-256.

- Rmd — `1ec1213c2f4552c295851a0d9b2b5a724311b70f1696eddad4eb9a32a6fae085`
- PDF — `be679cccfd9a247805d6b8e17a856191b66a537c0a9e1a1d71cde0f1cbcd7d6e`

Avaliei a exposição para leitores de economia política internacional, sem presumir periódico. A análise se limita ao manuscrito e à rubrica de exposição. Não fiz busca de novidade, verificação externa de fontes, replicação ou auditoria das provas. Os localizadores abaixo indicam linhas do Rmd e páginas desta versão do PDF.

## Avaliação por dimensão

### Clareza — Boa

#### Qualidade da escrita

A abertura faz o leitor imaginar duas decisões plausíveis para a mesma tarefa. A volta à seguradora na p. 5 explica por que uma proteção valiosa pode permanecer invisível nos dados de tráfego. A Figura 1 permite saber quem decide antes de qual choque. A frase “Only Beijing decides” evita atribuir a Washington um veto que o jogo não lhe dá. Não encontrei erros recorrentes de gramática ou digitação.

**X1 — Delimitar a pergunta sobre difusão na primeira resposta.** Resumo e introdução, linhas 22, 25–29 e 70–74, pp. 1 e 3. A pergunta fala em “global diffusion”. O resumo menciona a escolha de fornecedor, e a introdução já diz que as mesmas firmas podem usar IA o tempo todo. Mas “can use AI throughout” deixa em aberto se alguma firma pode abster-se. No modelo, a massa de compradores é fixa, cada firma escolhe um fornecedor para uma tarefa e a comparação vale para um país parceiro por vez. A abertura global funciona se o leitor souber de imediato qual margem da difusão recebe resposta. Manteria a pergunta e substituiria as duas frases seguintes na introdução por “I study one margin of global diffusion. In each partner country, firms already committed to using AI for a task choose whether to buy the American service or use a Chinese alternative.” No resumo, “Among firms that will use AI for a given task, I model the choice of supplier” faria a mesma delimitação.

#### Significância econômica

O exemplo da p. 2 é mais informativo do que um número isolado no resumo. A participação americana passa de 62,8% a 56% se o acesso é certo e de 40% a 56% no cenário com dissuasão. Essa inversão mostra a ordem de grandeza e o contrafactual. O texto a identifica como hipotética. Eu preservaria o resumo sem estimativa numérica. Destacar os 23,1 pontos percentuais da RAND ali daria destaque a uma associação entre países que o próprio artigo explica ser insuficiente para identificar o mecanismo.

**X2 — Dizer na Tabela 1 quais aberturas Pequim financiaria.** Linhas 39–64, 147–163 e 327–332, pp. 2, 5 e 10. O título da seção anuncia concordância entre os governos. A nota explica os sinais dos pagamentos, mas só bem depois o leitor conhece a regra de oferta. Na primeira linha, Pequim perderia 0,1200 e escolheria manter os pesos fechados. Na última, financiaria a abertura apesar da oposição americana. A distinção pode ser feita sem nova coluna. Acrescentaria à nota “Beijing would finance release in the last two rows. The first row shows what release would do if imposed. Washington would welcome release only in the middle row.” Isso também põe em evidência a diferença entre ganhos dos fornecedores e a preferência do governo americano.

#### Precisão da linguagem

**X3 — Explicar por que menor perda pode coexistir com maior risco.** Linhas 31, 101–117 e 123–131, pp. 1, 3 e 4. A narrativa inicial percorre a trajetória em que Washington desiste de exigir alinhamento. A seguir, o texto diz que a redução da perda esperada pode ter qualquer sinal. Falta a intuição política para o sinal menos óbvio. A uma participação americana fixa, se a exigência persiste, o parceiro menos exposto escolhe menos alinhamento. Com isso falha mais frequentemente na certificação. A probabilidade de execução após a falha continua igual. A distinção entre perda em caso de corte e frequência de corte é essencial para interpretar a proteção. Logo antes da proposição, sugiro “At a given US market share, a local backup makes a cutoff less costly. If Washington still requires certification, the partner aligns less and is more likely to fail. The backup can therefore make a cutoff more frequent even as it limits the damage each time. In the case below, Washington drops the requirement altogether.” A última frase marca a passagem para um caso suficiente.

**X4 — Reunir a condição comercial e os dois incentivos políticos.** Linhas 125–163 e 273–313, pp. 4–5 e 8–9. A identidade para a variação da participação é geral para cada par de soluções. A proposição impõe distribuição, limites do suporte e uma condição de monotonicidade que asseguram uma comparação com adoção única. É sob essas hipóteses suficientes que o artigo demonstra o critério apresentado como “if and only if”. O texto em seguida deriva quando os governos favorecem a abertura, mas deixa ao leitor juntar as hipóteses para reconstruir a afirmação central do resumo. Acrescentaria ao final do argumento, antes de “Multiple equilibria”, uma síntese curta, sem novo teorema. Sugestão de redação em inglês, com a notação do artigo.

> Suppose the proposition’s conditions hold and release raises the US share. Beijing finances the expansion of its rival’s market if the alignment it prevents is worth the cost, \(v a_F>(1+\phi)R\). Washington also welcomes release if \(\mu<\mu^*\). Above that threshold, while the same certification patterns persist, American suppliers still gain but Washington would prefer to keep the weights closed.

Essa síntese mantém a distinção entre quem escolhe e quem apenas prefere. O trecho sobre multiplicidade e A.6 já delimitam bem o que se pode concluir quando há mais de uma previsão consistente. Eu os manteria separados.

### Extensão — Enxuto

#### Introdução

A introdução termina no início da p. 2. O leitor recebe contexto, mecanismo e interlocutores nessa ordem. O parágrafo sobre a proteção financiada pelo rival e o contraste com tarefas diferentes justificam o espaço dedicado à literatura. Não acrescentaria uma seção autônoma de revisão.

#### Notas de rodapé

Há uma nota de afiliação e uma nota substantiva na p. 5. A nota substantiva informa a fonte e o denominador da padronização da distância diplomática. A quantidade é adequada.

#### Extensões desnecessárias

O contraexemplo de lucro menor em A.5 limita uma leitura apressada da tabela. A.6 mostra por que as previsões de adoção afetam a oferta de Pequim. A proposta experimental deixa claro que a assistência antecipada pode melhorar outras habilidades. Essas passagens merecem permanecer.

**X5 — Dar à comparação entre países uma pergunta que decorra da teoria.** Linhas 167–171 e 194–202, pp. 5–6. A seguradora mostra por que o tráfego pode ocultar a proteção. Logo depois, “Do Chinese models gain more ground in countries diplomatically distant from the United States?” parece introduzir uma previsão do jogo. Só após as estimativas o leitor aprende que distância diplomática não mede a crença das firmas nem a valoração americana. Anteciparia esse limite e enquadraria a tabela como exercício de interpretação. Uma transição possível seria “Can country traffic data distinguish firms replacing an American service from firms keeping a Chinese backup? Consider a pattern that could arise even without anticipation. Countries already facing restrictions may rely more on Chinese providers.” Depois apresentaria a associação com distância diplomática, mantendo explícito que a lista de 2026 não recupera a disponibilidade em 2025.

**X6 — Tornar legível a passagem dos mapas à amostra.** Linhas 171–194, pp. 5–6. O texto passa de 114 e 145 classificações recuperadas para 109 e 136 países elegíveis. A nota informa a exclusão dos Estados Unidos e da China e os controles, mas não discrimina quais filtros explicam as demais perdas. “Both maps” também pode significar apenas presença nos mapas, enquanto a nota de rodapé se refere à interseção das amostras analisadas. Acrescentaria à nota da tabela uma linha com as exclusões observadas por motivo em cada fonte, após conferir o fluxo amostral. Para a amostra comum, “Eligible in both samples (105 countries)” explicitaria o denominador. Não há informação suficiente no manuscrito para imputar motivos às perdas.

### Citações — Precisas quanto à correspondência interna

#### Problemas específicos

As onze entradas da bibliografia têm uso identificável. As fontes de dados ficam junto das variáveis, e as remissões à figura da RAND e à página da Microsoft ajudam a localizar o que foi classificado. Não identifiquei citação ornamental de método padrão nem divergência interna entre autor, ano e referência. A fidelidade externa das atribuições fica fora deste parecer.

**X7 — Separar o papel de cada interlocutor na comparação central.** Linhas 35–37 e 218–238, pp. 2 e 7. O parágrafo que começa com “An outside patron” reúne seis referências em três grupos. O contraste final com Bessler é mais fácil de reter porque explicita a unidade da comparação. Daria tratamento igualmente direto a Clayton e coautores e a Farrell e Gallini, preservando as atribuições já feitas pelo artigo e sem alegar precedência. Por exemplo, “A supplier may invite competition to reassure buyers (Shepard 1987, Farrell and Gallini 1988). A dominant power may attract partners by limiting its own discretion (Ikenberry 1998, Clayton, Maggiori, and Schreger 2026). Here Beijing pays to protect buyers because it wants their government to concede less to Washington. Washington retains discretion over access.” Manteria em seguida a frase sobre a mesma tarefa. O ganho é tornar explícitos o agente que financia a proteção e o motivo político.

## Veredicto geral sobre exposition

A apresentação já permite entender a contribuição sem acompanhar toda a álgebra. A revisão de maior retorno seria dar ao leitor um ponto único onde ele possa verificar por que há expansão americana, por que Pequim paga por ela e por que Washington pode preferir o contrário de seus fornecedores. O exemplo hipotético e a distinção entre tarefa e fornecedor merecem permanecer. A seção empírica funciona melhor como demonstração dos limites do que se observa.

## Cinco sugestões prioritárias

1. **X4** — Reunir as condições do resultado político antes da discussão da multiplicidade.
2. **X3** — Explicar o efeito da menor exposição na probabilidade de falhar na certificação.
3. **X1** — Definir a margem de difusão logo após a pergunta.
4. **X5** — Explicar antes da tabela o que uma associação entre países permite aprender.
5. **X2** — Mostrar quais linhas da Tabela 1 resultariam da escolha de Pequim.

## Índice único das críticas verificáveis

| ID | Localizador no Rmd | Resumo |
|---|---|---|
| X1 | 22, 25–29, 70–74 | A abertura pode explicitar que todas as firmas já escolherão algum fornecedor de IA. |
| X2 | 39–64, 147–163 | A primeira linha da Tabela 1 é contrafactual e a nota deixa implícita a decisão de Pequim. |
| X3 | 31, 101–117, 123–131 | Falta explicar a possibilidade de maior frequência de corte sob certificação persistente. |
| X4 | 125–163, 273–313 | A proposição e os critérios políticos aparecem separados, sem síntese das condições conjuntas. |
| X5 | 167–171, 194–202 | Os limites da distância diplomática como medida aparecem depois da associação estimada. |
| X6 | 171–194 | As exclusões entre as classificações recuperadas e as amostras elegíveis não estão discriminadas. |
| X7 | 35–37 | As analogias com compromisso do fornecedor e autocontenção da potência compartilham uma única frase. |
