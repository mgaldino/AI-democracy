# The Prosperity Trap

**AI Automation and the Crossed Fragility of Democracies and Autocracies**

Manoel Galdino (University of São Paulo) and Umberto Mignozzetti (University of California, San Diego)

> **Please do not cite this draft.** The current draft was written by AI solely to help the authors organize their thinking.

[AI-written draft](paper.Rmd) · [Numerical example](https://github.com/mgaldino/AI-democracy/blob/main/paper.Rmd#L224-L247) · [Main result](https://github.com/mgaldino/AI-democracy/blob/main/paper.Rmd#L314-L337)

Suppose AI raises your income today but may cost you your job tomorrow. Would you vote for higher taxes today to insure yourself against that possibility?

In our model, when AI initially raises most workers’ incomes, a majority opposes the taxes needed to fund social insurance. By the time job losses generate support for compensation, the legislature can pass a law, but the benefits arrive too late. We call this the **prosperity trap**.

## Why the timing of job losses matters

We compare two paths of automation in a two-period model. We assume that democratic governments learn about job losses through protest, but legislation takes time to implement. In autocracies, the ruling elite relies on a noisy assessment of the economy. Once the elite authorizes compensation, the government can act by decree.

**Table 1. How the two regimes respond under the conditions of Proposition 3.**

| Path of automation | Democracy | Autocracy |
|---|---|---|
| Job losses start early and accumulate | Protest prompts legislation while there is still time to compensate workers. | The elite misses the warning signs as the number of displaced workers grows. |
| Incomes rise before a sudden wave of job losses | Early gains undermine support for insurance. When workers demand compensation, it comes too late. | The shock is large enough for the elite to recognize it and authorize immediate compensation. |

For a range of parameter values, democracy survives the first path and falls under the second. Autocracy exhibits the opposite pattern. We call this reversal **crossed fragility**.

One policy implication follows. If a democracy sets up insurance in advance and benefits start automatically when job losses reach a specified level, workers need not wait for a new law.

## Files and PDF build

[paper.Rmd](paper.Rmd) is the current AI-written draft. [paper_original.pdf](paper_original.pdf) and the [slides](presentation.pdf) describe earlier versions. The [Lean files](formal_proofs/) also correspond to an earlier formulation.

To build the current PDF, install R with the `rmarkdown` package, Pandoc and a LaTeX distribution. From the repository root, run

```sh
Rscript --vanilla -e 'rmarkdown::render("paper.Rmd")'
```

This produces `paper.pdf` using the [bibliography](references.bib) and the plots in [figures/](figures/).
