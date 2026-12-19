# IA Diffusion · interpretação da Proposição 3 após a avaliação formal

## Estado

Esta versão de 29 páginas foi arquivada antes dos [ajustes do Deep Review](2026-12-19_ia_diffusion_deep_review.md#estado). [Artigo](../../output/ia_diffusion_98e9edd967b4/ia_diffusion.pdf) · [Fonte](../../output/ia_diffusion_98e9edd967b4/ia_diffusion.Rmd) · [Pacote reproduzível](../../output/ia_diffusion_98e9edd967b4/ia_diffusion_fontes.zip) · [Diff](../ressubmissao/ia_diffusion_pos_parecer_2026-12-19/alteracoes_finais.diff) · [Revisão independente](../ressubmissao/ia_diffusion_pos_parecer_2026-12-19/revisao_independente.md).

O [parecer formal completo](../2026-12-19_review-formal-model.md) e o [contrato](../argument_contracts/ia_diffusion/bea28718a2bd/argument_contract.md) documentam a [versão anterior arquivada](../../output/ia_diffusion_bea28718a2bd/ia_diffusion.Rmd). A nota 8,6 refere-se àquela versão. O pedido atual é uma revisão independente das mudanças. Não houve novo painel editorial, coleta, alteração de scripts, envio externo ou commit.

### Decisões sobre os onze comentários

- **D19-01 e RX19-01**. Na p. 10, contrastar a passagem de 80% para 83% sob a regra fechada em A.5 com a construção de A.4. Em A.4 toda falha de certificação leva à suspensão. Com mais clientes, o parceiro tem mais a perder e aumenta o esforço se pressionado. O limiar da exigência diminui e a frequência de exigências é não decrescente nas vendas. Uma queda de vendas pode moderar as exigências sob a regra antiga. Ainda assim o alinhamento esperado supera 0,48 em toda continuação aberta sob essa regra. Partindo de 2/3, a redução é insuficiente para cobrir 0,40. Com discricionariedade Washington abandona a exigência inclusive na base original de 50%. Em equilíbrio a participação sobe para 52%. Esse sinal da resposta às vendas pertence ao exemplo. Na vizinhança relativamente aberta valem as seis comparações estritas da proposição, com a mesma referência fechada e todas as combinações admissíveis de continuações.
- **TW19-01 e RX19-03**. Definir dissuasão completa pelas probabilidades um e zero. Uma indiferença no limite inferior do suporte com probabilidade zero é compatível com a Proposição 4. Preservar as desigualdades fracas.
- **TW19-02 e RX19-04**. Explicitar as oito unidades comuns e a fração da nona na p. 4 e em A.1. No resumo, distinguir troca livre do ganho de experiência por repetir o fornecedor. As duas datas, o ganho comum e a vantagem corrente permanecem os mesmos.
- **TW19-03**. Antes do teste de financiamento, fixar um equilíbrio fechado e escolher uma previsão aberta admissível para cada regra. O teste geral admite empate na retenção e a Proposição 3 estabelece comparações estritas.
- **RX19-02 e RX19-05**. Na p. 7, distinguir a ausência de um sinal geral para vendas da possibilidade de inferir o sinal após observar pagamento em um mercado conhecido. Na p. 8, identificar a previsão de 80% à qual os compradores respondem, distinguindo-a do equilíbrio de 83%.
- **D19-02 e TW19-04**. Não introduzir outro desenho de identificação após a compra, pois ele exigiria novas condições para comparar clientelas e estudaria outra etapa. Manter a remissão existente a A.5, que tem um subtítulo específico para o exemplo.

### Verificações

O controle de versões dos 45 itens do pacote aponta mudanças apenas no artigo e no extrato de A.1 a A.6. O manifesto foi validado na raiz e antes da reprodução em diretório limpo. O comando `sh model/reproduzir_ia_duas.sh` reproduziu os dois relatórios de cálculo e os dois CSVs das figuras byte a byte. O texto extraído com `pdftotext -layout` e a renderização de todas as páginas com `pdftoppm -scale-to 1050` coincidiram com os do PDF entregue. O diff passou em `git apply --reverse --check`. A inspeção visual independente cobriu as 29 miniaturas, com ampliação das páginas 1, 4, 7, 8, 10, 18, 19 e 28. As quebras de duas fórmulas após operadores na p. 7 são legíveis. Sem cortes ou sobreposições.

O leitor independente aprovou as quatro prioridades e sugeriu explicitar no resumo a ordem dos quantificadores. Incorporei a sugestão. Para cada base de equilíbrio fechada, alguns governos desistiriam da exigência. O grupo pode variar entre bases. O leitor conferiu a emenda e aprovou sem ressalvas. A p. 1 foi reinspecionada visualmente. O texto das pp. 2–29 permaneceu idêntico. Repeti a reprodução em pasta limpa. A prova de A.4 até o exemplo de custo menor coincide byte a byte com a anterior.

[SHA-256 dos arquivos finais](../ressubmissao/ia_diffusion_pos_parecer_2026-12-19/sha256.txt) · Fonte 98e9edd967b4 · PDF d9ed92deb7d2 · ZIP d3f579668573.

### Retomada

O pedido está concluído. Para retomar, ler primeiro a p. 10 e a revisão independente, depois os exemplos de A.4 e A.5 e a [avaliação da literatura](../ressubmissao/ia_diffusion_formal_2026-12-19/literatura.md). Se houver nova rodada editorial, vincular o contrato à versão de fato avaliada.
