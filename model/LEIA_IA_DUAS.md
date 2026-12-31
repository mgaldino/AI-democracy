# AI Diffusion under the Threat of Economic Coercion

## Reproduce the paper

The regime labels are C (closed weights) and O (open weights). The curves CSV uses these codes in its first column. The reaction CSV spells out the starting regime and the two counterfactual rules. In the paper, $K$ is publication cost, $r$ is the discount rate and $f_r(q)$ is the adjustment for risk. The share under mandatory demands is $n_j^{\mathrm{all}}$. The two endpoint means $\mu_j^{\mathrm{all}}$ and $\mu_j^{\mathrm{none}}$ need not be ordered. The frequency $\pi_j^{\mathrm{req}}(n)$ supports a forecast, whereas $\pi_j(n;\mu)$ follows from Washington's incentives. The three superscripts P, S and D in Appendix A.4 denote the prior rule, closed schedule and discretion.

Internal names in the shared solvers are retained for compatibility. For example, the certificate uses the Python alias F for rational arithmetic, BF for the closed secure share and C for the effort cost coefficient $c$. The paper driver translates the historical solver labels when writing results.

The examples use a common buyer discount rate of 10% between purchases. Only buyers discount the second net flow. In Table 1 the secure shares are 0.27 and 0.21, the repetition premium is 0.17, the effort cost coefficient is 0.23 and the election shock has half-width 0.05. Appendices A.4 and A.5 use separate markets. The shared solver modules retain a zero-rate default for older callers. Use the paper driver below to reproduce the discounted examples.

From the extracted root run `sh model/reproduzir_ia_duas.sh`. The PDF goes to output/pdf/ia_diffusion.pdf. Use Python 3.10 or later with assertions enabled, R with rmarkdown and knitr, Pandoc and pdfLaTeX with TikZ, mathpazo, amsmath, amssymb and booktabs. The Python calculation uses only the standard library. The figures use base R. No network or new search is required.

1. The driver model/ia_duas_artigo.py calls the solvers in ia_permanente.py and ia_h_comum.py on the fixed illustrations only. It records the calculations for Tables 1, 3 and 5 and the additional sign example in quality_reports/2026-12-31_ia_duas_contas.md. These synthetic illustrations include all three open equilibria at mean valuations of 0.70 and 0.708. The cases came from earlier exploration. The solver assumes interior responses and a single forced root for the tabulated examples. It stops on unresolved root isolation. Separate exact rational calculations check the counterexample to the single-pair inference in A.5. Table 2 collects analytical tests proved in A.3.
2. Appendix A.4 proves all six comparisons in Proposition 3 analytically. It also shows how a lower publication cost can separate the prior rule from the closed schedule. The separate application in Appendix A.7 compares the prior rule with discretion only. For that application model/ia_reversao_certificado.py verifies five comparisons over the rectangle of mean valuations from 0.635 to 0.650 and relative costs from 0.12 to 0.23 by exact rational arithmetic. The two coefficient lists and bounds appear in quality_reports/2026-12-31_ia_reversao_certificado.md. The certificate makes no claim about the closed schedule in Figure 1.
3. model/figuras_ia_duas.R uses two generated CSVs to reproduce Figures 1 and 3. The inset in Figure 3 enlarges the left end of the same closed-policy curve. The dashed lines use different mean valuations. Interpolation locates markers for plotting only. The equilibrium counts and reported shares come from the root isolation in step 1. Figure 2 is the timeline drawn directly in the source. Numerical entries in the prose and tables are transcribed from the results at the displayed precision.
4. model/render_ia_diffusion.R renders ia_diffusion.Rmd. The proof extract in model/ia_conjuntos_provas.md corresponds to Appendix A.1 through A.6. Appendix A.7 documents how the numerical examples were checked.
5. Table 4 is a separate descriptive exercise. The default build uses the reported results. To reproduce the country counts and estimates from the archived maps, follow the steps below.

To check the files as distributed before rebuilding, run `shasum -a 256 -c MANIFEST.sha256`. PDF metadata can differ after regeneration.

## Reproduce Table 4 offline

From the extracted root, use a fresh copy with Poppler, xmllint and the R packages countrycode, haven, png, jsonlite and sandwich. The historical script in the data directory also calls figures from an earlier paper. Only the following steps apply to Table 4.

```sh
cd data/difusao_ia
export LC_ALL=en_US.UTF-8
shasum -a 256 -c checksums.sha256
sh extrair.sh
Rscript --vanilla analise.R
shasum -a 256 -c derivados.sha256
```

Read `processed/modelos.csv` in the order `continente`, `comum`, `acesso` for each source. Use `positivos` over `n` for observed frequencies and `beta`, `li`, `ls` for the slope and 95% interval. The RAND checks use `alto` (top band only) and `sem_ajustes` (exclude every country listed in `ajustes.csv` for either map). See `docs/DATA_DICTIONARY.md` for definitions, `docs/COLLECTION_LOG.md` for the map protocol and `processed/resultados.md` for software versions. The paper reports rounded values.
