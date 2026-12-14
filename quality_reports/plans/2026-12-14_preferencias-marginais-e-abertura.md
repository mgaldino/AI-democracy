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

## Estado

- **Situação.** Primeira rodada com dois agentes de construção isolados e conferência analítica independente. As três notas e as contas dos exemplos sintéticos foram verificadas à mão. Sem scripts, estimação empírica, revisão de novidade ou solução conjunta.
- **Decisões.** O autor aprovou dividir o trabalho e fixou o foco na margem. Usar apenas mudança de regime como desfecho perderia mudanças na intensidade da preferência que preservam sua ordenação. A integração imediata dificultaria atribuir efeitos a cada mecanismo. As regras fiscais, a fiscalização empresarial na China e os exemplos são propostas dos agentes, em aberto.
- **A.** No [modelo de mobilidade](../../model/ia_mobilidade_preferencias.md), as derivadas locais são negativas dos dois lados de um salto positivo quando a maioria preserva o serviço. A [extensão com várias atividades](../../model/ia_mobilidade_margem_continua.md) permite derivada positiva em intervalo aberto para a mesma elite. Exige distinguir atividades ao tributar, vincular as rendas dentro da atividade e permitir a saída do fornecedor por atividade. A saída em bloco com alíquota uniforme restaura o salto. No produtor, a expansão de renda externa tributável diminui o apoio à democracia, efeito que desaparece na substituição de renda igualmente tributável. Ver a [auditoria de mobilidade](../2026-12-14_auditoria-mobilidade.md).
- **B.** Na [nota de abertura](../../model/ia_abertura_china.md), renovar a abertura pode ser ótimo mesmo quando iniciar seria desvantajoso. Isso exige uma perda política residual das cópias antigas após cessar a demanda. Ver a [auditoria de abertura](../2026-12-14_auditoria-abertura.md).
- **Próximos passos propostos.** (1) Testar se as rendas continuam ligadas quando o contrato é renegociável e se o efeito positivo sobrevive com renda total fixa na extensão. (2) Separar fiscalização possível sob cada regime e perda política do governante. (3) Na integração, distinguir intensidade $a$ e idade $i$. Levar a disponibilidade e o custo da cópia ao importador, devolver a adoção efetiva ao governo chinês e calcular a renda externa líquida nos EUA. Usar dois importadores se for preciso distinguir o efeito de ter a opção do incentivo de financiar a publicação. (4) Conferir a literatura antes de decidir o desenho do paper.
- **Leitura na retomada.** Esta nota, os modelos e auditorias acima, o [esboço inicial](2026-12-14_mobilidade-e-pesos-abertos.md) e o [programa sobre interesses materiais](2026-12-12_programa-interesses-materiais.md).
