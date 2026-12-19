# Editorial letter on the formal model

*AI Diffusion under the Threat of Economic Coercion* · 19 December 2026 · Resubmission · 29 pages

## Decision · Minor revision and resubmission

Dear Author,

The revision answers the central question in the previous decision. Suppose Washington can still adjust its demands to the number of customers exactly as it would before publication. Would Beijing pay? In the market in A.4, it would decline. If Washington can also reconsider its demand at a given customer base, Beijing pays. The American supplier gains customers, the partner concedes less and Washington itself prefers publication. Proposition 3 establishes all six strict comparisons across all admissible combinations of continuations on a nonempty relatively open set. The common closed reference makes that political comparison persuasive.

|Dimension|Score|Assessment|
|---|---|---|
|Model design|8.6/10|Strong mechanism with a sharper counterfactual|
|Technical presentation|8.8/10|Clear proof structure with one endpoint definition to correct|
|Exposition|8.5/10|Effective examples whose different sales responses deserve explanation|
|Overall|8.6/10|Minor revision within the present model|

## Assessment of the resubmission

The three independent readers found the changes described in the [response](ressubmissao/ia_diffusion_formal_2026-12-19/resposta.md). Together their tables account for RD-01–03, RTW-01–04 and RX01–05. In particular, A.4 now allows the entire closed schedule and lets each open policy generate its own forecasts. The lower-cost example shows that the two restrictions can give different funding decisions. A.7 properly limits its separate certificate to the prior rule. The port example, the treatment of Chinese commercial returns and the tests conditional on payment address the remaining substantive concerns. I would close all twelve earlier items.

The introduction gives earlier work credit for the possibility of restraint when outside help is available. The paper's distinctive question is why a rival would pay for a substitute that brings the sender customers. It is especially helpful to distinguish the general inference about payment from what an observer could infer in a particular market. Neither an isolated increase in sales nor the availability of outside support establishes the financing result.

I give design priority, followed by technical presentation and exposition, applying the criteria of Dixit (2015), Varian (1997/2016), Thomson (1999) and Board and Meyer-ter-Vehn (2018). The political comparison merits keeping the model. The principal remaining cost to the reader is having to infer from the appendix why the financing result survives a different response to sales from the one motivating the initial example. The overall score is an editorial judgment. Only supported concerns enter it, with overlapping comments counted once.

## Revision priorities

1. **Connect the two markets on p. 10.** In A.4 every failure leads to suspension. More buyers increase the partner's loss and effort. The closed threshold falls, so Washington demands alignment at least as often when sales rise. If sales fall, the old schedule can therefore soften demands. Even then, scheduled alignment exceeds 0.48 at every open root. Starting from two thirds, the reduction falls short of 0.40. At the same original 50% share, discretion removes the demand entirely. Compare this with A.5, where the old rule gives certain demands at 80% and none at 83%. The sign in A.4 belongs to that construction. The neighborhood result concerns six strict comparisons.
2. **Define complete deterrence by probabilities on p. 10.** At the exact lower endpoint of the interval in Proposition 4, the lowest valuation can tie and choose ordinary service. The event has probability zero. Use probability one under closed weights and zero under open weights. Keep the weak endpoint inequalities and the stronger description where strict margins justify it.
3. **Make the task bundle explicit on pp. 3–4 and in A.1.** If units are distinct, say each firm needs the eight common units and a fraction 1−x of the ninth. The current payoff then follows immediately from the premium.
4. **Name what is held fixed in two short passages.** On p. 7, distinguish the absence of a general sales sign from learning that sign after payment in a known market. On p. 8, state that fewer than 80% would buy *given a forecast of 80%*. The 83% equilibrium can then do its intended work. A reminder of the three open forecasts and a brief description of repeat use in the abstract are optional.

## Adjudication

[Evidence for each comment](review-formal-model/bea28718a2bd/adjudication.md) · [Validated record](review-formal-model/bea28718a2bd/adjudication.json) · [Argument contract](argument_contracts/ia_diffusion/bea28718a2bd/argument_contract.md)

- Contract `ia_diffusion:bea28718a2bd:round1` · PASS · JSON SHA-256 `e80657b802c83a4c7e7d9b80a5d8d14f8414293539db4ddfd40de9760a661eaf`.
- Manuscript SHA-256 `bea28718a2bddfe015f76bac15010061ddedec596fe238df216aa2c776a296ce` · PDF SHA-256 `2f9005a8cddac6276fc1d8c3e1f35b96b2fc8aae65f926e665d1b191a33cc30a`.
- **Confirmed** · TW19-01 and RX19-03 concern the same endpoint. TW19-02 concerns task composition. RX19-01 concerns the missing explanation at the point of use.
- **Partial** · D19-01 warrants connecting examples, with no general sign restriction. TW19-03 warrants an optional reminder because the forecasts are already distinct in A.4. RX19-02, RX19-04 and RX19-05 identify local ambiguities concerning conditioning, the price of the alternative and the buyer forecast. The detailed analysis resolves each.
- **Refuted as required corrections** · D19-02 and TW19-04. The fixed-base test already states the need for separate variation. A post-purchase design would require additional assumptions. The example already has a unique descriptive heading in the appendix section cited. Both suggestions were optional and neither affects the score.
- **Unresolved or reserved decisions** · None. All readers found the interpretation faithful. The validated record covers eleven comments, including overlaps.

## Recommendation to the author

I would revise these passages while keeping the game, proofs and treatment of multiple equilibria. The article now has a clear answer to the financing question. State the limits of that answer alongside it. The existence of the region says nothing about how common these markets are, and the country evidence cannot identify the mechanism. No new empirical design or selection rule is needed for the stated result.

This is an internal simulated decision with no designated journal. The readers reviewed the complete manuscript and the response in separate contexts. The exercise does not certify every proof, replicate the cited literature or establish priority across the field. The [reproduction record](ressubmissao/ia_diffusion_formal_2026-12-19/verificacao.md) describes separate checks. The reports below are reproduced in full. The submitted version remains unchanged.

Sincerely,

The formal model editor


---

## Full report · Design

# Model design review (Dixit / Varian / Board)

## Score: 8.6/10

**Recommendation — Minor revision on design grounds.** The paper establishes a politically meaningful financing reversal against a demanding counterfactual. I would retain the model and the main results. The remaining priority is to explain which way the response to sales runs in the example that proves the reversal.

**Review record.** *AI Diffusion under the Threat of Economic Coercion*, 19 December 2026. I read the complete source, lines 1–906 including A.1–A.7, the response letter and both versions of the argument contract. Source line numbers below refer to this submission.

| Identity check | Verified value |
|---|---|
| Contract | ia_diffusion:bea28718a2bd:round1 |
| ia_diffusion.Rmd | bea28718a2bddfe015f76bac15010061ddedec596fe238df216aa2c776a296ce |
| output/pdf/ia_diffusion.pdf | 2f9005a8cddac6276fc1d8c3e1f35b96b2fc8aae65f926e665d1b191a33cc30a |
| PDF length | 29 pages |

**Interpretive fidelity — PASS.** I found no material conflict with the contract. In particular, C14 concerns all pairs under imposed release, C19 limits the inference following payment, and C21 adds the closed schedule to the narrower comparison in C17. C22 establishes existence at a lower cost. The two constructions discussed below have different economic properties, consistent with those scopes.

## The model in one sentence

Beijing decides whether to finance a cheaper fallback before firms choose a supplier, anticipating that the resulting decline in what a partner would concede to keep American service may deter Washington from risking sales and thereby attract customers to the American supplier.

## Type of contribution (Board & Meyer-ter-Vehn)

The primary contribution is a political mechanism connecting a rival's investment to an endogenous market for the sender's service. The strongest secondary contribution is a test for what expansion across equilibrium forecasts reveals about policy at a fixed customer base. The paper builds on outside support and strategic restraint, as acknowledged at lines 39–47. Its distinctive question is why the party financing the alternative can want the sender to lose leverage even as the sender gains customers and welcomes the outcome.

## Assessment by dimension

### MD1. Quality of the question — Excellent

The insurer's first decision immediately makes the puzzle concrete (25–37). The reader can see why a service known to be temporary is still worth buying and why choosing it today carries an opportunity cost. The port example (43, 125) gives a recognizable meaning to the contested political margin. An existing denial of access may leave only a modest additional benefit from tighter inspections. This also explains why the value of further cooperation can vary independently of a partner's strategic importance. The hypothetical status of these examples is appropriate.

### MD2. Simplicity and economy — Adequate

The core game fits in a short statement (90–166). Two dates separate earned revenue from revenue still at risk. A common return to experience isolates the cost of losing the second use, even under free switching. Removing that return sets initial US share equal to the secure share and eliminates the sales reversal (139, 550–556). Removing the cost of an exception eliminates the threat and the motive for payment (160). Making failure always lead to suspension preserves the central financing result (689–725). The exception decision earns its place because it also produces a distinct route to a funded gain without fewer demands in an individual pair (615–617).

The offer game is economically equivalent here to a release choice at a known national cost. Its short treatment earns its space by clarifying why transfers cancel and foreign exclusivity income still matters. The geographical application and inversion exercise are useful, although the former relies on additive country decisions and the latter on additional regularity. Neither is needed to motivate an extra state variable or an equilibrium selection mechanism.

### MD3. Isolation of the mechanism — Excellent, with one interpretive qualification

The cleanest argument is at a common feasible share (141–160, 629–644). Release lowers the partner's loss by \(nd\). An imposed demand can therefore become more dangerous. For risk to fall at that share, sufficiently many administrations must abandon the demand. Positivity of the open residual up to the largest closed root turns this reasoning into a necessary condition at every original equilibrium base. At a single observed pair, the same inference can fail. The 80% to 83% example and the alternative 84% closed reference show why.

Proposition 3 adds the decisive intervention. Each election's demand decision follows the closed schedule, while effort and exceptions are recomputed under release. The prior rule freezes the decision at one closed root. All comparisons share that root. This avoids crediting reconsideration for a change produced entirely by evaluating the original rule at a different volume of sales. The proof also shows that the arbitrary extension below the lowest closed feasible share does no work locally (740).

One distinction matters for interpreting the mechanism. A.4 has \(p=1\) and a **decreasing** closed threshold \(T_F\) (689–694). Consequently the closed demand frequency is weakly **increasing** in sales. A smaller base under the imposed schedule can itself discourage demands. A.5 illustrates the other direction, with demands disappearing as the base grows from 80% to 83% (815–827). Thus A.4 establishes reversal even when Washington can respond to sales. It does not demonstrate that same reversal in an economy where more buyers themselves discourage demands. Neither Proposition 3 nor its proof requires this latter claim. Readers following the intuition at lines 35 and 491 could benefit from an explicit distinction.

### MD4. Richness of insights — Rich

Three results repay the extra structure. First, expected alignment can fall while aggregate private exposure increases (364). Second, identical supplier gains accompany opposite US preferences at 0.63 and 0.68, and including first-period revenue changes Washington's assessment at 0.63 (75–88, 415–419). Third, observed payment can exclude forecasts even though payment conveys no private information and selects no equilibrium (131, 286–290, 659). These are useful distinctions for studying coercion in other recurring service relationships. The distinction between the worst case across all releases and a conclusion conditional on financing is especially valuable where the unreached continuation is unobservable.

### MD5. Contribution type — Strong political mechanism and conditional inference

The political contribution survives the recognition that a patron can discourage coercion and that competition can reassure buyers. The paper asks whether the patron would incur the cost if the sender retained its entire response to sales, and who benefits when this restriction is relaxed. It is important that Beijing values prevented alignment but assigns no further value to changing host revenues (129, 216, 290). The result explains how a purely political benefit can justify payment subject to the fixed commercial loss. Observed real-world subsidies would require evidence on those excluded commercial motives.

The application is broader than open weights. An equally cheap independent hosted service works as well (92). That scope is an advantage for theory, but the traffic regressions cannot discriminate between the proposed mechanism and restrictions already in force. The manuscript recognizes this limit (435–466). The testable restrictions on risk and experience are more informative for this mechanism than the sign of a country correlation.

### MD6. Construction and development — Mature

The worked market precedes the general model. The distinction between predicted purchases at a fixed risk, an imposed decision and a discretionary response is essential to the logic of Figure 1. The move from that example to a general theorem is disciplined. A.4 uses a separate construction with strict margins, permits emerging roots and varies the shock laws. A.7 explicitly limits its region around Figure 1 to the prior rule. The low-cost variation in A.4 explains why the stronger comparison needs its own proof. Proposition 4 provides a way to recover all shares when mandatory demand has a unique share, leaving the core result independent of discretionary uniqueness.

## Response letter assessment

| Item | Design disposition | Evidence |
|---|---|---|
| RD-01 | Resolved | Lines 298–315 and 663–740 specify the interventions, common reference, and all-continuation comparison. The lower bound on scheduled alignment exceeds 0.48, so the reduction from \(2/3\) falls short of 0.40. Under discretion alignment vanishes and Washington gains \(2/75\). Five strict margins suffice because profitable financing implies a reduction in alignment. Lines 742–744 demonstrate payment at a scheduled root at cost ratio 0.09. Lines 888–906 keep the separate illustration within its stated scope. |
| RD-02 | Resolved | Lines 43 and 125 distinguish the existing policy from the additional effort at issue and explain why effort can matter even after a failed audit. |
| RD-03 | Resolved | Lines 129, 216 and 290 identify the restriction on commercial benefits and its role in interpreting payment. |
| Political contribution | Adequately delimited | Lines 39–47 and 493 distinguish prior arguments about outside assistance from the rival's willingness to finance reliability in a market where firms buy before political demands. This assesses the positioning as written. |
| Overlapping issues in RTW-01, RTW-02 and RX03 | Resolved for design | Lines 230–252, 282–290, 329, 489–491 and 659 specify the conditioning event, the nonempty funded subset and the scope of a worldwide guarantee. The switching administrations may differ across original bases. |

## Overall design verdict

The paper has a coherent answer to a substantive political question. Its strongest contribution is the financing comparison with the entire closed response to sales preserved. The result is robust across admissible continuations in a relatively open region. This is an existence claim about a region of primitives and gives no measure of its prevalence. The evidence for a universal inference from sales is deliberately more demanding than the evidence for one possible gain. I see no reason to reopen the equilibrium concept or expand the model.

## Constructive suggestions

1. **D19-01 — Clarify the direction of the sales response (priority, minor).** At lines 307–315 explain that in A.4 fewer buyers make the partner less willing to concede, so demands can become less frequent as sales fall. Even allowing this response leaves too much alignment for Beijing to pay. Refer to A.5 for the distinct case where more business discourages demands. This would connect the two examples without requiring another theorem.
2. **D19-02 — Make the fixed-base test concrete (optional).** At lines 481–483 distinguish offers made before procurement from independent variation in access after initial purchases but before the demand. The latter could hold the installed base fixed if the first purchase was not made in anticipation of differential access, the allocation has the relevant threshold composition, the base is feasible under both policies and hosted experience carries over to the local copy. Even then the comparison concerns that base. It cannot establish the universal guarantee by itself.

**Limits.** This is a conceptual design review of the supplied source and response. I checked the stated artifacts and traced the relevant analytic arguments. I did not run replication code, independently reconstruct the figures or country data, conduct a literature priority search, or certify every proof step. The judgments about novelty concern the distinction drawn in the manuscript.


---

## Full report · Technical presentation

# Technical presentation report (Thomson / Board)

## Score 8.8/10

**Recommendation — minor revision.** A reader can reconstruct the government decisions, buyer forecasts and funding tests from the text. The strongest feature is how the paper teaches the difference between comparing two equilibrium shares and asking what would change at the same share. The main correction concerns a quantifier in the definition of complete deterrence. A small clarification of the production example would also make the derivation of the buyer's payoff self-contained. Neither change calls for a new equilibrium calculation.

**Scope and identity.** I read the full source, including A.1–A.7, the 19 December response and both versions of the argument contract. I checked the 29-page PDF's identity and inspected the rendered figures on pp. 3, 4 and 13 and their surrounding presentation, including p. 12. Source line numbers below refer to this version.

| Object | Verified identity |
|---|---|
| ia_diffusion.Rmd | bea28718a2bddfe015f76bac15010061ddedec596fe238df216aa2c776a296ce |
| output/pdf/ia_diffusion.pdf | 2f9005a8cddac6276fc1d8c3e1f35b96b2fc8aae65f926e665d1b191a33cc30a |
| Contract | ia_diffusion:bea28718a2bd:round1 |

**Fidelity.** I concur with the contract's substantive reading, including C14's comparison on the overlap under a guarantee, C19's restriction after observing payment and C21's shared closed reference. C15 and the reconciliation of endpoint ties follow Proposition 4 and A.5 accurately. The prose at line 309 departs from that precise reading, as detailed below. I found no material conflict requiring a different interpretation of the theorems. I checked derivations against the manuscript and illustrations as a reader. I did not run the replication scripts, independently isolate all roots, audit the empirical inputs or verify the literature claims.

## Model structure

Beijing offers a transfer for publication to a developer that can refuse. A continuum of firms privately know their permanent needs and buy once before a public election. Initial service is delivered and the share is public. Washington observes the value of alignment and chooses ordinary access or certification. The partner trades off effort costs against national losses. Only after failure does Washington learn the independent political cost of an exception and compare it with the second margin at risk. Firms then observe access and choose again, with a common return to repeating a supplier. Washington values sales and alignment net of exception costs. Beijing values avoided alignment net of lost exclusivity and financing costs. Equilibrium combines sequential optimality, correct aggregate forecasts and a common forecast across histories within each access regime. A.1 supplies beliefs for unexpected shares. In the interventions only the demand decision can be imposed. A forecast pair supports its own optimal funding choice.

## Scorecard

| Dimension | Verdict | Reason |
|---|---|---|
| D2 Model presentation | Adequate | A single compact setup on pp. 3–5 introduces incentives in decision order, though one task-composition assumption remains implicit. |
| D3 Notation | Adequate | The distinction among four probabilities rewards the reader, with a few local overloads in the appendix. |
| D4 Definitions | Needs improvement | Complete deterrence has a literal universal definition on p. 10 and a probability definition on p. 12 that can differ at an admissible endpoint. |
| D5 Statements | Excellent | The four propositions distinguish necessary conditions, counterexamples, existence on a region and all-root claims. |
| D6 Proofs | Adequate | A.4's named steps are particularly effective, while the last part of Proposition 2 is harder to locate in A.5. |
| D7 Figures | Excellent | A quantified comparison, a timeline and an inversion diagram each perform a distinct analytical job. |
| D8 Assumptions and logic | Excellent | Local restrictions accompany the claims needing them, and examples show what fails when a restriction is dropped. |
| D9 Examples and applications | Excellent | The repeated insurer example, changing the closed reference, and the low-cost variant of A.4 distinguish easily conflated claims. |

## Detailed assessment

### TW19-01 · Define complete deterrence by probabilities throughout

**Diagnosis.** Line 309 says “every administration demands alignment with closed weights and none does after release.” Lines 388–395 and 770–774 allow equality at the electoral support endpoints. In the economy of Table 1, take the **exact** mean $\mu=L_F$, with $L_F<K_O$ by Table 5. Proposition 4 admits the pair $(r_F,B_O)$. At the lowest closed valuation, $\beta=L_F-e=T_F(r_F)$. By the tie rule on line 131, that administration chooses ordinary service. Its probability is zero, so $\pi_F=1$ still holds.

**Impact.** A reader applying the first verbal definition literally could exclude the lower endpoint from the existence interval. The expectation calculation, the weak inequalities in Proposition 4 and the proof remain correct under the probability definition. The illustration at 0.63 has strict separation and can retain its stronger wording.

**Revision.** At line 309 use “Under complete deterrence, Washington demands alignment with probability one under closed weights and with probability zero under open weights.” The endpoint reminder at line 388 then has exactly the intended role. This follows Thomson §4 on giving a concept a single unambiguous definition.

### TW19-02 · Specify the bundle of work in the buyer example

Lines 94 and 546 give nested technologies and the size of each firm's task. If the units represent distinct subtasks, these counts alone leave open which units each firm needs. The implied calculation uses all eight common units and $1-x$ of the extra unit. State that composition in one sentence, or specify that the units are interchangeable capacity. Then the incremental savings $1-x$ less the premium $1-B_j$ give $g=B_j-x$ directly. This is a clarification of the microfoundation. The solution already uses the intended $g$ consistently. See Thomson §4 on defining objects before deriving their implications.

### TW19-03 · Connect the financing statement directly to the four forecasts

Lines 298–305 give the exact economic comparison and correctly require one closed reference. A.4, lines 663–677, explicitly introduces the quadruple and shows why the three open shares may vary independently conditional on that reference. A short sentence before the display on p. 10 would bring that logic forward. For example, “Fix one closed equilibrium and choose one feasible open forecast under each rule. Each of the three alignments below uses the forecast for its own rule.” This helps a reader resist evaluating all three alignments at the discretionary share. The display permits a retention tie. Proposition 3 establishes strict retention. Preserve that difference. See Board and Meyer-ter-Vehn on defining the comparison before stating the result.

### TW19-04 · Give the counterexample a direct appendix locator

The prose generally introduces the economic comparison before the algebra. In particular the five signed margins at lines 730–740 make the sixth conclusion transparent. The longer proofs use descriptive steps in place of numbering, and the switch back to prose makes their endpoints clear. This is a qualitative assessment of the balance between prose and mathematics. I did not compute a word fraction. One navigation difficulty remains. A.3 sends the reader to A.5 for the final claim of Proposition 2, where the example follows the inversion and density proofs. Add “A.5, Expansion under an unchanged decision rule” at lines 244 and 648 or give the example a separate subheading and anchor. See Thomson §5 on proof structure and locating the steps that establish each claim.

### Figures, examples and assumptions

Figure 1's caption explicitly distinguishes imposed release from the share under actual retention. Figure 2 makes the timing of information and the safe first margin easy to check. Figure 3's magnified endpoint prevents a false extra intersection at 0.620. The three solutions in panel B support the inference after payment. The contrast between 80% and 84% at one open forecast illustrates why conditioning on payment matters. Table 3 separates equal national buyer masses from the single worldwide financing cost. The evidence section separates descriptive associations from planned tests and states the treatment conditions needed for the exact private effect. An extra diagram would add little.

## Notation inventory

Grouped by role. “First” identifies the main definition or, for local proof symbols, the first relevant block. Symbols suppressed within one policy retain their indexed meanings.

| Symbol | Meaning | First | Used in | Issue |
|---|---|---|---|---|
| $j,F,O$ | Access regime, closed and open | 92–94 | All results | Defined in words |
| $x,9-x,g,B_j,h,d$ | Private type, needs, current advantage, secure share, repeat benefit, competitive loss | 94–100 | Buyer choice, A.1–A.7 | TW19-02 |
| $n,n_j,n_2$ | Initial share, own equilibrium share, conditional second share | 111, 166, 560 | All results, off-path play | Distinct off path |
| $\tau,R,\phi,C,v$ | Transfer, lost exclusivity, financing rate, national cost, value of avoided alignment | 92, 129, 216 | Funding, A.3–A.4 | $R_A$ is a different quantity |
| $\beta,\mu,\varepsilon,G,Z$ | Valuation, mean, shock, electoral CDF, exception cost | 112–127 | Political choices, P1–P4 | Independent shocks clear |
| $a,c,m_1,m_2$ | Effort, cost coefficient, two sales margins | 125–129 | Payoffs and continuations | Only second margin exposed |
| $q,f(q),\mathcal L_j$ | Overall cutoff risk, buyer adjustment, partner loss | 135–145 | Fixed points and tests | Clear |
| $p,D,a_j,T_j$ | Cutoff after failure, expected failure cost, effort if pressed, demand threshold | 147–160 | P1–P4 | Infinite threshold handled |
| $\pi_j,Q_j,q_j,A_j$ | Demand frequency, risk under imposed certification, unconditional risk, expected alignment | 158–160 | All comparisons | Conditioning explicit |
| $S_j,I_j,E_j(\mu)$ | Residual, feasible interval, equilibrium set | 162–166 | P1–P4 | Own-root convention helpful |
| $\pi(n),\lambda,N(B,\lambda)$ | Common frequency schedule, constant frequency, induced unique share | 173–180 | P1, A.2, A.4 | Last requires uniqueness |
| $\Delta n,\Pi_j,R_A,\delta,U_j,V_j$ | Share change, supplier profit, alignment reduction, target, US payoff, option value | 195–222 | Tables 1–3 and proofs | Clear |
| $n_F^+,z,X_j^\pm,n_j^\pm,R_A^\pm$ | Largest closed share, gain target, extrema by outcome | 248–282 | Table 2, A.3 | Extrema may occur at different roots |
| $P,S,D,A^P,A^S,A^D$ | Prior, schedule, discretion and corresponding open alignments | 298–305 | P3, A.4 | Superscript $D$ distinct from failure cost |
| $r_j,\alpha_j$ | Mandatory share and its effort | 309, 372, 704, 833 | P3–P4, A.4–A.7 | $r_F$ initially pair-specific |
| $J,i,\omega_i,\mu_i,\beta_i$ | Market count, index, buyer fraction and national valuations | 321–327 | Corollary 1 | Market labels A and B local |
| $e,w_j,M_j,G^{-1},L_j,K_j$ | Half-support, required frequency, inverse mean curve, quantile, endpoint means | 372–388 | P4, A.5–A.7 | $L_j$ differs from $\mathcal L_j$ |
| $J_F,\mu^*,\rho$ | Closed alignment on the inverse curve, US preference cutoff, density bound | 411–419, 794 | A.5–A.7 | Separate from market count |
| $B,B_1,B_2,I_B,a_B,P_B^{\rm req},P_{B,\lambda}^{\rm act}$ | Generic secure shares and fixed-frequency survival ratios | 588–603 | A.2 | Local |
| $S_j^\pi,E_j^\pi,\bar q,k,t,H$ | Imposed residual and roots, risk ceiling, multiplier, share gap, uniform upper bound | 611–646 | A.2–A.3 | Later local reuse |
| $u,w,b^P,b^S,b^D,b^*,k$ | Imposed open shares, gross benefits, larger imposed benefit, rule index | 663–677 | A.4 | $w$ later denotes frequency in A.5 |
| $S_n,S_\mu,\mu_1,\mu_2,t,\ell,[l,u],\omega_L,\omega_M,\omega_H$ | Derivatives, comparison means, share gap, per-buyer loss, brackets, group weights | 760–835 | A.5 | Local roles stated |
| $P,H,P_b,b,n_0,s,t$ | Rational numerator and denominator, sign polynomial, threshold, origin, sign and transformed variable | 851, 896–904 | A.7 | Local reuse only |
| $N$, CI, HC3 | Sample count, confidence interval, variance correction | 451–460 | Table 4 | Context separates $N$ from the share function |

## Result-by-result assessment

| Result | Context and statement | Proof and intuition | Takeaway and limits |
|---|---|---|---|
| P1, 178–187 | Fix frequency under the exception-ratio restriction. | A.2 compares required and available survival per buyer, including capped effort. | Preserving share requires fewer demands at the respective equilibria. A decline can be too small. |
| P2, 230–252 | Impose publication and compare every pair. | A.3 uses residual signs and the ordering of conditional risk. A.5 supplies the unchanged-decision example. | A guarantee needs a positive mass of switches at each closed root. One gain need not. No ratio condition. |
| P3, 298–315 | Compare the prior rule, closed schedule and discretion with a common closed equilibrium. | A.4 bounds scheduled effort times frequency at every root and uses compactness under perturbation. | All six strict conclusions coexist on a relatively open set. Complete deterrence and uniqueness need not persist. |
| Corollary 1, 321–364 | One publication across additive markets with a common election. | A.4 separates decisions by market and constructs opposite effects. | One national guarantee is necessary for a global guarantee. The financing sum pays one cost. |
| P4, 370–419 | Order extremes first, then recover the set under stronger assumptions. | A.5 inverts required risk and adds the endpoint branches. Figure 3 illustrates the count. | Extreme shares weakly fall with valuation. Complete deterrence in some pair and all pairs has different tests. TW19-01 concerns the earlier definition. |

## Response letter check

| Items | Finding in this version |
|---|---|
| RTW-01, RX02 | Addressed. Lines 489–491 condition exceptions on failure and locate the national implication at each original equilibrium. |
| RTW-02, RX03 | Addressed. Lines 230, 242–246, 258–290 and 659 separate imposed, realized and conditional effects. The strict funding set can lack compactness, so the direct test matters. |
| RTW-03 | Addressed. Lines 431 and 788–829 use density 10 and show failure of the necessary inequality at 80% alongside a possible gain. |
| RTW-04 | Addressed. Lines 372 and 409–411 identify uniqueness under mandatory demands. |
| RD-01, RX04, RX05 | The technical content is present at 298–315, 366–407, 663–744 and 888–906. A.4 carries the schedule result. A.7 explicitly limits its separate certificate. |
| RD-02, RD-03, RX01 | Lines 33, 43, 129, 290 and 296 support the letter's descriptions of the additional concession, hosting-income restriction and prior forecast. |

## Prioritized suggestions

1. **TW19-01** Align the definition on p. 10 with the endpoint convention in Proposition 4.
2. **TW19-02** State which eight units of work every firm needs.
3. **TW19-03** Optionally introduce the three separate open forecasts in the main text.
4. **TW19-04** Optionally point directly to the embedded Proposition 2 example.

The response resolves the technical items it lists. The two recommended clarifications above concern the current wording. The assessment is limited to technical presentation.


---

## Full report · Exposition

# Model exposition report (Varian, Thomson, Board and Meyer-ter-Vehn)

*AI Diffusion under the Threat of Economic Coercion* · Formal resubmission · 19 December 2026

## Score 8.5/10

**Recommendation on exposition alone — Minor revision.** The paper makes its hardest inference intelligible. A fall in demands as American sales grow can occur under an unchanged policy schedule. Growth across every equilibrium comparison given release requires some administrations to change decisions at each original equilibrium share. The most useful remaining revision would explain why the example proving the financing result works even when the closed schedule slopes in the opposite direction from the intuition on page 1.

## Artifact and fidelity

I read the full source, lines 1–906, including A.1–A.7, the response letter, and the Markdown and JSON records of contract **ia_diffusion:bea28718a2bd:round1**. All 15 entries in the contract manifest passed SHA-256 verification. The source digest is **bea28718a2bddfe015f76bac15010061ddedec596fe238df216aa2c776a296ce**. The 29-page PDF digest is **2f9005a8cddac6276fc1d8c3e1f35b96b2fc8aae65f926e665d1b191a33cc30a**. I checked pagination against the extracted text and inspected rendered pages 3, 4, 9, 10 and 13, including all three figures. Locators below refer to this version.

**Fidelity verdict — PASS.** I found no material discrepancy between the paper and the contract. C13 concerns respective equilibrium shares under the exception condition. C14 concerns a fixed original share and requires no such condition. C19 separates imposed publication, realized outcomes and inference after payment. C21 and C22 use one closed reference and allow three different open forecasts. A.7 bounds the prior-rule comparison only. The wording issues below concern how a reader might interpret the prose. The formal statements or their nearby qualifications settle them.

## Assessment by dimension

### ME1. Structure — Excellent

The paper starts with a buyer's decision, shows a market in which both governments favor release, then introduces the game. Figure 2 on page 4 places the election after delivery and the exception after failed certification. The reader can see why the first margin matters to Washington before an election but drops out of the enforcement decision. Proposition 1 arrives on page 6, the inference from guaranteed growth on page 8 and the financing result on page 10. The worldwide extension follows on page 11. The paper has earned the detailed exercise of recovering equilibrium shares by the time it asks for it on page 12.

The strongest structural choice is to revisit the same 83% open forecast on successive pages. A different closed reference changes the commercial comparison on page 8 and Beijing's incentive on page 9. This order explains why the financing test must keep the reference fixed across rules. I would preserve it.

### ME2. Introduction — Very good

The claims processor faces a real decision even if suspension is certain. Today's work has value and starting with China would teach the firm to use its fallback. The two-date reasoning precedes any algebra. Lines 29–37 explain why cheaper Chinese service can make a maintained demand more dangerous while making a demand less attractive to Washington. The supplier's gain of 0.99 percentage point has an explicit denominator and a transparent decomposition.

Lines 39–47 give existing work credit for strategic restraint, outside assistance and the value of inviting competition. The paper's own question is sharpest in line 41. A rival chooses whether to pay before purchases. The sender can subsequently reconsider a demand at given sales. The rival may be willing to pay only if the sender retains this discretion. The port example distinguishes the value of existing cooperation from the value of a further concession. The abstract could convey more of the distinctive buyer mechanism in one sentence (RX19-04).

### ME3. Writing and style — Good

- **Voice and pace.** Short questions at lines 25, 35, 228 and 368 elicit distinct economic or political questions. The main text usually introduces a formula by naming the decision it describes. The more compressed sentences beginning with symbols occur mainly in proofs, for instance line 572.
- **Terms.** Lines 147–160 separate suspension after failure, suspension if a demand is imposed, and overall risk. Lines 204–208 distinguish conditional effort from expected alignment. The verbal definition of complete deterrence needs the same precision at support endpoints as the probability statement on page 12 (RX19-03).
- **Scope.** The broad claim about payment on page 7 needs a qualifier to fit the inference on page 9 (RX19-02). The 80% example would benefit from naming the forecast held fixed in the sentence about buyer response (RX19-05).
- **Footnotes and appendix.** The note on page 14 records the scale of diplomatic distance. The appendix uses descriptive headings and short explanations. The outline at line 679 and the economic interpretation of the bound at lines 719–723 are especially helpful. The economic direction of the closed schedule in that proof deserves a place in the main text (RX19-01).

### ME4. Length and stopping point — Appropriate

The main argument occupies 16 pages. The conclusion returns to the first sale and the cost of enforcement. The worldwide extension explains why the local effect need not pay for publication by itself. The share inversion shows how to find the full set needed for the earlier tests. Both extensions serve the political question. The country evidence is less central, but the equal 25% outcomes in Table 3 give the section a purpose. A cross-sectional comparison can miss opposite changes. The limitations on pages 14–15 and A.6 keep descriptive data, proposed experiments and model predictions distinct. I see no need for another extension or an equilibrium selection exercise.

### ME5. Examples and intuition — Excellent, with one missed opportunity

Figure 1 and Table 1 distinguish share, profit, political influence and national preferences. The figure labels both open rows as conditional on publication and its caption states the outcome if the prior rule actually governs financing. Figure 3 makes the endpoint solutions visible. The inset resolves a near intersection in panel A. Panel B and the text at line 407 let readers connect three equilibria to the single forecast consistent with payment at $\mu=0.70$.

The most revealing contrast across examples lies in A.4 and A.5. In A.5, greater sales can insulate the partner from demands along the original rule. In the A.4 construction, every failure leads to suspension and the closed demand threshold falls with sales. There, demands become weakly more frequent along the closed schedule. Both examples fit the model. Describing their difference would help readers see what American discretion adds.

## Check of the response letter

| Response | Finding in this version |
|---|---|
| RX01 | Addressed. Page 1, line 33, says the attainable concession can be too small to pursue. Figure 1, lines 58–63, 296 and 880 attach 0.1413 to the imposed demands with their own buyer forecast. |
| RX02 and RTW-01 | Addressed. Lines 489–491 specify an exception after failed certification and identify at least one national guarantee. The phrase “at each original equilibrium share some administrations” allows the identities to vary. |
| RX03 and RTW-02 | Addressed. Lines 230–252, 258–290 and 627–659 distinguish the three comparisons. The direct test on the funded subset avoids relying on an attained minimum there. No probability over pairs is assumed. RX19-02 concerns an earlier sentence. |
| RX04 and RX05 | The stated changes are present. A.4, lines 663–677, defines three gross benefits against one cost. The heading and opening question at lines 366–368 identify the recovery problem. Lines 402–407 connect panel B to financing. |
| RTW-03 and RTW-04 | Present in the stated scope. Lines 431 and 815–829 explain why failing the local bound can coexist with an open share of 83%. Lines 372 and 409 distinguish uniqueness under mandatory demands from uniqueness under discretion. |
| RD-01 through RD-03 and political framing | The promised explanations appear at lines 43, 129, 290, 298–315, 663–744 and 888. The lower-cost case asserts payment at an admissible scheduled root. The Figure 1 exercise has a narrower scope. Lines 39–47 delimit the contribution. I assessed the exposition of these claims. |

## Overall verdict

The paper gives a political science reader a way to ask what observing a sale or payment reveals about a government's decision. It also makes clear why a guarantee draws on counterfactual forecasts that payment might rule out. The remaining changes are local. The score reflects the distance between the main intuition and the example proving Proposition 3, and a few avoidable ambiguities in the language of inference.

## Five prioritized suggestions

1. **RX19-01 · Explain the direction of the closed schedule in the proof example.** Page 10, lines 305–315, and A.4, lines 689–723, 742–744. Page 1 quite reasonably describes how higher sales may discourage a demand. In the construction supporting the stronger result, the closed frequency is weakly increasing in sales. Add after the bound on alignment, “In this example Washington always cuts service after failure. As sales rise, the partner stands to lose more, and Washington demands alignment at least as often along its old schedule. With the cheaper fallback, Washington instead drops the demand even at the original 50% share.” This clarifies why the discretion comparison matters even when the old schedule works differently from the opening intuition. The sign belongs to this construction.
2. **RX19-02 · Qualify the inference from payment.** Page 7, line 216, says payment alone says nothing about the sign of sales. Page 9, lines 288–290, gives a market in which observing payment reveals the sign. A precise bridge would read, “Across markets, payment has no general implication for the sign of the sales change. In a specified market it can rule out some forecasts.” Table 2 then supplies the test.
3. **RX19-03 · Use probabilities in the definition of complete deterrence.** Line 309 says “every administration” in the closed regime. Lines 388–395 include the case $\mu=L_F$, where the lowest draw can tie, choose ordinary service and carry zero probability. Write “Under complete deterrence, Washington demands alignment with probability one under closed weights and with probability zero after release.” Keep the stronger wording where strict inequalities in a particular example justify it.
4. **RX19-04 · Give the abstract the buyer's reason to care.** Line 22 explains the political channel but leaves the cost of switching implicit. Consider replacing the opening explanation of switching with “Firms can switch suppliers freely, but only repeat customers keep the benefit of experience. A cheaper Chinese fallback reduces what a partner would concede to preserve American service.” This preserves the common $h$ and avoids suggesting that release lowers a switching fee.
5. **RX19-05 · Separate the response to a forecast from an equilibrium outcome.** Page 8, line 242, says “With open weights fewer than 80% would buy” just before introducing the 83% equilibrium. Replace this with “If firms forecast an 80% American share after release, fewer than 80% actually choose the American service. By continuity a lower open equilibrium exists.” The contrast then makes the logic of the residual visible without another equation.

**Limits.** This is a simulated editorial assessment of communication. I checked the response against the current manuscript. I did not consult earlier reports, rederive every proof, rerun numerical or empirical analyses, independently verify the cited literature or inspect every PDF page visually. The recommendation concerns exposition only.
