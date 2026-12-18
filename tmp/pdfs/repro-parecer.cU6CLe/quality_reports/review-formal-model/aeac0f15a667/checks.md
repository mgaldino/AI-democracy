# Independent numerical checks
Run from the project root with node quality_reports/review-formal-model/aeac0f15a667/check.cjs. All quantities are synthetic. Bisection uses 65 iterations. CSV comparisons use an absolute tolerance of 1e-10.
All assertions passed. The grid checks consistency with A.5–A.9. Uniqueness requires the analytic inequalities in the paper.

|Quantity|Value|
|---|---|
|Table 1, Washington, rows 2 and 3|0.043200000, -0.028800000|
|A.5 counterexample, open share, open and closed profits|0.410443446, 0.197740891, 0.217600000|
|A.6 closed roots and interior expected alignment|0.400000000, 0.544370680, 0.628000000, 0.121083088|
|A.7 upper bounds at .36|0.548571835, 0.462426240|
|A.7 mandatory share at .25, .33, .36|0.436435674, 0.390443097, 0.371920244|
|A.8 critical open loss and minimum sampled derivative bound|0.313989617, 0.087367969|
|A.9 closed, prior given release, discretion|0.514000000, 0.498217837, 0.560000000|
|A.9 China with discretion, China under imposed policy if opening, US and suppliers with discretion|0.024000000, -0.049787873, 0.004000000, 0.274400000|
|A.9 open interval for joint gains, varying B locally|1.363278022, 1.396666667|

Checked 222 rows of ia_mu_limites.csv, 221 rows of ia_reacao.csv and all nine numerical cells in ia_df3.csv.

## Additional adjudication checks

At open loss .30 under mandatory certification, conditional on release, the US share is 0.40819074, cutoff risk 0.50603087 and expected served mass 0.20163363 vs 0.21760000 closed.
With no high group and loss .25, the low buyer fraction must lie strictly between 0.34888149 and 0.70175439 for strict global reversal. Equality at the lower bound permits stagnation. These continuous shares describe the mixture calculation. Equal-size finite markets permit only attainable fractions. No funding claim follows from this interval alone.

At bO=.35 and open loss .25, T is increasing and its minimum on the new interval is 2.016111, above 1.55. The protected share is .35 and China gains 0.024.
At μB=1.50, aggregate US payoff change is -0.0248 with unchanged share movements. At .36 loss and equal low and intermediate weights the prior intermediate change is -0.02807976, the prior world change -0.04803988 and discretion adds enough for +.046 worldwide, reversing the intermediate sign too.
At common risk .456 the private insurance comparison in L327–334 yields 0.046. At zero risk it gives -0.068. Indifference occurs at 0.272. These are conditional examples, not empirical estimates.
