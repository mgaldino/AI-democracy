# AI Diffusion com desconto das firmas

## Estado

O desconto foi incorporado à [referência técnica](../../ia_diffusion.Rmd) por decisão de Manoel em 31/12/2026. Este estado substitui a pendência decisória do plano de investigação e a hipótese de extensão mencionada na tutoria. A tag local anotada `ia-diffusion-v1.0` guarda a versão anterior e o pacote original. A tag `ia-diffusion-v2.0` identifica a versão com desconto. Sem publicação ou envio. [Espaço autoral](../../ia_diffusion.md), cópia histórica ia_diffusion_referencia.md e nota de 30/12 preservados. Não sincronizar automaticamente esses arquivos.

### Decisões e alcance

- Só as firmas compradoras descontam o segundo fluxo líquido. A taxa comum finita e não negativa entre compras é ι. O custo de capital motiva a escolha. Limites de crédito e financiamento específico por fornecedor alterariam o jogo. Os governos preservam suas preferências.
- Manoel escolheu a opção A com 10% em todos os exemplos. Na Tabela 1, B fechado 0,27, B aberto 0,21, h 0,17, c 0,23 e e 0,05. Médias 0,35, 0,631, 0,64, 0,68 e 0,80. A Figura 3 ilustra a multiplicidade a 0,708. A alternativa B manteria a faixa antiga em A.7, com o máximo da curva fechada menos visível. A solução de deixar exemplos a taxa zero ou deslocar o desconto ao apêndice foi superada pelo pedido de incorporar o desconto e recalibrar.
- As ilustrações próprias de A.4 e A.5 usam respectivamente (h,c) de (0,265, 0,42375) e (0,8, 0,3968) para manter 50% a 52% e 80% a 83%. A.4 prova P3 para cada taxa finita em um conjunto relativamente aberto das demais primitivas, sob as duas regras impostas. A.7 certifica a regra anterior contra discricionariedade para μ de 0,635 a 0,650 e C/v de 0,12 a 0,23. Não transportar o certificado para a função fechada. Uma única continuação não prova uma garantia entre todos os pares.
- P1 a P4 e corolário passaram pela revisão adversarial após as correções registradas no [parecer](../ia_diffusion_desconto_modelo/revisoes.pdf). Revisão de Python e R por agentes distintos da implementação antes de executar. Conferência visual independente das 30 páginas, sem cortes. As figuras em R usam fontes PDF padrão sem incorporação. Reprodução em pasta vazia [conferida](../ia_diffusion_desconto_modelo/verificacao.md). A Tabela 4 descritiva foi preservada sem nova estimação. Não há nova decisão editorial de periódico.
- A pedido de Manoel, manter F/O e o restante da notação preexistente até discutir as sugestões. A revisão de notação recomenda C/O em romano, K para o custo, médias e participação identificadas pelas exigências e r para a taxa. Evitar C desacompanhado para designar ao mesmo tempo custo e regime fechado.

### Próximos passos e leitura

1. Discutir as páginas 1 e 2 do [parecer](../ia_diffusion_desconto_modelo/revisoes.pdf) antes de alterar símbolos. A página 3 sintetiza o parecer matemático. Fonte em [revisoes.md](../ia_diffusion_desconto_modelo/revisoes.md), compilável com Pandoc e pdfLaTeX.
2. Se houver autorização de renomeação, aplicar no Rmd, extrato das provas, rótulos, tabelas, figuras e guias de reprodução. Conferir invariância numérica e revisão independente. Usar [PDF do artigo](../../output/pdf/ia_diffusion.pdf), [guia](../../model/LEIA_IA_DUAS.md), [pacote](../../output/ia_diffusion_fontes.zip) e [verificador](../ia_diffusion_desconto_modelo/verificar.sh). O verificador para esta versão presume 30 páginas e compara Figura 2 e Tabelas 2 e 4 com v1.0.
3. Na retomada da [tutoria](2026-12-20_ia_diffusion_reescrita.md#estado), Manoel escreve no Markdown. Tratar o desconto como parte do modelo da referência técnica. Para o histórico de decisões, consultar a [investigação](../2026-12-31_desconto/investigacao.pdf) e a [comparação de calibrações](../2026-12-31_desconto_mu/medias.pdf).
