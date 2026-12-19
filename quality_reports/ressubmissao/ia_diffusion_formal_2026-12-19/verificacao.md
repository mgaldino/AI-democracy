# Conferência da versão enviada ao painel formal

## Artefato e escopo

Manoel pediu uma rodada de modelo formal, sem Edmans. A versão de 29 páginas com a prova ampliada foi [arquivada antes das novas edições](../../../output/ia_diffusion_4257845e4e2d/ia_diffusion.Rmd). O [parecer anterior](../../2026-12-18_review-formal-model_ia_diffusion_28p.md) avaliava 28 páginas. Os links deste diretório à versão vigente referem-se à rodada de 19/12. O histórico preserva os três conjuntos de bytes.

A [comparação da literatura](literatura.md) precedeu as alterações. Os dois textos de autor foram lidos em paralelo e conferidos em passagens específicas, inclusive as notas sobre preservar comércio e sobre um patrono estratégico. A [proposta de revisão](propostas.md) compara o parecer antigo com a versão de entrada arquivada. A [matriz de decisões](decisoes.md) e a [carta](resposta.pdf) registram as escolhas. O agente integrar_formal_29 fez as edições solicitadas. O leitor da proposta, o leitor visual e os novos pareceristas não editaram o artigo.

## Reprodução

O renderizador e os códigos de cálculo e produção de figuras permaneceram idênticos aos já validados. O Rmd foi compilado com Rscript --vanilla model/render_ia_diffusion.R. Conferi o [diff](alteracoes.diff) contra o artigo de entrada, inclusive com git apply --reverse --check. O extrato model/ia_conjuntos_provas.md corresponde às linhas 544–841. O [pacote de fontes](../../../output/ia_diffusion_fontes.zip) passou em unzip -tq. Os 45 itens do manifesto passaram na raiz e em uma extração limpa. O procedimento sh model/reproduzir_ia_duas.sh reproduziu os dois CSVs das figuras e os dois relatórios de cálculo byte a byte. Texto via pdftotext -layout e imagens das páginas via pdftoppm -scale-to 1050 coincidiram. O PDF recompilado pode variar em metadados.

Um agente conferiu visualmente o PDF de 29 páginas e a carta de duas páginas, ampliando em particular a Tabela 2, a Figura 3 e a equação no rodapé da p. 20. A separação da data no cabeçalho da carta foi corrigida. A comparação não inclui nova coleta, reestimação, revisão dos apêndices suplementares externos da literatura nem certificação em Lean. Não houve publicação, envio a terceiros ou commit.

## SHA-256

~~~text
bea28718a2bddfe015f76bac15010061ddedec596fe238df216aa2c776a296ce  ia_diffusion.Rmd
2f9005a8cddac6276fc1d8c3e1f35b96b2fc8aae65f926e665d1b191a33cc30a  output/pdf/ia_diffusion.pdf
bc7e53227ac3a2e794e50157a697ced518cc79c5c66ded60c0d29d0aef649a1a  output/ia_diffusion_fontes.zip
7ed024bd75a575940b143a81ccc55948414a30725bdfe9085a58ba9f94f36d37  model/ia_conjuntos_provas.md
429eb4999e883c53895baa4067ba7571c43ebe51f9c357dd180f0ee2865ba615  quality_reports/ressubmissao/ia_diffusion_formal_2026-12-19/resposta.md
89fb209a8208d1a5f2b0f66afe6aca7933794fda7c6bd9ed47ce83c76fd0bf88  quality_reports/ressubmissao/ia_diffusion_formal_2026-12-19/resposta.pdf
964d436be34b9d8ee6ae228d9cbb1be2914d5c683682b5406838154e4ef05fdc  pdftotext -layout
9ae003bf9cce039ba9d319bb303df96ab703150d884c82e42baa5f4b7eb3ec48  pdftoppm -scale-to 1050
~~~

Para as fontes dependentes e o comparativo com a versão efetivamente avaliada na rodada anterior, consultar a [revalidação](../../argument_contracts/ia_diffusion/bea28718a2bd/revalidation.md). Os validadores de contrato e adjudicação são as versões já examinadas por review-python, com SHA-256 e1901e629e28d5cc9de4297a2decbacf340e6320fad037867f2823514bf51564 e 78a6e751b7c02354200d5eac38e133f50e7e6e4cf6c7ac9bc213dc20d580d4cc.
