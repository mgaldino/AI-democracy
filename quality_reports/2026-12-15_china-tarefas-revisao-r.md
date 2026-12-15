# Revisão de código — verificar_china_tarefas.R

## Resumo executivo

Aprovado para execução em 15/12/2026. Revisão estática independente com a skill `review-r`, antes da execução. O revisor não alterou nem executou o script. O parecer cobre os exercícios sintéticos do arquivo e não certifica estimativas empíricas, demonstrações gerais ou o equilíbrio intertemporal.

Arquivo [model/verificar_china_tarefas.R](../model/verificar_china_tarefas.R). SHA-256 da versão revista e aprovada com onze cenários em 15/12/2026 `123b957002cbc89e5bdfab3912d33d8267cfefdf48030bc273cdee25fb395625`. A primeira versão aprovada tinha SHA-256 `59b148e7b8088f107c515498c4ce8a4d348d8b901d103a09bbf0fcac0c4fd41e`.

## Nota geral A

## Problemas críticos

Nenhum identificado no escopo declarado.

## Melhorias importantes

Nenhuma necessária antes da execução. Se os parâmetros forem variados fora dos cenários dados, usar tolerância no teste estrito de adesão da linha 48. No ramo acima do teto, desfazer a soma pelo inverso pode produzir um piso positivo de arredondamento quando o piso teórico é zero. A verificação de distância à grade na linha 59 também pressupõe um intervalo de transferências suficientemente pequeno. Nos cenários fornecidos o intervalo não passa de seis unidades e os caixas fechados acima do teto são inteiros à precisão relevante.

## Sugestões

- Se a rotina evoluir para uso com outros parâmetros, validar a positividade de massa, produtividade, curvatura fiscal e teto. O domínio atual é fechado por construção.
- Usar nomes para as colunas numéricas no retorno da função de política. As posições empregadas nas asserções e nas duas tabelas são consistentes nesta versão.
- Ao comunicar os resultados, manter a distinção já expressa na tabela 2 entre limiar com investimento fixo e limiar de uma decisão reotimizada. Quando o nível herdado é vinculante, recalcular as escolhas.

## Pontos positivos

- As linhas 6–36 descontam a melhor alternativa pública de cada capacidade. A interseção das restrições de utilidade compara também com o não pagamento. A receita é zero na igualdade de qualidades com preços nulos e na ausência de ganho sobre a cópia. Os desvios incluem preços que fariam a firma deixar de vender. As verificações analíticas e por grade são complementares.
- As linhas 37–64 incorporam o caixa de licenças uma única vez, invertem a função de adesão nos dois lados do teto e comparam o piso com o melhor ponto do ramo de treino. Isso evita usar somente a condição de primeira ordem na presença da opção de conservar o nível anterior. Além do teto e do piso obrigatório, gastos adicionais apenas aumentam o custo.
- As linhas 65–95 tratam as duas ordens da liderança, cópia superior, empate, primeira oferta e teto. Conferi algebricamente as razões, os sinais dos exemplos nas linhas 85–91 e a forma do limiar da linha 94. No exemplo principal o custo relativo excede por pequena margem o ganho de abrir quando o caixa americano independente é seis, compatível com a asserção de que o limiar vem antes do teto.
- A segunda revisão estática confirma o contraste entre os cenários 7 e 8 variando apenas K. A firma chinesa líder alcança o teto mesmo com o caixa independente igual a nove, pois a transferência de oito compensa as licenças. O ganho de reduzir o treino americano líquido da cópia é quatro vezes o logaritmo de dois menos um. Esse ganho fica entre os dois custos fiscais. Nos cenários 2 e 11, com estoque vazio, o custo fiscal de repor as licenças cai ao elevar K de um para três. Conferi que a decisão se inverte e que no cenário 11 a vantagem chinesa é positiva com abertura e negativa com fechamento.
- Uso de R base, caminhos relativos, grades pequenas, cálculo vetorizado das transferências e ausência de aleatoriedade dispensam pacotes externos e semente. O relatório só é gravado após as asserções. Não há amostragem ou inferência estatística.
