# IA e preferência das elites pelo regime

## Decisão do autor em 14/12/2026

Iniciar em paralelo e separadamente os modelos de mobilidade e de abertura. O autor acrescentou uma condição substantiva ao [esboço inicial](2026-12-14_mobilidade-e-pesos-abertos.md).

> Um aspecto importante é que IA muda a preferência das elites por democracia ou autocracia na margem, tudo o mais constante.

## O que comparar

Considere a mesma elite $e$ sob as duas instituições. Seja $a$ a exposição à IA e $z$ o conjunto das demais primitivas, incluindo os custos políticos e as instituições fiscais de cada regime. Escreva $V_e(r\mid a,z)$ para o valor que a elite obtém depois das escolhas de equilíbrio condicionais ao regime $r$. A unidade de medida precisa ser a mesma nas duas situações.

$$
\Delta_e(a;z)=V_e(D\mid a,z)-V_e(A\mid a,z).
$$

O objeto principal é a variação em $\Delta_e$ quando muda apenas $a$. Se a solução for suave, interessa a derivada parcial. Em mudanças discretas, comparar os dois valores de $\Delta_e$ e descrever os limites laterais. Um aumento de $\Delta_e$ pode reduzir a preferência pela autocracia sem tornar a democracia preferida. O sinal do nível informa a ordenação da elite. A instituição que prevalece depende ainda de quem tem poder de escolha.

Manter fixas as primitivas permite que preços, tributos e adoção reajam quando o modelo os endogeneíza. Comparar um país produtor com um importador exige primeiro fazer a comparação dentro de cada país. Uma diferença nos níveis dos dois países não identifica o efeito da IA. Distinguir também o aumento de exposição à IA da melhora de uma alternativa aberta, mantendo a tecnologia fechada disponível. O exemplo do esboço inicial variou apenas a segunda margem.

## Divisão do trabalho

| Frente | Pergunta | O que toma como dado | Entrega |
|---|---|---|---|
| A | Como o acesso revogável e a propriedade das rendas afetam a preferência de regime? | Oferta tecnológica externa | Preferências, condições de sinal e testes sobre a incidência fiscal |
| B | Quando vale a pena para uma autocracia sustentar a publicação de pesos? | Demanda externa e avanço da fronteira | Regra de publicação e trajetória das versões disponíveis |

As duas especificações são propostas de pesquisa. O controle político pode afetar a decisão de publicar pesos dentro de uma autocracia. Esse cálculo, por si só, não fornece a preferência da elite chinesa entre regimes.

## Objetivos da abertura escolhidos pelo autor em 14/12/2026

O autor isolou dois objetivos chineses em uma escolha multifatorial. Primeiro, reduzir as rendas de monopólio das empresas americanas para limitar seu reinvestimento e desacelerar o avanço da fronteira enquanto a China desenvolve uma alternativa às unidades de processamento gráfico (GPUs) da Nvidia. Segundo, reduzir o poder de coerção econômica dos EUA sobre terceiros países. São hipóteses para o jogo.

### Primeira tradução proposta para discussão

Separar a firma americana que precifica e investe do governo americano que pode condicionar o acesso. A China escolhe entre oferecer um serviço fechado e publicar pesos que o importador consegue operar. O novo objetivo permite que uma cópia útil afete preços mesmo sem adoção.

**Preço.** Imagine primeiro uma venda sem disputa política. O Brasil prefere a tecnologia americana, mas pode usar a alternativa chinesa se a oferta for ruim. Seja $v$ o valor bruto do serviço americano para o comprador, $c$ o custo de servi-lo e $b_s$ a melhor alternativa líquida, inclusive a possibilidade de recusar os dois serviços. A estratégia chinesa é $s\in\{F,O\}$, serviço fechado ou pesos abertos. Se $b_F<b_O<v-c$, a firma americana faz uma oferta única individual, conhece esses valores e o comprador aceita em empate, então $p_s=v-b_s$ e $\pi_s=v-c-b_s$. A venda permanece americana. A queda de lucro é $b_O-b_F$. A desigualdade entre as opções é hipótese a derivar considerando preço, defasagem, custo de computação e possibilidade de suspensão.

**Investimento.** Mantenha fixo o investimento desejado $I^*$, ótimo único de um retorno líquido estritamente côncavo. Com recursos externos limitados a $L$ e lucro disponível para reinvestimento, $I_s=\min\{I^*,L+\pi_s\}$. A queda de lucro reduz o investimento se e somente se $L+\pi_O<I^*$. O limite pode passar a ser vinculante apenas após a abertura. Se a competição também afeta os incentivos, comparar o lucro futuro com inovação ao de permanecer na tecnologia atual. Uma redução igual dos dois lucros futuros deixaria esse prêmio inalterado.

**Coerção.** Em outro exercício, após um pagamento irrecuperável, o país compara ceder a uma demanda política ou perder o acesso. Se o valor de continuar for $v$ e o de migrar for $b_s$, a perda evitada por ceder é $v-b_s$. A alternativa deve permanecer operacional após a ameaça. A ameaça precisa ser crível. Num jogo único, antecipar a coerção pode mudar a disposição inicial a pagar. Evitar somar a renda integral da primeira conta à concessão máxima da segunda como se fossem excedentes independentes.

**Corrida tecnológica.** Comparar a distância até a fronteira quando a alternativa chinesa de hardware se tornar operacional, com e sem abertura. Desacelerar a fronteira pode reduzir o atraso relativo mesmo sem alcançar a liderança. Se a abertura também sacrifica recursos para inovação chinesa, comparar os efeitos nos dois países. Evitar computar a mesma perda americana duas vezes, como lucro perdido e como atraso. Testar se a execução dos pesos abertos gera demanda por hardware ou nuvem americanos.

### Leituras consultadas em 14/12/2026

- [Schumpeter, Capitalism, Socialism and Democracy, cap. VIII, início e nota 1](https://eet.pixel-online.org/files/etranslation/original/Schumpeter%2C%20Capitalism%2C%20Socialism%20and%20Democracy.pdf?orgid=145#page=110). O uso de superlucros para financiar investimentos é uma possibilidade discutida explicitamente.
- [Hall e Lerner, The Financing of R&D and Innovation](https://www.nber.org/papers/w15325). Preferência por recursos próprios e restrição financeira vinculante são hipóteses distintas.
- [Aghion et al., Competition and Innovation](https://www.nber.org/papers/w9269). Competição e retorno incremental de inovar. O efeito sobre o esforço pode ter ambos os sinais.

## Sequência M1–M5 aprovada pelo autor em 14/12/2026

O autor incluiu o financiamento estatal chinês da abertura como peça central. A perda de receitas privadas pode reduzir o investimento necessário para alcançar os EUA. O jogo precisa permitir comparar abertura sem financiamento, abertura financiada e fechamento. A diferença tecnológica deve ser determinada em equilíbrio.

| Etapa | Conteúdo | Situação |
|---|---|---|
| M1 | Competição de preços, financiamento nos dois países e investimento | Primeira formulação em dois períodos |
| M2 | Restrição de hardware, escolha do financiamento estatal chinês e distância final | Primeira formulação com produtividade e data de disponibilidade do hardware exógenas |
| M3 | Coerção econômica sobre terceiros | [Primeira solução](../../model/ia_china_m3_coercao.md) com preço antecipado, disputa e corte endógeno |
| M4 | Custo político doméstico da abertura | [Primeira solução](../../model/ia_china_m4_controle.md) com fiscalização independente e possibilidade de separar mercados |
| M5 | Decisão dinâmica de abertura e trajetória da distância | Pendente de integração |

Em M2 a distância é entre capacidades tecnológicas. Em M5 será preciso distinguir a melhor geração de que a China dispõe da melhor geração que decide publicar. A diferença observada entre modelos abertos e fechados pode refletir as duas escolhas.

## Estado

- **Decisão do autor em 15/12/2026.** Manter separados a empresa que compra IA e o governo do país importador. A variante de incidência parcial da seção 5 de M3 passa a ser o caso-base em M4. A empresa decide a compra e suporta uma fração $\alpha$ da concessão política. A autoridade diplomática decide depois se cede e leva em conta o custo integral. Não se fixou um valor empírico de $\alpha$. O comprador unitário permanece como comparação.
- **Financiamento.** O governo chinês consegue condicionar o financiamento à publicação. Após recusa, a empresa fica sem esse apoio. O governo pode escolher de saída um programa fechado financiado. A segunda oferta de M2 ficou como contrafactual.
- **Situação.** [M1 e M2](../../model/ia_china_m1_m2_financiamento.md), [auditoria de M1 e M2](../2026-12-14_auditoria-china-m1-m2.md), [M3](../../model/ia_china_m3_coercao.md) e [auditoria de M3](../2026-12-15_auditoria-china-m3.md) ficam preservados. A [nota M4](../../model/ia_china_m4_controle.md) incorpora a decisão do autor e propõe um jogo doméstico. Exemplos sintéticos, sem estimação, revisão de novidade ou solução conjunta M1–M5.
- **Decisões.** O autor aprovou dividir o trabalho e fixou o foco na margem. Usar apenas mudança de regime como desfecho perderia mudanças na intensidade da preferência que preservam sua ordenação. A integração imediata dificultaria atribuir efeitos a cada mecanismo. As regras fiscais, a fiscalização empresarial na China e os exemplos são propostas dos agentes, em aberto.
- **A.** No [modelo de mobilidade](../../model/ia_mobilidade_preferencias.md), as derivadas locais são negativas dos dois lados de um salto positivo quando a maioria preserva o serviço. A [extensão com várias atividades](../../model/ia_mobilidade_margem_continua.md) permite derivada positiva em intervalo aberto para a mesma elite. Exige distinguir atividades ao tributar, vincular as rendas dentro da atividade e permitir a saída do fornecedor por atividade. A saída em bloco com alíquota uniforme restaura o salto. No produtor, a expansão de renda externa tributável diminui o apoio à democracia, efeito que desaparece na substituição de renda igualmente tributável. Ver a [auditoria de mobilidade](../2026-12-14_auditoria-mobilidade.md).
- **B.** Na [nota de abertura](../../model/ia_abertura_china.md), renovar a abertura pode ser ótimo mesmo quando iniciar seria desvantajoso. Isso exige uma perda política residual das cópias antigas após cessar a demanda. Ver a [auditoria de abertura](../2026-12-14_auditoria-abertura.md).
- **Decisão sobre B.** O autor escolheu a corrida tecnológica via reinvestimento e a redução da coerção dos EUA. Os argumentos condicionais sobre preço, financiamento e vulnerabilidade foram conferidos separadamente por revisor independente. A especificação é provisória. O jogo anterior de renovação foi conferido com benefício externo dado. Seu resultado não se transfere automaticamente para o novo jogo.
- **Resultado M3.** O comprador desconta do preço a parcela do custo de coerção que antecipa e internaliza. No exemplo com as duas vendas, abrir evita 1,5 unidade esperada de concessão. Se o comprador absorve tudo, o investimento americano cai 4,5 e o chinês cai 5. A China abre quando o custo que atribui à concessão por unidade supera 1/3. Se quem compra transfere o custo diplomático a terceiros, a queda do investimento americano pode chegar a 6. As regras de negociação, a incidência do custo, a alternativa disponível após a suspensão e os parâmetros são propostas, sem decisão autoral.
- **Resultado M4.** Uma autoridade local escolhe se comete irregularidade. A associação doméstica decide se verifica. A exposição política do centro pode crescer no início e depois cair quando as irregularidades se tornam menos frequentes. A perda depende da repercussão da prova frente ao custo do desvio encoberto. Se o centro puder separar os mercados sem custo, pode preservar o nível anterior de fiscalização. Se autoridades têm incentivos diferentes, a inversão da política sobrevive em parte dos parâmetros, mas desaparece no exemplo principal. As regras de divulgação da prova, de controle doméstico e de incidência dos custos são propostas, não escolhas do autor.
- **Próximos passos propostos.** (1) Avaliar se a prova pública de uma irregularidade local é o mecanismo doméstico apropriado e se a punição é crível. (2) Em M5 separar a melhor geração disponível da melhor versão publicada e incorporar as cópias antigas à alternativa do importador e à fiscalização doméstica. A mistura de abertura e fechamento em M4 compara ambientes, não períodos sucessivos. (3) Na integração com A, distinguir preferência marginal de transição de regime.
- **Leitura na retomada.** Esta nota, os modelos e auditorias acima, o [esboço inicial](2026-12-14_mobilidade-e-pesos-abertos.md) e o [programa sobre interesses materiais](2026-12-12_programa-interesses-materiais.md).
