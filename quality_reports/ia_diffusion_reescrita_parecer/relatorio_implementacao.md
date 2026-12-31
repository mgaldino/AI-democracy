# Relatório de implementação, etapa 1

Arquivos editados: `ia_diffusion.Rmd`, `model/ia_duas_artigo.py`, `model/ia_reversao_certificado.py`, `model/figuras_ia_duas.R`, `model/LEIA_IA_DUAS.md`. Nenhum código modificado foi executado e o PDF não foi renderizado. Só análise sintática (`ast.parse`, `parse()` do R). Nada foi commitado.

## Por achado

| ID | O que foi feito | Onde |
|---|---|---|
| D-01 | Referência com compromisso após a condição de preferência: 0,4146, 0,4200, 0,5400; "second best"; promessa anterior à jogada de Beijing, vinculante e crível; razão pela qual não está disponível. | Does Washington welcome release? |
| D-02 | Exceções mantidas; frases dizem quais resultados as usam. | Modelo, após as Assumptions 3 e 5 |
| D-03 | Lema 3 (caso em forma fechada) com prova e instância; condições (ii)-(iv) necessárias dado (i). Proposição 3 inalterada. | Antes da Prop. 3; A.4 |
| D-04 | Diz que vendas e lucros americanos não entram no payoff de Beijing. Nenhum parâmetro novo. | Modelo, Payoffs |
| D-05 | Ordem das seções mantida; uma frase diz que o teste compara conjuntos de equilíbrios e é teórico. | Após a Prop. 2 |
| D-06 | Tabela da regressão e texto movidos para o apêndice. | A.8 |
| D-07 | Financiamento e exigência descritos como cenários; frase sobre R<=0. Nenhum caso novo. | Modelo, Payoffs |
| D-08 | A.7 prova que a função fechada reproduz a regra anterior na economia principal; seis comparações; limite e convenção declarados; verificação exata no certificado. | A.7; Reconsidering a demand; certificado |
| D-09 | Função fechada apresentada como contrafactual que isola a mudança da decisão a uma participação dada. | Reconsidering a demand |
| D-10 | Inclinação de T_j e condição em que vendas desencorajam exigências, com escopo. | Após o Lema 3 |
| D-11 | Coluna Partner com valores, apresentada como medida de bem-estar separada; decomposição da variação; frase sobre exigência induzida; driver calcula e confere os seis valores. | Introdução, Tabela 1; A.7; ia_duas_artigo.py |
| D-12 | Uma frase deixa de lado medidas do parceiro antes da primeira compra. | Modelo, Equilibrium |
| D-13 | Parágrafo curto sobre generalidade e sobre o que os pesos acrescentam. | Conclusão |
| D-14 | Oito unidades comuns mantidas (ver T-21). | Modelo |
| X-01 | Lema 1 com prova e enunciado em linguagem corrente. | What do American sales reveal? |
| X-02 | Abstract diz que alguns governos deixam de exigir. | Abstract |
| X-03 | Figura 1 com linha de referência e linha para qualquer das regras impostas; 14,03% na figura e na legenda; barras removidas. | Introdução; figuras_ia_duas.R; CSV do driver |
| X-04 | Economia principal como fio; todos os mercados nomeados em uma tabela. | Tabela de mercados |
| X-05 | Alignment e termos explicados no primeiro uso; resultados antes da literatura. | Introdução |
| X-06 | Antiga Prop. 4(b)-(c), J_C e teste local no apêndice; 4(a) virou Remark 1; teste de garantia curto. | A.5; Which market shares... |
| X-07 | Igual a D-06. | A.8 |
| X-08 | Cinco jogadores listados, payoffs exibidos, solução pelas etapas da Figura 2. | The model |
| X-09 | Frase sobre a relação entre as duas perguntas; ordem mantida. | Introdução |
| X-10 | Passagens comprimidas reescritas com a inferência explícita; conclusão diz a direção da mudança. | Corpo e conclusão |
| X-11 | Regras definidas juntas em uma tabela, um rótulo cada. | What do American sales reveal? |
| X-12 | Tabela de notação; nenhum símbolo renomeado. | Início do apêndice |
| X-13 | Tabela 1 permanece na introdução. | Introdução |
| X-14 | Um parágrafo de robustez. | Does Washington welcome release? |
| X-15 | Frases sobre transferência de armas unidas e ligadas à definição de mu; duas citações mantidas. | Modelo, Political conditionality |
| X-16 | Ambientes amsthm para hipóteses e resultados. | Todo o texto |
| X-17 | Uma prova com título por resultado; verificações computacionais em A.7; divulgação na nota da Tabela 1. | Apêndice |
| X-18 | Quebras de página só antes de referências, apêndice e A.8; "we" removido; "iff" só no apêndice. Layout a conferir no render. | Todo o texto |
| T-01 | Numerado como Lema 2, com prova. | Antes da Prop. 2; A.2 |
| T-02 | Dividida em Remark 1 (corpo) e Proposição A.1. | Corpo; A.5 |
| T-03 | Apenas tabela de notação. | Apêndice |
| T-04 | "Policy/access" para Beijing, "demand" para Washington; "mandatory" no lugar de "forced". | Todo o texto e certificado |
| T-05 | Apenas tabela de notação. | Apêndice |
| T-06 | Prova da Prop. 2 reunida sob um título. | A.3 |
| T-07 | Passo da taxa finita anunciado como parte 4 e dividido em (4a)-(4e). | A.4 |
| T-08 | PBE com previsão comum por política de acesso; crenças após participações inesperadas; payoffs reunidos. | Modelo, Equilibrium |
| T-09 | Restrição da razão chamada de referência; leituras de elasticidade e densidade; quais resultados a usam. | Após a Assumption 5 |
| T-10 | Figura nova de limiares em dois painéis (deslocamento e movimento). | Figura 3; CSV do driver; R |
| T-11 | Seis comparações listadas; topologia em nota de rodapé. | Prop. 3 |
| T-12 | Exemplos e comentários retirados dos enunciados. | Props. 1 e 2 |
| T-13 | Faixa de dissuasão completa sombreada nos dois painéis, extremos rotulados. | Figura 4; figuras_ia_duas.R |
| T-14 | Barras removidas; referência com risco fixo incluída. | Figura 1 |
| T-15 | Hipóteses numeradas; I_j antes da continuidade; "admissible" definido. | The model |
| T-16 | Tabela de mercados numéricos com parâmetros. | The model |
| T-17 | Equações citadas numeradas e referidas pelo número. | Todo o texto |
| T-18 | "Guaranteed" e "possible" definidos antes do uso técnico. | Modelo, etapa 2 |
| T-19 | Nota da Tabela 1 diz que as entradas iguais são coincidência de parâmetros. | Nota da Tabela 1 |
| T-20 | Tabela dividida em "Given release" e "With Beijing's choice". | Tabela de garantias |
| T-21 | Oito unidades mantidas; montagem repetida em A.1 reduzida. | A.1 |
| E-01 | Qualificações sobre preços, margens e lucros de hospedagem no abstract e na introdução. | Abstract, introdução, conclusão |
| E-02 | Origem exploratória e escolha de participações redondas declaradas. | Nota da Tabela 1, tabela de mercados, A.7 |
| E-03 | "Gain customers" onde se trata de clientes. | Abstract, introdução |

## Marcadores

Nenhum. Os seis valores do ganho do parceiro vêm da conferência independente enviada pelo coordenador e entraram no texto; `model/ia_duas_artigo.py` passa a calculá-los e a conferi-los por `assert` (tolerância 1e-6), ainda sem execução.

## Conferência independente incorporada

1. Convenção da função fechada abaixo de 0,11545 declarada no corpo e em A.7.
2. Referência com compromisso reescrita sem afirmar que o serviço ordinário é o melhor compromisso.
3. Necessidade de (ii)-(iv) dado (i) incluída após o Lema 3. A família que mostra a classe não vazia para todo r finito (seção S2 de `verificacao/analytical_check.md`) não foi incluída; era opcional e não a conferi.
4. Desigualdade estrita entre pi_O e pi_C só com massa eleitoral entre os limiares.
5. Coluna Partner com valores, medida de bem-estar separada, sinal positivo sob dissuasão completa.

## Provas: conferência e dúvidas

- Lemas 1, 2, 3, instância (mu = 0,27, e = 0,004) e argumento de A.7: conferidos à mão, sem erro nos enunciados do brief.
- Conjuntos completos do mercado de decisões inalteradas ({0,80; 0,8138; 0,84} e {0,7893; 0,8205; 0,83}): vêm das conferências dos pareceristas. O driver passa a verificá-los com tolerância 5e-5, ainda sem execução.

## Frases que precisam da aprovação do autor

1. Razão de a promessa de serviço ordinário não estar disponível: os compradores assinam antes da eleição e o governo em exercício não pode vincular o próximo.
2. "Release is nevertheless a second best for Washington."
3. Financiamento e exigência como cenários, e a frase sobre R <= 0.
4. O parágrafo de generalidade na conclusão (D-13).
5. A frase sobre medidas do governo parceiro antes da primeira compra (D-12).
6. A frase que relaciona as duas perguntas na introdução (X-09).
7. O abstract inteiro, em especial a frase sobre os governos que deixam de exigir (X-02).

## Pendências e riscos

- Etapa 2: rodar o driver, o certificado e as figuras; renderizar o PDF.
- Conferir no render: ambientes amsthm via `\bproof`/`\eproof`, `longtable`, `\IfFileExists` das figuras, posição de rótulos e inset nas Figuras 3 e 4.
- A Figura 3 ainda não existe em disco (`figures/ia_duas_limiares.pdf`).
- Referências às seções do apêndice (A.1 a A.8) são digitadas à mão.
- O texto não informa a origem dos parâmetros do mercado de exceções de A.2.
- O mercado de exigência induzida vem da busca exploratória (`ia_permanente.py` varre esses valores); o texto diz isso.
- `ia_diffusion.md`, `ia_diffusion_referencia.md`, os solvers compartilhados e o ZIP em `output/` não foram tocados e ficam defasados em relação ao Rmd.
- O dashboard do DCP não foi atualizado (fora dos arquivos que o brief permite editar).

## Rodada 2

Nada foi executado nem renderizado; só análise sintática. Implementei os 25 itens, sem discordâncias. A meta de 16 páginas (seção D) só pode ser conferida no render. A pendência da Rodada 1 sobre a ausência de `figures/ia_duas_limiares.pdf` está resolvida.

| Item | O que foi feito |
|---|---|
| 1 | `md_extensions: "-latex_macros"` em `pdf_document`. |
| 2 | Chaves trocadas por `\begingroup\small` e `\endgroup`. |
| 3 | `\addtocounter{table}{-1}` após a longtable. |
| 4 | A.7: primeiro passo enunciado em [0,1; 0,21]; a extensão da fórmula vale entre n_O^all e a borda inferior; nenhuma participação aberta abaixo de n_O^all. Docstring de `closed_schedule()` ajustada. |
| 5 | Passo 6 escreve "comparisons (i), (ii) and (iii)", "comparison (iv)", (v), (vi). L443-L452 usam "Condition" e não são ambíguas. |
| 6 | Frase substituída pela redação proposta. |
| 7 | Desigualdade trivial removida do certificado. |
| 8 | Figura 4: escala vertical comum (0,605 a 0,720), mesmos ticks, faixa nos dois painéis, um único rótulo da faixa em A, rótulos "one equilibrium" e "three equilibria" junto às linhas, inset em A acima da faixa com escala própria e título; legenda explica o inset e a faixa; linhas de grade removidas. Posições dos rótulos conferidas só por cálculo; precisam de conferência visual. |
| 9 | Figura 3: rótulos das duas participações em lados opostos das linhas; "Electoral band" na parte de baixo da faixa; legenda identifica a segunda linha em A como participação aberta sob discrição. Conferência visual pendente. |
| 10 | Remissões ao apêndice no corpo (texto, notas e tabelas) reduzidas; contagem por busca: 14. |
| 11 | As sete equações passaram a ser citadas; nenhum rótulo fica sem referência. |
| 12 | A.1 remete às equações numeradas e mantém só as derivações. |
| 13 | "Regime" substituído por "policy" nas quatro ocorrências. |
| 14 | Parágrafo reescrito com as duas perguntas explícitas. |
| 15 | Prova do teste em ambiente proof, com marca de fim. |
| 16 | Busca exploratória fica na nota da Tabela 1 e em A.7; a nota da tabela de mercados mantém v, R, phi. |
| 17 | Reduzido a uma frase. |
| 18 | Parágrafo encurtado, com a convenção em uma oração e a região. |
| 19 | Frase passa a dizer o que a proposição acrescenta. |
| 20 | Comparação 0,70 contra 0,708 em uma frase. |
| 21 | Tabela 2 com colunas `p{}` e `\arraystretch` de 1,3. |
| 22 | "In every row of the table." |
| 23 | Legenda da Figura 1 explica o traço. |
| 24 | Nota da tabela de mercados diz que o mercado de exceções é construído em A.2. |
| 25 | Linhas em branco duplas removidas. |

## Rodada 3

Só análise sintática do R; nada executado, renderizado ou commitado. Posições dos rótulos calculadas sobre os dados e a conferir no render; a meta de 16 páginas também.

| Item | O que foi feito |
|---|---|
| 1 | Inset de A movido para dentro da faixa (21,0 a 27,8; 0,640 a 0,686), com título, curva, linha tracejada e rótulos separados; rótulos das participações abaixo da linha. |
| 2 | Rótulo da faixa em A perto do topo (0,693) e repetido em B no meio da faixa. "20.03%" movido para 0,710. |
| 3 | "21%" em B movido para 0,690, dentro da faixa. |
| 4 | Frase dividida em duas. |
| 5 | Cortes abaixo. Também reduzi a altura da Figura 4 de 3,90 para 3,55 pol. |

Cortes e encurtamentos do item 5:

- Tabela de mercados: saíram da primeira coluna "Table 1, Figures 1, 3A, 4", "Table 4" (dois países) e "Figure 3B"; cabeçalho "Market and use" virou "Market"; larguras das colunas redistribuídas.
- Legenda da Figura 4: saíram "The curves ... and the vertical segments give the solutions at the endpoints" (fundida em uma frase curta), "is the interval of complete deterrence with unique shares", "within it a horizontal line meets only the segment at 20.03% under closed weights and only the segment at 21% under open weights" e "The inset in A magnifies the left end of the closed curve on its own vertical scale: the line at 0.631 meets the curve once, at 21.59%, and passes below the segment that starts at 20.03%" (restou "detailed in the inset").
- "The thresholds differ across policies, but they lie on the same side of the band."
- Parágrafo da inclinação após o Lema 3: saiu "The second inequality on c has a substantive reading"; fórmula passou para o texto corrido.
- Nota da tabela de garantias: "At fixed mu, guaranteed means every pair and possible means at least one. Beijing retains in a tie." (ambas já estão no texto).
- Legenda da Figura 3: "A shift of the curve at given sales changes the decision." e "A movement along the curves changes the decision." (já no texto e nos títulos dos painéis).

Ajustes finais (mesmas regras, só análise sintática):

| Item | O que foi feito |
|---|---|
| F1 | Figura 4, painel B: rótulo da faixa centrado em x = 15,4 com cex 0,76. |
| F2 | "In the main market, all six comparisons of Proposition 3 below hold throughout ..." |
| F3 | Saiu a frase de roteiro "This section starts from what release does at a given share and then asks what a rise in American sales says about Washington's behavior" (a seguinte virou "I distinguish rules for Washington's demands"). O quarto parágrafo da conclusão virou uma frase; saiu "American suppliers can gain customers" e a repetição "if Washington responds to sales as before, yet pay if Washington reconsiders a demand at the same level of sales" (está no abstract e na introdução). Saíram ainda "The terms of (10) are equilibrium objects" (fundida com a frase seguinte) e "Changes in the number of customers exposed can move both". |

Última lista: os 12 reparos de redação e o rótulo "three equilibria" da Figura 4B foram aplicados como pedidos (só análise sintática do R; a extensão de 16 páginas a conferir no render).
