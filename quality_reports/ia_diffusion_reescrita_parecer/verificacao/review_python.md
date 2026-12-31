# Revisão de código: check_new_statements.py

Revisor: sessão principal (o script foi escrito pelo agente verificador). Revisão feita antes da execução.

## Resumo executivo
O script testa os enunciados S1 a S5 com frações exatas nos limites e com ponto flutuante nas buscas de equilíbrio. As fórmulas (perda, esforço, limiar, risco, frequência, regra fechada, valor de opção, payoff de Washington) conferem com o manuscrito.

## Nota geral: A

## Problemas críticos 🔴
Nenhum.

## Melhorias importantes 🟡
- A busca de raízes usa grade e bisseção com teste de tangência. Duas raízes na mesma célula passariam sem registro. Para S3 a unicidade tem certificado por subdivisão exata; para S2 tem prova à mão.
- Os valores esperados de S5 vêm do mesmo agente. A independência está na contabilidade firma a firma, que não usa a fórmula fechada.

## Sugestões 🟢
- 1.148 linhas para cinco enunciados. Poderia ser dividido em módulos, sem efeito nos resultados.

## Pontos positivos ✓
- Controles negativos (p = 0, esforço aberto igual a um, e = 0,01), cinco distribuições eleitorais, cinco taxas de desconto, semente fixa e teste de que cada caso foi exercitado.

## Depois da primeira execução
Uma falha em 85 checagens: a comparação exata da fórmula de S5. Diagnóstico: com esforço no teto, `effort` devolve o inteiro 1 e `1 / 2` vira ponto flutuante. As 716 falhas ocorreram só nesses casos, com diferença máxima de 2,2e-16. Corrigido em `partner_change` com `F(1, 2)`. Nenhum enunciado foi afetado.
