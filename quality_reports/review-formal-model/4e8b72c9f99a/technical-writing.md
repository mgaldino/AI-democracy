# Technical presentation report (Thomson / Board)

## Score: 8/10

**Recommendation. Revise the statements and their interpretation.** The paper's strongest technical result is that a robust increase in initial American purchases requires some administrations to abandon demands at **each** original equilibrium base. This result survives the relaxation of Proposition 1's restriction on exception costs. The most prominent formal statement on robustness instead gives arithmetic tests on extrema. A reader looking for the political theorem must assemble it from three sections. Give the necessity result and its counterexample the status of a named result. Correct the interpretation of the density bound. I see no need to introduce equilibrium selection or a new economic mechanism to do either.

**Scope and record.** I read `ia_diffusion.Rmd`, lines 1–696, including A.1–A.7, and inspected rendered pages 1–22 of `output/pdf/ia_diffusion.pdf`. SHA-256 values verified against both representations of contract `ia_diffusion:4e8b72c9f99a:round1` are `4e8b72c9f99af64d9f88ad0b9c28a5dcfe84496355f51c59ff82715d0b9fcba7` for the source and `8965c9f0f848397eda052a36834ea2377cf9779f45c4037eeda5165b664e28f4` for the PDF. Line references below refer to the source. I agree with the contract's account of the claims and their scope, including C13–C16. TW-02 concerns the prose around C16, whose mathematical direction the contract correctly records. This is a review of the exposition and its internal logic. I did not run the numerical programs, reconstruct the datasets or verify priority over the literature.

## Model structure

Beijing may offer a transfer for verifiable publication. The developer trades that payment against foreign exclusivity income. A unit mass of firms privately know their permanent task types and buy twice, earning a common experience premium when repeating either supplier. Publication lowers the cost of the Chinese alternative. The first US share is public before the election reveals Washington's marginal value of alignment. Washington chooses whether to require certification, the partner trades quadratic alignment costs against domestic firms' expected losses, and certification fails with probability one minus alignment. Only after failure does Washington learn the political cost of an exception, which it weighs against the second margin at risk. Buyers observe access and may switch freely. Washington also values the first margin ex ante. Beijing dislikes alignment and bears the real resource and financing costs of release. Equilibrium requires sequential optimality, correct atomistic forecasts and identical continuation forecasts after histories leading to the same access regime. The unexpected-share beliefs in A.1 complete play. Every pair of closed and open roots supports a financing best response. The extension combines national continuations under a common election, additive payoffs and separate decisions (86–156, 260–274, 481–519, 573–590).

## Scorecard

| Dimension | Verdict | Comment |
|---|---|---|
| D2. Presentation of the model | Excellent | A single game occupies parts of pp. 3–4, with the solution through p. 5. Figure 2 locates all seven stages. |
| D3. Notation | Needs improvement | Symbols for publication cost and alignment extrema collide precisely where they enter the same test. |
| D4. Definitions | Adequate | The economic objects are defined with examples. The three demand policies need a side-by-side definition before their first comparison. |
| D5. Statements of results | Needs improvement | The political implication and the limit of inference have lower formal visibility than the tests on extrema. |
| D6. Proofs | Adequate | The sign arguments and endpoint cases are persuasive. Some short arguments do too much work inside one paragraph. |
| D7. Figures and diagrams | Adequate | The timing diagram and bars work. The left panel of Figure 3 nearly hides the distinction on which its root count turns. |
| D8. Assumptions and logical structure | Needs improvement | The conditions are mostly present, but one substantive behavioral restriction is illustrated before it is interpreted and the role of another bound is reversed in prose. |
| D9. Examples and applications | Excellent | The insurer, the retained first sale and the change from 80% to 83% convey separate economic and inferential lessons. |

## Detailed analysis

### TW-01 · High priority · Give the political implication a formal home (D4, D5)

**Diagnosis.** The abstract and introduction ask what a gain reveals about the *same* customer base (22, 35–37). Proposition 1 concerns two potentially different bases (162–175). Proposition 2 ends with tests on outcomes (218–235). The same-base implication appears under a paragraph heading on the next page (237–248). The counterexample occurs after the worldwide extension and inversion (354–366), and the proof of the fixed-rule comparison is in A.2 (546). The argument is present. Its hierarchy makes it easy to report Proposition 1 as the main political implication and incorrectly carry its ratio restriction into the stronger guarantee.

**Impact.** A reader could mistakenly infer a same-base switch from two observed shares. Even if the two equilibrium demand frequencies are known, that inference requires additional information. In the example the entire frequency change survives an imposed common rule, despite the fact that the discretionary thresholds differ. The exercise preserves the relevant decisions at the two forecasts. It does not establish optimality of the imposed rule at every open forecast (641–643).

**Suggestion.** Give Proposition 2 a second part or an immediately adjacent named consequence. A compact statement would read as follows.

> Under discretion, if every open equilibrium has strictly more initial US customers than every closed equilibrium, then at each closed equilibrium share a positive probability of administrations switches from demanding alignment to ordinary service when publication occurs at that same share. The converse fails. An increase for one pair of equilibria can occur with no such switch at the initial share.

Then give the proof in three sentences. The open residual must be positive up to the largest closed root, including every closed root. At each such root, the improved Chinese offer makes a reduction in unconditional suspension risk necessary. Conditional on a demand, suspension is weakly more likely at that base, so a positive probability of administrations must abandon the demand. Point to 566 for insufficiency and move the two comparisons 80% to 83% and 84% to 83% alongside the statement. Retain the qualification in 366 about funding and coordination. This binds the empirical limit of inference directly to the theorem.

**Reference.** Board and Meyer-ter-Vehn on structuring a result around its substantive takeaway. Thomson §4 on definitions and §5 on the proof's guiding argument.

### TW-02 · High priority · Interpret the direction of the electoral mass restriction (D5, D6, D8)

**Diagnosis.** At 368–372 the heading asks how many administrations must reconsider and the gloss says the displayed bound “limits how much electoral probability can lie between the thresholds.” The density *assumption* caps this probability. The displayed *conclusion* tests whether the cap can accommodate a large enough switch. Increasing the supplied upper bound on the density makes the displayed necessary inequality easier to satisfy. It cannot by itself tell us the actual mass that switched.

**Impact and check.** At a closed root passing the strict local test, write the open risk evaluated there as $q_O(n_F)$. Since $Q_O(n_F)\ge Q_F(n_F)>0$, the proof at 624–628 implies

$$
\frac{2hd}{(h+t)(h+t-d)Q_F(n_F)}
<\pi_F(n_F)-\pi_O(n_F)
\le \rho[T_O(n_F)-T_F(n_F)],\qquad t=B_F-n_F.
$$

The left side gives a necessary minimum change in frequency. The right side gives the greatest mass the density cap permits in that interval. Eliminating the threshold difference and weakening the resulting restriction yields the paper's test, equivalently $\rho>A_F(2-q_F)(3-q_F)/(2D(n_F)q_F)$. The denominator is positive under the strict local test. This is a necessary lower threshold on an admissible density cap. Passing it is insufficient. The 80% to 83% comparison correctly illustrates why the test does not bind arbitrary expanding pairs.

**Suggestion.** Either use the two-sided inequality to answer the current heading or keep the existing display and ask “Can enough administrations change their decisions?” Follow with “If the electoral density is too diffuse, too few administrations can lie between the two thresholds to offset competition at the old customer base.” Preserve the stated scope of uniqueness of the open share or a guarantee across all pairs. This is an interpretation correction, with no change to the proof's final inequality.

**Reference.** Thomson §5 on displaying the logic of inequalities. Board and Meyer-ter-Vehn on the match between a heading, a result and its interpretation.

### TW-03 · Medium priority · Distinguish what is fixed in each comparison (D2, D4, D8)

**Diagnosis.** The example refers first to unchanged suspension risk (51), then to an unchanged requirement to certify (59, Figure 1). The text later distinguishes a constant frequency and an unchanged function of the share (160–177). The word “rule” can cover either intervention in ordinary language. The last two regimes have different logical implications even with the same underlying enforcement technology.

**Impact.** Table 1's market supplies an unusually good example of the distinction. At the same closed reference, 14.01% holds unconditional risk fixed, 11.13% preserves all demands and allows the response to change, and 21% lets Washington reconsider. The open entries compare publication policies. Under the prior rule Beijing would retain exclusivity, leaving the share at 20.01% (254). A reader can easily count the 11.13% as a realized policy forecast.

**Suggestion.** Retain the counterfactual note in Figure 1 and add a compact key at 160. The fixed-risk calculation is buyer arithmetic. Under the prior rule, for each election draw the closed decision at a specified closed equilibrium is imposed for every forecast. Under a common share-dependent rule the same function is evaluated at potentially different forecasts. Under discretion Washington optimizes for each policy and share. Use “imposed” explicitly for the first two political rules. If space is tight, keep the arithmetic example on p. 2 and give only the three political definitions together. At 123 add why within-policy forecast invariance matters. It prevents a rejected offer or a different transfer from coordinating firms on another continuation. It is a substantive restriction on comparisons, fully compatible with the absence of a ranking among the remaining roots.

**Reference.** Thomson §4 on distinguishing definitions by examples. Board and Meyer-ter-Vehn on introducing assumptions at the point of economic use.

### TW-04 · Medium priority · Separate the quantities competing for the same symbol (D3, D4)

**Diagnosis.** The developer loses $R$ (121), the alignment reduction is $R_A$ (196), and its extrema become $R^-,R^+$ just as they are compared with $(1+\phi)R$ (206–233). The generic outcome convention would suggest $R_A^-,R_A^+$. The letter $N$ denotes a share function (164), a country count (260) and a continuation mass (495). The buyer type $x$ becomes the maximum closed share at 237 and an arbitrary closed reference at 579.

**Impact.** The $R$ collision obscures the units of Beijing's decision. The other collisions are local but make it harder to reconstruct a proof from the text.

**Suggestion.** Keep $R$ for foreign income, $R_A$ and $R_A^\pm$ for alignment reductions, and write $R_{A,i}^\pm$ in the extension. Use $n_F^+$ directly at 237 or label it $\bar n_F$. Keep $N(B,\lambda)$ and use a separate market count and a second-date mass in A.1. At 150 define $Q_j$ as the cutoff probability *if a demand were imposed*, which gives it a continuation meaning even when $\pi_j=0$. The game's strategies already supply this value.

**Reference.** Thomson §§3–4 on predictable notation and defining the type of an object.

### TW-05 · Medium priority · State where the shape restriction does work (D5, D8)

**Diagnosis.** Proposition 1 gives the ratio condition and a uniform example, but its political meaning appears most directly in the conclusion (162, 432). The phrase “increases strictly from $B_O$ to $B_F$” at 164 risks confusing changes in the argument with levels of the share. For example, under certain certification Table 4 reports forced shares below both secure-service benchmarks for Table 1. Also, 647 cites A.2's “fixed-frequency comparison under uniqueness.” A.2's constant-frequency subsection assumes the ratio condition. The later common-rule paragraph, with the rule identically one, supplies the required conclusion under forced-root uniqueness alone.

**Impact.** Readers need to see why the restriction can order frequencies at different endogenous bases, and why several later results survive without it. A uniform example demonstrates consistency but leaves the economic exclusion obscure.

**Suggestion.** Before Proposition 1, explain that the chance of an exception may rise with US business at risk, but at most proportionally on each interval. A large concentration of exception costs just above the currently exposed margin could violate this condition. Write $N(B_O,\lambda)<N(B_F,\lambda)$ at every fixed $\lambda$, with the weak ordering in $\lambda$ stated separately. At 647 cite the common-rule paragraph of A.2 with $\pi\equiv1$ and unique forced shares. At 313 label the general monotonicity claim and the additional inversion assumptions as separate parts, as detailed below.

**Reference.** Board and Meyer-ter-Vehn on statement design and motivating restrictive assumptions. Thomson §5 on matching a proof to its hypotheses.

### TW-06 · Moderate priority · Let the proof structure do more of the reading work (D6)

A.1 explicitly resolves optimal switching away from the marginal buyer, unexpected shares and support for pairs (485–519). A.2's normalization handles saturation as well as interior alignment (523–544). A.3 handles tangencies, strict financing ties and the possibility that the funded subset is empty or noncompact (558, 575–577). These are material strengths. No additional equilibrium selection should be inferred from the examples.

The appendix generally uses connected explanatory prose around formulas. The density proof and the long numerical paragraph at 641 are harder to scan. My assessment against Thomson's 52–63.5% natural-language benchmark is qualitative. I did not calculate a percentage of words or glyphs. Subheads serve as proof landmarks, with few numbered steps or explicit end markers. Add short steps for (i) budget of risk reduction, (ii) mass of switching administrations and (iii) necessary bound in A.5. Divide 641 by forecast, then put the density comparison last. Give each major argument a final sentence identifying its proved result, especially where auxiliary bounds follow. In A.3 explicitly close the guarantee proof before the insufficient-switch construction. The technical detail belongs in this appendix. The three-sentence political proof in TW-01 is the main exception worth moving forward.

**Reference.** Thomson §5 on verbal scaffolding, separate cases and proof endings.

### TW-07 · Lower priority · Make near-tangency and the choice of examples legible (D7, D9)

Figure 2, p. 4, makes the ordering of delivery, election, failure and exemption precise. Figure 1, p. 3, reports explicit values and warns about differing scales. Figure 3, p. 10, has a harder task. The closed left vertical segment starts at about 0.620123, so close to the dashed 0.620 reference that the gap nearly disappears at page size. The caption correctly explains the gap. Add a short annotation at the endpoint or a magnified inset, and mark the vertical axis as mean valuation $\mu$ on the plot itself. The two panels use different means and scales. Put the means beside their dashed lines so the figure cannot be read as one cross-policy comparison. A Venn diagram would add little because ordering and root location carry the argument.

The insurer is memorable and the two first-period advantages in 49 illustrate opposite sides of the cutoff. Table 1 changes one political primitive, Table 2 explicitly changes technologies relative to Table 1, and A.7 explains exploratory selection. Retain these features. For a further explanatory example, use the existing three shares at 214 beside Proposition 2, with an extra column indicating whether Beijing pays. This already illustrates a guarantee for one government's preference and contingency for the other. No new parameter search is needed.

**Reference.** Thomson §4 on examples that distinguish neighboring concepts and §5 on the use of diagrams in arguments. Board and Meyer-ter-Vehn on purposeful examples.

## Notation inventory

Related symbols are grouped by function. The introduction column gives first substantive definitions, with earlier appearances flagged. Standard probability, integration, derivative, positive-part and extremum operators have their usual meanings.

| Symbol | Meaning | Introduced | Used | Issue or recommendation |
|---|---|---|---|---|
| $j,F,O$ | Access policy, closed and open weights | 86–88 | Throughout | Keep the verbal labels in table headers. |
| $\tau,R,\phi,C$ | Transfer, lost exclusivity income, financing cost rate, real release cost | 86, 121, 206 | 227–256, 573–590, 657 | Preserve $R$ for income alone. |
| $x,9-x,1-B_j,g$ | Permanent type, work required, premium, current American advantage | 88 | 127–133, 481–495 | $x$ reused for roots. |
| $B_j,h,d$ | Secure initial share, common repeat premium, price improvement $B_F-B_O$ | 88–94 | 129–135, 183–192, 419–426, A.1–A.7 | Explicitly associate secure share with $q=0$ when introducing $B_j$. |
| $n,n_j,n_F,n_O,\Delta n$ | Initial US share, own-policy roots and open minus closed change | 105, 131, 156, 183 | Throughout | Write $\Delta n=n_O-n_F$ once before the identity. |
| $\beta,\mu,\varepsilon,G$ | Realized and mean political value, election shock and its CDF | 106, 119 | 145–150, 260, 307–350, A.1–A.7 | $\mu$ appears in Figure 1 and Table 1 first. Add its verbal definition to the figure. |
| $a,c,a_j,A_j$ | Alignment action, cost coefficient, response if certification, expected additional alignment | 108, 119, 143, 150 | 194–256, 340–346, A.1–A.7 | Capitalization separates realized response from expectation. |
| $Z,m_1,m_2,v$ | Exception cost, two margins, Beijing's cost per unit aligned | 109, 119–121 | 137–145, 184–210, 346–350, A.1–A.7 | Timing clear. |
| $q,f(q),\mathcal L_j$ | Overall suspension probability, buyer transform, loss to domestic firms from a cutoff | 127–133 | 141–156, A.1–A.7 | Distinguish $\mathcal L$ from ordinary $L$ in inversion. |
| $p,D$ | Suspension given failure, expected cost conditional on failure | 137–141 | 143–150, 208, 370, A.1–A.7 | $D$ also appears as superscript for discretion. |
| $T_j,\pi_j,Q_j,q_j$ | Demand threshold, demand probability, cutoff under a demand, unconditional cutoff | 145–150 | Throughout | Specify hypothetical $Q_j$ when the demand has zero probability. |
| $S_j,I_j,E_j(\mu)$ | Residual, feasible interval, equilibrium set | 152–156 | 216–248, 354–360, A.1–A.5 | Mark imposed-rule sets when discretion is suspended. |
| $B,\lambda,N(B,\lambda),\pi(n)$ | Generic secure share, fixed demand frequency, implied share, common rule | 162–177 | 307, 523–546, 643 | Reserve the function $N$ for initial shares only. |
| $\Pi_j,\bar q,k,z$ | Supplier profit, risk ceiling, inverse transform at ceiling, gain target | 184–191 | 241, 358, 548–558, 618 | Distinguishable from $\pi_j$ and $Z$ by case. |
| $R_A,\delta,R^-,R^+$ | Reduction in alignment, loss target, its extrema | 194–204, 218–222 | 227–266, 340–344, 568–590 | See TW-04. |
| $U_j,V_j,(\cdot)_+$ | Washington's ex ante payoff, demand option, positive part | 206–210 | 230, 274, 346–350, 515–517, 577, 608–612 | State the positive part in words if desired. |
| $X_j,X_j^-,X_j^+,n_j^\pm,A_j^\pm,U_j^\pm$ | Continuous outcome and attained extrema over its own root set | 216–233 | 237–266, 517–590 | Good warning against taking all extrema at extreme shares. |
| $A^P,A^D$ | Open alignment under prior rule or discretion | 250–256 | 272, 579–584 | Keep the common closed reference explicit. |
| $N,i,\omega_i,\beta_i,\mu_i,R_i^\pm$ | Number of markets, index, buyer weight, country values and loss extrema | 260–266 | 268–301, 586–590 | Country indexing clear except $N$ and $R$. |
| $r_j,w_j,M_j,G^{-1}$ | Forced share, required demand probability, mean supporting a share, electoral quantile | 307–313 | 321–344, 596–614, 659–690 | Move domain restrictions ahead of the inverse formula. |
| $e,L_j,K_j$ | Shock half-width, forced and ordinary endpoint mean cutoffs | 313 | 321–328, 374, 596–606, 657–696 | $L$ need not be below $K$. |
| $\alpha_F,\alpha_O,J_F,\mu^*$ | Forced concessions, alignment on closed root curve, US indifference mean | 340–348, 378 | 608–614, 647, 685–692 | Keep $\mu^*$ conditional on the identified demand pattern. |
| $\rho,w_L,w_M,w_H$ | Density cap and low, middle, high buyer fractions | 368–378 | 620–649 | Use $\omega$ for fractions to distinguish them from $w_j(n)$. |
| $N$ in A.1 and Table 3 | Actual continuation mass and sample count respectively | 495, 396 | 495, 398–400 | Sample count is conventional. Rename continuation mass. |
| $a_B,I_B,L_B,R_{B,\lambda},B_1,B_2$ | Generic response, interval, required and supplied survival ratios, two secure shares | 525–538 | A.2 | Local definitions suffice. |
| $t,H,x,y,u,G_P,G_D$ | Share shortfall, auxiliary upper support, reference and two open roots, gross financing benefits | 552, 566, 579–584 | A.3, 624–635 | $H$ later denotes a polynomial. $G$ otherwise denotes a distribution. |
| $\mu_1,\mu_2,S_n,S_\mu,dn/d\mu$ | Two means, partial derivatives and branch slope | 594 | A.4 | Adequately distinguished from a global ordering. |
| $K,[x,y],P,H,P',H'$ | Local algebraic term, root bracket, numerator and denominator polynomials and derivatives | 624, 645, 663 | A.5, A.7 | Local $K$ is explicitly signaled but close to the endpoint notation. |

## Result-by-result assessment

| Result | Context and statement | Proof and intuition | Implication and recommended presentation |
|---|---|---|---|
| Proposition 1, 160–175 | The old demand frequency is fixed at a specified reference. The ratio restriction precedes both claims. | A.2, 523–544. Required survival per buyer strictly rises while delivered survival per buyer weakly falls. The cap on alignment is handled explicitly. | **Keeping the old share already requires lower demand frequency at the two actual bases.** Keep the necessary direction, clarify the two arguments of $N$ and state where the ratio condition matters. |
| Proposition 2, 214–248 | The three-root example motivates possible and guaranteed outcomes. The table distinguishes policy comparisons and actual losses. | A.1, 513–519 gives attainability. A.3, 556–577 separates extrema, sign tests, incentives and funded outcomes. The audience would benefit from the short sign proof in the text. | **A guarantee forces demand abandonment at every old base. A single gain does not.** Add this as a formal part. Add a row or displayed condition for possible actual expansion requiring one pair with both $n_O>n_F$ and $vR_A>C$. |
| Corollary 1, 260–301 | A common election and separate decisions precede the aggregate inequalities. One cost covers every market. | A.3, 586–590. Separability at each draw licenses simultaneous attainment. Under Proposition 1 the prior comparison loses everywhere. | **A worldwide gain requires a local reversal under the stated prior comparison.** Distinguish the share test conditional on release, funding and the further frequency restriction. Keep buyer weights in share accounting and the single cost in the political test. |
| Proposition 3, 303–338 | The text motivates feedback well. The general ordering and the stronger assumptions for inversion are packed together across pp. 9–10. | A.4, 594–606. A residual shift orders extrema. The inverse formula lists interior roots, with separate endpoint tests and explicit equality rules. | **Higher stakes weakly lower both extreme shares. Cross-pair comparisons remain unordered.** Use parts (a) ordering, (b) recovery of all roots and (c) complete deterrence. Say explicitly to take the union of all qualifying rows. At equality refer to 606. |

**Additional consequences.** The two-date choice proof at 485–495 explains the common $h$ mechanism correctly. Equal repeat premia imply that the marginal firm compares two repeated relationships when access continues. Under a cutoff it gives up experience with the Chinese supplier. This yields the risk term $hq/(2-q)$, and constant risk shifts the first threshold by exactly $-d$. The separation of supplier profit from national value at 183–210 and 346–350 is particularly effective. A drop in customers can coincide with higher supplier profit. A higher first margin can change Washington's ex ante ranking while leaving its enforcement decision unchanged. In 419–426 and 653, the individual-offer prediction is appropriately conditional on identical risk and experience. The country associations on pp. 12–13 supply no observation of either the required same-base decision or the equilibrium sets. Preserve that limitation.

## Prioritized constructive revisions

1. Put the same-base necessity, its failed converse and the fixed-rule example next to Proposition 2. State the joint requirement for a possible funded gain there.
2. Correct the direction of the electoral-mass explanation at 368–372. Show the mass interval if the current heading is retained.
3. Define the three political counterfactuals together. Motivate the ratio restriction and state the exact fixed-frequency inequality. Separate the general and conditional parts of Proposition 3.
4. Keep alignment extrema visibly distinct from real resource costs. Give the left endpoint in Figure 3 a readable annotation. Divide the long counterexample proof by forecast.

These changes use the existing game, proofs and illustrations. They preserve the distinction between a policy comparison, a funded release and a prediction that holds for every admissible pair.
