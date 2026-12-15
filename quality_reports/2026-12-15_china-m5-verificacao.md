# M5. Registro das continuações e da verificação

Em 15/12/2026 a solução analítica e o cálculo independente por iteração de valor coincidiram nos casos estacionários do [relatório](2026-12-15_china-m5-resultados.md). A maior discrepância absoluta entre um valor calculado e sua atualização pela equação de Bellman foi de 8,304 × 10⁻¹⁴. O teste de trajetórias usa tolerância de 10⁻⁸. Os resultados são sintéticos.

## Ordem das dependências

**Tabela 1. Manifesto de continuação.** A coluna de dependências indica as soluções de que cada etapa necessita. O bloco recorrente foi resolvido como um único ponto fixo descontado.

| Etapa | Depende de | Saída consumida | Estado |
|---|---|---|---|
| L1 | M1–M2 | Participação, caixa, investimento e produção de níveis por rodada | Derivação anterior e reconstrução independente |
| L2 | L1, M3 | Acordo, preços, investimento americano e concessões para cada alternativa | Reconstrução independente a partir das primitivas |
| L3 | M4 | Conduta do titular e perda de utilidade por informação pública | Analítico |
| I | L1, L2, L3 | [Contrato](../model/ia_china_m5_contrato.md), em valores da rodada, sem continuação privada | Conferido |
| V | I, V na data seguinte | [Recursão](../model/ia_china_m5_dinamica.md) e [cálculo em R](../model/verificar_china_m5.R) em paralelo, com o mesmo contrato | Solução analítica e verificação numérica dos estados estacionários |
| T | V com H igual a 1 | Indução para trás antes da chegada do novo hardware | Analítico |
| Extensão | I, alteração do custo informacional | Persistência parcial no caso curto | Analítico |

A [auditoria](2026-12-15_auditoria-m5.md) reconstruiu primeiro o subjogo das firmas e das autoridades diplomáticas sem consultar a solução de M5. Só o titular chinês avalia futuros contratos. Sua continuação entra uma vez com o desconto de uma rodada. O custo de informação já herdado é retirado de todas as alternativas. No caso de persistência integral, a primeira divulgação paga o valor presente da perda uma única vez. Os critérios de desempate e os retornos privados constam do contrato. Não há inferência sobre tipos ocultos.

## Revisão e execução

O agente mobilidade implementou o script. O agente conferencia aplicou `review-r` antes da execução, com nota A, e depois confrontou o resultado com o contrato final. Também aplicou `review-python` ao utilitário de identificação de arquivos da skill `solve-dynamic-games` antes do uso. O agente abertura fez a revisão analítica. A verificação do código foi estática pelo revisor e a execução coube à sessão principal.

O contrato inicial de SHA-256 `906145cf19c9d48912a27fda7ce6d7b9f25bd16b39a54a523fcb9a3659d8ce8c` recebeu precisões sobre a viabilidade financeira das ofertas americanas, a idade inicial das cópias e a titularidade após treino insuficiente. O revisor confirmou que nenhuma alterou a interface numérica da tabela 2 ou os estados dos exemplos. A nota passou a explicitar a resposta fora do caminho e a distinguir a indução até T da solução estacionária.

Comando na raiz, em R base, sem sorteios ou pacotes externos.

```sh
LC_ALL=pt_BR.UTF-8 LANG=pt_BR.UTF-8 Rscript --vanilla model/verificar_china_m5.R
```

As três execuções produziram o mesmo arquivo de resultados, inclusive a última com o contrato final. O script testa a política de divulgação e os subsídios, a ausência de oferta, a publicação comercialmente inútil, os dois empates do caso curto, as desigualdades de idade e o ciclo de duas rodadas. Não testa diretamente a transição em T, persistência parcial, desvios privados excepcionais, outras tolerâncias ou outras curvaturas de capacidade. Não há validação empírica nem verificação em Lean.

**Tabela 2. Arquivos da análise e identificadores SHA-256.**

| Arquivo | SHA-256 |
|---|---|
| model/ia_china_m1_m2_financiamento.md | d9b1df54c0c4009d47e1c4bb23d0a3f3db0e9845481ae2c2199c0e6871baa5b0 |
| model/ia_china_m3_coercao.md | eeb963a7acf507d96bda0a1e7ca5d4c0e965573226c41d29097c1dd8e51ae967 |
| model/ia_china_m4_controle.md | a4d8529f69e03d53de0f391fc23bcb1a55a73ae27932c61709d67070fd8ce3e7 |
| model/ia_china_m5_contrato.md | 0893c49700ba9b4233ee1e047dc7edf160608ad8344e74575625d69519102eeb |
| model/ia_china_m5_dinamica.md | 472aa2b367298825ce36a8bb6fcf36377b112500b6eaa091a476a895a1aa9c01 |
| model/verificar_china_m5.R | 69e89dab4cc59a735cc76450cab6b9adb77163dcb67be87f4fc2fb5d2dbf96d0 |
| quality_reports/2026-12-15_china-m5-resultados.md | 7940f358db1fc1595342d9cd852cfe78dc39e5f3a1e2d91b0a5c888492b30102 |
| solve-dynamic-games/scripts/hash_artifact.py | 0745f7527b407f0c6c94993f5ff3aa7bd1a22860eff3e8ec4cecc2fe734eac9b |

Se mudar uma resposta privada ou política corrente, recalcular I e todas as continuações afetadas. Se mudar apenas a transição, reexaminar os estados suficientes e os candidatos ao subsídio antes de reutilizar o código de V. Toda mudança da cauda estacionária exige refazer a indução anterior à mudança de hardware.
