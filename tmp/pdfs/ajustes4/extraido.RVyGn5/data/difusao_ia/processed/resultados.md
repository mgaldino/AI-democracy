# Diagnóstico e estimativas exploratórias

Células positivas são faixas acima da primeira (ou da segunda em alto). HC3, IC de 95%.

## Cobertura

Dimensões do CSV da Microsoft normalizado: 147 x 6. Cruzamento: 163 x 20. Comuns elegíveis: 105.
Faixas lidas MS 145, RAND 114. DP de distância diplomática no conjunto comum 0.7334.
Sem correspondência na lista de acesso (verificar): BLR CHN CUB HKG IRN PRK RUS SYR VEN
Nomes da lista sem ISO: Micronesia
Sem ponto ideal: GRL GUF HKG SRB TWN VEN
Sem PIB: CUB ERI GUF PRK SSD SYR TWN YEM

## Ausências por variável

| campo | NA_n |
| --- | --- |
| iso | 0 |
| rand | 49 |
| ms | 18 |
| economy | 16 |
| h1_25 | 16 |
| h2_25 | 16 |
| q1_26 | 16 |
| q2_26 | 16 |
| pre_pct | 133 |
| post_pct | 133 |
| gdp | 8 |
| ip | 6 |
| dist | 6 |
| region | 0 |
| api | 0 |
| grupo | 0 |
| base | 0 |
| comum | 0 |
| z | 6 |
| incerto | 0 |

## Dispersão

~~~
      dist            gdp                 ms             rand      
 Min.   :0.000   Min.   :   249.8   Min.   :1.000   Min.   :1.000  
 1st Qu.:1.519   1st Qu.:  2406.8   1st Qu.:1.000   1st Qu.:1.000  
 Median :2.559   Median :  6718.1   Median :2.000   Median :1.000  
 Mean   :2.252   Mean   : 17426.8   Mean   :2.041   Mean   :1.667  
 3rd Qu.:2.775   3rd Qu.: 22999.6   3rd Qu.:3.000   3rd Qu.:2.000  
 Max.   :3.799   Max.   :106017.5   Max.   :6.000   Max.   :3.000  
 NAs    :6       NAs    :8          NAs    :18      NAs    :49     
     h2_25      
 Min.   : 5.10  
 1st Qu.: 9.05  
 Median :13.40  
 Mean   :17.39  
 3rd Qu.:23.60  
 Max.   :64.00  
 NAs    :16     
~~~

## Diferenças entre grupos

| source | spec | grupo | n | acima | pct |
| --- | --- | --- | --- | --- | --- |
| rand | simples | OECD | 34 | 5 | 14.71 |
| rand | simples | BRICS | 9 | 7 | 77.78 |
| rand | simples | outros | 66 | 41 | 62.12 |
| rand | acesso | OECD | 34 | 5 | 14.71 |
| rand | acesso | BRICS | 8 | 6 | 75.00 |
| rand | acesso | outros | 65 | 40 | 61.54 |
| ms | simples | OECD | 33 | 10 | 30.30 |
| ms | simples | BRICS | 10 | 6 | 60.00 |
| ms | simples | outros | 93 | 68 | 73.12 |
| ms | acesso | OECD | 33 | 10 | 30.30 |
| ms | acesso | BRICS | 8 | 4 | 50.00 |
| ms | acesso | outros | 92 | 67 | 72.83 |

## Modelos lineares de probabilidade

| source | spec | n | positivos | beta | se | li | ls |
| --- | --- | --- | --- | --- | --- | --- | --- |
| rand | simples | 109 | 53 | 25.084 | 3.490 | 18.1664 | 32.002 |
| rand | renda | 109 | 53 | 24.231 | 5.558 | 13.2113 | 35.250 |
| rand | continente | 109 | 53 | 23.060 | 7.664 | 7.8578 | 38.262 |
| rand | acesso | 107 | 51 | 17.688 | 9.117 | -0.4003 | 35.777 |
| rand | comum | 105 | 51 | 23.241 | 8.134 | 7.0990 | 39.382 |
| rand | alto | 109 | 19 | 18.034 | 7.279 | 3.5968 | 32.471 |
| rand | sem_ajustes | 88 | 42 | 19.167 | 11.315 | -3.3429 | 41.677 |
| rand | sem_europa | 76 | 47 | 18.767 | 10.952 | -3.0747 | 40.610 |
| ms | simples | 136 | 84 | 15.587 | 4.378 | 6.9277 | 24.246 |
| ms | renda | 136 | 84 | -3.424 | 5.534 | -14.3700 | 7.522 |
| ms | continente | 136 | 84 | 8.186 | 6.947 | -5.5586 | 21.930 |
| ms | acesso | 133 | 81 | 4.418 | 8.720 | -12.8388 | 21.675 |
| ms | comum | 105 | 57 | 5.967 | 10.229 | -14.3313 | 26.265 |
| ms | alto | 136 | 32 | 11.539 | 6.427 | -1.1766 | 24.254 |
| ms | sem_ajustes | 113 | 74 | 7.294 | 10.071 | -12.6726 | 27.261 |
| ms | sem_europa | 105 | 69 | 10.529 | 8.556 | -6.4481 | 27.507 |

## Barras da figura 3 da RAND, valores aproximados

| iso | pre_pct | post_pct |
| --- | --- | --- |
| CHN | 74.4 | 88.5 |
| BLR | 2.4 | 47.6 |
| HKG | 20.9 | 46.2 |
| RUS | 3.5 | 37.6 |
| YEM | 5.0 | 31.8 |
| ZWE | 0.0 | 25.9 |
| ETH | 0.0 | 23.8 |
| SEN | 0.0 | 17.9 |
| IRQ | 0.3 | 17.1 |
| AZE | 0.3 | 17.1 |
| AGO | 0.0 | 15.9 |
| NAM | 0.0 | 15.6 |
| EGY | 0.3 | 12.6 |
| TUN | 0.0 | 12.4 |
| MNE | 0.0 | 12.4 |
| CIV | 0.0 | 12.1 |
| KGZ | 0.0 | 12.1 |
| NIC | 0.0 | 11.8 |
| UGA | 0.0 | 11.5 |
| RWA | 0.0 | 11.2 |
| ZMB | 0.0 | 10.6 |
| HND | 0.0 | 10.3 |
| DZA | 0.6 | 10.3 |
| KHM | 1.2 | 10.3 |
| BHR | 0.0 | 10.3 |
| MDA | 0.0 | 9.7 |
| NPL | 0.0 | 9.4 |
| GHA | 0.0 | 9.1 |
| SAU | 0.0 | 9.1 |
| TZA | 0.0 | 8.8 |

## Ambiente

~~~
R version 4.6.1 (2026-06-24)
Platform: aarch64-apple-darwin23
Running under: macOS Sonoma 14.7.3

Matrix products: default
BLAS:   /Library/Frameworks/R.framework/Versions/4.6/Resources/lib/libRblas.0.dylib 
LAPACK: /Library/Frameworks/R.framework/Versions/4.6/Resources/lib/libRlapack.dylib;  LAPACK version 3.12.1

locale:
[1] en_US.UTF-8/en_US.UTF-8/en_US.UTF-8/C/en_US.UTF-8/en_US.UTF-8

time zone: America/Fortaleza
tzcode source: internal

attached base packages:
[1] stats     graphics  grDevices utils     datasets  methods   base     

loaded via a namespace (and not attached):
 [1] R6_2.6.1          lattice_0.22-9    tzdb_0.5.0        magrittr_2.0.5   
 [5] glue_1.8.1        zoo_1.9-1         tibble_3.3.1      pkgconfig_2.0.3  
 [9] png_0.1-9         readr_2.2.0       lifecycle_1.0.5   cli_3.6.6        
[13] countrycode_1.9.0 grid_4.6.1        vctrs_0.7.3       sandwich_3.1-3   
[17] compiler_4.6.1    forcats_1.0.1     haven_2.5.5       hms_1.1.4        
[21] pillar_1.11.1     rlang_1.3.0       jsonlite_2.0.0   
~~~
