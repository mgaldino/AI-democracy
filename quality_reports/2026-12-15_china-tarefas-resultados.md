# Competição e ultrapassagem em uma janela de treino

Exemplos sintéticos. Reproduzir na raiz com `Rscript --vanilla model/verificar_china_tarefas.R`. Ponto decimal.

Base com U=10, C=9, P=8, M=24.5, W=9, L=1, H=1, K=1, beta=4, teto=14, B=g=0. Alterações conforme o script.

Subjogos de preços verificados em grade de desvios unilaterais de 501 pontos por firma (incluindo bordas) — 108 mais os cenários. Transferências comparadas com 10001 pontos por política e cenário. Tolerância absoluta de ganho 1e-9.

Custo relativo de abrir no exemplo (perda chinesa de capacidade e custo fiscal adicional) = 0.576997 . L crítico = 5.958366 .

Tabela 1. Preços, receitas e investimento na janela. F retém, O publica. A e N medem investimento americano e chinês, respectivamente.

|Cenário|Ação|Preço EUA|Preço China|Receita EUA|Receita China|A|Piso de adesão|Subsídio|N|
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
|Seguidora, P=8|F|0.571429|0.142857|8.000000|1.000000|9.000000|0.000000|0.385165|10.385165|
|Seguidora, P=8|O|0.500000|0.000000|6.125000|0.000000|7.125000|1.000000|1.000000|10.000000|
|Primeira abertura, P=0|F|0.645161|0.290323|10.197711|2.294485|11.197711|0.000000|0.343696|11.638181|
|Primeira abertura, P=0|O|0.500000|0.000000|6.125000|0.000000|7.125000|2.294485|2.294485|11.294485|
|Seguidora, P=8.9|F|0.511628|0.023256|6.413196|0.145754|7.413196|0.000000|0.418235|9.563990|
|Seguidora, P=8.9|O|0.500000|0.000000|6.125000|0.000000|7.125000|0.145754|0.424429|9.424429|
|Cópia já iguala a China|F|0.500000|0.000000|6.125000|0.000000|7.125000|0.000000|0.424429|9.424429|
|Cópia já iguala a China|O|0.500000|0.000000|6.125000|0.000000|7.125000|0.000000|0.424429|9.424429|
|EUA com caixa abundante|F|0.571429|0.142857|8.000000|1.000000|14.000000|0.000000|0.385165|10.385165|
|EUA com caixa abundante|O|0.500000|0.000000|6.125000|0.000000|14.000000|1.000000|1.000000|10.000000|
|Hardware H=0.9|F|0.571429|0.142857|8.000000|1.000000|9.000000|0.000000|0.385165|10.385165|
|Hardware H=0.9|O|0.500000|0.000000|6.125000|0.000000|7.125000|1.000000|1.000000|10.000000|
|China líder|F|0.142857|0.571429|1.000000|8.000000|2.000000|0.000000|0.000000|14.000000|
|China líder|O|0.000000|0.000000|0.000000|0.000000|1.000000|8.000000|8.000000|14.000000|
|Líder, custo fiscal baixo (K=100)|F|0.142857|0.571429|1.000000|8.000000|2.000000|0.000000|0.000000|14.000000|
|Líder, custo fiscal baixo (K=100)|O|0.000000|0.000000|0.000000|0.000000|1.000000|8.000000|8.000000|14.000000|
|Piso de capacidade ativo|F|0.571429|0.142857|8.000000|1.000000|8.010000|0.000000|0.000000|10.000000|
|Piso de capacidade ativo|O|0.500000|0.000000|6.125000|0.000000|6.135000|1.000000|1.000000|10.000000|
|Benefício complementar|F|0.571429|0.142857|8.000000|1.000000|9.000000|0.000000|0.385165|10.385165|
|Benefício complementar|O|0.500000|0.000000|6.125000|0.000000|7.125000|0.000000|0.424429|9.424429|
|Primeira abertura, P=0 e K=3|F|0.645161|0.290323|10.197711|2.294485|11.197711|0.000000|0.977812|12.272297|
|Primeira abertura, P=0 e K=3|O|0.500000|0.000000|6.125000|0.000000|7.125000|2.294485|2.294485|11.294485|

Tabela 2. Capacidades seguintes, vantagem chinesa e valor líquido para o governo. A última coluna dá o limiar estrito de H com o investimento da linha fixado, quando a China parte atrás ou empatada após a publicação. Se já lidera e a capacidade americana seguinte continua inferior à chinesa herdada, o limiar não se aplica.

|Cenário|Ação|EUA|China|China menos EUA|Valor|H de paridade pelo treino|
|---|---|---:|---:|---:|---:|---:|
|Seguidora, P=8|F|18.788898|18.361513|-0.427385|-0.501561|1.112763|
|Seguidora, P=8|O|17.854439|18.210340|0.355901|-0.144099|0.914868|
|Primeira abertura, P=0|F|19.662837|18.817165|-0.845673|-0.904736|1.235429|
|Primeira abertura, P=0|O|17.854439|18.697258|0.842819|-1.789511|0.810013|
|Seguidora, P=8.9|F|18.013047|18.032020|0.018973|-0.068487|0.995268|
|Seguidora, P=8.9|O|17.854439|17.973221|0.118782|0.028712|0.970741|
|Cópia já iguala a China|F|17.854439|17.973221|0.118782|0.028712|0.970741|
|Cópia já iguala a China|O|17.854439|17.973221|0.118782|0.028712|0.970741|
|EUA com caixa abundante|F|20.556229|18.361513|-2.194716|-2.268892|1.730965|
|EUA com caixa abundante|O|20.556229|18.210340|-2.345889|-2.845889|1.797636|
|Hardware H=0.9|F|18.788898|17.940071|-0.848827|-0.923003|1.112763|
|Hardware H=0.9|O|17.854439|17.788898|-0.065541|-0.565541|0.914868|
|China líder|F|11.772589|20.556229|8.783641|8.783641|0.111257|
|China líder|O|10.000000|20.556229|10.556229|-21.443771|0.071429|
|Líder, custo fiscal baixo (K=100)|F|11.772589|20.556229|8.783641|8.783641|0.111257|
|Líder, custo fiscal baixo (K=100)|O|10.000000|20.556229|10.556229|10.236229|0.071429|
|Piso de capacidade ativo|F|14.322763|9.000000|-5.322763|-5.322763|1.028504|
|Piso de capacidade ativo|O|13.256040|9.000000|-4.256040|-4.756040|0.787750|
|Benefício complementar|F|18.788898|18.361513|-0.427385|-0.501561|1.112763|
|Benefício complementar|O|17.854439|17.973221|0.118782|0.028712|0.970741|
|Primeira abertura, P=0 e K=3|F|19.662837|19.029378|-0.633460|-0.792812|1.171594|
|Primeira abertura, P=0 e K=3|O|17.854439|18.697258|0.842819|-0.034624|0.810013|
