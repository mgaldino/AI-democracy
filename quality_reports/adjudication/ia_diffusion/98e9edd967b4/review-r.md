# Revisão R independente para reprodução local do artigo

## Resumo executivo

**PASS pré-execução, nota A.** Em 19/12/2026, revisei os três scripts com a skill `review-r`. Nenhum erro crítico identificado para reproduzir as ilustrações e associações descritivas especificadas. Não executei R, não reestimei modelos e não alterei os scripts.

## Escopo e integridade

SHA-256 dos arquivos revisados

~~~
05e6596f62c01de658a1f55bc85476e10c1f43fb118877af88837d6c45a7574d  data/difusao_ia/analise.R
8364f545081736de76c1590ad6b45424fd2a3c05007b76fe9ec082ca0d750994  model/render_ia_diffusion.R
514d3f46bbd1b8180432e2123d07503ff1ff01c85d00905afaa7fcaa282474a1  model/figuras_ia_duas.R
9644667d988d471e9fa099a449511793f11b48e5ed80279b7df41eb003a31ff9  data/difusao_ia/extrair.sh
~~~

Os manifestos `checksums.sha256` e `derivados.sha256` conferiram para 9 entradas e 6 CSVs já existentes. Executei `sh -n extrair.sh` e `sh extrair.sh` em cópia local dos insumos, sem rede. Os quatro PNGs usados pelo R (ms, ms_euro, rand-000 e rand-001) e lista.txt coincidiram byte a byte com a extração preservada, verificados com `cmp`.

## Pontos positivos

- As classes usam a mediana das cores em nove pixels e distância à legenda, com exclusões e correções documentadas. A RAND usa classes 2 e 3 para ganho moderado ou grande e a Microsoft usa a partir da segunda classe para participação acima de 5%. A especificação alta usa a partir da terceira. Ausência de classificação fica fora da amostra.
- O código controla duplicatas, intervalos e alavancagem. Exclui EUA e China e exige controles disponíveis. A padronização usa os mesmos 105 países em ambas as fontes. Os modelos lineares reportam pontos percentuais, efeitos fixos de continente com Américas reunidas, log do PIB per capita, erros HC3 e quantis t com graus de liberdade residuais.
- Em `processed/modelos.csv`, na ordem da Tabela 4, a RAND tem 53/109, 51/105, 51/107 positivos e a Microsoft 84/136, 57/105, 81/133. A classe superior da RAND tem 19/109, inclinação 18,0 [3,6 a 32,5]. Retirar todos os países com registro em ajustes.csv de qualquer dos mapas dá 42/88 e 19,2 [−3,3 a 41,7].
- Scripts pequenos, determinísticos, caminhos relativos e operações adequadas à escala. O diagnóstico salva o ambiente. As figuras checam colunas, faixas, ordem e número de interseções para as parametrizações escolhidas. A interpolação posiciona marcadores. O renderizador consome o Rmd correto.

## Melhorias e limites

As estimativas são descritivas. HC3 não resolve dependência espacial, seleção de países ou incerteza de codificação dos mapas. Os resultados no manuscrito são transcritos e exigem cotejo após a reprodução. Usar o fluxo de duas datas para as figuras atuais. O antigo `data/difusao_ia/reproduzir.sh` chama também scripts de uma versão anterior. Para a Tabela 4 bastam a extração local, `LC_ALL=en_US.UTF-8 Rscript --vanilla analise.R` e a verificação dos CSVs dentro de `data/difusao_ia`.
