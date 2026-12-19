# Discricionariedade americana e financiamento chinês

## Estado

A etapa atual está em [revisão e ressubmissão](2026-12-18_ia_diffusion_ressubmissao.md#estado). Os resultados a seguir registram a versão preservada antes dos ajustes de apresentação.

Versão de 18/12/2026 incorporada por autorização de Manoel. [PDF de 25 páginas](../../output/ia_diffusion_52f14a68037b/ia_diffusion.pdf) · [Rmd](../../output/ia_diffusion_52f14a68037b/ia_diffusion.Rmd) · [Fontes para reprodução](../../output/ia_diffusion_52f14a68037b/ia_diffusion_fontes.zip) · [Diferenças no artigo](2026-12-18_ia_diffusion_proposicoes.diff). A [versão anterior de 22 páginas](../../output/ia_diffusion_fca4074c8ea4/ia_diffusion.pdf), seu Rmd e seu ZIP foram preservados na mesma pasta de arquivo. Sem commit ou envio externo.

### Decisões

1. Jogo de duas datas, h comum, decisão de financiamento de Pequim e seleção de equilíbrio ausente. Mantidas as hipóteses. A Proposição 1 trata da frequência da exigência nas participações de equilíbrio, com restrição sobre a razão de exceções por participação.
2. A Proposição 2 dá prioridade à inferência política. Dada a abertura, o ganho americano em todo par exige uma mudança de decisão em cada base fechada de equilíbrio. A recíproca é falsa. Um par favorável pode surgir sob a mesma regra. A Tabela 2 organiza os testes de extremos antes apresentados como proposição. O exemplo em μ = 0,70 separa garantia, possibilidade e inferência ao observar o pagamento.
3. Proposição 3 na p. 9. Existe um conjunto relativamente aberto em que Pequim prefere estritamente reter sob a regra anterior e pagar sob discricionariedade. A abertura eleva a participação americana inicial, reduz o alinhamento adicional esperado e melhora o resultado ex ante de Washington. As cinco comparações valem para toda tripla admissível com a mesma referência fechada. Congelar a decisão antes da oferta é um contrafactual, sem alegar otimalidade sequencial em toda história de abertura. Os testes gerais respeitam retenção no empate.
4. A.4, pp. 19–21, demonstra existência e robustez sem cálculo computacional. A construção tem participação americana de 50% sob retenção e 52% após a abertura, alinhamento de 2/3 a zero e ganho americano de 2/75. A prova admite novas raízes sem garantir unicidade ou dissuasão completa na vizinhança. A mera comparação entre custo e benefício não provaria compatibilidade de incentivos. A.7, p. 25, dá uma segunda verificação com exceções endógenas, para 0,625 ≤ μ ≤ 0,640 e 0,12 ≤ C/v ≤ 0,23, v positivo, nas condições da Tabela 1. É uma região suficiente, sem pretensão de cobertura máxima ou prevalência empírica.
5. O Corolário 1 estende o argumento a uma abertura mundial, com custo único. A.4 acrescenta um mercado com μ = 0,02, no qual a participação cai de 55% a 52% sem alterar o incentivo de Pequim. A Tabela 3 ilustra o resultado em outra economia. A antiga Proposição 3 sobre a inversão e os extremos passa a 4. O exercício descritivo passa à Tabela 4 e a verificação dos extremos à Tabela 5.

### Verificação

- Leitura independente da prova e revisão final das modificações por audit_integracao. Aprovadas a compatibilidade das continuações, a robustez, a prova do corolário e as remissões. Conferência visual independente por visual_p3 nas 25 páginas do PDF final, sem ressalvas. A apresentação foi lida por apresentacao_p3. Não houve formalização em Lean.
- [Apêndice A.1–A.6](../../model/ia_conjuntos_provas.md) sincronizado e comparado ao Rmd. [Instruções](../../model/LEIA_IA_DUAS.md) e [rotina de reprodução](../../model/reproduzir_ia_duas.sh) incluem o certificado exato. Scripts Python e R previamente revisados, sem alteração nesta etapa. Ver [prova prévia](2026-12-18_ia_reversao_financiamento.md) e [estado da extensão](2026-12-18_ia_diffusion_conjuntos.md).
- Conferidos os 45 arquivos do manifesto tanto na raiz quanto na extração limpa. Execução completa de sh model/reproduzir_ia_duas.sh na extração. Os [cálculos](../2026-12-18_ia_duas_contas.md), o [certificado](../2026-12-18_ia_reversao_certificado.md) e os dois CSVs foram reproduzidos byte a byte. Texto e páginas rasterizadas do artigo coincidiram. Sem nova busca de parâmetros, coleta ou reestimação da Tabela 4. O diff passou em git apply --reverse --check.

~~~text
52f14a68037b9bd3a0392eab12eae370a71780da79a47f59af3e28bd4a6f7ad5  ia_diffusion.Rmd
727a6cb5a577f9eb0f396ab9262eea808c528bedd66f1f7786a4a7820ffabfd7  output/pdf/ia_diffusion.pdf
294d5ecd428bd95476dac76f253eb203d82f3f8e537d4979cab3579856dd8f52  output/ia_diffusion_fontes.zip
d93d048c1958c684e40e2a26104379e7f1c27fc3ea3893b2b56df3802a2719f1  model/ia_conjuntos_provas.md
fbe47930c189efdf1aaab31c9676c7d934dd7566813e1de8ede03ea2ab833a13  pdftotext -layout
9674216c0e82f81ef18c3bb7da3b7ad85fde8bd027121367e14f5a7bd794a249  pdftoppm -scale-to 1050
~~~

### Retomada

A alteração solicitada está concluída. Para continuar, ler primeiro pp. 7–11 do PDF, depois A.3–A.5 e o fim de A.7. Usar o diff para separar as mudanças desta etapa das já feitas sobre a identidade do pagador. As demais sugestões dos pareceres ficam para decisão autoral em outra etapa.
