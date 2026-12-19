# Full revalidation of the argument contract

The source changes affect the political argument, the scope of the results and their proofs. The classification is **full**. No previous section reading was reused.

| Identity | Rmd SHA-256 | PDF SHA-256 |
|---|---|---|
| [ia_diffusion:4e8b72c9f99a:round1](../4e8b72c9f99a/argument_contract.json) | `4e8b72c9f99af64d9f88ad0b9c28a5dcfe84496355f51c59ff82715d0b9fcba7` | `8965c9f0f848397eda052a36834ea2377cf9779f45c4037eeda5165b664e28f4` |
| [ia_diffusion:4b58fa9c845b:round1](argument_contract.json) | `4b58fa9c845bc397db8ab3b95d3c03b4ec4fa5d60ca2008b8d05816248416d70` | `60870740880eaffa6e1232ef65e20576d90420b3e1c5e33d5bd69c210bc3bd1f` |

The archived Rmd and PDF under `output/ia_diffusion_4e8b72c9f99a/` match the [earlier manifest](../4e8b72c9f99a/sha256.txt). The adjacent source archive has SHA-256 `2f435e00a9a56e701dd8348e89b05b0146803368727138d7e568fe3fea526f1a`. Current artifacts are `ia_diffusion.Rmd` and `output/pdf/ia_diffusion.pdf`. All 16 entries in [sha256.txt](sha256.txt) match, including current inputs and figure files. A fresh unified diff matches [revalidation.diff](revalidation.diff) after excluding its two file headers (body SHA-256 `a1f87bb0dfc491a168355aa9beb0f112a6aab90d07991d6e9a48fe7d513b5599`).

The two PDFs span 22 and 28 pages respectively. Extracted headings confirm the new financing proposition and Table 2. The earlier P3 is now P4. Earlier Tables 2–4 become Tables 3–5. Figure 1's caption distinguishes imposed release from actual retention. The Figure 3 PDF and its plotting source changed while both figure CSVs, the Figure 1 PDF and the country results CSV retained their hashes. No visual equivalence is presumed. This check concerns the meaning of the source, not visual quality or numerical replication.

## Fresh readings and dependencies

| Reader and record | Current lines | Cross-check and result |
|---|---|---|
| [gate_framing](section_reads/section_01_framing.md) | 1–91, 486–499 | S02, S03, S06 confirm the distinction between legitimacy of a one-pair inference and the stronger guarantee, and the bilateral illustration. |
| [gate_model](section_reads/section_02_model.md) | 92–169 | S05 confirms two-date payoffs, common h, public histories, off-path composition and forecast invariance. |
| [gate_results](section_reads/section_03_results.md) | 170–435 | S02, S05, S06 separate the three political rules, the new P3, Corollary 1 and the scope of inversion. |
| [gate_evidence](section_reads/section_04_evidence.md) | 436–485, 802–805 | S02 and S03 distinguish common-risk offers from coverage randomization, predetermined bases and evidence for guarantees. |
| [gate_proofs](section_reads/section_05_proofs.md) | 534–722 | S02 and S03 identify the new exceptions counterexample, P2's two-base implications, the common reference in P3 and additive worldwide comparison. |
| [gate_extensions](section_reads/section_06_extensions.md) | 723–801, 806–871 | S02, S03, S05 distinguish P4 endpoint conditions, local tests and the additional region around Figure 1. |

The macro reader `gate_macro` read the entire source including references at 500–533 and all six records. No reader conflict required a second interpretation. The [reconciliation log](argument_contract.md#reconciliation-log) records the questions, evidence and resolutions, including the limited scope of the proposed coverage design.

## Claim continuity

- C01, C02, C04, C05, C08 and C12 retain their meanings. C12 distinguishes the analytic two-country construction at 719 from Table 3 at 340–365 and 849.
- C07 adds the inference from observed payment at 290–292. C09 includes the additional proposed coverage design at 482–484.
- C13 retains the ratio qualification. C14 now includes the two-base implications at 634–641. C15 follows P4 with endpoint equality conditions at 391–396 and 735–739. C16 retains the common-rule result and the 80% to 83% illustration.
- New C17 records the strict financing theorem and two regions (306–316, 660–709, 853–871). C18 tracks funded expansion through exceptions (612–614). C19 consolidates Table 2 and conditional inference (262–292, 654–656). C20 separates the local and density tests formerly grouped with C16 (424–432, 751–776). No predecessor ID was deleted.

## Checks

**PASS** for coverage, source anchors, scope, explicit non-claims, preferred specification (causal specification inapplicable, descriptive models recorded), ambiguity resolution and source identity. Each ID has current source locators and scoped evidence. The six section records cover all substantive units. The gate uses the source as its authority and leaves scientific validity to independent review.

The skill validator returned VALID for `argument_contract.json` against `ia_diffusion.Rmd`. Its structural and hash checks complement the full semantic reading.
