# Response to the Deep Review

*AI Diffusion under the Threat of Economic Coercion*

December 19, 2026

Dear Reviewer,

Thank you for pointing out how easily readers could conflate the two policy rules and overinterpret an observed payment. I have clarified the two comparisons, made the commercial assumptions explicit, and narrowed the claims about what an experiment could identify. Page numbers below refer to the revised manuscript.

## 1. What Figure 1 holds fixed (pp. 3, 9 and 30)

The opening example and Proposition 3 ask different questions. In the prior rule row of Figure 1, each administration keeps the decision it would have made at the original American market share. The new caption directs readers to Proposition 3, which also lets Washington respond to sales just as it would under closed weights. I kept the simpler example because it shows why a cheaper fallback can make a cutoff *more* likely if Washington maintains its demand. Appendix A.4 establishes the financing reversal under both restrictions in a separate market.

## 2. When expansion requires fewer demands (pp. 6, 7, 10 and 23)

I added a way to assess the restriction in Proposition 1. Let F_Z and f_Z denote the distribution function and density of the domestic cost of an exception. At each feasible margin at risk z = m₂n, a continuous density must satisfy

f_Z(z) ≤ F_Z(z) / z.

The right side is the average density from zero to z. A density rising strictly from zero up to its mode violates the condition at thresholds below the mode. A local increase alone need not do so.

A gain in one pair can come entirely from more frequent exceptions (Appendix A.2). I qualified the cross-country inference. If the prior rule gives a unique open share in each country, a worldwide gain under discretion implies both a national sign reversal and fewer demands there, even without the density restriction. Appendix A.4 now proves both claims. Proposition 2 needs neither restriction. With a guaranteed gain, some administrations drop their demands at each original share, holding sales fixed.

## 3. American prices and enforcement (pp. 4, 7, 9 and 24)

I now explain why prices and margins stay fixed. The comparison covers one model generation for which American rates and unit costs are set before Beijing moves. This assumption is more restrictive for a worldwide release.

A lower renewal margin makes suspension weakly more likely after failure at a given share. A price cut can also raise the partner's loss from a cutoff. Both effects can lower Washington's threshold for a demand. Appendix A.4 gives the exact limits after recalculating adoption under each rule. Beijing's strict reversal requires the largest benefit under either imposed rule to stay below the cost and the smallest discretionary benefit to exceed it. Washington's limit is the gain valued at the original margins, including the revised option value, per initial US customer after release. No single percentage applies across pricing responses.

## 4. Chinese profits and what payment reveals (pp. 8–10 and 14)

I added a sensitivity check on page 8. Suppose the developer's forgone exclusivity income R(n_F) depends on the closed American share. Let ΔH be the profit change for other Chinese providers, holding buyers' terms fixed. For a given rule and pair of forecasts, Beijing pays exactly when

v(A_F − A_O) + ΔH > (1 + φ)R(n_F).

The other providers' profits exclude the developer's forgone rent to avoid counting it twice. For a worldwide release, Beijing sums the gains across markets and pays the publication cost once.

Hosting losses could remove an expanding outcome from the set in which Beijing pays. Yet a firm that leaves the American service can run a local copy without paying a Chinese host. I therefore did not infer hosting revenue directly from market shares. Table 2's inference survives in conditional form. Observed payment reveals expansion only when the set of paying pairs is nonempty and every such pair implies expansion. Proposition 3 retains the original commercial assumptions, which I now repeat in the conclusion.

## 5. Country evidence and sensitivity to coding (p. 13, Table 4)

The table now reports cases and denominators for every estimate. In the full eligible samples, 53 of 109 countries recorded a moderate or large gain in Chinese web traffic share and 84 of 136 exceeded a 5% DeepSeek share. The note identifies the continent controls, with the Americas pooled. The replication files document color matching and individual coding decisions in `docs/COLLECTION_LOG.md` and `ajustes.csv` under `data/difusao_ia`.

The two additional comparisons on page 13 use checks already in the replication files. The RAND slope is 23.1 percentage points per standard deviation of diplomatic distance. Counting only the highest band gives 18.0 (95% CI [3.6, 32.5]). Keeping the original outcome and excluding countries flagged for manual review on either map gives 19.2 [-3.3, 41.7]. Excluding Russia and Belarus gives 17.7 [-0.4, 35.8]. All three Microsoft estimates remain imprecise.

I retained a descriptive linear comparison and omitted R². The case counts put the slopes in context. Overall fit cannot tell us whether fitted probabilities stay within bounds. A single slope can obscure opposing responses, as I now explain. The model permits sign reversals without imposing a common curve, and diplomatic distance does not measure Washington's valuation of alignment. A polynomial in distance would not test that prediction.

## 6. What an offer experiment can identify (p. 14 and Appendix A.6)

I withdrew the two-stage design. Researchers cannot readily randomize public access to weights across sovereign states. I retain the experiment that randomizes offers of help before purchase or after the second decision. This identifies the offer effect at a given coverage rate. Interpreting that effect as pure substitution requires the assumptions on page 14.

Changing the fraction offered help does not identify the effect of public release. The model compares two access regimes and supplies no extrapolation from intermediate coverage. Moreover, a single election reveals decisions conditional on a common shock. Recovering demand frequencies requires averaging over election outcomes. I now distinguish these requirements from the evidence needed to establish expansion across all equilibria.

Sincerely,  
Manoel Galdino
