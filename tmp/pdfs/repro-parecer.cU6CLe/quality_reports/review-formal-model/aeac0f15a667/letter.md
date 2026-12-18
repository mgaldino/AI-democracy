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
