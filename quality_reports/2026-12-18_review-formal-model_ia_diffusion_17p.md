# Formal model review · Editorial letter

*AI Diffusion under the Threat of Economic Coercion*  
18 December 2026 · 17-page manuscript · **Minor revision, simulated decision**

The two countries end at 56%. A cross section would miss both the cost of competition in one country and the value of protection in the other. The strongest contribution is to show why, for a given release, Washington's decision can determine the direction of the worldwide change even when American suppliers would lose customers in A and gain them in B under either rule.

## Consolidated assessment

| Dimension | Score | Assessment |
|---|---:|---|
| Model design | 8.5/10 | Strong comparative mechanism. Clarify who supplies the protection that changes a government's incentives. |
| Technical presentation | 8.5/10 | The proof checks support both propositions and both corollaries. Define the margin being compared in the prose as carefully as in the equations. |
| Exposition | 8.5/10 | The two markets make the result memorable. Explain why one country's political valuation changes across illustrations. |
| **Overall** | **8.5/10** | **Retain the game and sharpen the interpretation.** |

The assessment gives design priority over technical presentation, then exposition, following Dixit (2015), Varian (1997/2016), Thomson (1999) and Board and Meyer-ter-Vehn (2018). The independent readers gave identical ratings. I retain them after checking the substantive parts of their comments. Overlaps enter once. Optional extensions and alternative editorial choices carry no penalty. The mechanism is strong enough to justify a focused revision. The paper need not add a stage, select an equilibrium or classify real countries to establish its main claim.

## Priorities for the author

**1. Connect the worldwide theorem to the exact claim readers will remember (D3, X7).** Corollary 2 permits worldwide stagnation under the prior rule. It also permits losses in intermediate markets that turn into gains under discretion. Its broader criterion is correct. To isolate the stronger pattern in Table 2, add this implication within Proposition 2's family, holding release fixed.

$$
g>0,\qquad (w_M+w_H)g<w_Ld<(w_M+w_H)g+w_Ms .
$$

These conditions are necessary and sufficient for a strict worldwide decline followed by expansion with all strict national signs preserved. The two strict bounds compare the national losses with gains before and after the policy response. Their difference requires positive intermediate mass. Only intermediate countries change policy. Their gain under discretion is $g+s=0.16$, so their prior change must be positive as well. This is precisely $g>0$, or $\ell_O<\ell_O^*$ in this family. Low countries then lose under both rules and high countries, if present, gain under both. The left inequality forces some low countries. At the critical loss the previous intermediate change is zero. At 0.36, keeping the same A and B, Washington reverses the intermediate sign too.

For Table 2, with open loss 0.25, equal country weights give $0.036436<0.068<0.16$ after multiplying by two. Keep funding separate. Prior certification given release yields 49.82%. An anticipated rule would make funding unattractive to Beijing, leaving 51.40%. The current note already specifies that both columns condition on release. Its standalone use would benefit from including the latter consequence.

**2. Explain why B moves from 1.50 to 1.38 (X1).** The distinction between market shares and national welfare is sharper than the table suggests. At 1.50 Washington gains 0.0432 in B but loses 0.068 in A. It would oppose this worldwide release by 0.0248. At 1.38 the same firms switch suppliers and Beijing still pays, but Washington sacrifices a cheaper concession and gains 0.004 overall. The joint gains are local to a narrower interval than the market-share comparison, as A.9 already shows. That is a substantive prediction worth moving forward.

**3. Separate the insurer's own fallback from market-wide deterrence (D1, D2, T8).** The commercial evaluation story now explains readiness. A different question is whether one insurer's own backup causes it to sign in the example. At common zero risk, other firms' readiness also protects the untreated insurer. Under the illustration's assumptions on p. 10, the early group is 6.8 points less likely to buy American. The policy comparison gives a 16-point gain because risk changes. At a common 45.6% risk, the private contrast would instead be positive by 4.6 points. Give the opening buyer a market around it. It would also help to say how domestic advocates can observe continued supply after a public failure. The proposed offer comparison should specify coverage and exposure to other assignments before being interpreted as a private effect.

**4. Keep the procurement margin and scope explicit (T1, X4, T2, X2, T6).** At $\ell_O=0.30$ in Figure 2, retaining certification after release raises signatures from 40% to 40.82% but lowers the expected mass served from 21.76% to 20.16% of all buyers. The question about “sales” on p. 5 can have opposite answers. Use supplier choice for the first and contracts served for the second.

Similarly, in the middle bilateral game change only $b_O$ to 0.35. Open certification is still deterred because its minimum threshold exceeds 2. Beijing still gains 0.024. The US share falls from 40% to 35%. The abstract's conditional intuition needs the loss comparison from Proposition 1 or an explicit reference to the leading example. Tie the three regions in the introduction to unique outcomes in the studied family. In particular, 1.80 in Table 1 is intermediate at the lower loss, while 1.80 in Figure 3 is inside the open multiplicity band. State the primitives together near Proposition 2.

## Proof and evidence coverage

A.1–A.4 support sequential choices, existence under continuity, the expansion test and the governments' different objectives. A.5–A.7 support the worked examples, the higher-share/lower-profit counterexample, three closed roots at 1.20, and the constrained policy comparison. A.8 establishes the ordering of the two bands, two roots at each edge and three inside each band. A.9 relies on additive payoffs, unrestricted separate decisions and a single worldwide cost. A common election does not invalidate separability conditional on the draw. Relaxing these conditions would require a different argument.

[Independent checks](review-formal-model/aeac0f15a667/checks.md) include 221 loss settings, the closed case, Table 2 and the referee counterexamples. Finite checks complement the analytic argument. The six sets of estimates, intervals and sample sizes in Table 3 match the processed CSV after rounding. The outcomes are a thresholded change for RAND and a thresholded level for Microsoft. Neither measures procurement of the same task or the political value of a concession. Direct evidence on demands and concessions remains necessary. I did not reconstruct the maps, reestimate the regressions, execute the proposed experiment, verify historical priority or conduct a machine-checked proof.

## Comparison with the 12-page round

The [earlier letter](2026-12-18_review-formal-model.md) assessed source 3f14e1996f49. The [reconstructed source and diff](argument_contracts/ia_diffusion/aeac0f15a667/revalidation.md) establish the version change. The three new readers had fresh contexts and received neither earlier reports nor scores. Both rounds yield 8.5 and minor revision. The scientific scope has grown.

| Earlier IDs | Disposition in the 17-page version |
|---|---|
| DF1, DF3 | L76–82 supplies sunk evaluation and negligible retention. L240–247 and A.9 count worldwide exclusivity once. The new issue about shared deterrence is distinct. |
| DF2 | Previously optional. Corollary 1 now proves a general criterion under monotonicity. |
| TF1, TF2, XF5 | L141–145 separates support from slope. L201 distinguishes retention from the choice of unsuccessful offer. |
| TF3, TF4, XF2 | A.2 defines profit before differences, L139 states the strictness condition and A.2 uses the buyer threshold. The sales ambiguity concerns a different margin. |
| XF1, XF6 | The abstract now leads with the two countries. L173 explains the interval between the two crossings. |
| DF4, XF4, TF5, XF3 | L323–336 gives the offer estimand and conditional contrast. The abstract no longer promises the empirical exercise. The empirical table is now Table 3 and its definition stays together. Assignment details remain a design choice. |

## Adjudication and recommendation

[Contract](argument_contracts/ia_diffusion/aeac0f15a667/argument_contract.md) ia_diffusion:aeac0f15a667:round1 · PASS. [Adjudication](review-formal-model/aeac0f15a667/adjudication.md) and [validated record](review-formal-model/aeac0f15a667/adjudication.json) document all 19 entries. The record is technically ready for implementation. This review authorizes no edit.

- Rmd SHA-256 aeac0f15a6672a2d7342bb83b46001e4f1e5abdb67a1181526a3d8cd477f4d19
- PDF SHA-256 31c5921f41eba0bb89779e4b21de99d3f78e776f5f6795a19cd642174023f5fb
- Six confirmed comments cover outcome terminology (T1, X4), symbol collisions (T4, X5), dispersed primitives (T6) and the welfare comparison (X1).
- Eleven partial comments concern the opening and observability (D1, D2), the bridge to the stronger result (D3), empirical operationalization (D4), local scope (T2, X2), evaluation points and type distribution (T5, T7), assignment details (T8), headings (X6) and placement of the funding implication (X7). The supported concerns are limited to the issues specified here.
- Two optional proposals are rejected as grounds for a deduction. T3 gives a valid extra interval and X3 suggests a different placement of the election. Neither is required. No unresolved findings remain.

I recommend foregrounding the cross-country comparison. Let the bilateral case explain how the political response works and the worldwide result show when that response is decisive. Preserve the author's decision to characterize multiplicity separately. Further empirical design and institutional detail remain author choices.

The three reports follow verbatim. The adjudication governs the editorial judgment.

---

## Full review 1 · Design

# Model Design Review (Dixit / Varian / Board)

## Score: 8.5/10

The strongest result is that one worldwide decision creates opposite changes in US market shares in countries with identical economic conditions. Washington can determine the direction of the worldwide change even when its response preserves both national signs. The argument works in the stated example. The most valuable revision would identify the exact subset of Corollary 2 that delivers this stronger result.

I read the complete source and the text of the 17-page PDF, including the figures' labels and captions, Tables 1–3 and A.1–A.9. The SHA-256 identifiers match contract `ia_diffusion:aeac0f15a667:round1`. References below give source lines and PDF pages. I assessed the logic of the model and the interpretation of the empirical exercises. I did not reproduce the regressions or check the underlying maps. I found no contradiction with the contract.

## The model in one sentence

Beijing can purchase the worldwide release of a fallback that competes for the same task and reduces the damage of a US cutoff, changing what a partner will concede, whether Washington will demand it, and which supplier firms choose before the election.

## Type of contribution (Board and Meyer-ter-Vehn)

**A political mechanism with a consequential application and a comparative prediction.** The paper puts the decision to fund protection in the rival's hands while the incumbent retains the option to condition access. Washington's valuation of one additional concession varies across partners. This yields a comparison of national markets under the same intervention. The distinction from a supplier inviting a second source and from buyers allocating routine and difficult tasks to different models is clear in lines 37–41 (p. 2). My assessment concerns the intellectual content of this comparison. Historical priority would require a separate literature review.

## Assessment by dimension

### MD1. Quality of the question — Excellent

Why would making a rival product available win contracts for the incumbent? The insurer makes this puzzle intelligible, and the port example gives a political interpretation to the value of *additional* alignment (lines 25–35, p. 1). A reader can understand why a country's general affinity with Washington might be a poor guide to the value of pressuring it. Having two countries end at 56% gives the reader a concrete reason to care about their histories. A cross section would erase the central contrast. The conclusion correctly separates market share from dependence (lines 338–344, p. 10).

**D1 · Moderate · Individual choice and the common policy benefit.** Lines 25–29, 47, 321–334 (pp. 1–2, 10). The insurer appears to sign because it personally obtained a backup. In the main deterrence example, a firm without a backup would also face zero cutoff risk if the rest of the market had already deterred Washington. At that common risk the marginal private incentive actually points toward China. The opening is valid as a comparison of release regimes, and a private insurance effect is possible at positive common risk. Its causal reading matters because the aggregate game gives a single atomless buyer no influence over Washington. State in the opening whether other firms acquired usable copies too, then return to the individual comparison on p. 10.

### MD2. Simplicity and KISS — Excellent

The bilateral primitives, timing, backward induction and first result fit on pp. 3–4 (lines 74–149). The worldwide game adds a single decision with a common cost, preserving a tractable continuation in each market. One can remove the transfer negotiation and substitute a fixed release cost without affecting supplier choice. Keeping the short acceptance step makes clear why the transfer cancels domestically while lost foreign earnings remain (A.4, lines 433–439, p. 13).

Three removal tests help establish the minimum structure. Without a competitive disadvantage from release, secure markets cannot strictly lose US share. Without lower cutoff losses, the same installed base yields the same political incentives under both access regimes. Without Washington's freedom to reconsider certification, the two national signs still differ in Table 2, but the worldwide expansion disappears. The common election shock creates correlated valuations. Given additive payoffs and separate decisions, it introduces no further strategic interaction across markets. I would keep this structure.

### MD3. Isolation of the mechanism — Adequate

A.1–A.2 (lines 387–418, p. 12) distinguish certification, failure and enforcement. The installed base affects both partner exposure and Washington's incentive to enforce. This makes mandatory certification a demanding counterfactual. The partner still optimizes, and Washington still decides whether to grant an exception. Corollary 1 and A.7 (lines 155–179, 488–511, pp. 5–6, 15) show why freezing the cutoff probability can give the wrong sign. At a loss of 0.33 the two benchmarks give US shares on opposite sides of 40%.

**D2 · Moderate · Political credibility of the public condition.** Lines 109–123, 389–405 (pp. 3–4, 12). The interpretation rests heavily on a failed public certification making an exception costly while ordinary service before the demand remains available without that penalty. If maintaining service after failure is costless with certainty, the exception tie rule and positive installed base imply $p=0$, hence $a=0$, $D=0$ and ordinary service. The political channel disappears. The manuscript names a domestic constituency and excludes renegotiation. A short explanation of what its members can publicly verify after failure, and why quietly preserving service then carries a cost, would clarify which coercive institutions fit the argument. The zero-cost limit makes the stakes of that assumption transparent without adding a player.

### MD4. Richness of insights — Rich

Proposition 1 and A.3 (lines 141–149, 422–431, pp. 4, 13) provide a useful benchmark under strong support restrictions. They take the difference in certification decisions across all feasible forecasts as a premise. Proposition 2 and A.8 (lines 209–233, 515–541, pp. 7, 16) do more political work. They derive where each pattern occurs as only the mean value of additional alignment changes. The inverse mapping counts solutions, including the band endpoints. A.6 (lines 476–484, p. 14) demonstrates why selection would even affect funding. The paper wisely leaves these cases separate. The sign in high-stakes countries depends on switching costs, and the three-region classification is established for a particular family.

A.4–A.5 (lines 441–474, pp. 13–14) distinguish contracts, served contracts and political value. Washington can oppose a change that brings the same gain to its firms as one it welcomes. In Table 2 the joint gains are possible, with a small Washington surplus of 0.004. A.9 specifies the narrow interval in which that preference persists as B's valuation changes. The national share contrast survives beyond that interval.

**D3 · Moderate, highest priority · Exact scope of the worldwide result.** Lines 22, 260–280, 549–560 (pp. 1, 8, 17). Corollary 2 establishes when reconsideration is indispensable to strict worldwide expansion. Its inequalities also cover a change from a national loss to a gain in every intermediate market. The example correctly establishes the stronger possibility in the abstract. The general distinction takes one additional step. Within Proposition 2, strict worldwide contraction followed by expansion **with unchanged strict national signs** occurs exactly when

$$
g>0,\qquad (w_M+w_H)g < w_Ld < (w_M+w_H)g+w_Ms .
$$

Indeed, a worldwide reversal requires $w_Ms>0$. Only intermediate markets change policy, and their gain under discretion is $g+s=b_O-r_F>0$. Their gain under the prior rule is strictly positive exactly when $g>0$, equivalently $\ell_O<\ell_O^*$ here. At equality in the loss threshold the prior local change is zero. The strict left inequality excludes worldwide stagnation. Table 2 satisfies both refinements. This argument holds release fixed. For actual funding under discretion, apply Beijing's separate gain test. When Beijing anticipates the prior rule in Table 2, the outcome is retention at 51.40%. The 49.82% share answers the conditional question.

### MD5. Type of contribution — Strong comparative political economy

The same reasoning can travel to a rival funding a locally operable substitute for a service subject to political conditions. Portability requires a usable fallback after a cutoff, genuinely costly short-notice switching, a public condition with some credibility and country-specific discretion. The political prediction concerns changes in procurement for an existing task. The RAND change measure and Microsoft level measure in Table 3 concern different outcomes (lines 284–315, p. 9). The paper treats them as descriptive, notes the uncertainty after exclusions and explicitly rejects equating voting distance with the marginal value of pressure.

**D4 · Minor · Empirical discriminator for the country comparison.** Lines 286–290, 315, 321–336 (pp. 9–10). The proposed experiment specifies the early-offer comparison carefully. The country-level test gives less guidance on how to distinguish low from intermediate stakes when both end with ordinary service. Specify one observable comparison using the paper's own port example. Record an outstanding US request before release, whether the partner would grant it anyway, and whether certification for the same service is subsequently withdrawn in a market with a verified fallback. Compare procurement changes with a market already receiving ordinary service. Such evidence would help distinguish the hypothesized political sequence from substitution alone. It would still require an argument about concurrent shocks to identify causality.

### MD6. Construction process — Mature

The paper moves from a worked market to a bilateral game, a constrained policy experiment, variation in political stakes and a single worldwide offer. Table 1 varies willingness to pay for alignment in separate games. Table 2 makes a genuinely different comparison by exposing a country that would never motivate funding alone to a release financed for another country. A.9 (lines 545–560, p. 17) explains why national continuations remain separable and counts the worldwide cost once. This progression looks deliberately refined. The final experimental illustration returns to the starting buyer and supplies a useful check on how the story should be told.

## Overall design verdict

The core comparison is credible as a conditional theoretical result. Its strongest contribution is the coexistence of opposite national effects, identical final shares and a politically decisive response at the worldwide level. The manuscript already contains the elements needed to delimit that result sharply. The design does not require a larger game or a rule for choosing among equilibria.

## Constructive suggestions

1. State the strict, sign-preserving case immediately after Corollary 2 and keep the funding decision separate (D3).
2. Explain whose backup changes the insurer's incentive when Washington abandons certification (D1).
3. Use the costless-exception limit to motivate the public certification institution (D2).
4. Connect the port example to a concrete comparison of political demands and procurement before and after release (D4).

---

## Full review 2 · Technical presentation

# Technical presentation review (Thomson / Board)

## Score 8.5/10

**AI Diffusion under the Threat of Economic Coercion.** Both propositions and both corollaries follow under their stated hypotheses. The strongest result is the combination of opposite national responses and an aggregate reversal even when neither national response changes sign. Table 2 establishes this possibility. A small addition to Corollary 2 would tell readers exactly when it holds. The most consequential wording issue is the meaning of sales. Within Figure 2 itself, more firms can sign contracts even as fewer contracts are served in expectation.

I checked the complete source `ia_diffusion.Rmd` (SHA-256 `aeac0f15a6672a2d7342bb83b46001e4f1e5abdb67a1181526a3d8cd477f4d19`) and the 17-page PDF (SHA-256 `31c5921f41eba0bb89779e4b21de99d3f78e776f5f6795a19cd642174023f5fb`). The locators below use source lines and printed pages. I read the text of all pages, inspected the rendered figures and Table 2 on pp. 3, 5, 7 and 8, and checked the mathematics by derivation and substitution. This review concerns the statements, proofs and interpretation. It does not replicate the regressions, audit external sources, or certify every rounded digit by computation. Contract `ia_diffusion:aeac0f15a667:round1` accurately delimits C01–C12. No finding below overturns a contracted theorem.

## Model structure

Beijing decides whether to offer a domestic developer a transfer for release. The developer trades the transfer against foreign exclusivity income. A unit mass of firms privately observes relative costs, sees access, and simultaneously chooses a supplier for an existing task. Political exposure depends on the publicly known US share. After a public election draw, Washington trades commercial earnings against extra alignment, choosing ordinary access or certification. The partner trades a convex concession cost against expected suspension losses. Only after failure does Washington learn the cost of an exception and decide whether to suspend. Beijing counts domestic income, fiscal costs and concessions. Sequential optimality after public histories, rational aggregate forecasts taking the aggregate as given, identical forecasts under identical access, and stated tie rules support backward induction followed by a fixed point for each access regime and a transfer decision for each pair of continuations. The worldwide extension adds a common election, separate political choices and one worldwide release cost. The main comparisons use unique shares. The separate enumeration imposes no selection.

## Scorecard

| Dimension | Verdict | Assessment |
|---|---|---|
| D2 Model presentation | Good | One compact bilateral game, one separable extension, and a particularly efficient timing figure. |
| D3 Notation | Needs improvement | Several temporary proof symbols collide with the main comparative statics, and suppressed arguments obscure where risks are evaluated. |
| D4 Definitions | Needs improvement | The purchase and service margins admit opposite signs even within the featured family. |
| D5 Result statements | Good | Sharp equivalences with correct boundary conventions, with an opportunity to state the stronger joint pattern in the abstract. |
| D6 Proofs | Excellent | Backward induction, fixed points, inverse electoral probabilities and aggregation are logically coherent. |
| D7 Figures and diagrams | Excellent | The timeline, conditional comparisons and excluded boundaries each answer a distinct question. |
| D8 Assumptions and logical structure | Good | The proof supplies sufficient shape restrictions and a fully admissible example, but readers have to reconstruct the family from several pages. |
| D9 Examples and applications | Good | The change from a bilateral to a common release is unusually informative. The proposed design warrants a more precise estimand. |

## Detailed findings

Severity denotes the consequence for interpretation. A moderate issue could change which prediction a reader takes away. A minor issue raises the cost of verification. An enhancement strengthens communication without correcting an error.

### T1 — Moderate, D4. Define expansion by initial supplier choice

**Evidence and consequence.** L35, 80, 127–135, 147, 155–163 and 413–418, pp. 1, 3–5 and 12. The question “Would US sales still rise” introduces an equivalence about signed contracts. The model also has sales on which the supplier earns a margin. Those measures can disagree in Figure 2. Set $L=\ell_O=0.30$ in A.7 and impose continued certification. Then
$$
H(0.40)=0.40+0.30(0.60)[1-0.60(0.40)(0.60)]-0.56=-0.00592,
$$
while $H(0.41)=0.41+0.177(1-0.14514)-0.56>0$. Thus $0.40<n^C<0.41$. Since $q^C=(0.56-n^C)/0.30>0.50$, expected served contracts fall below $0.205$, from $0.40(1-0.456)=0.2176$. This is a conditional purchase comparison. The example does not assume that Beijing would fund the imposed rule. C02 and C06 are correct.

**Suggestion.** At the first definition of $n$, reserve “US share” for the fraction choosing the American supplier at procurement, and “contracts served” for $n(1-q)$ in expectation. Ask whether more firms would sign American contracts in L155. Keep the qualification in L147. Thomson §4 on unambiguous definitions.

### T2 — Moderate, D5. Mark the limits of the verbal deterrence prediction

**Evidence and consequence.** L22, 35, 141–147, 219–228 and 541, pp. 1, 4, 7 and 16. Read as a general statement, “Where the copy deters Washington ... it attracts them” would omit the strict comparison in Proposition 1. A genuine example follows by changing only $b_O$ in Table 1's middle row to $0.35$. This keeps $0<0.25<0.35<0.628$, $T_O\ge2$ throughout the new open interval by A.5, and the closed equilibrium unchanged. Release eliminates certification, yet $n_O=0.35<0.40=n_F$. Beijing still gains $0.024$ because alignment still falls by $0.24$. This checks the possible overreading of the abstract, not a contradiction of C01 or C03.

**Suggestion.** Attach the first-page comparison explicitly to the two-country example, or say that the US share rises where deterrence saves more than the better Chinese alternative costs US suppliers. Board and Meyer-ter-Vehn on matching the takeaway to the theorem.

### T3 — Enhancement, D5. Identify the subset of Corollary 2 that keeps both national signs

**Evidence and consequence.** L22, 272–280 and 549–558, pp. 1, 8 and 17. Corollary 2 answers exactly the aggregate question. Its inequalities can also hold with $g\le0$, in which case an intermediate market changes from a loss or zero to a gain. Table 2 illustrates a stronger joint result. A reader need not infer that extra condition from rounded numbers.

**Suggestion.** Add a direct implication. Under Proposition 2, strict aggregate expansion under discretion following no expansion under the prior rule requires $w_M>0$ because $s>0$. Every intermediate market gains under both rules if and only if $g>0$. In that case the first inequality forces $w_L>0$ and low markets lose under both rules. With no high markets and $g>0$, the corollary becomes
$$
\frac{g}{d+g}\le w_L<\frac{g+s}{d+g+s}.
$$
The left endpoint means stagnation under the prior rule. For a strict worldwide decline followed by a gain, make both inequalities strict. Table 2 places $1/2$ strictly inside this interval because $g\simeq0.036436<d=0.068<g+s=0.16$. This gives a range of buyer compositions for the headline result, subject to feasible country counts. Financing and Washington's welfare remain separate tests. Board and Meyer-ter-Vehn on translating statements into implications.

### T4 — Minor, D3. Keep the economic symbols stable in the appendix

**Evidence and consequence.** L213–228, 274, 394, 459, 480–484, 497–509 and 517–554, pp. 7–8, 12 and 14–17. In the main argument $d$ is the competitive loss, $s$ the gain from reconsidering certification and $L_j$ a political boundary. The proof also uses $d$ for $c/\ell_j$, $s$ for exposure and $L$ for a loss. Bare $L$ changes meaning at the transition from A.7 to A.8. The substitutions are internally consistent but make it harder to carry one proof into the next.

**Suggestion.** Keep $\ell_O$ or $\ell$ in A.7, use $\kappa_j=c/\ell_j$ in A.5–A.8 and $e$ for exposure in A.1. Reserve $d,g,s$ for aggregation. Thomson §3 on predictable notation.

### T5 — Minor, D3. Identify the evaluation point when dropping arguments

**Evidence and consequence.** L119–135, 139–145, 157–163 and 413–418, pp. 4–5 and 12. The identity uses two own-policy risks. The first proposition evaluates the closed loss at the open share. Corollary 1 evaluates both losses at the closed share. An unnoticed change of evaluation point would change the criterion.

**Suggestion.** Move the short convention from A.2 to L131. In the first identity write $\ell_Fq_F(n_F)-\ell_Oq_O(n_O)$ in full. Preserve the explicit arguments already used in the theorem statements. Thomson §3.

### T6 — Minor, D8. Specify the political-stakes family in one place

**Evidence and consequence.** L149, 165–170, 187, 211–228, 268, 517–541 and 556–558, pp. 4–8 and 16–17. Proposition 2 inherits its primitives from Figure 2, which refers back to Table 1, whose primitives come later in prose. Figure 3 depicts $\ell_O=0.36$, whereas Table 2 returns to $0.25$. The $1.80$ valuation in Table 1 is still intermediate under its technology. A reader using Figure 3's open band would misclassify it.

**Suggestion.** Put the common primitives for Proposition 2 immediately above its statement, including both uniform laws, the technology and the range for $\ell_O$. State that the band limits move with the latter. One sentence can explain that A.8 gives shape restrictions preserving the partition, with signs depending on technology. Board and Meyer-ter-Vehn on self-contained statements and scope.

### T7 — Minor, D2. State the distribution across firms

**Evidence and consequence.** L80, 127–131 and 409, pp. 3–4 and 12. The text specifies a uniform private type for each firm. The fixed point uses the stronger, customary reading that the realized cross section has exactly uniform mass at each threshold. Uniform marginal draws for individual firms alone need not have that property if the draws share a common component.

**Suggestion.** State that types are distributed uniformly across the unit mass of firms in each market, and that each firm privately observes its own type. This directly licenses the deterministic share without introducing another shock. Thomson §4.

### T8 — Minor, D9. Specify what remains fixed in the experimental comparison

**Evidence and consequence.** L319–336, p. 10. The common-risk illustration is valid as a conditional identity. The preceding identification sentence does not specify an assignment mechanism holding coverage fixed or whether the identities of assisted firms matter for others. If risk depends on the composition of recipients, an assigned firm's observed comparison can include changes in peers' exposure. The manuscript already distinguishes this comparison from the cross-policy result.

**Suggestion.** Describe random allocation of a fixed fraction within a market, state the common-risk or anonymous-coverage assumption for the direct interpretation, and distinguish an early offer from acquiring a working backup. Retain the separate evidence requirement at L336. Thomson §4 on definitions and Board and Meyer-ter-Vehn on the interpretation of examples.

## Notation inventory

| Symbol | Meaning | Introduced | Used | Assessment |
|---|---|---|---|---|
| $F,O,j$ | Closed or open weights and access index | 76–80 | Throughout | Clear once paired with the labels |
| $t,R,\phi$ | Developer transfer, forgone exclusivity income and fiscal wedge | 76–78 | 183–201, A.4, A.9 | Clear, $R$ worldwide at L240 |
| $a,c,v$ | Extra alignment, cost curvature, Beijing's loss per unit | 78–80 | A.1, A.4, A.9 | Clear |
| $m,\beta,\mu,\varepsilon$ | Served-contract margin, realized alignment value, mean, shock | 78, 84 | A.1–A.9 | Clear |
| $x,b_j,\ell_j$ | Firm cost, relative US advantage before cost, loss given suspension | 80 | A.2–A.8 and experiment | T7 |
| $n,n_j,I_j$ | Observed or forecast share, equilibrium share, feasible interval | 80, 129 | Throughout | T1, T5 |
| $Z,p,D$ | Exception cost, enforcement probability given failure, expected cost given failure | 100, 109, 117 | A.1–A.9 | Well distinguished |
| $a_j,T_j,\pi_j$ | Alignment under certification, demand threshold, probability of certification | 119–121 | A.1–A.9 | T5 |
| $A_j,q_j,Q_j$ | Expected alignment, unconditional suspension risk, buyer loss conditional on certification | 123, 139 | A.1–A.9 | Distinct dimensions, T5 |
| $\bar z$ | Upper support endpoint for uniform exception costs | 141 | A.3, A.5 | Clear |
| $n^C,H,H_F$ | Constrained open share, residual for certification under open or closed weights | 155–157, 426 | A.3, A.7 | Open residual unindexed but defined |
| $V_j,\mu^*,U_j$ | Option value, US indifference threshold, expected US payoff | 191, 197, 444 | A.4–A.5, A.9 | Clear |
| $r_j,h,L_j,K_j,\ell_O^*$ | Mandatory share, electoral half-width, lower and upper band limits, critical loss | 213–228 | A.7–A.9 | T4, T6 |
| $N,i,\mu_i,\beta_i,Z_i,n_i$ | Market count, index and local primitives or outcomes | 240–245, 547 | A.9 | Table 3 uses $N$ conventionally for sample size |
| $C,A_{ji},n_{ji},V_{ji}$ | Worldwide cost and country-specific values | 242–245 | A.9 | Clear |
| $A,B,\mu_A,\mu_B$ | Table 2 markets and their means | 260–261 | A.9 | Context separates market A from $A_j$ |
| $w_L,w_M,w_H,d,g,s$ | Buyer fractions, competition loss, change under required certification, discretionary increment | 274 | A.9 | T4 |
| $q$ | Common anticipated risk in the proposed comparison | 327 | 329–332 | T8 |
| $s,B_j,\Pi_j$ | Exposure, buyer response map, expected supplier profit | 394, 409, 413 | A.1–A.3, A.5 | T1, T4 |
| $\Delta,\Delta_C,\Delta_U$ | Open less closed, Beijing and Washington payoff changes | 413, 437, 450 | A.2–A.5 | Clear |
| $u,d,w(n),M(n)$ | Complement of share, cost ratio, required demand probability, supporting mean | 459, 480–482 | A.5–A.8 | T4 |
| $L,Q_L,Q_n,T_n,a^C,q^C$ | Open loss, partial derivatives, constrained alignment and risk | 497–507 | A.7 | T4 |
| $[r,s],r,b,I,L,K$ | Local bounding interval, then suppressed policy indices in A.8 | 509, 517–520 | A.7–A.8 | T4 |
| $\Delta^{\rm prior},\Delta^{\rm discretion}$ | Conditional worldwide share changes under the two rules | 551–554 | A.9 | Clear |

## Result-by-result assessment

| Result | Context and hypotheses | Statement and proof | Intuition and implication |
|---|---|---|---|
| Proposition 1, L141–147 | Uniform $Z$, support separation at every forecast, increasing closed residual | A.3 proves uniqueness, lost alignment, the iff criterion and the profit implication | Removing risk wins contracts only if savings exceed substitution. T2. |
| Corollary 1, L155–165 | Unique discretionary shares, opposite policies at the roots, increasing continuous constrained residual, $n_F\in I_O$ | A.7 establishes both directions with the correct weak and strict inequalities | Holding release fixed, dropping certification is necessary exactly when continued certification cannot produce expansion. T1. |
| Proposition 2, L213–228 | Uniform family, fixed switching loss, mean varies | A.8 establishes disjoint closed multiplicity bands and the three unique intervals | Political stakes alone can reverse the national effect. At high stakes the cost of switching decides the sign. T6. |
| Corollary 2, L274–280 | Buyer mass entirely in unique regions, one release, previous certification decisions preserved in the comparison | A.9 proves the iff inequality using the average of local changes | The extra intermediate-market gain can turn a world loss into a gain. T3 identifies the case preserving local signs. |

## Proof checks and presentation

The appendix separates the hypotheses, algebra and conclusions effectively. The named substeps of A.7–A.9 do the work of numbered steps. End squares mark the formal results. Expository calculations have clear verbal conclusions. By inspection the proof pages alternate substantial prose with short displays, especially in A.1–A.4 and A.9. The densest calculations in A.5–A.8 are accompanied by sign arguments. I did not count tokens or estimate a percentage against the suggested 52–63.5% natural-language range. Figure 1 shows exogenous information before the appropriate choice, Figure 2 distinguishes mandatory policy from frozen risk, and Figure 3 depicts the gaps much more directly than a set diagram would. The insurer, the low and intermediate comparison, the indifference boundaries and the share/profit counterexample give readers concrete instances, limiting cases and a check on an invalid converse.

| Appendix | Verification |
|---|---|
| A.1, L387–405 | The exception tie gives a strict tail. The minimum is bounded by $mn$. Completing the square leaves $a=n\ell p/c\in[0,1]$. At zero induced alignment the demand has weakly negative value, including when $D=0$. |
| A.2, L407–418 | The response lies in $I_j$. Continuity of $D$ follows from its Lipschitz bound. At a zero of $p$ the squeeze on $q$ suffices even without a continuous threshold. Endpoint signs prove existence under the stated continuity condition. The profit identity counts served contracts once. |
| A.3, L422–431 | Strict support restrictions imply $q_O=0$, $q_F>0$. The lower endpoint bound and strictly positive upper residual establish the unique closed root. The outside-interval case and strict profit sign are handled correctly. |
| A.4, L433–453 | The domestic transfer cancels and $R$ is lost once. The tie rules cover $\phi=0$ and zero net gain. At fixed share the option is weakly increasing in $a$. The expression for $\mu^*$ changes sign inside the region only if that boundary is reached. |
| A.5, L457–474 | Integration gives $D=n-n^2/2$. Differentiation gives the displayed $-Q'$ and $T''$. The compactness argument applies to admissible perturbations. Closed revenue is $0.2176$, the option in the middle row is $0.1168$, and the implied gain is $0.0432$. The $b_O=0.54$ example bounds open profit strictly below closed profit. |
| A.6, L476–484 | Below $0.40$ the maximal loss cannot support the required share. The two endpoints qualify. The bound on $M'$ uses $Q'<0$ and convexity correctly. Only the lower endpoint has expected alignment exceeding $0.20$. |
| A.7, L488–511 | The residual comparison at $n_F$ has the correct direction. The scalar crossing is increasing on the stated interval. At $0.36$, $Q(0.40)=0.1786752$. The split bounds for discretion are below $0.56$ until demand disappears. The fixed-risk crossing solves $0.456L=0.16$, a separate condition. |
| A.8, L515–541 | The inverse $M$ connects $L$ to $K$ monotonically. The lower derivative bounds are positive for both regimes. Endpoints with a zero-probability indifferent type are included in the bands. Two roots occur at each band edge and three inside. The ordering follows from the minimum open lower threshold exceeding the closed upper threshold. The general sufficient conditions preserve the formulas, with technology determining the signs. |
| A.9, L545–560 | Additivity and unconstrained country actions permit optimization separately even conditional on the common election. Buyer averages determine shares and total gains determine funding. Conditional on release, $(0.56+0.436436)/2=0.498218$. With discretion both choose $0.56$. Under the anticipated prior rule the gross Chinese gain is about $0.0702<0.12$, so retention gives $(0.628+0.40)/2=0.514$. Washington's discretionary gain is $0.092-0.088=0.004$, positive only over the relevant part of the intermediate interval with A fixed. |

The evidence section, L284–336, keeps the descriptive and experimental objects separate. Table 3's eligible denominators follow from $114-2-3=109$ and $145-2-7=136$. The common sample contains 105 countries. Restricting to listed countries yields 107 and 133. The two dependent variables differ in both provider scope and level versus change. The common standardization, map uncertainty, post-period availability list and the limit of voting distance as a political proxy are disclosed. The experimental arithmetic at common zero risk is $-0.068$ against the cross-policy $0.228-0.068=0.16$. These statements concern procurement of one task. Neither the table nor the proposed intervention measures total AI uptake or identifies deterrence by itself.

## Prioritized constructive suggestions

1. Resolve T1 and T2 before circulation. Both have counterexamples within the paper's own economic environment if interpreted broadly.
2. Use T3 to connect Corollary 2 to the headline national and worldwide result in a sentence or short displayed implication.
3. Implement T6 and T5 where the reader first encounters the comparative statics, then remove the symbol collisions in T4.
4. Clarify the realized type distribution and the proposed randomization in T7 and T8. Neither requires a new mechanism.

---

## Full review 3 · Exposition

# Model exposition review (Varian / Thomson / Board and Meyer-ter-Vehn)

## Score: 8.5/10

**AI Diffusion under the Threat of Economic Coercion**, December 18, 2026. I read all 560 lines of *ia_diffusion.Rmd* and inspected the rendered pages 1–17. Both SHA-256 digests match the supplied contract *ia_diffusion:aeac0f15a667:round1*. Line numbers refer to that source. This review evaluates communication, including the presentation of the proofs and evidence. It does not independently replicate the estimates or certify the algebra.

The paper gives readers a puzzle they can remember. Two otherwise identical markets end at 56% American market share. In one, American suppliers have lost customers. In the other, they have gained them. The hardest part to communicate is why Washington might welcome the same release that costs it a concession. The move from the bilateral example to the two-country game offers a particularly good way to explain how close that decision can be.

## Assessment by dimension

### ME1. Paper structure — Excellent

The first page gives the puzzle and the answer. The bilateral illustration precedes the game. The paper solves the procurement problem on p. 4, compares rules on p. 5 and completes the funding decision on p. 6 before assembling national markets. The principal comparative result on p. 7 and the aggregation result on p. 8 arrive well before the end of the ten pages of substantive text. The question headings make the argument easy to follow as a talk. The last paragraph returns to a consequential distinction between market share and dependence.

**X1 · Moderate · pp. 2, 7–8 and 17, lines 57–68, 211–228, 260–280 and 556–558.** The choice of 1.38 for country B appears arbitrary until A.9. Readers familiar with the 1.50 example may reasonably expect that adding country A leaves Washington in favor of release. Yet the bilateral gain of 0.0432 in Table 1 falls short of the loss of 0.068 in A. The same two national share movements can thus accompany either US preference. Give this comparison immediately after Table 2. One possible sentence is “At the valuation of 1.50 in Table 1, Washington's gain in B would fall short of its loss in A. At 1.38 the same buyers switch suppliers, but Washington gives up a less valuable concession and gains 0.004 overall.” This makes the narrow range in A.9 intelligible without adding another proposition.

### ME2. Introduction — Excellent

The insurer explains why downloading one model can prompt a contract with its competitor. The port example separates a valuable additional concession from diplomatic affinity. The two literature paragraphs locate the contribution economically and politically without a catalogue of implications. The abstract explicitly conditions the world comparison on release. The first page also makes clear that the task already uses AI.

**X2 · Moderate · pp. 1, 6–7 and 16, lines 35, 205, 219–233 and 537–541.** The unqualified sequence “At low political stakes … At intermediate stakes … At high stakes” reads like a general partition of all countries. Proposition 2 gives the partition for a specified family, leaving two bands with multiple outcomes. The scope paragraph in A.8 explains which signs depend on technology. Introduce the sequence with “In the example, consider countries where buyers settle on a unique market share under each policy.” A short qualification here protects the contribution when the introduction is read alone.

**X3 · Minor · pp. 1 and 3, lines 25–37, 84–106.** Readers meet the governments and firms early, but the reason firms must forecast political behavior arrives in Figure 1. Bring the key information constraint to the insurer's decision. For instance, “The insurer must sign before an election reveals how much Washington values Brazil's cooperation.” Keep the timing of exceptions in the model.

### ME3. Writing and style — Adequate

- **Voice and syntax.** Short sentences and present tense predominate. The body generally introduces a symbol with a word or a question. Displays have verbal explanations. The author uses the first person for modeling decisions and describes the proposed experiment conditionally.
- **Economy.** One substantive footnote carries the scaling and dates for diplomatic distance. The model's political assumptions remain in the text. The underbraces on p. 4 identify the two opposing forces at a glance.
- **Proof narrative.** A.1–A.2 explain optimal actions, consistency of forecasts and profits. A.3–A.4 connect the sign test and the two governments' preferences to the game. A.5–A.7 separate robustness, multiplicity and the policy experiments. A.8 gives the scope of the argument after the proof. A.9 explains why the common election permits separate country decisions and why Beijing pays once. These are helpful destinations for a reader following one result.
- **Visual presentation.** All three figures and all three tables fit on their respective pages with captions and readable labels. The dashed final stage in Figure 1, the two crossings in Figure 2 and the hollow endpoints in Figure 3 convey substantive distinctions. I saw no clipped equations or tables.

**X4 · Moderate · pp. 1–2, 4–6, 12 and 14, lines 35, 47, 147, 155–163, 193, 413–418 and 474.** “Would US sales still rise” introduces a corollary about contracts signed. Later “lost sales” refers to contracts that go unserved. A.5 shows why this distinction can change the conclusion about profits. Ask “Would the share signing American contracts still rise?” Reserve “contracts served” for the margin calculation. Likewise specify “the US share of buyers” in place of the bare “adoption” on p. 2. All firms already perform the task with AI.

**X5 · Minor · pp. 8, 14–17, lines 274–278, 459–465, 501, 532–535 and 549–552.** The letter \(d\) denotes the competitive loss in Corollary 2, becomes the cost ratio \(c/\ell_j\) in A.5 and A.8, then returns to the competitive loss in A.9. The definitions are local but adjacent proofs invite carrying over the wrong quantity. Give the ratio a separate symbol throughout A.5–A.8.

### ME4. Length and stopping point — Lean

The extensions earn their space. Multiplicity explains why the gaps in Figure 3 matter for funding. The world game explains why the low-stakes country receives weights it could never induce Beijing to fund on its own. Table 3 reports descriptive associations, distinguishes a change from a level and flags the limitations of the later availability list and map readings. The proposed experiment adds a useful warning about a shared policy response. An early offer can lower US purchases by 6.8 percentage points at common zero risk even as release raises the share by 16 points across policies. The text states what the offer identifies and what further political evidence is needed. I would keep both empirical sections short and retain the mechanical proofs in the appendix.

**X6 · Minor · p. 9, lines 290–315.** Table 3's headings “Chinese traffic gains” and “DeepSeek share” can make 23.1 and 8.2 look like changes in continuous market shares. The note and the prose explain the binary outcomes correctly. Bring those definitions into the column headings, for example “Moderate or large gain” and “Share above 5%,” keeping the source names and the units in the note.

### ME5. Examples and intuition — Excellent

The insurer connects the opening intuition, the cost of emergency migration, the limits of web traffic and the proposed test. Figure 2 demonstrates why imposing certification differs from holding cutoff risk fixed. Figure 3 makes the limits of a single prediction visible. Table 2 then uses the cheaper emergency switch, allowing the US share in B to rise even with certification. The table note correctly states which decisions still adjust.

**X7 · Moderate · pp. 8 and 17, lines 263–280 and 549–560.** The distinction between 49.82% and 51.40% is explicit but separated from the table by the corollary. A reader presenting Table 2 alone could take the middle column as the outcome of announcing a binding rule before Beijing acts. Move the last two sentences of p. 8 into the table note or the paragraph directly below it. For example, “The 49.82% calculation assumes release. If Beijing anticipated the prior rule before making its offer, it would retain the weights and the world share would remain 51.40%.” The existing comparison of 3.64 and 16 percentage points then explains how the global sign changes while both national signs persist.

## Overall verdict

The argument is unusually easy to reconstruct from the opening example and two pages of country results. The most valuable revision would show readers how the identical pattern of purchases can coexist with different government preferences and why the comparison holding release fixed differs from the outcome of a rule announced in advance. These points already have support in the manuscript. They require changes in emphasis and placement.

## Top five improvements

1. **X1.** Explain the switch from 1.50 to 1.38 by comparing Washington's gain in B with its loss in A.
2. **X7.** Put the funding implication beside the 49.82% column in Table 2.
3. **X4.** Name the outcome in Corollary 1 as the share signing American contracts.
4. **X2.** Qualify the opening three cases by the example and uniqueness conditions.
5. **X3.** Put the election after the insurer's commitment in the opening vignette.
