# Reversão do financiamento por discricionariedade americana

## Estado

Manoel autorizou a incorporação. A demonstração está em A.4 e a aplicação à Figura 1 em A.7. Ver [versão vigente e verificações](2026-12-18_ia_diffusion_proposicoes.md#estado).

### Etapa anterior de verificação isolada

A Proposição 3 candidata é um teorema de existência no jogo bilateral de duas datas e h comum. Há uma região aberta na qual a discricionariedade de Washington induz Pequim a financiar uma abertura que reduz o alinhamento adicional esperado, aumenta a participação americana inicial e é preferida pelos dois governos. Todas as triplas admissíveis satisfazem as comparações estritas. O contrafactual impõe a decisão eleitoral da mesma continuação fechada original antes da oferta chinesa. Não há seleção de equilíbrio.

O pedido foi verificar a prova antes de alterar o artigo. A numeração e o texto do artigo seguem inalterados. A mudança editorial continua reservada ao autor. Rejeitou-se uma simples equivalência entre custo e benefício como demonstração de existência, pois faltaria provar a compatibilidade com as decisões de Washington e das firmas. Um único ponto arredondado tampouco bastaria para garantir uma região aberta.

1. Ler a [nota de quatro páginas](../../output/pdf/ia_reversao_financiamento.pdf) e o [fonte](../../model/ia_reversao_financiamento.tex). A página 2 fornece um exemplo exato independente de software. A página 3 verifica um retângulo suficiente na própria economia da Tabela 1 e a página 4 permite novas raízes sob perturbações.
2. Conferir [certificado racional](../2026-12-18_ia_reversao_certificado.md) e [revisão independente](../2026-12-18_game-theory-audit_ia_reversao.md). A auditoria adversarial passou sem questões críticas ou médias e inclui uma verificação manual alternativa dos sinais. Ao transpor o enunciado, explicitar que as raízes forçadas também são únicas nas construções e que a robustez usa semicontinuidade superior das triplas. A existência não caracteriza a maior região possível e não estima prevalência.
3. Se houver decisão de incorporar o resultado, retomar [o estado do artigo](2026-12-18_ia_diffusion_conjuntos.md), a comparação com a regra anterior e A.1–A.4 e A.7. A demonstração da página 2 pode anteceder a proposição de inversão hoje numerada 3. A verificação da página 3 usa a inversão e pode ficar após ela no apêndice.

## Reprodução

O agente com review-python aprovou o script com A antes da execução. O reteste em diretório limpo reproduziu os bytes do certificado e o texto do PDF. As quatro páginas foram inspecionadas visualmente por agente separado. Não houve nova busca de parâmetros, reestimação ou formalização em Lean.

~~~sh
python3 -B model/ia_reversao_certificado.py
mkdir -p tmp/pdfs/ia_reversao output/pdf
pdflatex -interaction=nonstopmode -halt-on-error -output-directory=tmp/pdfs/ia_reversao model/ia_reversao_financiamento.tex
pdflatex -interaction=nonstopmode -halt-on-error -output-directory=tmp/pdfs/ia_reversao model/ia_reversao_financiamento.tex
cp tmp/pdfs/ia_reversao/ia_reversao_financiamento.pdf output/pdf/
~~~

## SHA-256 da entrega

~~~text
fca4074c8ea48545c01e0da3e57eefb1381407c1f72c02920c6cf1cdf5800533  ia_diffusion.Rmd
7bab57c2549682da9377bc043c708a219cab96349230211ff9539cd177e4395d  output/pdf/ia_diffusion.pdf
a1f5a631349fabb12422c9d82fdff5ff8c1a4165cdaf2c16409ae4230e2c37a3  output/ia_diffusion_fontes.zip
c17a4cfc8569d05f49060e4c585116bf5459d0b6a42750f6c43284314bebe96c  model/ia_reversao_financiamento.tex
8c556e964784e49d5bf4930f9e653903e005ead94c5257f908fd2f858d5acd84  output/pdf/ia_reversao_financiamento.pdf
9e519bc4bc42f92f1fdb92a42e4096421c3c4ff70e47ea815b1f389c08c4794b  model/ia_reversao_certificado.py
8815c0bf46fe1765eab1883c67d7c6d895e1a6598daa4fe49d3c88dbf1c79ec4  quality_reports/2026-12-18_ia_reversao_certificado.md
7d45f00b211e3b673ad402f6eb457fcc5089cec94fa2f6f458cf5d6f80d1e83f  quality_reports/2026-12-18_game-theory-audit_ia_reversao.md
~~~
