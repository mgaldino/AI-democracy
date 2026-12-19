# AI Diffusion under the Threat of Economic Coercion

## Reproduce the paper

From the extracted root run `sh model/reproduzir_ia_duas.sh`. The PDF goes to output/pdf/ia_diffusion.pdf. Use Python 3.10 or later with assertions enabled, R with rmarkdown and knitr, Pandoc and pdfLaTeX with TikZ, mathpazo, amsmath, amssymb and booktabs. The Python calculation uses only the standard library. The figures use base R. No network or new search is required.

1. The driver model/ia_duas_artigo.py calls the solvers in ia_permanente.py and ia_h_comum.py on the fixed illustrations only. It records the calculations for Tables 1, 2 and 4 and the additional sign example in quality_reports/2026-12-18_ia_duas_contas.md. These synthetic illustrations include all three open equilibria at a mean valuation of 0.70. The cases came from earlier exploration. The solver assumes interior responses and a single forced root for the tabulated examples. It stops on unresolved root isolation. Separate exact rational calculations check the counterexample in A.5. The general results do not depend on the graphical grid.
2. model/figuras_ia_duas.R uses two generated CSVs to reproduce Figures 1 and 3. Figure 2 is the timeline drawn directly in the source. Numerical entries in the prose and tables are transcribed from the results at the displayed precision.
3. model/render_ia_diffusion.R renders ia_diffusion.Rmd. The reviewed proofs in model/ia_conjuntos_provas.md correspond to Appendix A.1 through A.6. Appendix A.7 documents how the numerical examples were checked.
4. Table 3 is a separate descriptive exercise. Inputs, coding, outputs and instructions are in data/difusao_ia/README.md. The default build preserves that report and does not collect data or reestimate the regressions.

To check the files as distributed before rebuilding, run `shasum -a 256 -c MANIFEST.sha256`. PDF metadata can differ after regeneration.
