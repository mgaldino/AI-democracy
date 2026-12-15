# Verificação de M4 com controle da informação

15/12/2026. [Modelo](../model/ia_china_m4_controle.md), [script](../model/verificar_china_m1_m4_boxcox.R), [tabelas 6 a 8](2026-12-15_china-m1-m4-resultados.md) e [conferência teórica](2026-12-15_auditoria-m4-informacao.md).

## Revisão anterior à execução

O agente independente com a skill `review-r` atribuiu nota A ao script SHA-256 `9704d477d02c76c40f3736c7b44d68dfe993ea8305d32d6e8352041b483342fc`. Este registro resume o parecer. A comparação com o arquivo anterior restringiu a mudança analítica a M4. Conferiram-se o valor de estar no poder e fora dele, a ausência de efeito da informação sem reação, o limite de controle pleno e a regra de abertura. A perda imposta pelo sucessor entra no prêmio do cargo, sem ser cobrada novamente na decisão de abrir. O controle opcional custa o mínimo entre absorver a perda e restringir a informação. A revisão não identificou impedimentos à execução. O exercício eleitoral é algébrico e não integra a grade numérica.

## Execução

Da raiz do projeto, com R 4.6.1 e a configuração UTF-8 indicada, foram executadas duas rodadas depois da revisão.

```sh
LC_ALL=pt_BR.UTF-8 LANG=pt_BR.UTF-8 Rscript --vanilla model/verificar_china_m1_m4_boxcox.R
```

As duas produziram o SHA-256 `1d6111a96835d95f7117dcd4d5dbdc92e16faa675e2fcd35f49f158c172a1eef`. As tabelas 1–5 e 9 foram preservadas. Os 74 contratos dizem respeito às otimizações de financiamento de M1–M3 e ao contrafactual da segunda oferta. Em M4, o script testa separadamente a monotonicidade, o limiar de abertura, a política de restrição, desempates e extremos do controle social. Nos valores do exemplo, a abertura sem restrição deixa de ser escolhida quando a probabilidade condicional de reação atinge aproximadamente 0,196546. O resultado é ilustrativo. Não estima a capacidade de responsabilização da sociedade chinesa.

## Escopo histórico

A [versão arquivada](../model/arquivo_m4_local/model/ia_china_m4_controle.md) estuda a conduta de agentes locais. A [auditoria logarítmica anterior](2026-12-15_auditoria-china-log-m1-m4.md) continua aplicável a M1–M3 e ao M4 arquivado. Para reproduzir somente a versão anterior, executar seu script a partir da raiz do arquivo, em `model/arquivo_m4_local/`, mantendo seu relatório separado do atual.
