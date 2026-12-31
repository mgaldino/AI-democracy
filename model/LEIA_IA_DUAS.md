# AI as a Technological Chokepoint: Competition between the United States and China

## Reproduce the paper

The regime labels are C (closed weights) and O (open weights). The curves CSV uses these codes in its first column. The reaction CSV spells out the starting regime and the two counterfactual rules. In the paper, $K$ is publication cost, $r$ is the discount rate and $f_r(q)$ is the adjustment for risk. The share under mandatory demands is $n_j^{\mathrm{all}}$. The two endpoint means $\mu_j^{\mathrm{all}}$ and $\mu_j^{\mathrm{none}}$ need not be ordered. The frequency $\pi_j^{\mathrm{req}}(n)$ supports a forecast, whereas $\pi_j(n;\mu)$ follows from Washington's incentives. The three superscripts P, S and D denote the prior rule, closed schedule and discretion.

Internal names in the shared solvers are retained for compatibility. For example, the certificate uses the Python alias F for rational arithmetic, BF for the closed secure share and C for the effort cost coefficient $c$. The paper driver translates the historical solver labels when writing results.

The examples use a common buyer discount rate of 10% between purchases. Only buyers discount the second net flow. In Table 1 the secure shares are 0.27 and 0.21, the repetition premium is 0.17, the effort cost coefficient is 0.23 and the election shock has half-width 0.05. The paper's table of numerical markets names all of them. Appendices A.2, A.3 and A.4 use separate markets. The shared solver modules retain a zero-rate default for older callers. Use the paper driver below to reproduce the discounted examples.

From the extracted root run `sh model/reproduzir_ia_duas.sh`. The PDF goes to output/pdf/ia_diffusion.pdf. Use Python 3.10 or later with assertions enabled, R with rmarkdown and knitr, Pandoc and pdfLaTeX with TikZ, mathpazo, amsmath, amssymb, amsthm, array, longtable and booktabs. The Python calculation uses only the standard library. The figures use base R. No network or new search is required.

1. The driver model/ia_duas_artigo.py calls the solvers in ia_permanente.py and ia_h_comum.py on the fixed illustrations only. It records the calculations for the payoff table (including the partner column), the two-country table and the verification table, the partner's payoff in the induced-demand market, the full equilibrium sets of the unchanged-decision market, the closed-form instance of Lemma 3 and the additional sign example in quality_reports/2026-12-31_ia_duas_contas.md. These synthetic illustrations include all three open equilibria at mean valuations of 0.70 and 0.708. The cases came from earlier exploration. The solver assumes interior responses and a single root under mandatory demands for the tabulated examples. It stops on unresolved root isolation. Separate exact rational calculations check the single-pair case of Proposition 2 in A.3. The table of guaranteed and possible outcomes collects analytical tests proved in A.3.
2. Appendix A.4 proves Lemma 3 and all six comparisons in Proposition 3 analytically. It also shows how a lower publication cost can separate the prior rule from the closed schedule. Appendix A.7 shows that all six comparisons hold in the main market, where the closed schedule gives the same outcomes as the prior rule. For that application model/ia_reversao_certificado.py checks, by exact rational arithmetic, the bounds over the rectangle of mean valuations from 0.635 to 0.650 and relative costs from 0.12 to 0.23, and the numerical bounds of the closed-schedule argument. The two coefficient lists and bounds appear in quality_reports/2026-12-31_ia_reversao_certificado.md.
3. model/figuras_ia_duas.R uses three generated CSVs (ia_duas_reacao, ia_duas_limiares and ia_duas_curvas) to reproduce Figures 1, 3 and 4. The inset in Figure 4 enlarges the left end of the same closed-policy curve. The dashed lines use different mean valuations. Interpolation locates markers for plotting only. The equilibrium counts and reported shares come from the root isolation in step 1. The shaded band in Figure 4 is the interval of complete deterrence with unique shares. Figure 2 is the timeline drawn directly in the source. Numerical entries in the prose and tables are transcribed from the results at the displayed precision.
4. model/render_ia_diffusion.R renders ia_diffusion.Rmd. The file model/ia_conjuntos_provas.md is a literal extract of Appendices A.1 to A.6, which hold the proofs. Appendix A.7 documents how the numerical examples were checked and A.8 holds the descriptive regression.
5. The table in Appendix A.8 is a separate descriptive exercise. The default build uses the reported results. To reproduce the country counts and estimates from the archived maps, follow the steps below.

To check the files as distributed before rebuilding, run `shasum -a 256 -c MANIFEST.sha256`. PDF metadata can differ after regeneration.

## Reproduce the Appendix A.8 table offline

From the extracted root, use a fresh copy with Poppler, xmllint and the R packages countrycode, haven, png, jsonlite and sandwich. The historical script in the data directory also calls figures from an earlier paper. Only the following steps apply to that table.

```sh
cd data/difusao_ia
export LC_ALL=en_US.UTF-8
shasum -a 256 -c checksums.sha256
sh extrair.sh
Rscript --vanilla analise.R
shasum -a 256 -c derivados.sha256
```

Read `processed/modelos.csv` in the order `continente`, `comum`, `acesso` for each source. Use `positivos` over `n` for observed frequencies and `beta`, `li`, `ls` for the slope and 95% interval. The RAND checks use `alto` (top band only) and `sem_ajustes` (exclude every country listed in `ajustes.csv` for either map). See `docs/DATA_DICTIONARY.md` for definitions, `docs/COLLECTION_LOG.md` for the map protocol and `processed/resultados.md` for software versions. The paper reports rounded values.
