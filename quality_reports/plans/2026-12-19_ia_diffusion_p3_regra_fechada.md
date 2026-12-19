# Discricionariedade americana e financiamento chinês

## Estado

Esta etapa está arquivada. Para a versão vigente, ver [literatura e ressubmissão formal](2026-12-19_ia_diffusion_ressubmissao_formal.md#estado).

Versão de 19/12/2026, 29 páginas. Manoel autorizou incorporar a extensão diretamente à Proposição 3, com prova no apêndice, e destacar o resultado na introdução e na conclusão. [PDF](../../output/ia_diffusion_4257845e4e2d/ia_diffusion.pdf) · [Fonte](../../output/ia_diffusion_4257845e4e2d/ia_diffusion.Rmd) · [ZIP reproduzível](../../output/ia_diffusion_4257845e4e2d/ia_diffusion_fontes.zip) · [Mudanças no artigo](../2026-12-19_ia_diffusion_p3_regra_fechada.diff) · [Versão anterior de 28 páginas](../../output/ia_diffusion_4b58fa9c845b/ia_diffusion.pdf).

### Decisão e alcance

A Proposição 3 na p. 10 distingue manter a decisão de cada administração numa única base fechada e manter a função de decisões fechada inteira. No segundo exercício Washington ainda pode reagir ao número de clientes. Numa vizinhança relativamente aberta de A.4, Pequim prefere estritamente reter em ambos os contrafactuais e publicar sob discricionariedade. Sob discricionariedade aumentam a participação inicial americana e o valor esperado para Washington, e diminui o alinhamento esperado. As seis comparações valem para toda combinação de continuações com a mesma referência fechada. As duas datas, h comum e a ausência de seleção foram preservados.

- [Resumo e introdução](../../ia_diffusion.Rmd#L22) e [conclusão](../../ia_diffusion.Rmd#L489) distinguem o incentivo para exigir alinhamento da capacidade de obter uma concessão e a implicação bilateral da mundial.
- [A.4](../../ia_diffusion.Rmd#L661) dá o teste simultâneo, a construção, o limite de alinhamento acima de 0,48 e a prova com possíveis novas raízes. Para cada economia toma-se sua própria função fechada. O complemento abaixo do domínio comum é irrelevante localmente. A soma mundial é feita por regra antes de comparar as duas somas com o custo único.
- [Contraexemplo](../../ia_diffusion.Rmd#L742) com custo em unidades de alinhamento de 0,09. Os cinco sinais antigos coexistem com pagamento sob a função fechada em pelo menos uma raiz. Isso exclui uma interpretação universal da nova comparação. Optou-se por preservar o exemplo da Figura 1 e restringir explicitamente o [certificado de A.7](../../ia_diffusion.Rmd#L888) às cinco comparações que efetivamente testa.
- A [nota analítica](../ia_diffusion_p3_regra_fechada_verificacao.md) é anterior à incorporação. O enunciado vigente usa S para a função fechada. A [rodada de pareceres](2026-12-18_ia_diffusion_ressubmissao.md) e suas notas referem-se ao artigo anterior. Não houve nova avaliação editorial integral.

### Validação

O agente conferir_p3_final leu o artigo, conferiu a matemática e apontou a remissão do corolário, corrigida e reaprovada no fonte final. O agente visual_p3_29 inspecionou as 29 páginas e reinspecionou as quatro alteradas na última passagem (1, 2, 16, 24). Sem falhas visuais registradas. A prova é analítica, sem certificação em Lean.

A compilação com o renderizador do projeto e a reprodução em extração limpa com sh model/reproduzir_ia_duas.sh terminaram sem mensagens de erro. Os 45 hashes do manifesto conferiram na raiz e na extração. A comparação de manifestos com a versão anterior identifica mudanças apenas no Rmd, no extrato de A.1–A.6 e nas instruções de reprodução. O extrato corresponde ao fonte e o diff passou em git apply --reverse --check. Os dois CSVs das figuras, o relatório de cálculos e o certificado coincidiram byte a byte. O texto e a renderização das 29 páginas coincidiram na recompilação. Não houve nova coleta ou reestimação. Sem commit ou envio externo.

~~~text
4257845e4e2d5fd1fa2f035e8d74d97c84103ea9b6f07bbc5d7dcfcb6e2b44bb  ia_diffusion.Rmd
c5834b83b7caf056dc73b22077e42d6b887ff4d76465cda0aac0ce5f5eafe2e7  output/pdf/ia_diffusion.pdf
ee3e50aca2a33e46cdfa4096f847addb6020536aba356882807231f0c037bdfc  output/ia_diffusion_fontes.zip
f7692d583c9cf1d4fa8c1c8ca53ce85b7df330da7dc0ed83b4c2e863682f062c  model/ia_conjuntos_provas.md
faa68a8461bb9918a76377e282601d10c50411d49a011ce4c44aaf93968aac83  pdftotext -layout
e4bcb5f0d2481c9324044e138519adfccbc2680ef862a3a10342703869485e00  pdftoppm -scale-to 1050
~~~

### Retomada

1. Ler P3, A.4 e a conclusão na versão vigente. A implementação solicitada está concluída.
2. Se Manoel solicitar outra rodada de edição, consultar os itens em aberto na ressubmissão de 18/12. Permanecem separados o posicionamento bibliográfico C-R1 e a ilustração dos máximos distintos EXR-05.
3. Para uma nova avaliação integral, revalidar o contrato contra o novo hash. O anterior identifica somente a versão arquivada.
