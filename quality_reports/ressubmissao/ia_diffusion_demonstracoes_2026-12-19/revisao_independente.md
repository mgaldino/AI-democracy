# Conferência independente da transferência das demonstrações

**PASS sem ressalvas no fonte final de 19/12/2026.** Todas as demonstrações transferidas têm cobertura no apêndice. O corpo preserva os resultados, o mecanismo político e os exemplos.

Comparei o fonte de partida do contrato `ia_diffusion:3774ed244a64:round1` com a edição recebida, usando `git diff --no-index -U0` e leitura das seções de destino. Escopo limitado aos cortes, às demonstrações e às dependências afetadas. Não houve nova estimação nem auditoria integral dos resultados originais.

| Fonte | SHA-256 |
|---|---|
| Original | `3774ed244a645fe21d7f0d16254f4931865940581a878b6aec1609d6697bf3e1` |
| Primeira edição conferida | `7fe664350f11cc845ec75bee5885ba4394407bf8d03acef1cbfbb4824d252ff4` |
| Segunda edição conferida | `339f8fc4847a95e7e77e5c9ddffcf18079405b01fdc85e0907a2570f3781d57b` |
| Edição final conferida | `b31e34bc55025d5024676a35ced1c480ef49f3adb89b22f78f33d2735d851080` |

## Cobertura

- A.1 preserva a prova por tipo, integração da perda, tratamento fora da trajetória e existência de continuações para cada par. A indiferença marginal, o caso transferível e a minimização estritamente convexa do parceiro ficaram explícitos.
- A.2 mantém o argumento de cruzamento de P1 e o contraexemplo. A derivada da razão é correta. O limite do risco usa a monotonicidade de f e o limite superior de 1 para o risco. A comparação de margens é condicional à base e aos termos dos compradores. O exemplo de custo na primeira data altera os lucros sem alterar a decisão posterior.
- A.3 mantém o teste de garantia, a tangência, o ganho mínimo com igualdade admissível e a insuficiência da mudança de incentivos. O ganho de outros provedores exclui a renda do desenvolvedor. A reserva entra uma vez, o empate mantém a retenção e a inferência continua exigindo o conjunto não vazio de pares pagantes.
- A.4 mantém a construção de P3, a vizinhança, o contraexemplo de custo menor e o mesmo vetor fechado entre regras. A extensão da comparação por unicidade sem a restrição de P1 usa corretamente o mínimo da regra constante em cada mercado. Os testes agregados respeitam o custo mundial único e os pesos iguais.
- A.5 preserva P4, seus casos de fronteira, a derivação da indiferença americana e os testes de adoção única, massa eleitoral e três faixas. Também preserva o contraexemplo de P2 com 80%, 83% e 84%. A.6 expande o contraste de ofertas, a diferença entre coberturas e o efeito da eleição comum. A.7 mantém a certificação e confere a primeira margem com os números em `quality_reports/2026-12-18_ia_duas_contas.md`.

No primeiro diff, as únicas substituições de texto original do apêndice foram a explicitação da minimização em A.1 e a expansão de A.6. Não encontrei supressão de demonstrações. Encaminhei uma ressalva de escopo sobre a remissão a A.5 na linha 411 e ajustes de precisão sobre publicação imposta, o limite de influência e a direção da implicação entre vendas e risco.

## Conferência final

O segundo diff, entre a primeira e a segunda edição, contém mudanças apenas nas linhas 319, 397, 411 e 607. Conferi cada alteração. A comparação entre países condiciona na publicação. O teto de influência não pressupõe que exista um par com dissuasão completa. A massa eleitoral é condição para passar o teste local e a divisão em três faixas fica restrita ao caso com adoção única em ambos os regimes. A conclusão sobre vendas esperadas na segunda data usa conjuntamente a expansão inicial e a queda do risco. As quatro questões foram resolvidas.

**PASS final em b31e34bc5502.** O terceiro diff altera apenas a prosa da linha 607 em A.2. A contagem de vendas esperadas, a direção das desigualdades, o exemplo da Tabela 1 e todos os passos do limite de risco permanecem equivalentes. O fonte de A.4 não foi alterado nessa passagem.
