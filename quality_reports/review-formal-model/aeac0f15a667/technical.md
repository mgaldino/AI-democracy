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
