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
- Confirmed: D-01, D-04, D-06, D-08, D-09, D-10, D-11, D-12, D-13, X-01, X-02, X-03, X-04, X-05, X-07, X-08, X-09, X-10, X-11, X-12, X-14, X-16, X-17, X-18, T-01, T-02, T-04, T-05, T-06, T-07, T-08, T-10, T-11, T-12, T-13, T-14, T-15, T-16, T-17, T-18, T-19, T-21, E-01, E-02, E-03
- Partial: D-02, D-03, D-05, D-07, D-14, X-06, X-13, X-15, T-03, T-09, T-20
- Refuted: none
- Unresolved: none
- Touch a decision already recorded by the author: D-02, D-05, X-06, X-09, X-12, T-03, T-05, T-21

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

## Full report: Model Design

# Model Design Report (Dixit / Varian / Board)

- Manuscript: "AI Diffusion under the Threat of Economic Coercion"
- Source: `ia_diffusion.Rmd`, SHA-256 `297e9d0adddaa3754c7c8868661ab595195317b9ec57aedc2fbf08e82a65c242`
- Contract: `ia_diffusion:297e9d0addda:round1`
- Dimension: conceptual design only. Proof technique and exposition are touched only where they bear on design.
- L = line of the Rmd, p. = page of the PDF. My own calculations are labelled as such and can be reproduced with the script at the end.

## Score: 6.5/10

The core mechanism is good and genuinely political. A better outside option can lower a coercer's take so far that it stops coercing, which makes its own exports safer. The game itself is stated in about two and a half pages. Three things hold the score down. The baseline carries machinery that the headline result does not use. The headline is an existence claim although a characterization in primitives is within reach. The model leaves out the benchmark that explains its most striking finding, namely that Washington would do better still by tying its own hands.

## The model in one sentence

Firms choose a supplier before knowing whether Washington will put renewal at risk to extract alignment from their government. A cheaper Chinese fallback lowers what that government would concede, and this can make the demand not worth the sales it endangers. Beijing may therefore pay for the fallback, American service becomes safer, and American suppliers can gain customers.

## Type of contribution (Board & Meyer-ter-Vehn)

Primary: a political force isolated in a new application. Partial insurance of the target can switch coercion off, and the coercer's own exporters collect part of the benefit.

Secondary: a decomposition of a sales gain into a move between equilibria under a fixed rule and a change of decision at a fixed customer base (Proposition 2, Appendix A.3). This is a useful conceptual distinction with little observable content so far (D-05).

The technical contribution (Proposition 4's inversion, the root-counting in A.7) is competent and instrumental. The empirical contribution is negligible by the paper's own account (D-06).

## Assessment by dimension

### MD1. Quality of the question [Adequate, close to Excellent]

"Why would a rival pay to make a leading power's exports more reliable?" is a real puzzle, stated in one line and intelligible to a non-specialist. The Brazilian insurer (L25-27, p. 1) passes Varian's interest test. The paper also says why one should care: technological leadership need not convert into influence (L452, p. 14).

Two weaknesses.

*The premise is undocumented.* The introduction contains no instance of Beijing paying for, or even encouraging, a release, and no instance of Washington conditioning AI access on alignment. The one release discussed is DeepSeek R1 (L403, p. 13), and nothing is said about who bore its cost. The model assumes $R>0$ (L127, p. 4), so a developer must be paid to publish. If developers publish for commercial reasons ($R\le0$), release happens without Beijing and the title question disappears. A reader needs a reason to believe the $R>0$ case is the relevant one (D-07).

*The puzzle is easier inside the model than in the question.* A rival paying to help American exporters is puzzling because rivals dislike each other's commercial success. Beijing's payoff contains $v$ times alignment and the publication cost, and nothing else (L127, L200). American sales enter it nowhere. The sensitivity check at L270 (p. 8) adds Chinese hosting profits, which is a different object. So the model answers "Beijing cares about alignment and is indifferent to American sales". That may be right, but it should be a result with a bound (D-04).

### MD2. Simplicity and KISS [Needs simplification]

What is done well. The effect of release is a single parameter shift, $B_{\mathrm C}\to B_{\mathrm O}$. The text says candidly that "an equally cheap, independent hosted offer would have the same effect" (L90, p. 3). The learning return $h$ passes the Schelling-Spence test, and the paper runs it: with $h=0$ or transferable experience the share is $B_j$ whatever the risk (L135, L513). Free switching is a stark and clarifying assumption.

What fails the test. I removed components one at a time and asked whether Proposition 3 survives.

| Component | Needed for the headline (Prop. 3)? | Evidence |
|---|---|---|
| Learning return $h$ | Yes | L135: without it risk is irrelevant to the first purchase |
| Exceptions ($Z$, $p$, $D$) | No | The paper's own construction sets $Z=2$ almost surely, so exceptions never occur (L661-669, p. 21) |
| Electoral shock $\varepsilon$ | No | With $\beta\equiv0.27$ in the A.4 economy all six comparisons still hold (my calculation) |
| Buyer discount rate $r$ | No | With $r=0$ in the A.4 economy they still hold (my calculation). The rate then needs its own existence paragraph (L724) |
| Developer and $\tau$ | No | Collapses to one number, $K=(1+\phi)R$ (L200) |

The exception stage is the costly one. It creates the need for the ratio restriction in Proposition 1. That restriction then generates the caveats in the text (L172, L179, L181, L210, L220, L305, L307) and the counterexample in A.2 (L583-585). With $p\equiv1$ the ratio $(1-p)/n$ is identically zero, so Proposition 1 holds with no side condition at all.

The election is a subtler case. The opening frames the buyer's risk as electoral (L25). Yet in every worked comparison where the paper reports a gain in American customers, each regime's decision is the same after every electoral outcome (Figure 1, Table 3 market B, the A.4 market, the 80/83 example, the A.2 example). The buyer's risk there comes from certification failure. The shock serves existence and the language of frequencies, which is a legitimate technical role that the text should name.

"One paper, one model" holds for the game and fails for the apparatus around it: four propositions, a corollary, three demand rules, a guaranteed/possible calculus, six separately parameterized numerical economies, a cross-country regression and a field-experiment design.

### MD3. Isolation of the mechanism [Adequate]

The mechanism is identifiable and the paper isolates it at a common share: $\mathcal L_{\mathrm C}-\mathcal L_{\mathrm O}=nd$, hence lower $a$, hence higher $T$ (L141, L605-609). The fixed-risk benchmark in the introduction (14.03% against 21%, L51-61) separates the competitive loss from the reliability gain very effectively.

Two gaps.

*The commitment problem is never named.* Washington moves after the first purchase, so it cannot promise restraint. That is why release can help it. In any complete-deterrence pair, release yields Washington $(m_1+m_2)B_{\mathrm O}$. Binding itself to ordinary service with closed weights would yield $(m_1+m_2)B_{\mathrm C}$, which is larger by exactly $(m_1+m_2)d$. So whenever Washington welcomes release in such a pair, it would have preferred to tie its own hands. The paper gestures at this ("without any American promise of restraint", L45, p. 2) and cites Ikenberry (1998) and Farrell and Gallini (1988). It neither states the benchmark nor says why Washington cannot commit. This is the deepest insight in the model (D-01).

*The counterfactual behind the headline lacks a referent.* The "closed schedule" conditions Washington's demand on the election and on sales and ignores the Chinese fallback. The text says such rules "need not be optimal after release" (L276). No institution is offered that would behave this way, so the reader cannot tell whether the reversal compares two possible worlds or decomposes one (D-09).

### MD4. Richness of insights [Adequate, with unexploited potential]

Good insights already present:

- Expansion and supplier profit can move in opposite directions (Table 1, $\mu=0.631$).
- The same firms and the same shares can come with opposite Washington preferences ($\mu=0.64$ against $0.68$).
- Greater exposure can coexist with less influence (L336, p. 10).
- One release can have opposite national effects (Corollary 1).

Insights the model contains and the paper leaves out or buries:

- *Release as a substitute for commitment*, just described.
- *Who protects the partner?* The partner's welfare is never reported. I computed it for the paper's economies. The partner gains in all five rows of Table 1 and in the A.4 market. In the "induced demand" economy (L919, p. 30) it loses about 0.115: a cheaper fallback provokes a demand and leaves the country it was meant to insure worse off. That paradox currently occupies a few lines on the last page.
- *When do sales restrain Washington?* The central distinction depends on whether more sales discourage demands. The 80/83 example has one sign and the A.4 market the other (L283). Without exceptions the sign has a one-line condition (D-10).
- *Transfer to other settings.* The model is about any fallback that lowers $B$: payment systems, pipelines, telecom equipment, chips. The paper never says so.

### MD5. Type of contribution

See above. The paper should choose. As written it presents the inference question ("What do American sales reveal?") and the financing question ("When does Beijing pay?") as equals. The second is the puzzle and the stronger result. The first is mostly a caution about multiplicity.

### MD6. Construction process [Adequate]

Signs of maturity: a worked example comes before the model, fixed-risk and fixed-rule benchmarks are used, limits are stated plainly (L373, L430, L876), and the exploratory search behind the examples is disclosed (L876, p. 29). Sensitivity to American margins and to Chinese hosting profits is addressed.

Signs that a simplification round is missing. The model went from an example to a general version, and the general version was never cut back to what the results use. Each result has its own economy. The flagship economy is explicitly disclaimed for the paper's headline comparison (L56, L921), although the comparison in fact holds there (D-08).

## Overall verdict on design

There is a publishable idea here and the game is close to the right size. I would not recommend a different model. I would recommend a smaller one, with the freed space used for the commitment benchmark, the partner's welfare and a closed-form version of the headline.

To show that this is feasible, here is a candidate statement. Set $r=0$, no exceptions ($p\equiv1$, $D=m_2n$) and $\beta=\mu$ known. Write $\ell_j(n)=B_j+h-n/2$, so that
$$
a_j=\frac{n\ell_j}{c},\qquad T_j=m_2\left[\frac{c}{\ell_j}-n\right],\qquad T_{\mathrm O}-T_{\mathrm C}=\frac{m_2\,c\,d}{\ell_{\mathrm C}(\ell_{\mathrm C}-d)}>0 .
$$
Assume $B_{\mathrm C}(B_{\mathrm C}/2+h)<c<2(B_{\mathrm O}/2+h)^2$. The first inequality gives $a_j<1$ and the second makes both thresholds decrease in $n$. Let $\underline n_{\mathrm C}=B_{\mathrm C}-h$. Then the whole of Proposition 3 follows from
$$
\begin{aligned}
&T_{\mathrm C}(\max\{n_{\mathrm O}^{\mathrm{all}},\underline n_{\mathrm C}\})<\mu\le T_{\mathrm O}(B_{\mathrm O}), &&\text{demands made under C and the closed schedule, dropped under discretion}\\
&B_{\mathrm O}>n_{\mathrm C}^{\mathrm{all}}, &&\text{American share rises}\\
&\alpha_{\mathrm C}-\alpha_{\mathrm O}<K/v<\alpha_{\mathrm C}, &&\text{Beijing's decision reverses}\\
&(m_1+m_2)(B_{\mathrm O}-n_{\mathrm C}^{\mathrm{all}})>\alpha_{\mathrm C}[\mu-T_{\mathrm C}(n_{\mathrm C}^{\mathrm{all}})], &&\text{Washington gains.}
\end{aligned}
$$

*Sketch.* Below $n_{\mathrm C}^{\mathrm{all}}$ the residual under mandatory demands is positive and discretion only lowers risk, so there is no closed root there. At and above it $T_{\mathrm C}(n)\le T_{\mathrm C}(n_{\mathrm C}^{\mathrm{all}})<\mu$, so the demand is made and $n_{\mathrm C}^{\mathrm{all}}$ is the only root. (Here $n_{\mathrm O}^{\mathrm{all}}<n_{\mathrm C}^{\mathrm{all}}$ and $T_{\mathrm C}$ is decreasing, so the first condition covers $n_{\mathrm C}^{\mathrm{all}}$ too.) With open weights $T_{\mathrm O}(n)\ge T_{\mathrm O}(B_{\mathrm O})\ge\mu$ for every $n\le B_{\mathrm O}$, so no demand is made and $B_{\mathrm O}$ is the only root. Under the closed schedule the same argument at $n_{\mathrm O}^{\mathrm{all}}$ gives $n_{\mathrm O}^{\mathrm{all}}$ as the only root, so the prior rule and the closed schedule coincide. The remaining lines are the paper's own payoff comparisons. The author should check this independently before using it.

The A.4 parameters with $r=0$ and $\beta\equiv0.27$ satisfy every line: $T_{\mathrm C}=0.2670<0.27\le0.2871$, $0.52>0.4965$, $0.0669<0.40<0.6640$, and Washington gains $0.0345$.

This turns "there exists an open set" into conditions a reader can interpret, and it needs no compactness argument.

## Constructive suggestions (numbered)

1. **State the commitment benchmark as a result.** Add Washington's payoff from binding itself to ordinary service before the first purchase, with closed weights. Show that in a complete-deterrence pair the gain from release equals the gain from self-restraint minus $(m_1+m_2)d$. Then say why Washington cannot commit (turnover in office is the natural answer, and it would give the election a real job). This links the paper to the literature it already cites on strategic restraint and second-sourcing.
2. **Cut the baseline to what the headline uses.** Baseline without exceptions and with $r=0$. Keep the electoral shock only as the device that yields existence and frequencies, and say so. Move exceptions to one extension that reports what they add: gains with no fall in demands (A.2) and a uniquely induced demand (A.7).
3. **Replace or precede Proposition 3 with a characterization** along the lines above. Keep the open-set argument as a robustness remark.
4. **Give Beijing a distaste for American sales.** Add $-w\Pi_j$ and report the largest $w$ at which Beijing still pays.
5. **Use one economy throughout the main text.** Table 1's economy at $\mu=0.64$ delivers every comparison in Proposition 3, including the closed schedule.
6. **Demote Proposition 2** to a lemma or remark on multiplicity, and retitle the section so that it does not promise an inference from observed sales.
7. **Report the partner's payoff** and bring the induced-demand case into the main text as the paradoxical counterpart of the headline.
8. **Cut Table 4 and the regression.** Keep half a page on what would have to be measured.
9. **Document the premise** with one case of Washington conditioning technology access on alignment and one of Chinese official support for open release, or present both openly as scenarios.
10. **Add a paragraph on transfer** to other fallbacks, listing what must hold: relationship-specific experience, a coercer that moves after adoption, and a third party that values the averted concession.

## Findings

| ID | Severity | Location | Criticism | Evidence | Proposed fix |
|---|---|---|---|---|---|
| D-01 | major | L45, L202-206, L287-291; pp. 2, 7, 9 | The commitment problem that makes release valuable to Washington is never stated, and no commitment benchmark is given. | In a complete-deterrence pair $U_{\mathrm O}=(m_1+m_2)B_{\mathrm O}$. Binding itself to ordinary service with closed weights gives $(m_1+m_2)B_{\mathrm C}$, larger by $(m_1+m_2)d$. Figure 1's economy: 0.4146 with closed weights, 0.4200 with release, 0.5400 with commitment, so release recovers about 4% of the commitment gain. A.4 market: 1.0133, 1.0400, 1.1000 (about 31%). | Add the benchmark as a short result and state why Washington cannot commit. |
| D-02 | major | L123-127, L143-156, L172-181; pp. 4-6 | The baseline contains components the headline does not need, and the exception stage generates most of the paper's side conditions. | Exceptions never occur in the proof of Proposition 3 ($Z=2$, L661-669). With $p\equiv1$, $(1-p)/n=0$ and Proposition 1 needs no restriction. The failure of Proposition 2's converse also survives without them: with $r=0$, no exceptions, $(B_{\mathrm C},B_{\mathrm O},h,c)=(0.90,0.895,0.30,2.4)$ and $\beta\sim U[2.215,2.235]$, the pair $(0.7208,0.895)$ is an expansion in which all demand at the first base and none at the second under both policies. The A.4 reversal survives $\beta\equiv0.27$ and, separately, $r=0$. | Baseline with $p\equiv1$ and $r=0$. Exceptions as one extension, credited with what they do add: gains with no fall in demands (A.2) and a unique equilibrium with an induced demand (A.7). The latter is impossible when $p\equiv1$ and $a_j<1$, since $T_j(B_j)=m_2[c/(B_j/2+h)-B_j]$ falls in $B_j$, so no demand at $B_{\mathrm C}$ implies $B_{\mathrm O}$ is an open equilibrium. |
| D-03 | major | L22, L276-281, L710-724; pp. 1, 9, 22-23 | The abstract says "I identify conditions" for the reversal. The paper gives a restatement in endogenous alignment levels and an existence result on an unspecified open set. | L278 is written in $A_{\mathrm C},A^{\mathrm P},A^{\mathrm S},A^{\mathrm D}$, all equilibrium objects. Proposition 3 asserts "a nonempty relatively open set". The one interpretable bound, the cost interval of width $v\min\{\alpha_{\mathrm C},\alpha_{\mathrm O}\}$, is inside a proof (L684). | State sufficient conditions in primitives (see the verdict section) or change the abstract to an existence claim. |
| D-04 | major | L127, L200, L270; pp. 4, 7-8 | Beijing's payoff omits any distaste for American commercial success, the feature that makes the title question a puzzle. | Baseline payoff is $-vA_j$ minus cost. $\Delta H$ (L270) covers Chinese hosts' profits only. With an added term $-w\Pi_j$ Beijing still pays iff $vR_A-K>w\,\Delta\Pi$. From the paper's own figures: $w<0.0220/0.1416\approx0.155$ at $\mu=0.64$ and $w<0.0054/0.0975\approx0.056$ at $\mu=0.631$. In the A.4 market, $w<0.08/0.2067\approx0.387$. | Add $w$ and report the tolerated range. The answer becomes a bound on how zero-sum the rivalry can be. |
| D-05 | major | L164, L212-234, L440; pp. 6-8, 14 | Proposition 2 is presented as telling what sales reveal, but its antecedent is not observable and its conclusion follows by eliminating the only other channel. | At a common share $S_{\mathrm O}-S_{\mathrm C}=h[f_r(q_{\mathrm C})-f_r(q_{\mathrm O})]-d$ and $Q_{\mathrm O}\ge Q_{\mathrm C}$ by construction, so a higher residual can only come from $\pi_{\mathrm O}<\pi_{\mathrm C}$ (L605-609). "Guaranteed" quantifies over all pairs, and the text concedes that establishing it "requires bounds on both equilibrium sets" (L440). The paper correctly says a single gain is uninformative on this point (L210, L220). | Present it as a lemma about multiplicity. Retitle the section. Give the space to the financing result. |
| D-06 | major | L399-430, Table 4; p. 13 | The regression does not bear on the model and dilutes a one-model paper. | By the paper's own account distance "measures neither beliefs nor $\mu$", "existing restrictions alone could explain the pattern", and even a direct measure of $\mu$ "could mask opposite effects" (L430). The outcome is Chinese web traffic, while the model speaks of initial American share, demands and concessions. No predicted slope is stated. | Cut the table. Keep the measurement paragraph (L432) and the distinction between private and public effects (L434-438), shortened. |
| D-07 | major | L25-47, L127, L403; pp. 1-2, 4, 13 | The empirical premise of the question is not documented. | No case is given of Beijing paying for or promoting a release, or of Washington conditioning AI access on alignment. The model needs $R>0$. If $R\le0$ developers publish unpaid and the title question lapses. The only release mentioned, DeepSeek R1, comes with no statement about who financed it. | One documented case for each side, or an explicit statement that both are scenarios. Discuss $R\le0$ in a sentence. |
| D-08 | major | L56, L272, L661-703, L921; pp. 3, 9, 21-22, 30 | The flagship economy is disclaimed for the headline comparison, and a second economy is introduced to carry it, although the first already does. | In Table 1's economy at $\mu=0.64$, the closed schedule demands alignment for sure wherever $T_{\mathrm C}(\max\{n,\underline n_{\mathrm C}\})\le0.59$. On $[\underline n_{\mathrm C},n_{\mathrm C}]=[0.1155,0.2003]$ the maximum of $T_{\mathrm C}$ is 0.5813, so $\pi=1$ at every open share up to $n_{\mathrm C}$. Above $n_{\mathrm C}$ there is no open root (L581). The unique schedule share is therefore 11.33%, alignment is 0.1412 and Beijing's net gain is $-0.0627$, as under the prior rule. All six comparisons in Proposition 3 hold. | Report this, use one economy in the main text, and move the A.4 market to the appendix. |
| D-09 | minor | L166-170, L274-279; pp. 6, 9 | The closed schedule has no institutional interpretation, so the meaning of "if Washington responds to sales as before" is unclear. | The rule reacts to sales and elections, ignores the fallback, and "need not be optimal after release" (L276). | Tie it to an institution (for instance a statute or agency rule keyed to American commercial exposure), or call it a decomposition. |
| D-10 | minor | L181, L283, L448; pp. 6, 9, 14 | Whether higher sales discourage demands under a fixed rule is central to the argument and is shown only by examples with opposite signs. | 80/83 example: demands fall with sales. A.4 market: they "can rise but never" fall (L283). With $p\equiv1$, $T_j'(n)=m_2[c/(2\ell_j^2)-1]$, so sales discourage demands iff $c>2\ell_j(n)^2$. | Add this as a one-line lemma: sales restrain Washington when alignment is costly for the partner relative to its per-customer exposure. |
| D-11 | minor | L123, L202, L919; pp. 4, 7, 30 | The target of coercion has a payoff function and its welfare is never reported. | My calculation (firms' undiscounted surplus on both dates minus alignment cost): the partner gains 0.144 at $\mu=0.64$ and loses 0.115 in the induced-demand economy, where release would trigger the demand. | Add a partner column to Table 1 and bring the induced-demand case into the main text. |
| D-12 | minor | L131-141; p. 5 | The partner government is passive before the first purchase, although each adoption raises national exposure in a way the firm ignores. | $\mathcal L_j$ is increasing in $n$ and firms take $n$ as given (L129). Procurement rules or taxes on American service are the obvious domestic alternative to a Chinese release. | One paragraph justifying the omission, or a remark comparing the two instruments. |
| D-13 | minor | L90, L444-452; pp. 3, 14 | The generality of the mechanism is conceded in one sentence and never used. | "An equally cheap, independent hosted offer would have the same effect" (L90). Open weights matter only as a fall in $B$ and, in Corollary 1, as a cost paid once. | Add a paragraph on other settings and on what is specific to weights: non-excludability across countries and irreversibility. |
| D-14 | minor | L92, L127, L200; pp. 3-4, 7 | Two microfoundations add objects that vanish immediately. | Eight common units and a fraction of a ninth serve only to define $g=B_j-x$. The developer, $\tau$, $R$ and $\phi$ serve only to define $K$. | State $g=B_j-x$ with a one-line motivation, and a publication cost $K$ with the financing detail in a footnote. |

No finding is rated critical. I found no error in a proposition that would undermine the design. I did not audit the proofs line by line, which is outside this dimension.

## Relation to the argument contract

I agree with the contract's reading and use its terminology. Three clarifications.

- D-03 concerns the word "conditions" in the abstract. The contract classifies C06 as existence, which is also my reading of Proposition 3.
- D-08 adds to the contract's non-claim that Figure 1 does not test the closed schedule. The manuscript indeed does not test it. My calculation shows that the test, if run, is passed.
- D-05 accepts every limit the paper states about Proposition 2. The criticism concerns its prominence and the section title.

## Verification script

Self-contained Python (standard library) for the calculations marked as mine.

```python
def f(q, r): return q / (2 + r - q)

def solve(g, a, b):
    ya = g(a)
    for _ in range(100):
        m = (a + b) / 2
        if g(m) * ya > 0: a = m
        else: b = m
    return (a + b) / 2

def econ(BC, BO, h, c, r, uniform):
    """uniform=True: Z ~ U[0,1]; False: exceptions never occur. m2 = 1."""
    B = {"C": BC, "O": BO}
    p = (lambda n: 1 - n) if uniform else (lambda n: 1.0)
    D = (lambda n: n - n * n / 2) if uniform else (lambda n: n)
    L = lambda j, n: n * (B[j] + h) - n * n / 2
    a = lambda j, n: min(1.0, p(n) * L(j, n) / c)
    T = lambda j, n: (1 - a(j, n)) * D(n) / a(j, n)
    nall = {j: solve(lambda n: B[j] - h * f(p(n) * (1 - a(j, n)), r) - n,
                     B[j] - h / (1 + r), B[j]) for j in "CO"}
    return p, L, a, T, nall

# D-08: Table 1's economy under the closed schedule
p, L, a, T, nall = econ(.27, .21, .17, .23, .10, True)
lo = .27 - .17 / 1.10
grid = [lo + (nall["C"] - lo) * i / 20000 for i in range(20001)]
print("D-08 max T_C on [lo, nC]:", max(T("C", n) for n in grid), "< 0.59; schedule share", nall["O"])

# D-02, D-03: A.4 economy with beta = 0.27 for sure, at r = 0.10 and r = 0
for r in (.10, 0.0):
    p, L, a, T, nall = econ(.55, .52, .265, .42375, r, False)
    lo = .55 - .265 / (1 + r)
    aC, aO = a("C", nall["C"]), a("O", nall["O"])
    print("A.4, r =", r, "| T_C(sched)", T("C", max(nall["O"], lo)), "T_O(BO)", T("O", .52),
          "| nC", nall["C"], "| aC-aO", aC - aO, "aC", aC,
          "| dW", 2 * (.52 - nall["C"]) - aC * (.27 - T("C", nall["C"])))

# D-02: expansion with unchanged decisions, no exceptions, r = 0, beta ~ U[2.215, 2.235]
p, L, a, T, nall = econ(.90, .895, .30, 2.4, 0.0, False)
n0, n1 = nall["C"], .895
print("no-exception pair", n0, n1, "| thresholds at n0", T("C", n0), T("O", n0),
      "at n1", T("C", n1), T("O", n1), "at BC", T("C", .90))

# D-01: commitment benchmark
print("Table 1:", 2 * .20034259 + .01388986, 2 * .21, 2 * .27, "| A.4:", 1 + 2 / 3 * .02, 1.04, 1.10)

# D-11: partner payoff (Chinese payoff without experience under C normalized to zero)
def partner(BC, BO, h, c, nC, piC, nO, piO, uniform=True):
    p, L, a, T, _ = econ(BC, BO, h, c, 0.0, uniform)
    def W(j, n, pi, dd):
        B = BC if j == "C" else BO
        q = pi * p(n) * (1 - a(j, n))
        return 2 * dd + n * B - n * n / 2 + (1 - n) * h + (1 - q) * L(j, n) - pi * c * a(j, n) ** 2 / 2
    return W("O", nO, piO, BC - BO) - W("C", nC, piC, 0.0)
t = (.27, .21, .17, .23)
print("partner, Table 1:", partner(*t, .27, 0, .21, 0), partner(*t, .21594, .8552, .21, 0),
      partner(*t, .200343, 1, .21, 0), partner(*t, .200343, 1, .113286, 1))
print("partner, A.4:", partner(.55, .52, .265, .42375, .5, 1, .52, 0, False))
print("partner, induced demand:", partner(.628, .56, .50, .50, .628, 0, .47324, 1))
```

## Full report: Technical Presentation

# Technical Presentation Report (Thomson / Board)

- Manuscript: *AI Diffusion under the Threat of Economic Coercion*, `ia_diffusion.Rmd`, SHA-256 `297e9d0adddaa3754c7c8868661ab595195317b9ec57aedc2fbf08e82a65c242` (recomputed, matches the contract)
- Contract: `ia_diffusion:297e9d0addda:round1`. My reading does not diverge from it on any formal claim.
- Standards: Thomson (1999), "The Young Person's Guide to Writing Economic Theory"; Board and Meyer-ter-Vehn (2018), "Writing Economic Theory Papers".
- Locators: L = line of the Rmd, p. = page of the PDF.
- Independence: no other file in `quality_reports/`, `model/`, `notes/` or `output/` was opened.
- Scope: dimensions D2 to D9. I do not assess the empirical estimates in Table 4 or the replication code.

## Score: 6.5/10

The mathematics is in good order. I followed the proofs in A.1 to A.5 line by line, recomputed the constructions, and found no error. The model is compact (about two and a half pages) and has a clean primitive, since release changes one parameter, $B_j$. The writing of the theory keeps the paper from a higher score. The central distinction is carried by a notational convention that is easy to miss. The most useful general result has no number. Proposition 4 bundles definitions, remarks and three claims under different hypotheses. One symbol family names two different objects inside the same inequality. All of this can be repaired without touching the results.

## Structure of the model

**Players:** Beijing; a Chinese developer; a unit mass of firms with private type $x\sim U[0,1]$; Washington; a partner government. American suppliers are non-strategic, with fixed prices and margins. **Actions:** Beijing offers a transfer $\tau$ and the developer accepts or refuses; firms pick a supplier at each of two dates; Washington chooses ordinary service or certification, and after a failure grants an exception or suspends; the partner chooses alignment $a\in[0,1]$. **Information:** $x$ is private, the share $n$ is public, $\beta=\mu+\varepsilon$ becomes public at the election, and $Z$ is learned by Washington only after a failure. **Preferences:** firms value cost savings, a gain $h$ from repeating a supplier, and discount the second date at rate $r$; the partner minimizes $ca^2/2$ plus the expected loss $\mathcal L_j$ from suspension; Washington values $\beta a$ plus margins $m_1,m_2$ less $Z$ if it grants an exception; Beijing loses $v$ per unit of alignment and $(1+\phi)R$ upon release. **Timing:** the seven steps in Figure 2. **Equilibrium:** sequential optimality after every public history, correct forecasts by atomistic firms, one common adoption forecast per access regime, and stated tie rules. The paper gives this concept no standard name. All equilibrium pairs $E_{\mathrm C}\times E_{\mathrm O}$ are compared and none is selected.

## Scorecard

| Dimension | Verdict | Comment |
|---|---|---|
| D2. Model presentation | Adequate | One model, short, with a clear timeline. Payoffs are given in prose and the equilibrium concept is unnamed. |
| D3. Notation | Needs improvement | Core symbols are mnemonic, but $R$ and $R_A$ collide in one inequality, and same-share and own-share comparisons differ only by a suppressed argument. |
| D4. Definitions | Needs improvement | Key terms are italicized when defined. Several arrive after their first use, and one rule carries four names. |
| D5. Statement of results | Needs improvement | Propositions 1 and 2 have crisp cores. Proposition 4 is overloaded, and a load-bearing general result has no number. |
| D6. Proofs | Adequate (correct); organization needs improvement | No error found. The proof of Proposition 2 is spread over two sections, that of Proposition 3 is interrupted by a remark, and no proof has an end mark. |
| D7. Figures and diagrams | Needs improvement | The timeline and Figure 3 work. The paper's main distinction, a move between equilibria against a change of decision, has no picture. |
| D8. Assumptions and logic | Needs improvement | Assumptions are unnumbered and dispersed. The one controversial restriction is described by density geometry, with no political reading. |
| D9. Examples and applications | Adequate | The examples are exact and separate the cases well. The economies have no names and their parameters are hard to find. |

## Detailed analysis

### D3. Notation

**Diagnosis.** (a) L162 (p. 5) sets the rule "Unless I show an argument, quantities refer to each policy's own share in the pair." From there, $\pi_{\mathrm O}<\pi_{\mathrm C}$ and $\pi_{\mathrm O}(n)<\pi_{\mathrm C}(n)$ are different claims, and the paper's contribution is the difference between them. Proposition 1 concerns the first, Proposition 2 the second, and L395 (p. 12) has to spell out the contrast in words. (b) $R$ is the developer's forgone income (L127), while $R_A$ is the reduction in alignment (L196). Both enter $vR_A>K=(1+\phi)R$ (L200, p. 7). A reader expects $R_A$ to be a kind of $R$. (c) Smaller collisions in the body are $J$ countries (L297) against $J_{\mathrm C}(n)$ (L385), the function $D(n)$ (L145) against the superscript D for discretion (L276), the residual $S_j$ (L160) against the superscript S for schedule (L276), and $\pi_j$ frequency against $\Pi_j$ profit (L186). In the appendix, $H$ has three meanings (L620, L753, L882) besides $\Delta H$; $t$ has three (L593, L749, L935); $P$ has four (L563, L643, L882, L931); $z$ and $s$ have two each.

**Impact.** The body introduces close to sixty symbols by my count. A reader who loses the convention in (a) will read Propositions 1 and 2 as near duplicates.

**Suggestion.** Mark equilibrium values, for instance $\pi_j^*:=\pi_j(n_j)$, and always show the argument otherwise. Rename $R_A$ to $\Delta_A$ or $\Delta A$. Rename the superscripts P, S, D to words or to $\mathrm{fix},\mathrm{sch},\mathrm{dis}$. Give each appendix subsection its own letters.

**Reference.** Thomson, Section 3: "The best notation is notation that can be guessed."

### D4. Definitions

**Diagnosis.** Three rules are defined at L168-170 (p. 6), and a fourth, the closed schedule, at L274 (p. 9). L226 (p. 8) already uses "the closed rule" for that fourth object. The appendix adds "an unchanged decision rule" (L831) and "the closed decision" (L843, p. 27). The word *policy* means Beijing's access regime at L82, L92 and L228, and Washington's demand decision in the title of Proposition 2 (L214). *Regime* is a third name for access (L129, L156, L183, L344). The share under certain demands is the "mandatory" share or residual nine times and the "forced" share or residual eight times. *Guarantee* appears at L181 (p. 6) before *guaranteed* is defined at L212 (p. 7).

**Impact.** "Prior rule" and "closed schedule" both hold something fixed from the closed regime, and neither name says what. Since Proposition 3 depends on the reader keeping them apart, this is the costliest naming problem in the paper.

**Suggestion.** Define all four rules together in one table with columns *what is fixed*, *what can adjust*, *frequency at share $n$*:

| Rule | Held fixed | Frequency at open share $n$ |
|---|---|---|
| Fixed decision (now "prior rule") | each administration's decision at $n_{\mathrm C}$ | $\pi_{\mathrm C}(n_{\mathrm C})$ |
| Fixed schedule (now "closed schedule") | the closed decision at every share | $\pi_{\mathrm C}(n)$, and its value at the left end of $I_{\mathrm C}$ for lower $n$ |
| Discretion | nothing | $\pi_{\mathrm O}(n)$ |

"Common rule" then becomes the class containing the first two. Reserve *access* for Beijing's choice, *demand* for Washington's, and choose *mandatory* or *forced*.

**Reference.** Thomson, Section 4: be unambiguous when defining a term, and use one name per concept.

### D5. Statement of results

**Diagnosis.** (a) The ordering result for common rules is stated in a paragraph (L181, p. 6) and proved in a paragraph (L579-581, p. 18). It needs no ratio restriction. It delivers the sentence "can never guarantee it", closes the A.2 example (L585), supplies the multi-country result (L734) and signs the last pattern in A.5 (L849). (b) Proposition 4 runs 26 source lines (L344-369, p. 11). It holds three claims under two sets of hypotheses, defines $n_j^{\mathrm{all}},\alpha_j,\pi_j^{\mathrm{req}},M_j,\mu_j^{\mathrm{all}},\mu_j^{\mathrm{none}}$ inside the statement, and carries four remarks. The symbol $\alpha_j$ is defined there (L346) and never used in the statement; its next use in the body is L385. (c) Proposition 3 announces "all six comparisons" (L281, p. 9) without numbering them, and speaks of a "relatively open set of the remaining primitives" whose topology appears only at L716 (p. 22), although those primitives include two probability laws. (d) Propositions 1 and 2 contain an example and commentary inside the statement (L174, L220).

**Impact.** A reader cannot cite the common-rule result, cannot parse Proposition 4 on a first pass, and has to reconstruct what Proposition 3 delivers.

**Suggestion.** Number the common-rule result (wording in the constructive suggestions). Split Proposition 4 into a lemma (ordering), a proposition (finding all shares) and a corollary (complete deterrence), with the definitions placed before them. Enumerate (i) to (vi) in Proposition 3 and add the clause "in the topology of weak convergence, with convergence of the first absolute moment of the electoral shock."

**Reference.** Board and Meyer-ter-Vehn: "Define p. Define q. Theorem: Every p is q."

### D6. Proofs

**Diagnosis.** The proofs are correct and mostly verbal. By my rough character count, prose makes up 75 to 83 percent of A.2 to A.5. This is a different measure from Thomson's 52-63.5 percent, and it suggests only that the proofs do not lack words. The difficulties lie elsewhere. The necessity part of Proposition 2 is at L605-609 (p. 19), the failure of the converse at L620-622 (p. 20), and the remaining claim at L831-845 (p. 27), inside the section devoted to Proposition 4. The proof of Proposition 3 has a three-step outline (L659) that omits the fourth step it needs, "Any finite discount rate" (L724). That step comes after a remark that is no part of the proof (L722) and compresses about ten claims into one paragraph. There is no end-of-proof mark in the appendix, and only Proposition 3 has a heading "Proof of".

**Impact.** A referee checking "for each finite buyer discount rate" may conclude that the proof stopped at $r=0.10$.

**Suggestion.** Give each result one block, *Proof of Proposition k*, with numbered steps and $\blacksquare$. Move the 80/83 percent example to A.3. Move L722 after the end of the proof, or to the text. Add step 4 to the outline and split L724 into (4a) bound on $t$, (4b) thresholds fall, (4c) unique discretionary shares, (4d) positive alignment under both imposed rules, (4e) choice of $K/v$.

**Reference.** Thomson, Section 5, on dividing proofs into steps and marking their end.

### D7. Figures and diagrams

**Diagnosis.** Figure 2 is a good timeline. Figure 3 is informative. Figure 1 is a table of nine numbers with ornamental bars: its scales are unstated ("Scales differ by column", L56), the 0.97 point gain is invisible, and the fixed-risk benchmark of 14.03 percent, which the text uses at L51 and L61, is absent. No figure shows a fixed point of the adoption equation. The distinction between a move along multiple equilibria and a change of decision at a given share is geometric and is explained in words only.

**Suggestion.** See T-12 to T-14.

**Reference.** Thomson on geometric examples and diagrams for logical relations.

### D8. Assumptions and logical structure

**Diagnosis.** Assumptions are placed at L96, L98, L123-125, L147, L174 and L346, with no numbers. The body assumes $p$ continuous "on the feasible adoption intervals" at L147, before $I_j$ is defined at L160, and never says that $I_j$ is that interval. The restriction that $(1-p(n))/n$ is nonincreasing is the only assumption beyond regularity that Proposition 1 needs. The text explains it as a comparison between a density and its running average (L172, p. 6), and adds that a unimodal density rising strictly from zero fails it below the mode. The reader is told how it can fail and is given no reason to believe it.

**Suggestion.** Number the assumptions A1 to A5 in decreasing order of plausibility. State the restriction as an elasticity: where $p$ is differentiable, it says $-np'(n)/(1-p(n))\le1$, so a one percent rise in sales raises the probability of an exception by at most one percent. Give one political reason, or say that the assumption is a benchmark. Add a table of which result uses which assumption. Proposition 2 does not need the restriction, and this strength deserves display.

**Reference.** Thomson on ordering assumptions by plausibility and motivating them in proportion to how controversial they are.

## Notation inventory

| Symbol | Meaning | Introduced | Used | Problem? |
|---|---|---|---|---|
| $\mathrm C,\mathrm O$; $j$ | closed, open weights; index | L90, L92 | throughout | $\mathrm C$ next to the cost $c$; index called "policy" and "regime" |
| $\tau$ | transfer offered | L90 | A.3 | none |
| $x$ | firm type | L92 | A.1, A.6 | none |
| $B_j$ | US share with secure service; also one minus the price premium | L92 | throughout | $B$ also an argument of $N$ and, in A.4, the revised $B_{\mathrm O}$ (L749) |
| $g$ | current American advantage | L92 | model, A.1 | none |
| $h$ | gain from repeating a supplier | L94 | throughout | none |
| $d$ | $B_{\mathrm C}-B_{\mathrm O}$ | L96 | throughout | near $D$ |
| $r$; $k=2+r$ | buyer discount rate | L98; L804 | throughout | none |
| $n$, $n_j$ | initial US share | L109, L133 | throughout | called share, adoption, forecast, base, customer base |
| $\beta,\mu,\varepsilon,G$ | value of alignment, mean, shock, CDF | L123 | throughout | none |
| $a$, $a_j$; $c$ | alignment; its cost parameter | L123, L149 | throughout | none |
| $Z$, $p$, $D$ | exception cost, probability of suspension after failure, expected cost of failure | L125, L145 | throughout | $D$ clashes with superscript D |
| $v$, $R$, $\phi$, $K$ | Beijing's unit loss, forgone income, funding cost, publication cost | L127, L200 | L200 on | **$R$ clashes with $R_A$** |
| $m_1,m_2$ | margins | L127 | throughout | near $M_j$ |
| $q$, $Q_j$, $q_j$ | risk taken as given, risk given a demand, unconditional risk | L131, L153, L156 | throughout | three close symbols, defined clearly |
| $f_r$ | $q/(2+r-q)$ | L133 | throughout | no name; $h f_r(q)$ is a risk premium |
| $\mathcal L_j$ | partner's loss from a cutoff | L139 | throughout | $L(s)$ at L753 is another object |
| $T_j$ | threshold for a demand | L153 | throughout | none |
| $\pi_j$, $\pi(n)$, $\pi_j(n;\mu)$ | demand frequency | L154, L169, L348 | throughout | near $\Pi_j$; own-share or common-share depends on a suppressed argument |
| $A_j$; $A^{\mathrm P},A^{\mathrm S},A^{\mathrm D}$ | expected alignment | L156, L276 | L196 on | superscripts reuse $S$ and $D$ |
| $S_j$, $I_j$, $E_j$ | adoption residual, feasible interval, equilibrium set | L160, L162 | throughout | $I_j$ never named "feasible"; $E_j$ beside $\mathbb E$ and $e$ |
| $\lambda$, $N(B,\lambda)$ | constant demand probability, unique share | L176 | A.2, A.4 | none |
| $\Pi_j$, $U_j$, $V_j$ | supplier profit, Washington's payoff, option value | L186, L204 | throughout | none |
| $R_A$, $R_A^\pm$ | reduction in expected alignment | L196, L242 | throughout | **see $R$** |
| $X_j^\pm$, $n_{\mathrm C}^+$ | extrema over $E_j$ | L231, L240 | Table 2, A.3 | next to $(\cdot)_+$ for the positive part (L204) |
| $\delta$; $\Delta n$, $\Delta H$ | target loss; changes | L256; L185, L270 | L270, A.3 | $\Delta H$ next to three other $H$ |
| $J$; $\omega_i$, $\mu_i$ | countries; weights; means | L297-299 | A.4, A.5 | **$J$ clashes with $J_{\mathrm C}(n)$** (L385) |
| $n_j^{\mathrm{all}}$, $\alpha_j$ | share under mandatory demands, effort there | L346 | A.3 to A.7 | "forced" and "mandatory"; $\alpha_j$ unused where defined |
| $e$, $\pi_j^{\mathrm{req}}$, $M_j$, $\mu_j^{\mathrm{all}},\mu_j^{\mathrm{none}}$ | support bound, required frequency, threshold mean, its endpoints | L346-354 | A.5, A.7 | all defined inside Proposition 4 |
| $P_B^{\rm req},P^{\rm act}_{B,\lambda}$; superscript P; $P/H$; $P_b$ | service probability; prior rule; numerator; polynomial | L563; L643; L882; L931 | appendix | four uses of $P$ |
| $H$ | support bound; $\min b^{\mathrm D}$; denominator | L620; L753; L882 | appendix | three uses |
| $t$ | $B_{\mathrm C}-n_{\mathrm C}$; date; change of variable | L593, L724, L804; L749; L935 | appendix | three uses |
| $z$; $s$; $b$ | $m_2n$ or target gain; margin vector or sign; benefit or level | L549, L593; L751, L933; L646, L929 | appendix | two uses each |
| $\eta,\rho,\ell,\kappa_t,\sigma$ | local constants | L593, L810, L818, L749, L653 | appendix | none |

## Result-by-result analysis

**Proposition 1 (L174-177, p. 6)**

| Board step | Assessment |
|---|---|
| Context | Good: three rules, then the restriction |
| Statement | Two short claims; the example and "No uniformity assumption" belong outside |
| Proof | A.2, one monotonicity argument, no heading |
| Intuition | Good (L179): each additional buyer gains less and needs safer access |
| Implication | Good: L181-190 |

*Takeaway:* if exceptions rise at most proportionally with sales, the American share can be kept after release only if Washington demands less often in equilibrium.

**Common-rule ordering (L181, p. 6; unnumbered)**

| Board step | Assessment |
|---|---|
| Context | Missing |
| Statement | Embedded in a paragraph |
| Proof | A.2 (L579-581), short and general |
| Intuition | Missing |
| Implication | "Can permit a gain ... but can never guarantee it" |

*Takeaway:* under any rule that treats both access regimes alike, release lowers the smallest and the largest equilibrium share.

**Proposition 2 (L214-220, p. 7)**

| Board step | Assessment |
|---|---|
| Context | Good question at L210 |
| Statement | Excellent display; three added sentences are remarks or separate results |
| Proof | Split between A.3 (pp. 19-20) and A.5 (p. 27) |
| Intuition | Good (L222): with a better fallback the partner concedes less at the same base |
| Implication | L224-234; a diagram would help most here |

*Takeaway:* if American suppliers gain whatever buyers expect, some administrations must drop their demands at every original equilibrium share.

**Proposition 3 (L281, p. 9)**

| Board step | Assessment |
|---|---|
| Context | Good: the display at L278 states the test |
| Statement | Six conclusions, unnumbered; topology undeclared |
| Proof | A.4, well-labelled steps, then a remark interrupts the last one |
| Intuition | L283-285 argue through numbers; one general sentence on why $T_{\mathrm O}(n)>T_{\mathrm C}(n)$ drives the reversal is missing |
| Implication | Washington's test (L289) and margin limits (L293) |

*Takeaway:* there are markets where Beijing pays only because Washington can reconsider a demand at a given level of sales, and there both governments and American suppliers prefer release.

**Corollary 1 (L299-303, p. 10)**

| Board step | Assessment |
|---|---|
| Context | Good (L297) |
| Statement | An existence claim followed by two exact tests; defines $\omega_i$ and $R_{A,i}^-$ inside |
| Proof | A.4; short; depends on separability, which deserves mention in the statement |
| Intuition | Good through Table 3 |
| Implication | L305-309 |

*Takeaway:* one release can raise the American share in one country and lower it in another when only the value of a further concession differs.

**Proposition 4 (L344-369, p. 11)**

| Board step | Assessment |
|---|---|
| Context | Good question at L342 |
| Statement | Overloaded (T-02) |
| Proof | A.5, labelled (a) to (c), clear |
| Intuition | Thin: L371 points to Figure 3 and gives no reason for the interior maximum |
| Implication | L373, L383-387 |

*Takeaway:* for each forecast one can compute how much Washington must value alignment for buyers to confirm it, and this curve lists all equilibrium shares.

## Verification of the proofs

I followed each step by hand and then recomputed the constructions in 40-digit arithmetic. Script: `technical_checks/check_appendix.py`. Results: `technical_checks/check_appendix_results.md` (155 checks, no failure). A separate agent reviewed the script before it was run; I then strengthened the checks it called weak, and those additions were not reviewed again. Equilibrium shares were found by scanning the residual $S_j(n)$ directly, which tests Proposition 4 and does not presuppose it.

| Item | What was checked | Result |
|---|---|---|
| A.1, buyer choice | Three ranges of $g$; cutoff $g=hf_r(q)$; $I_j$; repeat purchases by both groups; $\mathcal L_j$ and its slope | Correct |
| A.1, politics | Partner's first- and second-order conditions; $T_j$; continuity where $p=0$; endpoint signs; bound $V_j\le\mu a_j$ | Correct |
| A.2, density form | $\frac{d}{dn}\frac{1-p}{n}=\frac{zf_Z-F_Z}{n^2}$ | Correct |
| A.2, Proposition 1 | $P_B^{\rm req}$ and $P^{\rm act}_{B,\lambda}$ (symbolic); monotonicity with the cap $a_B=1$; ordering in $B$ and $\lambda$; contrapositive for part 2 | Correct |
| A.2, common rule | $S_{\mathrm O}^\pi\le S_{\mathrm C}^\pi-d$ on the overlap; both extrema fall; case with empty overlap | Correct |
| A.2, funded gain | $q_{\mathrm C}(0.20)=0.916$; residual signs; $\max T_j\approx8.06<25$; closed share $0.1613$, open share $0.2678$, $R_A=0.0415>0.02$ | Correct; the printed bounds are conservative |
| A.2, size and margins | $q_{\mathrm C}>(2+r)d/(h+d)$; $h>(1+r)d$; bound on $n_{\mathrm C}$ through $\eta$; signs in $m_2$ | Correct |
| A.3, Proposition 2 | Same-share comparison of residuals; both single-pair implications; limiting argument for the converse; tests in Table 2 | Correct |
| A.4, construction | $n_{\mathrm C}^{\mathrm{all}}=1/2$, $\alpha_{\mathrm C}=2/3$, $T_{\mathrm C}=1/4$, $T_{\mathrm O}(B_{\mathrm O})=0.28714$; unique discretionary shares 0.50 and 0.52 | Correct |
| A.4, prior rule | Open share 0.4578, reduction 0.0659, below the stated 0.09 | Correct |
| A.4, closed schedule | One root, 0.46630; expected alignment 0.5471; reduction 0.1195, below 0.40 | Correct. The bound 0.48 at L701 is looser than its own next term, $0.89(0.60)=0.534$ |
| A.4, Washington | $2/75$ and $2/39$ | Correct |
| A.4, openness | Sequential compactness; no atom of $Z$ at the relevant margins; uniform integrability of $\beta$ | Correct |
| A.4, any finite rate | Algebra for $T_{\mathrm O}(B_{\mathrm O})-T_{\mathrm C}(n_{\mathrm C}^{\mathrm{all}})$ and the bound $0.6t$; numerically at $r=0,\,0.1,\,0.5,\,2,\,20$ | Correct |
| A.4, Corollary 1 | Separability; second country at $\mu_2=0.02$; uniqueness argument without the ratio restriction | Correct |
| A.5, Proposition 4 | Inversion, endpoint conditions, root counts, part (c); at 21 combinations of economy and $\mu$ the curve $M_j$ and the residual give the same set | Correct |
| A.5, electoral mass | $\frac{khd}{(h+t)(h+t-d)}$, $T_{\mathrm O}-T_{\mathrm C}$, final bound; $0.048$ against $61/420$ | Correct |
| A.5, 80/83 example | All printed values. Full sets: $E_{\mathrm C}=\{0.80,\,0.8138,\,0.84\}$, $E_{\mathrm O}=\{0.7893,\,0.8205,\,0.83\}$ | Correct |
| Tables 1, 3, 5 | Every model-generated number; 85.52% at $\mu=0.631$; three open shares at $\mu=0.708$ | Correct |
| A.7, region | Identity for $P_b$; nine positive coefficients in each regime, in exact rational arithmetic; 0.00249 | Correct |

Not recomputed: the locations of the stationary points of $M$ (L904; the extreme values were confirmed), the polynomial test for $J_{\mathrm C}$ (L909), and Table 4.

## Constructive suggestions, by impact

1. **Number the common-rule result and place it between Propositions 1 and 2.** Possible wording: "*Lemma 1.* Let the demand frequency be any continuous function $\pi(n)$ that is the same under both access regimes. Then the smallest and the largest equilibrium shares are strictly lower after release." Proposition 2 then answers a visible question: what must change for a gain to be guaranteed?
2. **Mark equilibrium values.** Write $\pi_{\mathrm O}^*<\pi_{\mathrm C}^*$ in Proposition 1 and $\pi_{\mathrm O}(n)<\pi_{\mathrm C}(n)$ in Proposition 2. The contribution becomes legible in the symbols.
3. **Draw the 80/83 percent example.** Plot the share $B_j-hf_r(q_j(n))$ that a forecast $n$ induces, against the 45-degree line, for both regimes. The three crossings of each curve and the coincidence of decisions at 0.80 and 0.83 show Proposition 2 at a glance. A second panel can show a guaranteed gain with Table 1's economy at $\mu=0.64$.
4. **Break up Proposition 4** into a lemma, a proposition and a corollary, with definitions before the statements.
5. **Put the rules in one table** with names that say what is held fixed (see D4).
6. **Give each result one proof block** with numbered steps and an end mark.
7. **State payoffs in displays and name the equilibrium.** A compact version, for the political stage and up to terms that do not depend on the player's action: partner, $-ca^2/2-\mathcal L_j\mathbf 1\{\text{cutoff}\}$; Washington, $\beta a+m_1n+m_2n\mathbf 1\{\text{service}\}-Z\mathbf 1\{\text{exception}\}$; Beijing, $-va-(R+\phi\tau)\mathbf 1\{\text{release}\}$; developer, $(\tau-R)\mathbf 1\{\text{release}\}$.
8. **Give the economies names** and one parameter table at the end of the model section.

## Findings

No critical finding. "Major" marks a problem that obstructs understanding or citation of a result. "Minor" marks a local repair.

| ID | Severity | Locator | Criticism | Evidence | Proposed correction |
|---|---|---|---|---|---|
| T-01 | major | L181, p. 6; L579-581, p. 18 | The general ordering result for common rules carries the paper's central distinction and has no number. | It yields "can never guarantee it" (L181) and is used at L585, L734 and L849. It needs no ratio restriction. | State it as a lemma or proposition before Proposition 2, with its own proof block. |
| T-02 | major | L344-369, p. 11 | Proposition 4 packs three claims, two sets of hypotheses, six definitions and several remarks into one statement. | $\alpha_j$ is defined at L346 and never used in the statement. "For this part and part (c), assume ..." changes hypotheses midway. | Split into lemma, proposition and corollary. Define $n_j^{\mathrm{all}},\pi_j^{\mathrm{req}},M_j$ beforehand and move $\alpha_j$ to L385. |
| T-03 | major | L162, p. 5; L177, p. 6; L218, p. 7; L395, p. 12 | Own-equilibrium and same-share comparisons are told apart only by whether an argument is printed. | "Unless I show an argument, quantities refer to each policy's own share in the pair." L395 has to restate the difference in words. | Use a mark for equilibrium values ($\pi_j^*,a_j^*,q_j^*$) and always print the argument otherwise. |
| T-04 | major | L168-170, p. 6; L226, p. 8; L274, p. 9; L831 and L843, p. 27; L92, p. 4; L214, p. 7 | One concept has several names and one name covers several concepts. | "Closed rule", "closed schedule", "unchanged decision rule" and "closed decision" name the same object. "Policy" is Beijing's access at L82, L92 and L228, and Washington's decision in the title of Proposition 2. "Forced" and "mandatory" alternate (8 and 9 uses). | One table defining the rules by what each holds fixed. One word for Beijing's choice, one for Washington's. |
| T-05 | major | L127, p. 4; L196-200, p. 7; L297, p. 10; L385, p. 12; appendix | Symbols collide, worst of all $R$ (income) and $R_A$ (alignment) in the same payment condition. | "$vR_A>K$" with "$K=(1+\phi)R$" (L200). Also $J$ and $J_{\mathrm C}$; $D(n)$ and superscript D; $S_j$ and superscript S; three meanings of $H$ and of $t$, four of $P$ in the appendix. | Rename $R_A$ to $\Delta_A$, index countries by $i\in\mathcal W$ so that $J$ is free, and give appendix objects distinct letters. |
| T-06 | major | L605-622, pp. 19-20; L831-845, p. 27 | The proof of Proposition 2 is split across two appendix sections, with its last claim proved inside the section on Proposition 4. | L622: "A.5 proves the remaining claim of Proposition 2." No end-of-proof marks; only Proposition 3 has a "Proof of" heading. | Move the 80/83 example to A.3. Give every result a headed proof with numbered steps and an end mark. |
| T-07 | major | L659, p. 21; L722-724, p. 23 | The step that proves Proposition 3 for every finite discount rate is missing from the outline, follows a remark, and is one dense paragraph. | The outline lists three steps. "Why the two restrictions differ" (L722) stands between the openness argument and "Any finite discount rate" (L724). | Announce four steps, move L722 out of the proof, and split L724 into sub-steps (4a) to (4e) as in D6. |
| T-08 | major | L123-129, p. 4; L203, p. 7; L521 and L528, pp. 16-17 | Players and payoffs are never collected, and the equilibrium concept has no name. | The partner enters the section without being introduced as a player. In the body only Washington's payoff is displayed, on p. 7, after Proposition 1. The partner's objective is at L528. Beliefs after unexpected shares are only at L521. | List the five players first, display each payoff, name the concept (for example perfect Bayesian equilibrium with a common forecast per access regime) and mention off-path beliefs in the body. |
| T-09 | major | L172-174, p. 6; L210, p. 7 | The ratio restriction, the only assumption beyond regularity behind Proposition 1, has no substantive motivation. | The text explains it by comparing a density with its running average, and notes that a unimodal density rising strictly from zero fails below the mode. | Restate it as an elasticity of at most one, give a political reason or call it a benchmark, and list which results use it (Proposition 1, uniqueness in 4(b)) and which do not (Proposition 2). |
| T-10 | major | L210-228, pp. 7-8 | The distinction between a move across equilibria and a change of decision has no diagram. | The 80/83 example takes two paragraphs. The body never reports the full sets, $\{0.80,0.8138,0.84\}$ and $\{0.7893,0.8205,0.83\}$. | Plot the induced share against the forecast, with the 45-degree line, for both regimes. |
| T-11 | minor | L281, p. 9; L716, p. 22 | Proposition 3 refers to "all six comparisons" without listing them and to an open set without a topology. | The primitives include two probability laws. Weak convergence with first moments appears only at L716. | Enumerate (i) to (vi) and name the topology in the statement or a footnote. |
| T-12 | minor | L174, p. 6; L220, p. 7 | Propositions 1 and 2 carry examples and commentary in the statement. | "For example, if $Z$ is uniform ..."; "None of these claims requires Proposition 1's restriction". | Move these sentences to the paragraph after each result. State the single-pair claim of Proposition 2 as a numbered part. |
| T-13 | minor | L377-381, p. 12 | Figure 3 hides the condition it could show. | Each panel has its own vertical scale, so the gap between $\max M_{\mathrm C}=0.631386$ and $\min M_{\mathrm O}=0.699856$ (Table 5), the condition in Proposition 4(c), cannot be seen. $n_j^{\mathrm{all}}$ and $B_j$ are unlabelled. | Plot both curves on a common $\mu$ axis, shade the band of complete deterrence, and label the endpoints. Keep the inset. |
| T-14 | minor | L53-57, p. 3 | Figure 1 repeats nine numbers with bars whose scales are not given, and omits the benchmark used in the text. | "Scales differ by column." The 14.03% fixed-risk share (L51, L61) is absent. The gain from 20.03% to 21.00% is hard to see. | Replace it with a decomposition of the share, 20.03 to 14.03 to 21.00, with the $-6.00$ and $+6.97$ points labelled. |
| T-15 | minor | L96-98, p. 4; L123-125, p. 4; L147 and L160, p. 5; L129, p. 5; L276, p. 9 | Assumptions are unnumbered and dispersed, and two terms are used without a definition. | $p$ is assumed continuous on "the feasible adoption intervals" (L147) before $I_j$ appears (L160). "Admissible" forecasts (L129, L276, L281) are never defined. | Number the assumptions. Introduce $I_j$ as the feasible interval before L147. Define an admissible forecast as an element of $E_j(\mu)$ or of the corresponding set under an imposed rule. |
| T-16 | minor | L82, p. 3; L268, p. 8; L283, p. 9; L397, p. 12; L876 and L900, p. 29 | The numerical economies have no names and their parameters are dispersed. | Table 1's $c=0.23$ appears only in the note to Table 5. The body cites "Beijing's threshold of 0.20" without giving $v,R,\phi$. "The earlier example" is the 80/83 economy, whose parameters are on p. 27. | Name the economies and give one parameter table. Add the parameters to the note of Table 1. |
| T-17 | minor | all displays | No displayed equation has a number, and cross-references are verbal. | 20 displays in the body and 45 in the appendix, with no tag. "The interval just tested" (L605), "The preceding argument" (L618), "Under A.5's inversion assumptions" inside A.5 (L849). | Number the displays that are cited again: the adoption equation, $a_j$, $T_j$, $S_j$, $R_A$, $M_j$. |
| T-18 | minor | L181, p. 6; L212, p. 7 | "Guarantee" is used as a technical term before it is defined. | L181: "can never guarantee it". The definition is at L212. | Define *guaranteed* and *possible* at the end of the model section, next to $E_{\mathrm C}\times E_{\mathrm O}$. |
| T-19 | minor | L73, p. 3 | The first row of Table 1 shows $-0.1200$ three times for unrelated reasons. | The first two entries equal $2(0.21-0.27)$. Beijing's equals $-K=-0.12$. | Change $R$ slightly, or explain the coincidence in the note. |
| T-20 | minor | L244-264, p. 8 | Table 2 mixes outcomes with release imposed and outcomes of the full game. | The note has to say "Rows one and four impose release regardless of payment." | Use two panels, *Given release* and *With Beijing's choice*, and add actual expansion (L266) to the second. |
| T-21 | minor | L92, pp. 3-4; L503-505, p. 16 | The eight common units of work play no role, and A.1 repeats the model almost verbatim. | Only $g=B_j-x$ enters any later expression. | Normalize to the unit only American AI covers, mention the common work in one clause, and cut the repetition in A.1. |

## Full report: Exposition

# Report on the Exposition of the Model (Varian / Thomson / Board)

- **Manuscript**: "AI Diffusion under the Threat of Economic Coercion", `ia_diffusion.Rmd`, SHA-256 `297e9d0adddaa3754c7c8868661ab595195317b9ec57aedc2fbf08e82a65c242`, 30-page PDF
- **Contract**: `ia_diffusion:297e9d0addda:round1`. I read the paper first and the contract second. My reading does not diverge from it. X-03 adds a calculation on a point the contract records as untested.
- **Scope**: exposition and communication only. I did not audit the proofs.
- **Locators**: L = line of the Rmd, p. = page of the PDF.

## Score: 5.5/10

The paper has a good puzzle, a good opening example and a short main text, with every proposition stated by p. 11. Its central mechanism is hard to extract. The step that drives everything, namely that at a given level of sales a cheaper fallback makes some administrations stop asking, is never stated as a result in the main text. The main figure illustrates a different comparison from the headline proposition. The prose compresses several inferences into single short sentences. A theorist willing to reread pp. 5-9 will recover the argument. A typical reader in International Relations probably stops at p. 5.

### Where a first reading broke down

1. **p. 1, sixth paragraph (L35).** I did not yet know what Washington demands, who the "administrations" are, or why a forecast can "fulfill itself". The paragraph asks me to distinguish two explanations of a sales increase before I have understood one.
2. **p. 5 (L131-162).** Setup, solution and equilibrium definition run together. About fifteen objects are defined on one page, and no player's objective is displayed.
3. **p. 8, first two paragraphs (L226-228).** I needed Appendix A.5 to understand what "the closed rule" was and why the example mattered.
4. **p. 9 (L283-293).** The numbers 2/3, 0.48, 0.40, 50%, 52%, 4/15 and 2/39 belong to a market whose parameters appear only on p. 21.
5. **p. 11 (Proposition 4).** I could not tell which question about AI diffusion the result answers.

## Assessment by dimension

### ME1. Structure of the paper: Needs improvement

**What works.** The main text takes fourteen pages. Propositions 1, 2 and 3 appear on pp. 6, 7 and 9, well before Board's p. 15 mark. Section headings are questions, which helps navigation. The timeline (Figure 2, p. 4) is clear and complete. Long proofs are in the appendix.

**What does not.**

- **Two questions compete for the lead.** The abstract and L41 promise to explain why a rival would pay. The first results section (L164-234, pp. 6-8) answers another question: what a rise in American sales reveals about Washington's demands. The financing result, which answers the opening question, comes third, on p. 9. Both questions are legitimate and they share a mechanism, but the paper never tells the reader how they are ordered or why the second is needed for the first.
- **An extension precedes part of the baseline.** Corollary 1 extends the model to many countries on p. 10. Proposition 4 then returns to the single-country game on p. 11 to characterize its equilibrium shares. Its opening line, "Which shares enter the tests in Table 2?" (L342), points back three pages.
- **Generality comes before the simple case.** From p. 5 onward, results are phrased for pairs in E_C × E_O. Figure 1 and Table 1 have unique adoption, and the whole economic story can be told there. Varian's advice is to solve the simplest case first and generalize afterwards.

**A sequence that would serve the argument better**

| Section | Content | Approx. pages |
|---|---|---|
| Introduction | Puzzle, demand, mechanism, results, literature | 2 |
| Model | Players, timeline, displayed payoffs | 2 |
| What release does at a given level of sales | Backward solution, new Lemma 1, new figure, Proposition 1 | 2.5 |
| When does Beijing pay? | Figure 1 economy, Proposition 3, Washington's preference | 2 |
| What do sales reveal? | Multiple equilibria, the 80/83 example, Proposition 2 | 2 |
| One release, many countries | Corollary 1, Table 3 | 1 |
| What evidence would test the mechanism? | L432-440 | 0.75 |
| Conclusion | | 0.5 |

### ME2. Introduction: Needs improvement

**What works.** The first two paragraphs (L25-27) are excellent. "Why sign the American contract if the insurer were certain that Washington would do so?" is a concrete puzzle, and the answer teaches the role of experience without a symbol. There is no padding about the importance of AI. The line "Here a rival can make American service more reliable without any American promise of restraint" (L45) states the novelty in one sentence.

**What does not.**

- **The demand is never explained.** "Washington's willingness to demand alignment" (L31) is the first mention of the political side of the model. The reader is not told what alignment is, that service is conditioned on it, or what triggers a cutoff. The port-inspection example that would explain it appears at L43 without explanation and is developed only at L123 (p. 4).
- **"Administrations" arrive without the election.** L37 and the abstract say that "some administrations must abandon their demands". The reader learns on p. 4 that the election draws Washington's valuation, so that "some administrations" means "for some electoral outcomes".
- **The contribution comes late.** The first "I show" is in the ninth paragraph (L41, p. 2).
- **Literature interrupts the argument.** L39 (sanctions research) separates the guarantee result (L37) from the financing puzzle (L41). L43 opens with a result about two countries and closes with interwar arms transfers.
- **The worked example outgrows the introduction.** L49-86 give a numerical market, a three-row figure and a five-row table with payoffs for three actors, indexed by a parameter (μ) that is defined on p. 4.

**The abstract skips the step that makes the result intelligible.** It says release "can make American service safer by reducing what a partner would concede to avert a cutoff" (L22). A reader will infer the opposite: a partner that concedes less fails certification more often, so service becomes riskier. The introduction says exactly that at L31. The missing link is that Washington then stops asking. A version that contains it:

> Why would a rival pay to make a leading power's exports more reliable? Firms choose between American and Chinese AI before an election that determines how much Washington values political concessions from their government. Washington may then condition service on a concession and suspend it if the condition is not met. Releasing Chinese model weights gives firms a cheaper fallback, so their government would concede less to avert a cutoff. Some administrations find the smaller concession too little to justify the sales it puts at risk and stop asking. American service becomes safer, and American suppliers can gain customers. Beijing pays because the concession is averted. In an open set of markets Beijing pays if Washington reconsiders its demand at a given level of sales and keeps the weights closed if Washington responds to sales as before. When sales rise in every equilibrium comparison, some administrations must have dropped demands they would have made at the original level of sales.

### ME3. Writing and style: Needs improvement

| Criterion | Assessment | Example |
|---|---|---|
| Short sentences (Thomson) | Met, to excess. Connectives that carry the logic are missing | L228: "Multiplicity alone neither ensures a gain nor selects a pair." |
| No sentence starts with a symbol | Met, with one exception in the appendix | L533: "$A_j$ is expected additional alignment." |
| Consistent voice | Not met | "I compare" (L129), "we impose" (L212), "we can ask" (L342), "We attach" (L545) |
| One term per object | Not met | prior rule, common rule, closed rule, closed schedule, imposed rule |
| Notation economical and distinct | Not met | R, R_A and R(n_C). J and J_C. π_j and Π_j |
| Abbreviations kept out of prose | Mostly met | "iff" five times in the main text (L238, L262, L266, L270) |
| Technical detail in the appendix | Partly met | Margin tests and hosting sensitivity remain on pp. 7-9 |
| Footnotes used sparingly | Met | One substantive footnote (p. 13) |
| Narrative appendix | Partly met | Descriptive run-in headings help. The proof of Proposition 2 is split between A.3 and A.5 |

**The main stylistic problem is compression.** Sentences are short, but each one often holds a conclusion whose premise is elsewhere. Consider L226 (p. 8):

> "The entire fall in frequency survives imposing the closed rule under both policies. Its decisions coincide with discretionary choices at these two shares even though the thresholds differ. The rule need not be optimal elsewhere after release (Appendix A.5)."

The reader must recall which fall, which rule and which thresholds. A version that spells out the inference:

> In this market sales rise from 80% to 83% although, at each of those two shares, every administration makes the same decision with closed and with open weights. At 80% all of them demand alignment. At 83% none does. The gain comes from the share buyers expect. It therefore depends on which equilibria are compared. With closed weights 84% is also an equilibrium, and starting from that share release costs American suppliers one point.

The same treatment would help L228, L268, L307, L383, L395 and L440. In the conclusion, "may still face a different American demand" (L452) leaves the direction of the change unstated in the paper's closing paragraph.

**Terminology.** L166 announces "three rules". A fourth label, "the closed rule", is used at L226 (p. 8). It appears to be the "closed schedule" defined at L274 (p. 9), which is itself a special case of the "common rule". The abstract speaks of "an unchanged policy rule", and A.5 of "an unchanged decision rule". The share of American customers is also called forecast, base, customer base, adoption and, in the appendix, root.

### ME4. Length and when to stop: Long

The page count is modest. The content per page is not: four propositions, a corollary, four tables, three figures, four numerical economies, a cross-national regression and an experimental design in under fourteen pages, with 24 references to the appendix.

The point has been made by the end of p. 10. What follows adds little to it.

- **Section "Which market shares can political incentives sustain?" (L340-397, pp. 11-12)** is a method for locating equilibrium shares. Proposition 4(a) has a substantive reading: higher political stakes lower American sales at both extremes. Parts (b) and (c) are tools for constructing examples. So are the function J_C (L385) and the local test (L389-397).
- **Table 4 (L403-430, p. 13)** reports a regression that the paper itself disconnects from the model: "Voting distance measures neither beliefs nor μ" (L430). The abstract and introduction do not mention it. It is the last evidence the reader sees, and it invites referees to debate map coding and Russia instead of the mechanism.
- **Side results inside the main sections**: the US price cut (L208), hosting profits (L270) and margin compression (L293). Each is a robustness remark placed in the middle of an argument.

The trade-off in cutting is small. Moving Proposition 4(b)-(c) to A.5 costs the main text the derivation behind Figure 3, which can be replaced by one sentence and a pointer. Moving Table 4 costs a descriptive fact that may interest readers of AI policy, and it can survive in an online appendix.

### ME5. Use of examples and intuition: Adequate

**What works.** The Brazilian insurer is a model of how to open a theory paper. Table 1 separates the interests of suppliers, Washington and Beijing neatly, and the text on it (L86) is among the clearest in the paper. Table 3 makes Corollary 1 immediate. L222 and L291 explain results in plain English. L336 offers a real insight in one line: "Greater aggregate exposure to a cutoff coexists with less political influence."

**What does not.**

- **The mechanism has no display in the main text.** L141 says that release lowers the partner's loss by nd at a given share. L222, after Proposition 2, says in words that the partner then concedes less. The next step, T_O(n) > T_C(n), appears only in the appendix (L609 on p. 19, L622 on p. 20). It is the reason Washington reconsiders.
- **The headline result has no figure.** Figure 1 compares discretion with the prior rule. Its caption sends the reader elsewhere for the comparison in the abstract: "Proposition 3 also considers a rule that lets demands respond to sales as before" (L56). A.7 confirms that the illustration "does not test retention under the entire closed schedule" (L921).
- **Four economies share the main text**, and switches are signalled by phrases such as "in the earlier example" (L283, L397), "in this example" (L293) and "Return to Figure 1" (L272).
- **Examples are numerical where geometry would teach more.** The central distinction, a response to sales versus a new decision at given sales, is a movement along a curve versus a shift of the curve. Every reader knows that distinction from supply and demand, and the paper never uses it.

## General verdict on exposition

The underlying idea can be explained in a paragraph, and that is a real asset. A cheaper fallback shrinks the concession, the smaller concession no longer justifies the risk to sales, Washington stops asking, and the rival has paid to make American service safer. The manuscript makes the reader assemble that paragraph from L31, L33, L141, L222 and L609.

The problem comes from the order in which the material is presented and from how much of it is presented. The paper protects every statement against multiplicity, alternative rules and alternative margins at the moment the statement is made. Those qualifications are to its credit, and most of them belong after the simple case has been understood. I found no expository flaw that misstates a result, so no finding is rated critical. The eight major findings together explain why the paper is harder to read than its idea requires. All of them can be fixed without new theory.

## Top 5 suggestions for improvement

### 1. State the mechanism as a lemma and draw it (X-01, X-02)

Place this before Proposition 1:

> **Lemma 1 (A cheaper fallback at a given share).** Fix a share n > 0 feasible under both policies, with p(n) > 0 and a_O(n) < 1. Release lowers the partner's loss from a cutoff by nd and lowers its concession, a_O(n) < a_C(n). A demand becomes more likely to end in suspension, Q_O(n) > Q_C(n). Washington must value alignment more to make one, T_O(n) > T_C(n). Hence π_O(n) ≤ π_C(n).

Follow it with the plain statement: "At a given share, release makes each demand riskier and can make demands rarer. When the open equilibrium is unique, American suppliers gain customers exactly when, at the original share, cutoff risk falls by enough to offset the cheaper Chinese offer." The second sentence is the test already derived at L389-393.

Then plot T_C(n) and T_O(n) against n, with a horizontal band for the values of β that the election can produce. The vertical distance between the curves is the change in Washington's threshold at given sales. Movement along T_C is the response to sales under the closed schedule. In Figure 1's economy the band is [0.59, 0.69]. At the closed share of 20.03%, T_C is about 0.581, below the band, so every administration demands. T_O is about 0.745, above the band, so none does. One picture shows the mechanism, the distinction between rules and the reason Beijing pays.

### 2. Carry Proposition 3 with the Figure 1 economy (X-03, X-04)

The reader meets the headline comparison in a third economy without a table. A hand calculation suggests this is unnecessary. In Figure 1's economy (B_C = 0.27, h = 0.17, c = 0.23, μ = 0.64, e = 0.05),

T_C(n) = c(1 − n/2) / [(1 − n)(B_C + h − n/2)] − n(1 − n/2).

This rises from about 0.532 at the lowest feasible closed share (0.1155) to about 0.5899 at B_O = 0.21. The lowest possible β is 0.59. Under the closed schedule every administration therefore demands alignment at every feasible open share. The closed schedule then reproduces the prior rule: an 11.33% share, alignment of 0.1412 and a net loss of 0.0627 for Beijing. If the replication code confirms this, the six comparisons in Proposition 3 hold in Figure 1's economy. The margin at 0.21 is thin (about 0.0001), so it needs an exact check. The middle row of Figure 1 could then read "Open, demands respond to sales as before", and the main figure would illustrate the main result.

The 80/83 example would remain for the one job only it can do, showing a gain without a change of decision. The A.4 market would stay in the appendix as the construction behind the proof.

### 3. Rewrite the introduction around the demand, the mechanism and the results (X-02, X-05)

Explain the demand when it first appears (L31):

> After the election Washington may condition service on a concession. It could require Brazil to tighten inspections of Chinese cargo and suspend access if an audit fails. I call the concession alignment. Administrations differ in how much they value it, and buyers sign before knowing which one will take office.

State the contribution by the fourth or fifth paragraph:

> Beijing pays to avert a concession. A cheaper fallback lowers what Brazil would give up to keep American service. If Washington still asks, Beijing has bought a smaller concession. If Washington finds that concession too small to justify the sales at risk, it stops asking, and American service becomes safer. I show that this last step can decide whether Beijing pays, that it can leave American suppliers with more customers and Washington better off, and that a guaranteed rise in American sales always involves it.

Group the literature after the results. Keep Figure 1 in the introduction and move Table 1 to the results.

### 4. Stop after the point has been made (X-06, X-07)

Move Proposition 4(b)-(c), J_C and the local test to A.5. Keep 4(a) as a one-sentence remark beside Figure 3. Move Table 4 and its discussion to an online appendix. Rename the section "What evidence would test the mechanism?" and build it from L432-440, written out as prose. Gather the price, hosting and margin remarks (L208, L270, L293) in one robustness paragraph. This frees roughly two pages for the lemma, the figure and fuller explanations.

### 5. Present the model in standard form and solve it backward (X-08)

Open with the players: "The game has five players: Beijing, a Chinese developer, a unit mass of firms, Washington and the government of the country where the firms operate, which I call the partner." Display the objectives in the model section:

- Partner after a demand: −ca²/2 − (1 − a)p(n)L_j(n)
- Washington's gain from a demand over ordinary service: βa − (1 − a)D(n)
- Beijing: −vA_j, minus (1 + φ)R if it pays for release

Then add a subsection, "Solving the game", that works back from stage 7 and refers to the numbered stages of Figure 2: supplier renewal, exception, concession, demand, first purchase. The present order starts with the first purchase (L131), moves to the exception (L143), then the concession (L147) and the demand (L151), with no signpost.

## Findings

Severity: 0 critical, 8 major, 10 minor.

| ID | Severity | Locator | Criticism | Textual evidence | Proposed correction |
|---|---|---|---|---|---|
| X-01 | major | L141, L151-156, L170, L222 (pp. 5-7). Appendix L609, L622 (pp. 19-20) | The step that drives the paper, a higher threshold for demands at a given share after release, is never stated in the main text. The reader gets the first link at L141, the second in words after Proposition 2, and the third only in the appendix. | L170: "Even at the same share, π_C(n) and π_O(n) can differ." No direction or reason is given. | Add Lemma 1 before Proposition 1, with a figure of T_C(n) and T_O(n) against n and the band of β (Suggestion 1). |
| X-02 | major | L22 (p. 1) | The abstract omits the link between a smaller concession and safer service. As written, the sentence suggests the opposite of what L31 says about demands that Washington maintains. | "It can make American service safer by reducing what a partner would concede to avert a cutoff." | Say that Washington then stops asking. Replacement abstract under ME2. |
| X-03 | major | L53-61 (p. 3), L283-285 (p. 9), L921 (p. 30) | The main figure illustrates the prior rule, while the abstract and Proposition 3 emphasize the closed schedule. The headline comparison has no figure or table. | L56: "Proposition 3 also considers a rule that lets demands respond to sales as before." L921: "It does not test retention under the entire closed schedule." | Check the closed schedule in Figure 1's economy. My hand calculation indicates that it coincides with the prior rule there. Relabel the middle row if confirmed (Suggestion 2). |
| X-04 | major | L224-226, L238, L272, L283-293, L311-336, L397 (pp. 7-12) | The main text uses four numerical economies and switches among them with vague pointers. The parameters of the third appear only in A.4. | L285: "The partner concedes 2/3 with closed weights." L293: "falls short of 4/15 under discretion at every equilibrium". | Use the Figure 1 economy throughout. Keep 80/83 only for Proposition 2 and Table 3 only for Corollary 1. Name each economy when it is used. |
| X-05 | major | L31-47 (pp. 1-2) | The introduction relies on terms it has not explained (alignment, administrations, equilibrium forecasts), states its contribution in the ninth paragraph, and places literature between two steps of the argument. | L37: "at each share sustainable with closed weights, some administrations must abandon their demands even holding sales fixed." | Explain the demand at L31, state the results by the fifth paragraph, then the literature (Suggestion 3). |
| X-06 | major | L340-397 (pp. 11-12), with L230-264 (p. 8) | Proposition 4(b)-(c) is a method for locating equilibrium shares. It follows the multi-country extension, takes most of a page to state and has little political content. Table 2 and "How to check a guarantee" are similarly mechanical. | L342: "Which shares enter the tests in Table 2?" | Move 4(b)-(c), J_C, the local test and Table 2 to A.3 and A.5. Keep 4(a) as a remark with Figure 3, before the section on Beijing. |
| X-07 | major | L399-430, Table 4 (p. 13) | The regression is tied to no prediction of the model, and the text says its regressor measures neither relevant quantity. The abstract and introduction do not announce it. | L430: "Voting distance measures neither beliefs nor μ. Even with a direct measure of μ, a single slope could mask opposite effects". | Move Table 4 to an online appendix. Rename the section and build it on L432-440. |
| X-08 | major | L90-162 (pp. 3-5) | The players are never listed and no objective function is displayed in the model section. Setup and solution are mixed, and the order of the solution is not explained. | L123: "It values domestic firms' net earnings at renewal in the same units as the cost of alignment." The partner's objective is first written at L528 (p. 17), and Washington's ex ante payoff at L202-205 (p. 7). | List the five players, display the objectives, and add "Solving the game" keyed to the stages of Figure 2 (Suggestion 5). |
| X-09 | minor | L22, L25-41, L164-234, L281 (pp. 1-9) | The paper leads with the financing puzzle and then spends its first results section on what sales reveal. The relation between the two questions is not explained. | Section order: "What do American sales reveal about political demands?" (L164) precedes "When does Beijing pay for release?" (L236). | State the hierarchy in the introduction, or reorder as in the table under ME1. |
| X-10 | minor | L226, L228, L268, L307, L383, L395, L440, L452 (pp. 8, 10, 12, 14) | Compressed sentences omit the inference that links them, and several pronouns lack a clear referent. The closing paragraph leaves the direction of change unstated. | L226: "Its decisions coincide with discretionary choices at these two shares even though the thresholds differ." L452: "may still face a different American demand". | Write out the inference. Rewritten L226 under ME3. At L452 say whether the demand is dropped, reduced or newly made. |
| X-11 | minor | L22, L166-170, L226, L274-276 (pp. 1, 6, 8, 9), L831 (p. 27) | Several labels refer to overlapping rules, and "closed rule" is used a page before the closed schedule is defined. The American share is also called forecast, base, customer base and adoption. | L166: "Consider three rules for demands." L226: "imposing the closed rule". L274: "a common rule that preserves the entire *closed schedule*". | Define all rules once, at L166, with the closed schedule as the leading common rule. Use one name per object. |
| X-12 | minor | L90-162, L196, L270, L297, L385 (pp. 3-12) | The notation is heavy, has no summary table and reuses letters. | R is forgone rent, R_A the reduction in alignment and R(n_C) a function. J counts countries and J_C(n) is alignment. π_j is a probability and Π_j a profit. | Add a notation table. Rename the reduction in alignment (for example ΔA) and the number of countries. |
| X-13 | minor | L49-86 (pp. 2-3) | The introduction reports a five-row table of payoffs indexed by μ, which is defined on p. 4, with two rows that differ only between 0.631 and 0.64. | L56: "at a mean valuation of alignment μ = 0.64". | Keep Figure 1 and its paragraph in the introduction. Move Table 1 and L86 to the results. |
| X-14 | minor | L190, L208, L270, L293 (pp. 6-9), and 24 appendix references in the main text | Robustness remarks interrupt the main argument, and frequent pointers to the appendix break the reading. | L293: "If only first-period unit costs rise, Washington still favors release for an increase below 2/39 per customer." | Gather these remarks in one robustness paragraph and cut the pointers that do not support a claim in the text. |
| X-15 | minor | L39, L43-47 (p. 2) | Literature paragraphs list findings without saying what each implies for this model. The arms-trade citations support no claim in the paper. | L43: "Neither arms sales nor alliances measure the value of that extra concession." | Give each group of work one sentence on what it leaves open and how the model answers it. Drop the arms-trade sentences or use them to motivate μ. |
| X-16 | minor | L174-177, L214-220, L299-303, L344-369 (pp. 6, 7, 10, 11) | Formal statements are set in ordinary text, so it is unclear where they end. Definitions and comments sit inside Proposition 4. | L220, "The converse fails", reads as commentary, while L622 calls the example it announces "the remaining claim of Proposition 2". | Use theorem environments. Define n^all, π^req and M_j before the statement and move comments after it. |
| X-17 | minor | L503-505 (p. 16), L599-622 and L831-845 (pp. 19-20, 27), L874-939 (pp. 29-30) | The appendix repeats the setup, splits the proof of Proposition 2 between A.3 and A.5, and files computational checks under "Proofs". The disclosure that examples came from a search appears only on p. 29. | L876: "The synthetic examples in Table 5 were chosen after an exploratory search. They illustrate possibilities and say nothing about prevalence." | Put the whole proof of Proposition 2 in A.3. Move A.7 to the replication material or retitle the appendix. Add the disclosure to the note to Table 1. |
| X-18 | minor | L53, L192, L295, L338, L375 (pp. 2, 6, 9, 11, 12), L65 and L407 (pp. 3, 13), L129, L212, L342, L389, L238-270, L533 | Small matters of form. Forced page breaks leave blank space and separate the discussion of Figure 3 from the figure. The captions of Tables 1 and 4 touch the top rule. "I" alternates with "we", "iff" appears in prose, and one sentence starts with a symbol. | L129: "I compare all admissible forecasts". L212: "Here we impose release in every pair". L533: "$A_j$ is expected additional alignment." | Remove the manual `\newpage` commands, add `\smallskip` after the two captions as in Table 3, use "I" throughout, and write "if and only if" or "exactly when". |
