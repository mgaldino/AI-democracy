# AI Diffusion — revisão conjunta da notação

## Estado

Manoel aprovou a revisão conjunta em 31/12/2026. Esta decisão substitui a pendência sobre símbolos no [plano do desconto](2026-12-31_ia_diffusion_desconto_modelo.md#estado). A referência é [ia_diffusion.Rmd](../../ia_diffusion.Rmd) e o [PDF de 30 páginas](../../output/pdf/ia_diffusion.pdf). A tag local anotada ia-diffusion-v2.1 distingue esta revisão da ia-diffusion-v2.0, que já incorporava o desconto. A ia-diffusion-v1.0 guarda a versão anterior ao desconto. Sem envio ou publicação. O [Markdown autoral](../../ia_diffusion.md) e ia_diffusion_referencia.md permanecem intactos.

### Convenções aprovadas

- C e O em romano designam closed e open. O custo de publicação é K. A troca conjunta elimina a ambiguidade de C e evita a alternativa de indexar o custo por pub.
- A taxa comum das firmas é r. O desconto incide apenas no fluxo líquido da segunda compra. A ilustração mantém 10%. A função de risco é f_r. A participação sob exigência obrigatória é n_j com expoente all. A comparação de um par arbitrário depois da P3 usa n_C e a_C(n_C), sem antecipar unicidade.
- As médias nas pontas de M_j usam os expoentes all e none. Sua ordem pode inverter, como mostra a Tabela 5. Evitar barras de limite inferior e superior. A frequência necessária para sustentar a previsão usa π com expoente req. A frequência efetiva continua π.
- Em A.4 as três previsões abertas usam n_O com expoentes P, S e D. Compartilham a mesma participação fechada. Índices de países vêm depois da vírgula. Os geradores mantêm nomes internos históricos por compatibilidade e exportam os rótulos novos. A primeira coluna do CSV de curvas usa C e O.
- Sem alteração de parâmetros, regras, quantificadores ou resultados. Revisão independente confirmou equivalência matemática. Os geradores passaram por review-python e review-r antes da execução. A conferência visual incluiu as 30 páginas e nova inspeção das páginas 11–15 após ajuste de paginação. A parte empírica começa na 13. A Tabela 4 foi preservada, sem reestimação.

### Retomada

1. Consultar o [artigo](../../ia_diffusion.Rmd) e o [guia de reprodução](../../model/LEIA_IA_DUAS.md). O [parecer da v2.0](../ia_diffusion_desconto_modelo/revisoes.pdf) documenta a motivação das trocas e a revisão anterior do desconto.
2. Para reproduzir, usar o [ZIP](../../output/ia_diffusion_fontes.zip) e rodar sh model/reproduzir_ia_duas.sh da raiz extraída. Para comparar com v2.0 no repositório, usar sh quality_reports/ia_diffusion_notacao/verificar.sh. Ver [verificação](../ia_diffusion_notacao/verificacao.md). O verificador da etapa do desconto permanece histórico e específico à v2.0.
3. Na retomada da [tutoria](2026-12-20_ia_diffusion_reescrita.md#estado), usar os símbolos da v2.1 ao discutir o texto de Manoel. Não sincronizar a escrita autoral sem pedido.
