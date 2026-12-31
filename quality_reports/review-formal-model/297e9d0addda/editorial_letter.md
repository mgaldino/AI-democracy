# Editorial Letter: Formal Model Review

**Manuscript**: "AI Diffusion under the Threat of Economic Coercion", `ia_diffusion.Rmd`, tag `ia-diffusion-v2.1`, 30-page PDF
**Date**: 31 December 2026
**Standards**: Thomson (1999), Board and Meyer-ter-Vehn (2018), Dixit (2015), Varian (1997/2016)

Three reviewers read this version in separate contexts. They had no access to earlier letters or to the project's notes. I then checked each of their findings against the manuscript. L is a line of the Rmd.

## Decision: R&R major

## Consolidated scores

| Dimension | Score | Rating |
|---|---|---|
| Model design | 6.5/10 | Adequate, with a strong core mechanism |
| Technical presentation | 6.5/10 | Adequate; correct proofs, weak organization |
| Exposition | 5.5/10 | Needs improvement |
| **Global** | **6.2/10** | **Major revision** (simple mean of the three, 6.17) |

I kept the reviewers' scores. No finding was refuted. The findings I reduced to partial change emphasis and would not move a score by half a point.

## Editorial synthesis

The paper has one very good idea. A cheaper Chinese fallback shrinks what a partner would concede to keep American service. The smaller concession may no longer justify the sales it puts at risk, so Washington stops asking and American service becomes safer. A rival can therefore pay for something that brings customers to American suppliers. The idea is political, surprising and short enough to explain in a paragraph.

The mathematics holds. The technical reviewer followed A.1 to A.5 line by line and found no error. The five readers who prepared the argument contract, each responsible for part of the paper, found none either. The items not recomputed are listed at the end of this letter.

The main weakness is that the reader has to assemble the idea. The decisive step, that at a given share release raises the valuation at which Washington finds a demand worthwhile, appears in the appendix (L609, L622) and is never stated in the body. The abstract skips it, and its sentence then reads as the opposite of L31. The figure that opens the paper illustrates a different rule from the one in the abstract. The payoffs of Beijing and the partner are given only in words.

The three dimensions point the same way. The design reviewer wants a smaller model, the technical reviewer wants the central result numbered, and the exposition reviewer wants it drawn. All three requests serve the same page of the paper.

## Hierarchy applied: Design > Technical presentation > Exposition

Design is good enough to justify investing in the other two. No reviewer asks for another model, and none of the major findings threatens a proposition. Two design points deserve attention before any polishing. The first is the missing commitment benchmark (D-01), because it says what the result means: Washington welcomes release as a second best, since a binding promise of ordinary service would serve it better. The second is where the headline is shown (D-08). Beyond these, the bottleneck is exposition.

## Priorities for revision

1. **State the mechanism in the body, then draw it** (X-01, X-02, T-01, T-10). Add a lemma for a fixed share: release lowers the concession, raises the threshold for a demand, and so weakly lowers the frequency of demands. Number the result that no common rule can guarantee a gain. Show both in one diagram, as a shift of the threshold curve against a movement along it. Repair the abstract sentence at L22.
2. **Let Figure 1 carry the headline** (D-08, X-03, X-04). An exact calculation shows that in Table 1's economy the closed schedule demands alignment at every share an open equilibrium can have, for every μ in [0.635, 0.650]. It therefore reproduces the prior rule: an 11.33% share, alignment of 0.1412 and a net loss of 0.0627 for Beijing. All six comparisons of Proposition 3 hold there. The sentence at L921 can be replaced by a stronger one after the proof is written out. State the limit too: the schedule does not vary over these shares, so this economy does not show a rule that reacts to sales. The market in A.4 does, and should stay for that purpose.
3. **Say what a promise would be worth, and what Beijing's payoff leaves out** (D-01, D-04). In a complete-deterrence pair, release gives Washington (m₁+m₂)B_O and a binding promise with closed weights would give (m₁+m₂)B_C. One remark after L291 is enough, with a sentence on why the promise is unavailable. The body should also state that American profits do not enter Beijing's payoff, since the title question is puzzling only to a reader who assumes they do.
4. **Stop once the point is made** (D-06, X-07, X-06, T-02). The regression in Table 4 is disconnected from the model by the paper's own account (L430). Proposition 4(b)-(c) is a method for locating shares.
5. **Present the model in standard form with one name for each object** (X-08, T-08, X-11, T-04, T-06, T-07). List the five players, display the payoffs and define all rules at L166. Give each proof one block with an end mark.

## Adjudication of the findings

- Contract: `ia_diffusion:297e9d0addda:round1`, artifact SHA-256 `297e9d0adddaa3754c7c8868661ab595195317b9ec57aedc2fbf08e82a65c242`
- Confirmed: @@CONFIRMED@@
- Partial: @@PARTIAL@@
- Refuted: none
- Unresolved: none
- Touch a decision already recorded by the author: @@HELD@@

The confirmed part of each partial finding:

| ID | What holds | What does not |
|---|---|---|
| D-02 | The headline does not use exceptions, the electoral shock or discounting | Exceptions carry two other results, and the author decided to keep them |
| D-03 | "I identify conditions" (L22) promises more than an existence result | The paper gives exact payment and preference conditions and one explicit region |
| D-05 | The section title promises an inference from observed sales | The proposition has content and the text states its limits |
| D-07 | No documented case supports the premise, and R≤0 is not discussed | The paper presents the situation as a supposition |
| D-14 | The eight common units enter no later expression | The developer, R and φ are used again |
| X-06 | 4(b)-(c) are tools and can leave the body | 4(a) and the special case at L397 are substantive |
| X-13 | Table 1 is indexed by μ before μ is defined | Its rows at 0.631 and 0.64 carry different messages |
| X-15 | The arms-transfer sentences at L43 support no claim | The other two literature paragraphs are tied to the model |
| T-03 | A suppressed argument separates two kinds of comparison | Propositions 1 and 2 print what matters |
| T-09 | The ratio restriction has no political motivation | Its elasticity reading is already in the text |
| T-20 | Table 2 mixes two kinds of outcome | The note says which is which |

Three findings came from the readers of the contract. The abstract and introduction omit the qualifier "with US prices and margins fixed" that the conclusion carries (E-01). The search behind the examples is disclosed only for those in Table 5 (E-02). "Suppliers gain" means customers at L22 and profit at L86 (E-03).

## Choices reserved for the author

| Choice | Gain | Cost | What becomes harder later | My recommendation |
|---|---|---|---|---|
| Move Table 4 to an online appendix | The body stays on one model, and referees discuss the mechanism | The paper loses its only data | Little: the table can return if a referee asks for evidence | Move it and keep the paragraph at L432 on what to measure |
| Move Proposition 4(b)-(c) to the appendix | About a page and a half for the lemma, the diagram and fuller explanations | Figure 3 loses its derivation in the body | Little | Move it and keep 4(a) as a remark |
| Add a closed-form special case before Proposition 3 | The reader sees when the reversal happens, in terms of primitives | It holds only without exceptions, without discounting and with Washington's valuation known in advance, and it needs a proof check | The paper would have two versions of the headline to keep consistent | Do it after priorities 1 to 3. Until then, let the abstract claim possibility |
| Give Beijing a distaste for American profits | A bound on how hostile the rivalry can be before Beijing stops paying | One more parameter, and every payment condition changes | The payoff would have to be carried through Corollary 1 and A.5 | State the assumption in the body and report the bound in one sentence for Table 1 |

Three suggestions run against decisions the author has already taken: removing exceptions from the baseline (D-02), leading with Beijing's financing at the expense of the general mechanism (X-09, MD5 of the design report) and renaming symbols (X-12, T-03, T-05). I do not reopen them. One sentence on which results use exceptions, one on how the two questions are ordered and a notation table meet the diagnosis behind each.

## Strategic recommendation to the author

Revise. The return on effort is high, because priorities 1 to 3 need one lemma that is already proved in the appendix, one exact calculation that is already done and one line of algebra. A political science audience is the natural one. The present draft asks that audience for more patience than the idea requires, and I would not submit before the mechanism can be read off a single page of the body.

## What was not verified

- Table 4 and the data behind it were not recomputed.
- The locations of the stationary points at L904 and the polynomial test at L909 were checked only on a grid or at a few points.
- The closed-form special case in the design report was rederived by hand and tested on random markets. It has no written proof.
- No reviewer searched for documented cases of Chinese financing or American conditionality (D-07).

Records: `review-formal-model/297e9d0addda/adjudication.md` (evidence for each finding), `editor_checks/check_editor_results.md` (calculations) and `argument_contracts/ia_diffusion/297e9d0addda/argument_contract.md`, all under `quality_reports/`.

---
