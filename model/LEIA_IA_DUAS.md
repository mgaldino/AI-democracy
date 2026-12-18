# AI Diffusion under the Threat of Economic Coercion

## Reproduce the paper

From the extracted root run `sh model/reproduzir_ia_duas.sh`. The PDF goes to output/pdf/ia_diffusion.pdf. Use Python 3.10 or later with assertions enabled, R with rmarkdown and knitr, Pandoc and pdfLaTeX with TikZ, mathpazo, amsmath, amssymb and booktabs. The Python calculation uses only the standard library. The figures use base R. No network or new search is required.

1. The driver model/ia_duas_artigo.py calls the solvers in ia_permanente.py and ia_h_comum.py on the fixed illustrations only. It records the calculations for Tables 1, 2 and 4 and the additional sign example in quality_reports/2026-12-18_ia_duas_contas.md. The cases were originally found by exploration. They are synthetic examples, not estimates. The solver assumes interior responses and a single forced root for these cases. It stops on unresolved root isolation. The general results do not depend on the graphical grid.
2. model/figuras_ia_duas.R uses two generated CSVs to reproduce Figures 1 and 3. Figure 2 is the timeline drawn directly in the source. Numerical entries in the prose and tables are transcribed from the results at the displayed precision.
3. model/render_ia_diffusion.R renders ia_diffusion.Rmd. The analytical review used model/ia_duas_proposicoes.md and then model/ia_duas_necessidade.md. The latter adds the all-pairs result for uniform exception costs and a unit second margin. The paper combines the two results in English. For final numbering and scope see the manuscript.
4. Table 3 is a separate descriptive exercise. Inputs, coding, outputs and instructions are in data/difusao_ia/README.md. The default build preserves that report and does not collect data or reestimate the regressions.

To check the files as distributed before rebuilding, run `shasum -a 256 -c MANIFEST.sha256`. PDF metadata can differ after regeneration.
