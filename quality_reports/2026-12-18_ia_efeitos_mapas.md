# Mapas com melhora chinesa equivalente a três pontos de mercado

Base potencial americana B de 41,5% a 79,5% em passos de 0,25 ponto. Média eleitoral de 0,35 a 0,85 em passos de 0,001. Três meias larguras eleitorais e. h=0,38, c=0,40 e Z uniforme unitário. Redução de 3 pp na base potencial, mantida em todas as comparações.
Em sample=all comparam-se todos os pares com adoção única. Em publish apenas os que justificam a abertura com C/v=0,20. A amostragem da grade não representa frequência empírica.

## Cobertura

         e cells unique_pairs publish     max_res
     0.025 76653        63884       0 4.93355e-15
     0.050 76653        73000     237 3.09147e-13
     0.100 76653        76653       0 7.85751e-12

## Extremos observados na grade

         e  sample  metric         max         min
     0.025     all d_align   1.8975678   -3.915672
     0.025     all   d_cut   6.3225864    0.000000
     0.025     all  d_exig   0.0000000    0.000000
     0.025     all d_gross  -0.0761335   -0.405939
     0.025     all d_share  -3.0000000   -5.119182
     0.025     all d_tasks  -0.0778395   -0.432315
     0.050     all d_align  43.9494146  -38.706002
     0.050     all   d_cut  32.4218482  -46.224553
     0.050     all  d_exig 100.0000000 -100.000000
     0.050     all d_gross   1.6844842   -1.578396
     0.050     all d_share   8.4227144  -10.351974
     0.050     all d_tasks   1.3958197   -1.288422
     0.050 publish d_align -20.0418160  -38.706002
     0.050 publish   d_cut -16.9471448  -46.224553
     0.050 publish  d_exig -50.4000560 -100.000000
     0.050 publish d_gross   1.6844842    0.569617
     0.050 publish d_share   8.4227144    0.943556
     0.050 publish d_tasks   1.3958197    0.420437
     0.100     all d_align  41.8894178   -6.421167
     0.100     all   d_cut  19.3645969   -4.368198
     0.100     all  d_exig 100.0000000  -13.024034
     0.100     all d_gross  -0.0298635   -1.024059
     0.100     all d_share  -1.9108557   -7.073701
     0.100     all d_tasks  -0.0711552   -0.757785

## Pontos de comparação

        B    mu rootsF rootsO   d_exig    d_align     d_cut  d_share   d_tasks
     0.47 0.520      1      1   0.0000   0.000000   0.00000 -3.00000 -0.195585
     0.47 0.535      1      1 -60.9566 -23.743216 -21.41917  1.55776  0.538080
     0.47 0.540      1      1 -59.7546 -23.919416 -22.87161  2.79064  0.617116
     0.47 0.550      1      1   0.0000  -2.448993   4.21657 -4.25060 -0.339264
     0.47 0.575      1      1   0.0000  -2.448993   4.21657 -4.25060 -0.339264
     0.47 0.590      1      1   0.0000  -2.448993   4.21657 -4.25060 -0.339264
     0.47 0.650      1      1   0.0000  -2.448993   4.21657 -4.25060 -0.339264
     0.65 0.520      1      1   0.0000   0.000000   0.00000 -3.00000 -0.129759
     0.65 0.535      1      1   0.0000   0.000000   0.00000 -3.00000 -0.129759
     0.65 0.540      1      1   0.0000   0.000000   0.00000 -3.00000 -0.129759
     0.65 0.550      1      1   0.0000   0.000000   0.00000 -3.00000 -0.129759
     0.65 0.575      1      1 100.0000  43.944530  24.23864 -8.24045 -0.965824
     0.65 0.590      1      1 100.0000  43.944530  24.23864 -8.24045 -0.965824
     0.65 0.650      1      1   0.0000   0.279748   1.81855 -3.44281 -0.195712
       d_gross publish
     -0.191238   FALSE
      0.731003    TRUE
      0.792807    TRUE
     -0.328694   FALSE
     -0.328694   FALSE
     -0.328694   FALSE
     -0.328694   FALSE
     -0.126901   FALSE
     -0.126901   FALSE
     -0.126901   FALSE
     -0.126901   FALSE
     -1.247494   FALSE
     -1.247494   FALSE
     -0.197737   FALSE

## Faixas da referência no corte fino

     group     lo     hi    N rootsF rootsO publish
         1 0.4500 0.5344  845      1      1   FALSE
         2 0.5345 0.5350    6      1      1    TRUE
         3 0.5351 0.5355    5      3      1      NA
         4 0.5356 0.5407   52      1      1    TRUE
         5 0.5408 0.5410    3      1      1   FALSE
         6 0.5411 0.5417    7      1      3      NA
         7 0.5418 0.6800 1383      1      1   FALSE

## Extremos para a China disposta a abrir no corte fino

      metric edge      value id    d     mu    exigF     exigO       AF         AO
      d_exig  min -98.396954  1 0.03 0.5356 1.000000 0.0160305 0.388882 0.00592705
      d_exig  max -50.453599  1 0.03 0.5407 1.000000 0.4954640 0.388882 0.18431650
     d_align  min -38.295494  1 0.03 0.5356 1.000000 0.0160305 0.388882 0.00592705
     d_align  max -20.149920  1 0.03 0.5345 0.518157 0.0000000 0.201499 0.00000000
       d_cut  min -37.234517  1 0.03 0.5356 1.000000 0.0160305 0.388882 0.00592705
       d_cut  max -17.970848  1 0.03 0.5345 0.518157 0.0000000 0.201499 0.00000000
     d_share  min   0.751554  1 0.03 0.5345 0.518157 0.0000000 0.201499 0.00000000
     d_share  max   5.748124  1 0.03 0.5356 1.000000 0.0160305 0.388882 0.00592705
     d_tasks  min   0.417575  1 0.03 0.5345 0.518157 0.0000000 0.201499 0.00000000
     d_tasks  max   1.106345  1 0.03 0.5356 1.000000 0.0160305 0.388882 0.00592705
     d_gross  min   0.583012  1 0.03 0.5345 0.518157 0.0000000 0.201499 0.00000000
     d_gross  max   1.404983  1 0.03 0.5356 1.000000 0.0160305 0.388882 0.00592705
           qF         qO       nF       nO publish
     0.378014 0.00566883 0.381439 0.438920    TRUE
     0.378014 0.18639439 0.381439 0.400945    TRUE
     0.378014 0.00566883 0.381439 0.438920    TRUE
     0.179708 0.00000000 0.432484 0.440000    TRUE
     0.378014 0.00566883 0.381439 0.438920    TRUE
     0.179708 0.00000000 0.432484 0.440000    TRUE
     0.179708 0.00000000 0.432484 0.440000    TRUE
     0.378014 0.00566883 0.381439 0.438920    TRUE
     0.179708 0.00000000 0.432484 0.440000    TRUE
     0.378014 0.00566883 0.381439 0.438920    TRUE
     0.179708 0.00000000 0.432484 0.440000    TRUE
     0.378014 0.00566883 0.381439 0.438920    TRUE

## Exemplos da referência

         mu    exigF     exigO       AF         AO       qF         qO       nF
     0.5200 0.000000 0.0000000 0.000000 0.00000000 0.000000 0.00000000 0.470000
     0.5345 0.518157 0.0000000 0.201499 0.00000000 0.179708 0.00000000 0.432484
     0.5348 0.569634 0.0000000 0.221734 0.00000000 0.198994 0.00000000 0.428014
     0.5356 1.000000 0.0160305 0.388882 0.00592705 0.378014 0.00566883 0.381439
     0.5400 1.000000 0.4024545 0.388882 0.14968783 0.378014 0.14929788 0.381439
     0.5500 1.000000 1.0000000 0.388882 0.36439206 0.378014 0.42017966 0.381439
           nO   d_exig   d_align     d_cut   d_share   d_tasks   d_gross publish
     0.440000   0.0000   0.00000   0.00000 -3.000000 -0.195585 -0.191238   FALSE
     0.440000 -51.8157 -20.14992 -17.97085  0.751554  0.417575  0.583012    TRUE
     0.440000 -56.9634 -22.17338 -19.89944  1.198647  0.484848  0.665814    TRUE
     0.438920 -98.3970 -38.29549 -37.23452  5.748124  1.106345  1.404983    TRUE
     0.409345 -59.7546 -23.91942 -22.87161  2.790642  0.617116  0.792807    TRUE
     0.338933   0.0000  -2.44899   4.21657 -4.250598 -0.339264 -0.328694   FALSE

## Parâmetros dos extremos nos mapas

         e  sample  metric edge        value      B    mu publish
     0.025     all  d_exig  min    0.0000000 0.4150 0.350   FALSE
     0.025     all  d_exig  max    0.0000000 0.4150 0.350   FALSE
     0.025     all d_align  min   -3.9156721 0.4150 0.582   FALSE
     0.025     all   d_cut  min    0.0000000 0.4150 0.350   FALSE
     0.025     all   d_cut  max    6.3225864 0.4150 0.582   FALSE
     0.025     all d_share  min   -5.1191816 0.4150 0.582   FALSE
     0.025     all d_share  max   -3.0000000 0.4150 0.350   FALSE
     0.025     all d_tasks  min   -0.4323147 0.4150 0.582   FALSE
     0.025     all d_gross  min   -0.4059392 0.4150 0.582   FALSE
     0.025     all d_align  max    1.8975678 0.7550 0.847   FALSE
     0.025     all d_tasks  max   -0.0778395 0.7950 0.350   FALSE
     0.025     all d_gross  max   -0.0761335 0.7950 0.350   FALSE
     0.050     all  d_exig  min -100.0000000 0.4150 0.550    TRUE
     0.050     all   d_cut  min  -46.2245531 0.4150 0.550    TRUE
     0.050     all d_share  max    8.4227144 0.4150 0.550    TRUE
     0.050     all d_tasks  max    1.3958197 0.4150 0.550    TRUE
     0.050     all d_gross  max    1.6844842 0.4150 0.550    TRUE
     0.050 publish  d_exig  min -100.0000000 0.4150 0.550    TRUE
     0.050 publish   d_cut  min  -46.2245531 0.4150 0.550    TRUE
     0.050 publish d_share  max    8.4227144 0.4150 0.550    TRUE
     0.050 publish d_tasks  max    1.3958197 0.4150 0.550    TRUE
     0.050 publish d_gross  max    1.6844842 0.4150 0.550    TRUE
     0.050 publish d_align  max  -20.0418160 0.4475 0.539    TRUE
     0.050     all d_align  min  -38.7060019 0.4675 0.536    TRUE
     0.050 publish d_align  min  -38.7060019 0.4675 0.536    TRUE
     0.050 publish d_share  min    0.9435561 0.4675 0.535    TRUE
     0.050 publish  d_exig  max  -50.4000560 0.5025 0.534    TRUE
     0.050 publish   d_cut  max  -16.9471448 0.5025 0.534    TRUE
     0.050 publish d_tasks  min    0.4204374 0.5025 0.534    TRUE
     0.050 publish d_gross  min    0.5696173 0.5025 0.534    TRUE
     0.050     all  d_exig  max  100.0000000 0.5475 0.534   FALSE
     0.050     all   d_cut  max   32.4218482 0.5475 0.534   FALSE
     0.050     all d_share  min  -10.3519741 0.5475 0.534   FALSE
     0.050     all d_tasks  min   -1.2884218 0.5475 0.534   FALSE
     0.050     all d_gross  min   -1.5783956 0.5475 0.534   FALSE
     0.050     all d_align  max   43.9494146 0.6450 0.571   FALSE
     0.100     all  d_exig  min  -13.0240337 0.4150 0.598   FALSE
     0.100     all d_align  min   -6.4211672 0.4150 0.598   FALSE
     0.100     all   d_cut  min   -4.3681984 0.4150 0.507   FALSE
     0.100     all d_share  max   -1.9108557 0.4150 0.598   FALSE
     0.100     all d_tasks  max   -0.0711552 0.4150 0.507   FALSE
     0.100     all d_gross  max   -0.0298635 0.4150 0.507   FALSE
     0.100     all d_tasks  min   -0.7577846 0.7350 0.712   FALSE
     0.100     all  d_exig  max  100.0000000 0.7375 0.717   FALSE
     0.100     all d_align  max   41.8894178 0.7375 0.717   FALSE
     0.100     all   d_cut  max   19.3645969 0.7375 0.717   FALSE
     0.100     all d_share  min   -7.0737013 0.7375 0.717   FALSE
     0.100     all d_gross  min   -1.0240590 0.7375 0.717   FALSE
