# Condições gerais para a perda de influência americana

## Estado

Em 18/12/2026, o [artigo de 19 páginas](../../output/pdf/ia_diffusion.pdf) e o [Rmd](../../ia_diffusion.Rmd) incorporam a decisão de Manoel de enunciar as condições analíticas e reservar os números para ilustrações. O pedido de implementação e revisão até aprovação foi concluído em duas rodadas científicas independentes da implementação. Ver [diff da revisão](2026-12-18_ia_diffusion_generalizacao.diff) e [fontes](../../output/ia_diffusion_fontes.zip). O registro anterior de 17 páginas refere-se à entrada deste trabalho.

**Resultado central, p. 8.** A Proposição 2 exige probabilidade de corte após falha $p(n)=\Pr(Z>mn)$ contínua e positiva nos intervalos de adoção, distribuição eleitoral contínua e estritamente crescente em $[-e,e]$, raiz única sob exigência certa em cada regime, $M_F,M_O$ estritamente crescentes e $e<L_F<K_F<L_O<K_O$. Entre as regiões com adoção única em ambos os regimes, a redução de alinhamento $A_F-A_O$ é máxima em $K_F<\mu<L_O$. A largura é $L_O-K_F$. A magnitude é $\alpha_F=r_F\ell_F p(r_F)/c$, onde $r_F$ é a base sob exigência certa. No jogo bilateral, existe uma região de adoção única em ambos os regimes com redução efetiva de pelo menos $\delta\in(0,1]$ se e somente se $\alpha_F\ge\delta$ e $v\alpha_F>C$. A primeira desigualdade permite igualdade, a segunda respeita a retenção no empate. Uma publicação mundial pode beneficiar um mercado onde a redução bilateral não pagaria o custo.

**Decisões e limites.** O caso uniforme fornece condições suficientes de derivadas e uma ilustração. Exigir dissuasão em toda previsão seria restritivo demais. A.8 caracteriza raízes pela inversão da probabilidade eleitoral e separa o critério dos extremos de $M$ da condição conservadora sobre $T$. Sem a forma e a ordem da Proposição 2 a classificação não é automática. As pp. 6 e 18 distinguem a frequência da exigência da resposta do parceiro, com limites em primitivas para exigência parcial sob unicidade. A alternativa A continua valendo, com multiplicidade separada sem seleção. O sinal de redução de alinhamento é o oposto ao da variação aberto menos fechado no mapa exploratório de efeitos.

Mantida a especificação do artigo com perda fixa por cliente e uma margem. A condição $\ell_j<b_j$ preserva vantagem residual para certos tipos mesmo com corte certo. A origem desse valor não foi microfundamentada. A [variante de ganho comum por repetição](../../model/ia_h_comum.tex) continua separada. Não transportar automaticamente para ela a divergência entre contratos e lucro ou a reversão mundial sem mudança de sinal nacional, que dependem da especificação comercial. Só Pequim decide publicar. Sem estimação adicional, calibração, seleção de máximos numéricos ou alteração das figuras. Preservadas as duas seções empíricas, com identificação individual da oferta de teste separada da comparação entre políticas.

**Mapa da revisão.**

| Páginas | Resultado |
|---|---|
| 4–6, 14–17 | Proposição 1 sem uniformidade de $Z$, lucro e contratos, Corolário 1 e diferença entre risco fixo e exigência mantida |
| 6–8, 18–19 | Alinhamento, magnitude, financiamento bilateral, Proposição 2 e prova geral antes da aplicação numérica |
| 9–10, 19 | Custo mundial único, efeito da discricionariedade sobre a publicação, Corolário 2 e prova da preservação dos sinais |
| 10–12 | Descrição dos dados, intervalo para sinais opostos no experimento e no agregado, limites da interpretação |

**Revisão independente.** O agente de revisão usou a skill devils-advocate. Na primeira rodada, fonte 364164a06158, o veredito foi REVISE. A prova mundial antecipava um aumento que dependia das desigualdades da reversão. A exposição não distinguia suficientemente abertura hipotética e abertura financiada. Foram corrigidos também o empate com $d=0$, o escopo da condição de sinais invariantes, o critério de extremos e a descrição do desfecho binário da Microsoft. Na Figura 3, com $\mu=2$, a participação de 37,19% é condicional à abertura e a de equilíbrio é 40% porque $0,24-0,16819<0,20$.

Na segunda rodada o mesmo revisor conferiu o diff, o fonte ab1b8beffbcd e o PDF 72dc29b35b93. Veredito **PASS sem ressalvas** no escopo científico solicitado, inclusive no teste conjunto da p. 8, no empate e em $v=0$. Parecer analítico. A validade empírica das premissas e a escolha entre especificações comerciais não foram objeto de validação.

**Inspeção visual independente.** PASS sem ressalvas nas 19 páginas. O agente conferiu a paginação, as três figuras, as três tabelas e as fórmulas, em especial a Proposição 2 e os limites da p. 18. Não encontrou cortes, sobreposições ou símbolos ausentes.

**Reprodução.** Script inalterado, aprovado com A por agente com review-r antes da execução. Em diretório limpo, extrair o ZIP e executar a partir da raiz do pacote

~~~sh
mkdir -p output/pdf tmp/pdfs/ia_diffusion
LC_ALL=en_US.UTF-8 Rscript --vanilla model/render_ia_diffusion.R
~~~

Teste de integridade do ZIP aprovado. A recompilação reproduziu o texto extraído com pdftotext -layout e todas as 19 páginas rasterizadas com pdftoppm -png -scale-to 1250, verificadas com cmp e diff. O diff reverso foi testado em modo seco. Os dados e os scripts de figuras permaneceram os do pacote anterior. Nenhuma reestimação foi executada.

SHA-256

~~~
dba30e3f1db6050abddc4e62db2c14b2de79b7ed37a71947cde5deed47e2c5dc  ia_diffusion.Rmd antes da revisão
ab1b8beffbcd3e6479f4f561654e9cef47aa595e0fb420f54f7cb10907cee8a5  ia_diffusion.Rmd
72dc29b35b930edc3af3d74e74e7ef8f9356195bf81e3965de53853fb85548d6  output/pdf/ia_diffusion.pdf
09ee8e8c9e4414dd876377ce85abe508cf219ff5c16033432198daa80812fcea  output/ia_diffusion_fontes.zip
8364f545081736de76c1590ad6b45424fd2a3c05007b76fe9ec082ca0d750994  model/render_ia_diffusion.R
a9f22cc07efdd2b78a2fcce57d859b37f5db6747ac33c13fd052fb15c8140f53  quality_reports/plans/2026-12-18_ia_diffusion_generalizacao.diff
~~~

**Retomada em ordem.** Não há correção pendente do parecer. Se Manoel quiser prosseguir, ler o [estado das decisões do modelo](2026-12-14_preferencias-marginais-e-abertura.md#estado), depois as pp. 6–10 e A.8–A.9 da versão acima. Para discutir a especificação comercial, comparar a p. 3 com a nota de ganho comum antes de mudar o artigo. A decisão editorial sobre a permanência das duas seções empíricas continua com o autor.
