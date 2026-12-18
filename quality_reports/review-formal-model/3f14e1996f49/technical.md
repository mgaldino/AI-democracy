# Technical presentation review (Thomson / Board and Meyer-ter-Vehn)

## Score — 8.5/10

The paper makes a difficult distinction unusually clear. A buyer can face a smaller loss in a suspension even as a larger customer base increases the partner's aggregate exposure. The decision to require certification then depends on what Washington would actually obtain. Figure 2 and A.7 make the distinction precise. The main remaining revisions concern the scope of the equilibrium characterization, the division of labor among the proposition's hypotheses, and the accounting for profit. I found no reason in this reading to overturn the expansion test or the comparison of government preferences.

**Artifact.** Contract `ia_diffusion:3f14e1996f49:round2`, Markdown and JSON, gate PASS. Source `ia_diffusion.Rmd`, SHA-256 `3f14e1996f499394596e478b79fbca31b738a8ffd49d08fcb1d0849fbb65ac03`. PDF `output/pdf/ia_diffusion.pdf`, SHA-256 `d36d0ee174eac18e9a362463dbecfb7e3b28e680c62912dd72904a3feb26f876`. Both hashes checked. References to lines below use this source.

**Coverage.** I read the complete source and the text of all 12 PDF pages and inspected all 12 rendered pages. Coverage includes the abstract and motivation (pp. 1–2), Table 1 (p. 2), the game and Figure 1 (p. 3), solution and proposition (p. 4), Figure 2 (p. 5), government preferences and multiplicity (p. 6), evidence and proposed experiment with Table 2 (pp. 6–7), conclusion and references (p. 8), A.1–A.2 (p. 9), A.3–A.4 (p. 10), A.5–A.6 (p. 11), and A.7 (p. 12). The contract's account of the claims and qualifications is supported by the paper. TF1 concerns a sentence in the manuscript that goes beyond the outcome characterization needed by the contract. This is an independent presentation review by inspection. I ran no project scripts, reestimated no data, and did not certify mathematical correctness or external references.

## Structure of the model

Beijing offers a transfer for verifiable release or abstains. The developer trades the transfer against lost exclusivity income. Observing access and their private costs, a unit mass of buyers already committed to the same AI task simultaneously chooses a supplier. Each compares a net service advantage with the expected loss from interruption. The resulting US share is public and fixed when an election reveals Washington's value of alignment. Washington values served contracts and alignment, chooses ordinary service or certification, and learns the cost of an exception only after failure. The partner chooses costly additional alignment to limit expected disruption. Beijing values lower alignment with Washington and bears lost external earnings and a fiscal cost. Independent shocks, sequential optimality, correct aggregate forecasts taken as given by each buyer, identical forecasts for identical access, and the stated tie rules determine the relevant outcomes conditional on adoption roots. The main comparisons have one root per access regime. A.6 enumerates alternatives separately without country selection.

## Scorecard

| Dimension | Verdict | Reason |
|---|---|---|
| D2. Model presentation | Excellent | One page introduces the actors, objectives, information, timing, and equilibrium of one game before solving it. |
| D3. Notation | Adequate | The probability notation is economical. The commercial profit level remains implicit before differencing (TF3). |
| D4. Definitions | Needs improvement | Retention is an outcome that can follow distinct offers. The full-game paragraph claims more precision about actions than the tie rules deliver (TF1). |
| D5. Statements of results | Adequate | The conditional expansion test is exact. The lead-in groups a slope condition with bounds on electoral support (TF2). |
| D6. Proofs | Excellent | The appendix supplies the key steps for existence, uniqueness, comparisons, the counterexample, and the separate enumeration. |
| D7. Figures and tables | Excellent | The timeline and counterfactual curves answer different questions. One float interrupts a measurement definition (TF5). |
| D8. Assumptions and logic | Adequate | Regularity and support conditions are local to the results. One strict comparative statement needs its positive-enforcement qualification (TF4). |
| D9. Examples and applications | Excellent | The numerical cases separate competition, insurance, deterrence, and the choice to fund. The data section explains what goes unobserved. |

## Detailed assessment and recommendations

### TF1. State exactly what a pair of continuations determines

**D2, D4. Priority 1.** Page 3, lines 72 and 105. Page 6, lines 169–173 and 187. A.4, lines 321–325. The full-game paragraph says that a pair of continuations “determines Beijing's offer.” If funding is unattractive, abstention and a refused offer below \(R\) both preserve exclusivity. A.4 explicitly equates their continuations and charges the fiscal cost on a transfer. The tie rule favoring retention leaves these two ways of retaining exclusivity equivalent. The smallest-offer rule applies only to successful offers. This matters for the description of strategies, even with a unique adoption share in each regime. It has no effect on the predicted access regime, purchases, or concessions.

**Recommendation.** Replace the sentence with “A pair of continuations determines whether Beijing secures release. If it does, it offers \(R\).” If a particular action under retention matters to the author, state that abstention represents all unsuccessful offers. No new selection rule over adoption roots is needed. The same distinction applies to the marginal buyer at line 121. The displayed weak inequality specifies an innocuous purchase convention at a single type of mass zero. The uniqueness result concerns the share. *Thomson, §4, definition of the object characterized.*

### TF2. Separate the electoral bounds from the adoption slope

**D5, D8. Priority 1.** Page 4, lines 133–145. A.3, lines 310–317. A.7, lines 382–384. The phrase “the bounds of the electoral support satisfy” governs three inequalities. Only two involve those bounds. The first two impose certification under every closed forecast and ordinary service under every open forecast. The third makes the closed residual strictly increasing. A reader trying to understand why the proposition cannot establish the whole of Figure 2 needs this distinction. In particular, the open support restriction rules out a demand even away from equilibrium. A.7 allows such demands at low shares and excludes those shares as equilibria.

**Recommendation.** Group the support inequalities together and follow them with “Also assume \(1+Q_F'(n)>0\) in the interior of \(I_F\), so that \(n+Q_F(n)\) is strictly increasing.” Introduce the result with a sentence naming the two certification patterns. Keep the existing if-and-only-if expansion test within these hypotheses. This would also make clear why a change in demands is imposed across all forecasts in the proposition and established only in equilibrium in the weaker-backup example. *Board and Meyer-ter-Vehn, organization of theorem statements and economic interpretation.*

### TF3. Define the level of expected profit before using its change

**D3, D4, D6. Priority 2.** Table 1, lines 51–60. Pages 3–4, lines 74, 115–128 and 141–143. A.2, lines 299–304. A.4, lines 327–332. A.5, line 360. The paper gives the margin per served contract and the probability of interruption. A.2 asks the reader to subtract “the two expected profits” and first uses the symbol in \(\Delta\Pi\). An explicit definition of \(\Pi_j\) would explain why the middle row has a 0.16 increase in share, a 0.3424 gain for US suppliers and a 0.0432 gain for Washington. These are different objects. The option value already incorporates the loss of suspended sales.

**Recommendation.** Immediately after the adoption equation, or at the latest before the A.2 identity, write “At each policy's own root, US suppliers expect to earn \(\Pi_j=mn_j[1-q_j(n_j)]\).” The government comparison on p. 6 can then refer to the ordinary-service benchmark \(mn_j\) in \(U_j=mn_j+V_j\). Adding \(V_j\) to \(\Pi_j\) would double count forgone sales. The paper's existing government calculation is correct on this point. *Thomson, §§3–4, symbols and definitions before use.*

### TF4. Qualify strict reductions in alignment at a fixed share

**D4, D8. Priority 2.** Pages 1 and 4, lines 31, 109–115 and 133. A.1, lines 280–291. A.4, line 332. The sentence “At a given share, a backup reduces alignment under certification” is strict in ordinary usage. From \(a_j=n\ell_jp(n)/c\), the change is strict when \(np(n)>0\). The general setup allows zero enforcement even at a positive share. For instance, when an exception is always free, both conditional alignment choices are zero. A.4 already uses the weak ordering. The proposition imposes positive enforcement everywhere relevant.

**Recommendation.** Write “At a given positive share, a backup reduces the concession under certification whenever suspension remains possible.” The next sentence about a persistent demand then follows directly. In the opening, “when a suspension is credible” would convey the same qualification if desired. *Thomson, §4, boundary cases. Board and Meyer-ter-Vehn, exact scope of the result.*

### TF5. Keep each measurement definition together through the page break

**D7, D9. Priority 3, layout only.** PDF pp. 6–7, lines 197–220. Table 2 intervenes between “Microsoft AI Economy Institute (2026, 10)” and “reports the level of DeepSeek's share in 2025.” The table remains legible. The interruption occurs precisely where readers must distinguish a change in one share from a level in another.

**Recommendation.** Put the Microsoft sentence and country counts in a short paragraph kept together, or shorten the preceding paragraph enough to complete that sentence above the float. Check the rendered break. The confidence intervals, sample sizes, and descriptive interpretation need no change on this account. *Board and Meyer-ter-Vehn, proximity of a display to its explanation.*

## Notation inventory

The table lists economic objects and local proof notation. A missing argument in the solution denotes evaluation at the current forecast or the indicated policy's root.

| Symbol | Meaning | Introduced | Used | Issue |
|---|---|---|---|---|
| \(j,F,O\) | Access index, closed and released weights | 72–76 | 105–393 | Clear |
| \(t,R,\phi\) | Transfer, foregone foreign income, fiscal cost per unit raised | 72–74 | 169–173, A.4–A.7 | TF1 concerns actions |
| \(a,c\) | Additional alignment and quadratic cost coefficient | 74–76 | 103–119, A.1–A.7 | Clear |
| \(v,m\) | Beijing's loss per unit of alignment and margin per US contract served | 74 | 109, 169–189, A.1–A.7 | TF3 |
| \(b_j,x,\ell_j\) | Certain-access share under uniform costs, private cost disadvantage, loss per buyer in a cutoff | 76 | 121–165, A.1–A.7 | Clear |
| \(n,n_j\) | Observed or forecast US share and policy-specific root | 76–78, 123 | 109–191, A.1–A.7 | Clear |
| \(\beta,\mu,\varepsilon\) | Realized value of alignment, bilateral mean, election shock | 74, 78 | 115–191, A.1, A.3–A.7 | TF2 |
| \(Z,\bar z\) | Cost of an exception and upper bound in the uniform case | 94, 103, 135 | 109–145, A.1, A.3, A.5–A.7 | Clear |
| \(p(n),D(n),D_F\) | Enforcement probability after failure, expected cost after failure, cost at the closed root | 111, 353 | 113–179, A.1–A.7 | Clear |
| \(a_j(n),T_j,\pi_j\) | Alignment under certification, political threshold, probability of certification being required | 113–115 | 117–191, A.1–A.7 | TF4 |
| \(A_j,q_j\) | Expected additional alignment and unconditional cutoff probability | 115–117 | 121–191, A.1–A.7 | Clear |
| \(I_j,B_j(n)\) | Candidate interval and forecast-to-purchase map | 123, 295 | A.2–A.7 | Clear |
| \(Q_j(n),H(n)\) | Expected buyer loss given certification and closed residual under universal certification | 133, 312 | 135–143, A.3, A.5–A.7 | TF2 |
| \(V_j,U_j,\mu^*\) | Value of discretion, Washington's expected payoff, conditional break-even valuation | 177, 329, 183 | 179–189, A.4–A.7 | TF3 |
| \(\Delta,\Delta n,\Pi_j,\Delta\Pi\) | Open minus closed, share change, expected supplier profit and change | 299–302, 360 | A.2–A.5 | TF3 |
| \(\Delta_C,\Delta_U\) | Gains from release for Beijing and Washington | 323, 336 | A.4–A.5 | Clear |
| \(s,\mathbf 1\) | Exposure weighted by enforcement and indicator | 280, 277 | A.1 | Clear |
| \(u,d,w,M\) | Complement of share, \(c/\ell_j\), required demand probability, implied electoral mean | 345, 366–368 | A.5–A.7 | Clear |
| \(L,Q(n,L),T(n,L),\pi(n,L)\) | Open cutoff loss and corresponding conditional loss, threshold and demand probability | 376–379 | A.7 | Clear |
| \(Q_L,Q_n,[r,s]\) | Partial derivatives and a local bounding interval | 382–384 | A.7 | Local reuse of \(s\) is clear |
| \(n^C,a^C,q^C\) | Share, alignment and risk under imposed certification after release | 386–391 | A.7 | Clear |
| \(N\), CI, HC3 | Sample size, confidence interval and robust standard error convention | 207–216 | Table 2 | Clear |

## Result-by-result assessment

The paper has one labeled proposition. The other rows identify the logical role of each derivation.

| Result and context | Statement and proof | Intuition and implication |
|---|---|---|
| A.1, p. 9. Service after investment | The exception cutoff and partner's best reply generate the demand threshold. Completing the square establishes feasibility and uniqueness. | More customers raise exposure and the cost to Washington of enforcing the threat. A concession can occur without a cutoff. |
| A.2, p. 9. Any pair of roots | A continuous enforcement probability suffices for existence. The two differences are identities for any pair of roots. The proof treats \(p=0\) separately. | Expected loss savings must exceed competitive erosion for expansion. Suspended sales also affect profit. |
| **Proposition**, p. 4 and A.3, p. 10 | In the stated region, both roots are unique, open alignment vanishes, and expansion occurs exactly when \(b_O\in I_F\) and \(Q_F(b_O)>b_F-b_O\). The increasing residual proves the test. | Evaluate the closed loss at the candidate open share. When the test passes, more buyers and uninterrupted service jointly raise profit. |
| A.4, p. 10. Full-game comparison | Each continuation pair gives the funding inequality and Washington's preference. The threshold in the mean holds while the two political patterns persist. | Beijing pays for avoided concessions. Washington can favor the same outcome because purchases adjust. Only Beijing finances it. |
| A.5, p. 11. Hypothetical markets | Uniform-tail formulas, strict bounds, and continuity support Table 1 and local robustness. A separate unfunded comparison shows profit can fall with a larger share. | Identical gains for suppliers can coexist with opposite US government preferences. |
| A.6, p. 11. Multiplicity | The increasing inverse equation yields exactly one interior root in addition to the two boundary outcomes at the specified mean. | Only the lowest closed share induces funding. The enumeration supplies no country assignments or probabilities. |
| A.7, p. 12. Weakening the fallback | Monotonicity in the loss and bounds over intervals exclude lower discretionary roots. The constrained and fixed-risk comparisons cross the closed share at different losses. | At \(L=0.36\), 37.19% is conditional on a release that Beijing would decline to finance. Anticipated imposition leaves 40% under retention. Discretion gives 56%. The fixed-risk 39.584% is accounting. |

**Proof style.** A.1–A.4 introduce the object before manipulating it and end with a consequence. A.5–A.7 are denser, but the argument for excluding low forecasts precedes the numerical bounds in A.7. Descriptive headings separate steps there. The square marks the end of A.3 and A.7, and the other sections have identifiable verbal conclusions. The prose-to-mathematics assessment is qualitative. I did not compute a token share or treat a target proportion as a validity test.

**Examples and evidence.** Figure 1 labels the exceptional last move. Figure 2 distinguishes optimizing, imposed certification, and fixed risk with direct labels, line styles, and two crossings. The abstract preserves the contingency of mandatory certification. The two tables distinguish hypothetical payoffs from descriptive percentage-point estimates. The proposed assistance comparison on p. 7 explicitly allows common political spillovers and skill transfer. Its estimand remains distinct from the market-wide effect of release. These features make the analysis accessible without a second game, an additional theorem, or a country-specific equilibrium choice.

## Prioritized revisions and finding index

| ID | Priority | Locator | Revision |
|---|---|---|---|
| TF1 | 1 | pp. 3, 6, 10, lines 72, 105, 169–173, 187, 321–325 | Characterize release and the successful transfer precisely. |
| TF2 | 1 | pp. 4, 10, 12, lines 133–145, 310–317, 382–384 | Separate support restrictions from monotonicity. |
| TF3 | 2 | pp. 4, 9–11, lines 123–128, 299–304, 327–332, 360 | Define expected supplier profit before differencing. |
| TF4 | 2 | pp. 1, 4, 9–10, lines 31, 109–115, 133, 280–291, 332 | Condition strict alignment reductions on positive exposure and enforcement. |
| TF5 | 3 | pp. 6–7, lines 197–220 | Keep the Microsoft measure's subject and verb together. |
