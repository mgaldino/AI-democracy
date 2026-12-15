# Auditoria teórica de M4 — controle da informação

15/12/2026. **Parecer favorável sob as hipóteses declaradas.** Refiz as contas à mão e conferi as 22 linhas das tabelas 6 a 8 do relatório numérico. A nova nota é coerente com M3 e separa a decisão de publicar da preferência do titular por disputar eleições. Não executei o script nem reproduzi o teste dos 74 contratos. A auditoria anterior de M4 trata de outro mecanismo.

**Tabela 1. Versões conferidas, com SHA-256.**

| Arquivo | SHA-256 |
|---|---|
| model/ia_china_m4_controle.md | a4d8529f69e03d53de0f391fc23bcb1a55a73ae27932c61709d67070fd8ce3e7 |
| model/ia_china_m3_coercao.md | eeb963a7acf507d96bda0a1e7ca5d4c0e965573226c41d29097c1dd8e51ae967 |
| model/ia_china_m1_m2_financiamento.md | d9b1df54c0c4009d47e1c4bb23d0a3f3db0e9845481ae2c2199c0e6871baa5b0 |
| quality_reports/2026-12-15_china-m1-m4-resultados.md | 1d6111a96835d95f7117dcd4d5dbdc92e16faa675e2fcd35f49f158c172a1eef |
| model/arquivo_m4_local/model/ia_china_m4_controle.md | 1bfe3281f6d3e494a04017032abbc72207683a924a621a7e45a283e56d01b35c |

O link relativo para a [formulação anterior](../model/arquivo_m4_local/model/ia_china_m4_controle.md) resolve para a nota sobre fiscalização dos agentes locais. Seu hash coincide com o da versão revisada anteriormente. O link para os [resultados](2026-12-15_china-m1-m4-resultados.md) aponta para o relatório com as novas tabelas.

## Contas

**Informação.** Condicional à tentativa, $q=\eta\sigma$ pela regra do produto, supondo que a contenção exige a informação. Como a tentativa é gratuita, o titular tenta sempre que $q<1$. Em $q=1$ escolhe agir regularmente por desempate. O sucessor enfrenta os mesmos incentivos. A diferença entre os valores de ocupar e perder o cargo é $(R+S)(1-q)$. Para $R=S=1$, a tabela da nota dá corretamente 2, 1 e 0.

**Abertura.** Em M3, $\alpha=1/4$ implica preços 10,875 e 5,25 e investimentos americanos 8,875 e 3,25. Com $s=(\sqrt{82}-8)/2$ no fechamento e piso vinculante de 3 na abertura,

$$
G=\ln\!\left(\frac{8{,}875}{3{,}25}\frac{6}{8+s}\right)
-\frac{9-s^2}{9}+\frac{4{,}5-3}{4}
\simeq 0{,}058964.
$$

O titular conserva o cargo nessa etapa e perde apenas $R\sigma(y-\eta_F)$ se não restringir a informação. Para $R=1$ e aumento de 0,3, os custos 0,03 e 0,30 implicam, respectivamente, abrir e fechar. Com restrição, a inclinação do custo em $\eta$ é $R\sigma-\gamma$. Escolhe o piso se positiva e $y$ se negativa ou nula, neste último caso por desempate. O mínimo é $(y-\eta_F)\min\{R\sigma,\gamma\}$. Em empate entre políticas fecha. Com $G$ fixo, não há reabertura por aumento de $y$.

**Eleições.** A loteria do titular dá $\Delta_e=k-(1-p)(1-q)(R+S)$. Mantendo os demais parâmetros fixos, $\partial\Delta_e/\partial q=(1-p)(R+S)$. Se $p=1$ ou se $\sigma=0$, maior informação não altera essa preferência. Quando a abertura preserva o piso doméstico, também não há mudança por esse canal.

## Conferência das tabelas numéricas

- **Tabela 6.** Nas nove combinações, a perda é $\sigma(y-0,2)$. Para $y=0,2$ ou $\sigma=0$ a perda é nula. Nas quatro combinações restantes ela vale 0,03, 0,08, 0,30 e 0,80. Só a primeira fica abaixo de $G$. Para $y=0,5$, o limiar exato é $G/0,3$, apresentado como 0,196546. O fechamento no empate refere-se à expressão sem arredondamento.
- **Tabela 7.** Com $\sigma=1$ e $y=0,5$, o custo total é $0,3\min\{1,\gamma\}$. Para $\gamma=0$ e $0,1$, a abertura mantém $\eta=0,2$ e gera ganhos de 0,058964 e 0,028964. Para $\gamma=1$ e 7, a capacidade sob abertura seria 0,5, mas a escolha é fechar. Na igualdade de custos de restrição prevalece o acesso livre.
- **Tabela 8.** Nas nove combinações de $\eta$ e $\sigma$, os valores de $q$ são 0, 0,25, 0,5 ou 1. As diferenças correspondentes são 2, 1,5, 1 ou 0. O zero negativo na última linha representa zero. A tabela explora o domínio geral de $q$, inclusive valores de $\eta$ abaixo do piso ilustrativo da tabela 6.

## Limites

A nota explicita que o governante avalia $G$ e os benefícios do cargo na mesma unidade de utilidade. O exemplo de desviar uma licitação para a empresa familiar é compatível com os retornos simétricos e com a hipótese de manter fixa a chance eleitoral $p$. A divulgação não altera a permanência no cargo nesta etapa. A plena indiferença entre ocupar e perder o cargo em $q=1$ depende da ausência de outras vantagens do poder. O efeito sobre a preferência por eleições mantém o mesmo controle efetivo nos dois regimes. A ligação causal entre pesos abertos e informação verificável continua sendo uma hipótese.
