# M4. Controle da informação e valor de estar no poder

15/12/2026. O autor escolheu como mecanismo doméstico a capacidade do titular de usar o cargo em benefício próprio, fora das regras. A formulação abaixo é uma proposta. Mantêm-se o financiamento condicionado de [M1–M2](ia_china_m1_m2_financiamento.md) e a distinção entre empresa compradora e governo importador de [M3](ia_china_m3_coercao.md).

**Por que controlar a informação?** Quem está no poder pode se beneficiar do abuso da posição pública. Quem perde o cargo pode ficar exposto ao abuso do sucessor. Se os cidadãos conseguem impedir o abuso de qualquer titular, desaparecem tanto a vantagem de praticá-lo quanto o medo de sofrê-lo.

## 1. Exemplo

O governante pode desviar para uma empresa da família um contrato que, pelas regras da licitação, caberia à empresa de um adversário. A medida vale 1 para quem governa e custa 1 ao adversário. Se os cidadãos conseguem demonstrar a violação e fazê-la reverter a tempo, ninguém recebe a vantagem indevida nem sofre a perda. O que importa para o titular é ter essa possibilidade à disposição.

**Tabela 1. Valor esperado do cargo em relação a ficar fora, em unidades de utilidade.** Valores hipotéticos. Consideram-se somente os benefícios e prejuízos do abuso.

| Probabilidade de controle efetivo | No poder | Fora do poder | Vantagem de estar no poder |
|---|---:|---:|---:|
| 0% | 1 | −1 | 2 |
| 50% | 0,5 | −0,5 | 1 |
| 100% | 0 | 0 | 0 |

## 2. Informação e controle efetivo

Seja $\eta$ a probabilidade de que uma violação produza informação pública verificável. Seja $\sigma$ a probabilidade de que os cidadãos consigam impedi-la ou revertê-la a tempo, dada essa informação. A reação pode passar por organização coletiva ou instituições que responsabilizam o titular. Por ora, reunimos essas etapas em $\sigma$. Condicional a uma tentativa, a probabilidade de controle efetivo é $q=\eta\sigma$. É possível saber de tudo e não conseguir impedir nada.

A conduta regular vale zero e tentar o abuso não tem custo direto. Se o abuso prevalecer, o titular ganha $R>0$ e o adversário perde $S\ge0$. Se for impedido, ambos recebem zero. O titular escolhe a conduta regular em empate. Com $q<1$, aproveitar a oportunidade rende $(1-q)R>0$. Com $q=1$, não há ganho. As mesmas regras valem para o sucessor. Logo,

$$
V_{\rm dentro}=(1-q)R,\qquad V_{\rm fora}=-(1-q)S,
$$
$$
V_{\rm dentro}-V_{\rm fora}=(1-q)(R+S).
$$

O titular perde $R$ por unidade adicional de controle efetivo. A vantagem de ocupar o cargo cai ainda mais se $S>0$, pois a oposição também fica mais protegida. Com controle pleno, a indiferença exige que não haja outros prêmios de governar, como salário, prestígio ou preferências sobre políticas públicas. Esse limite não define democracia. A regra de que o perdedor da eleição entrega o cargo é distinta da eficácia do controle social.

## 3. A decisão de abrir os pesos

O governo escolhe a política tecnológica enquanto ocupa o cargo. A hipótese a testar é que cópias executáveis sem autorização tornem mais fácil produzir e compartilhar evidência. Com pesos fechados, $\eta=\eta_F$. Com pesos abertos, $\eta=y\ge\eta_F$. Mantemos $\sigma$ fixa. O ganho internacional líquido $G$ já incorpora investimento, subsídio e concessões diplomáticas de M3. Supomos que o governante valorize esse ganho e os benefícios do cargo na mesma unidade de utilidade. A China abre se e somente se

$$
G>R\sigma(y-\eta_F).
$$

Em empate fecha. O dano ao adversário $S$ entra na comparação entre estar dentro e fora. Ele não entra nessa decisão porque a política não troca a identidade do titular nesta etapa. A chance de remoção em resposta a uma revelação ainda não é endógena.

No exemplo logarítmico de M3, a empresa importadora suporta um quarto do custo político e $G\simeq0{,}058964$. Se $R=1$ e a publicação eleva a chance de informação de 20% para 50%, o custo é 0,03 quando $\sigma=0{,}1$ e 0,30 quando $\sigma=1$. No primeiro caso o governo abre. No segundo, fecha. A mesma informação é mais custosa onde os cidadãos conseguem agir sobre ela.

**Separação entre mercados.** Se, após publicar, o governo puder limitar a informação doméstica a $\eta\in[\eta_F,y]$ ao custo $\gamma(y-\eta)$, com $\gamma\ge0$, ele minimiza $R\sigma(\eta-\eta_F)+\gamma(y-\eta)$. Preserva o piso se $\gamma<R\sigma$ e permite $y$ nos demais casos, inclusive no empate. O custo mínimo de abrir é $(y-\eta_F)\min\{R\sigma,\gamma\}$. Para $G$ fixo, maior disponibilidade potencial de informação nunca torna a abertura mais atraente. Desaparece a reabertura por disciplina de subordinados.

## 4. Consequência para a preferência de regime

Como exercício separado, suponha que o titular possa impedir eleições a custo $k$, permanecendo no poder, ou disputá-las com chance $p$ de vencer e entregar o cargo se perder. Fixe a política de IA, $q$ e os demais retornos nos dois regimes para isolar a alternância. Mantenha $p$ e $k$ constantes ao variar $q$. A vantagem de aceitar eleições é

$$
\Delta_e=pV_{\rm dentro}+(1-p)V_{\rm fora}-(V_{\rm dentro}-k)
=k-(1-p)(1-q)(R+S).
$$

Se $p<1$, o controle efetivo reduz o que o titular está disposto a gastar para impedir eleições. Isso pode acontecer sem inversão da preferência. No limite $q=1$, ocupar ou deixar o cargo vale o mesmo pelo canal do abuso. Se $k>0$, o titular prefere poupar o custo de impedir a eleição. Este exercício não está somado ao objetivo de M3 e não pressupõe que $\eta$ ou $\sigma$ sejam iguais entre regimes no mundo real.

[Resultados reproduzíveis](../quality_reports/2026-12-15_china-m1-m4-resultados.md). A [formulação anterior](arquivo_m4_local/model/ia_china_m4_controle.md) tratava de um governante que podia ganhar com a disciplina de subordinados. Fica preservada como comparação, fora da especificação principal.
