# Revisão e ressubmissão interna do artigo de difusão

## Estado

Etapa arquivada. Ver a [versão vigente com P3 ampliada](2026-12-19_ia_diffusion_p3_regra_fechada.md#estado) para o tratamento de RD-01.

[Artigo em 28 páginas](../../output/ia_diffusion_4b58fa9c845b/ia_diffusion.pdf) · [Fonte](../../output/ia_diffusion_4b58fa9c845b/ia_diffusion.Rmd) · [Pacote reproduzível](../../output/ia_diffusion_4b58fa9c845b/ia_diffusion_fontes.zip) · [Decisões por sugestão](../ressubmissao/ia_diffusion_2026-12-18/decisoes.md) · [Diff desde a versão de 25 páginas](../review-formal-model/52f14a68037b-revisao/alteracoes.diff).

Manoel autorizou uma agente a resolver D3–D8 e pediu revisão independente com iteração. Depois autorizou os ajustes pertinentes dos dois pareceres sobre a versão 4e8b72c9f99a, mantendo os pontos de divergência, e a ressubmissão interna com resposta aos dois editores simulados. Sem envio a periódico, commit ou publicação.

### Implementação

O [artigo de 25 páginas](../../output/ia_diffusion_52f14a68037b/ia_diffusion.pdf), seu Rmd e ZIP estão preservados. Permanecem as duas datas, h comum, custo mundial único, mesma referência fechada e nenhum mecanismo de seleção. A posição sobre teorias de compromisso, avaliada diferentemente pelos leitores, foi preservada. O novo parágrafo sobre ameaças distingue três histórias de serviço contínuo. A leitura dos informes separou o que já estava resolvido na [etapa de proposições](2026-12-18_ia_diffusion_proposicoes.md) do que ainda exigia nova intervenção.

Em A.2, sob exceções muito sensíveis à exposição, um ganho financiado é possível com exigências constantes. Isso delimita P1. Em A.3, um par favorável sem mudança de decisão em nenhuma das duas bases exige multiplicidade em ambos os regimes. A P4(c) enuncia a garantia exata. A Figura 3 amplia o primeiro extremo de A, onde 0,620123 está acima de 0,620. Na aplicação, a nota da Tabela 4 identifica janelas e cortes, e a proposta experimental separa efeito de oferta e efeito total.

### Validação das mudanças

- [Rodada 1](../review-formal-model/52f14a68037b-revisao/rodada-1/parecer-sintese.md), [rodada 2](../review-formal-model/52f14a68037b-revisao/rodada-2/parecer-sintese.md), [confirmação final](../review-formal-model/52f14a68037b-revisao/rodada-4/parecer-sintese.md). O leitor técnico passou de 9,6 a 9,9, com A+ em D3–D8. Outro leitor atribuiu [A ao conjunto dos ajustes](../review-formal-model/52f14a68037b-revisao/rodada-2/avaliacao-fixes.md) e [A+ após a precisão sobre o efeito total](../review-formal-model/52f14a68037b-revisao/rodada-4/avaliacao-fixes.md). A rodada 3 foi um teste de paginação, sem nova nota. A avaliação dos ajustes e a avaliação de mérito editorial são distintas.
- [Revisão do R](../review-formal-model/52f14a68037b-revisao/validacao-r.md) antes de cada execução do código alterado. Renderizador e scripts de cálculo previamente revisados e inalterados. As 28 páginas foram conferidas por outro leitor, com reinspeção das páginas afetadas. O extrato de A.1–A.6 foi sincronizado. O diff passou na verificação reversa do Git.
- Os 45 hashes do manifesto conferiram na raiz e em extração limpa. Após execução de sh model/reproduzir_ia_duas.sh, os dois relatórios de cálculo e os dois CSVs coincidiram byte a byte. Texto e renderização das 28 páginas por pdftotext -layout e pdftoppm -scale-to 1050 idênticos e figuras individuais idênticas a 1500 pixels. O PDF recompilado pode diferir nos metadados. Nenhuma nova busca, coleta ou reestimação. Sem formalização Lean.

~~~text
4b58fa9c845bc397db8ab3b95d3c03b4ec4fa5d60ca2008b8d05816248416d70  ia_diffusion.Rmd
60870740880eaffa6e1232ef65e20576d90420b3e1c5e33d5bd69c210bc3bd1f  output/pdf/ia_diffusion.pdf
406970dbf839b8069aa7261a2976ff2ec2d6e8513bb84d80491c16556960d8e5  output/ia_diffusion_fontes.zip
565aaedf92b1b36d3a7768e8ab3f295a6ac9cdd76cb68d32d556c77c542b2bbb  pdftotext -layout
156d778b1b051aa73589db1c8b4de69f257db1673ecccc50711f4aee5123e0a2  pdftoppm -scale-to 1050
~~~

### Resultado da ressubmissão interna

Os seis leitores independentes receberam a mesma versão congelada e a resposta do painel correspondente, sem notas anteriores ou meta de avaliação. O [contrato](../argument_contracts/ia_diffusion/4b58fa9c845b/argument_contract.md) passou na revalidação. Os dois registros de adjudicação foram validados. As cartas editoriais incluem os pareceres integrais.

| Painel | Resposta enviada | Carta recebida | Adjudicação | Recomendação |
|---|---|---|---|---|
| Edmans | [Resposta](../ressubmissao/ia_diffusion_2026-12-18/cartas/edmans.pdf) | [8,3/10](../../reports/edmans_review_ia_diffusion_2026-12-18_4/carta_editorial.md) | [14 itens](../adjudication/ia_diffusion/4b58fa9c845b/adjudication_round2.md) | Revisão menor. Antes 7,5 e revisão maior |
| Modelo formal | [Resposta](../ressubmissao/ia_diffusion_2026-12-18/cartas/formal.pdf) | [8,7/10](../2026-12-18_review-formal-model_ia_diffusion_28p.md) | [12 itens](../review-formal-model/4b58fa9c845b/adjudication.md) | Revisão menor. Antes 8,0 e revisão menor |

Os dois painéis confirmam as mudanças descritas nas cartas e a contribuição conjunta de P2 e P3. O leitor técnico novo voltou a apontar questões de definição em D4. O A+ da etapa anterior avalia os ajustes solicitados. O desenho não requer seleção, mais períodos ou estimação. Não houve mudanças no artigo após essa ressubmissão. Não tratar READY_FOR_IMPLEMENTATION como autorização para editar. [Índice dos documentos](../ressubmissao/ia_diffusion_2026-12-18/README.md).

### Verificação analítica de RD-01 em 19/12/2026

Manoel pediu verificar a extensão antes de alterar o texto. A [nota independente](../ia_diffusion_p3_regra_fechada_verificacao.md) parte da construção de A.4. Existe uma vizinhança relativamente aberta, possivelmente menor que a de P3, em que os cinco sinais se mantêm e Pequim também prefere estritamente reter quando Washington segue toda a regra fechada. A conclusão abrange cada combinação admissível com a mesma referência fechada. A extensão da regra abaixo do intervalo fechado é irrelevante localmente. Não se exige unicidade perto da construção. O resultado foi verificado em separado e o manuscrito de 28 páginas permanece inalterado.

Na construção, sob a função fechada toda raiz aberta excede 46% e o alinhamento esperado supera 0,48. O benefício em unidades de alinhamento é inferior a 2/3 − 0,48, abaixo do custo de 0,40. A nota também verifica o limite lógico. Alterar somente R para 0,0225 reduz o custo em unidades de alinhamento para 0,09. Os cinco sinais de P3 continuam válidos, mas Pequim também paga sob a função fechada em uma continuação. Por isso o resultado novo fortalece a conclusão de existência e não decorre logicamente dos cinco sinais.

### Próximos passos se Manoel abrir nova rodada

1. Ler as duas cartas editoriais, as respectivas adjudicações e o Rmd acima. Na abertura, distinguir capacidade e incentivo para exigir uma concessão. A garantia mundial implica pelo menos uma nacional. Somente no mercado com garantia é que cada base fechada exige mudança de decisão. Distinguir os pares após observar pagamento dos pares sob publicação imposta.
2. Avaliar C-R1 sobre antecedentes da iniciação da coerção, sobretudo Peksen e Peterson e Cilizoglu e Bapat. As comparações partiram dos resumos publicados. Preservar a decisão sobre compromisso até indicação de Manoel. Conferir EXR-05 antes de usar o exemplo. Máximos distintos são compatíveis com algum par que combina expansão e pagamento.
3. Se houver autorização para incorporar RD-01 do [leitor de desenho](../review-formal-model/4b58fa9c845b/design.md), ler a nota acima. Distinguir a regra anterior, a função fechada aplicada a cada base e a discricionariedade. Manter a referência fechada comum e a quantificação sobre todas as continuações. Evitar generalizar o resultado para qualquer economia que satisfaça P3.
4. Se autorizada nova edição, gerar novo PDF, ZIP e hashes e renovar a leitura de fidelidade. Sem autorização para enviar a periódico.
