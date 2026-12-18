# Revisão prévia do código

Parecer do agente independente python, com a skill review-python, registrado pelo responsável pela implementação. Revisão estática contra model/ia_modelo_minimo.tex e quality_reports/2026-12-16_ia_minimo_contas.md antes de qualquer execução.

- Primeiro SHA-256 `00669c556aecf7c7a0cba998249f2bc5b226709f5e9b4ef38fc633c1ebeafe46`. Bloqueio. O teste usava 1,67 para o empate americano. Como U_F = 0,1568 + 0,24 μ e U_O = 0,56, o ganho ainda seria 0,0024.
- Resposta. Troquei as quatro ocorrências por 1,68. O revisor confirmou a diferença e aprovou a execução do SHA-256 `44a7c3c2f8bc086c0e910b60c8114a10337527a96aeaefdefb1a77f861c03e07`, nota A, sem objeção crítica remanescente.
- Escopo. Ele conferiu fórmulas uniformes, inversão, controles de sinal, pagamento calculado de duas formas, bisseções, comparação de resultados e empates. A exaustividade depende da prova 11. Em O a igualdade no limite inferior é analítica, pois r_O é aproximado no programa. Consultas numéricas em O ficam afastadas dos cortes.
- Sugestões de manutenção. Para futuras ampliações, considerar registros nomeados e anotações de tipo. Preservadas as tuplas nesta versão auditada. A referência original acompanha o ZIP.

## Segundo script

O mesmo agente realizou revisão estática com review-python e aprovou antes da execução model/verificar_ia_faixas.py, SHA-256 `8e154b7fb2c20c20bd448dd7ec9e9e814e3ee6ace008d27e80eb26f371eb3d8b`, sem achado crítico. Conferiu os quatro intervalos de bisseção, as expressões de risco, influência, pagamentos e o hash da dependência. A importação executa o primeiro verificador e regrava o Markdown. O script localiza os empates. A prova 16 estabelece unicidade e exclui outros empates no ramo misto.
