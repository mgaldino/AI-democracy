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
