# Formal model review · Editorial letter

*AI Diffusion under the Threat of Economic Coercion*  
18 December 2026 · Simulated editorial decision · **Minor revision**

The most persuasive result is that Washington's freedom to drop a political demand can determine whether Beijing pays to make an American contract safer. This result deserves to lead the revision. The paper can support it with its existing game if readers understand how a local backup remains available when firms correctly expect never to need it.

## Assessment

| Dimension | Score | Assessment |
|---|---:|---|
| Model design | 8.5/10 | Strong mechanism with one important assumption to interpret |
| Technical presentation | 8.5/10 | Results stand, with local qualifications to the equilibrium and comparative statics |
| Exposition | 8.5/10 | Effective example and figure, with two similar cases to distinguish earlier |
| **Overall** | **8.5/10** | **A focused revision should suffice for the stated claim** |

I gave priority to design, followed by technical presentation and exposition. All three readers arrived at the same score independently. I retain those scores after checking the evidence. The main design concern affects the interpretation of a primitive. The proof of the illustrated possibility survives it. The technical qualifications sharpen what the paper characterizes, and the writing changes can help readers see why that characterization matters. A request for a more general theorem carries no penalty. I count overlapping comments on the proposition and pagination only once in this assessment.

The review uses the criteria of Dixit (2015), Varian (1997/2016), Thomson (1999) and Board and Meyer-ter-Vehn (2018). Its scope is the formal argument and its presentation. The scores do not measure the historical novelty of the result or the empirical strength of evidence for the mechanism.

## Why the result matters

In both Table 1's middle market and Figure 2's rightmost case, the US share of firms procuring AI for the task rises from 40% to 56%. The two observations alone cannot tell us whether Washington's response is essential. Hold release fixed and require certification while preserving the option to make exceptions. The American share reaches 43.64% with the better backup and only 37.19% with the costlier emergency switch. The latter case isolates the political decision. Let Beijing anticipate the rule and the distinction goes one step further. It would lose 0.0769 by funding that weaker backup, so it retains exclusivity and the share stays at 40%.

With discretion, Beijing gains 0.024 from release and Washington gains 0.0432. Aggregate exposure actually edges up from 0.20 to 0.2016. What falls is the probability of enforcement after a failed certification, from 60% to 44% at the two equilibrium shares. This distinction between exposure and the credibility of a threat gives the paper a clear contribution to the international political economy of AI. It is a bilateral possibility. The country estimates cannot tell us which firms had an operational fallback or which demands a government chose to forgo.

## Priorities for revision

1. **Explain where readiness comes from (DF1, DF3).** A firm that expects no interruption would save any avoidable expenditure whose only benefit comes after a cutoff. The game gives firms a supplier choice and treats fallback capability as available. Say what makes this plausible for the insurer. One interpretation is that ordinary model evaluation already provides the necessary capability and a switch incurs its residual cost only during a disruption. The author should decide whether that account fits the application. Also state what market the developer's lost exclusivity income covers. The illustration compares separate bilateral settings. A single global publication decision would require accounting for costs and benefits across markets.

2. **Distinguish the two examples at first mention (XF1, XF6).** Identify the abstract's case by its costlier emergency switch. Explain the interval between Figure 2's dots. At a loss of 0.33, keeping risk fixed yields 40.95% while keeping certification yields 39.04%, conditional on release. The partner's response and discretionary enforcement explain why the accounting exercise can even predict the wrong sign. Keep the subsequent funding decision separate.

3. **Specify exactly what is unique (TF1, TF2, XF5).** A pair of continuations determines whether Beijing secures release and the transfer it pays on success. When it retains exclusivity, abstention and an offer below the developer's reservation value have the same consequence. In the proposition, distinguish the two restrictions on electoral support from the slope condition on the closed adoption equation. The former fix certification choices at all feasible forecasts. The latter makes the residual strictly increasing. A.7 permits demands at low forecasts and rules those forecasts out as equilibria. Preserve the separate treatment of multiplicity without country-level selection.

4. **Make the payoff comparison easy to check (TF3, TF4, XF2).** Define supplier earnings $\Pi_j=mn_j[1-q_j(n_j)]$ before taking differences. Washington's payoff $mn_j+V_j$ already charges the lost sales through the option value. At a fixed share, conditional alignment falls strictly only if $np(n)>0$. In A.2 use “buyer threshold” where “cutoff” could suggest a suspension.

5. **Keep the evidence tied to the question it can answer (DF4, XF4, TF5, XF3).** The text already recognizes common deterrence across experimental arms. An individual offer of installation assistance would identify the effect of that offer under prevailing coverage. Mapping it into model payoffs requires extra assumptions. The author could use the last line of the abstract for the measurement lesson that an unused backup leaves no trace in web traffic. Keep the definition of the Microsoft outcome together across the break on pp. 6–7.

## Adjudication and scope

The [argument contract](argument_contracts/ia_diffusion/3f14e1996f49/argument_contract.md) passed before review. All readers used the same [manuscript](../ia_diffusion.Rmd), the [12-page PDF](../output/pdf/ia_diffusion.pdf) and proofs A.1–A.7. The [evidence by finding](review-formal-model/3f14e1996f49/adjudication.md) and [validated record](review-formal-model/3f14e1996f49/adjudication.json) preserve locations, counterevidence and dispositions.

- Contract ID `ia_diffusion:3f14e1996f49:round2`
- Rmd SHA-256 `3f14e1996f499394596e478b79fbca31b738a8ffd49d08fcb1d0849fbb65ac03`
- PDF SHA-256 `d36d0ee174eac18e9a362463dbecfb7e3b28e680c62912dd72904a3feb26f876`
- Contract JSON SHA-256 `8e3b0026d070bd7ac0731475810d5c265181dd587b7436c9aeb7853ef6b3af4a`

| Status | IDs | Editorial treatment |
|---|---|---|
| Confirmed (12) | DF1, TF1–TF5, XF1–XF6 | DF1 concerns interpretation. TF2 and XF5 overlap, as do TF5 and XF3. XF4 identifies an omission whose remedy is optional. |
| Partial (2) | DF3, DF4 | Clarify the geographic scope of the cost and the mapping of assistance to private returns. The bilateral accounting and the paper's existing limits on identification remain valid. |
| Refuted as a defect (1) | DF2 | A.7 suffices for the claim made. A general diagnostic would require an additional monotonicity assumption on the constrained open market. |
| Unresolved (0) | None | No material interpretive conflict remains. |

The author retains the choice of economic interpretation for readiness and the scope of the release cost, as well as editorial discretion over the abstract (DF1, DF3, XF4). The preserved bilateral scope matters for DF3. The record counts reader comments, including overlaps. Its technical disposition is `READY_FOR_IMPLEMENTATION`. This letter applies no changes to the reviewed manuscript.

## Strategic recommendation

Keep the game and lead with the reversal under mandatory certification. A short, credible account of operational readiness would do more for this version than adding another stage to the game. If readiness actually requires a discretionary investment that pays only after suspension, the author faces a different research question about sustaining that investment. The current result should then be explicitly conditional on capability. I would settle that interpretation before developing an empirical design or extending the theory beyond the bilateral AI market.

The full independent reviews follow in their original wording. The adjudication above governs the consolidated recommendation.

---

## Full review 1 · Model design

# Model design review (Dixit, Varian, Board and Meyer-ter-Vehn)

## Score 8.5/10

**AI Diffusion under the Threat of Economic Coercion** · Independent design assessment · December 18, 2026

- Contract ID `ia_diffusion:3f14e1996f49:round2` · Markdown and JSON read in full. Both agree with my reading of the argument. I found no material discrepancy requiring a change to the contract.
- Source `ia_diffusion.Rmd` · SHA-256 `3f14e1996f499394596e478b79fbca31b738a8ffd49d08fcb1d0849fbb65ac03`
- Rendered `output/pdf/ia_diffusion.pdf` · SHA-256 `d36d0ee174eac18e9a362463dbecfb7e3b28e680c62912dd72904a3feb26f876`
- Coverage includes all source lines 1–393 and the text of all 12 rendered pages. Pages 1–2 introduce the puzzle and Table 1, p. 3 specifies the game and Figure 1, pp. 4–6 solve it and develop Figure 2, and pp. 6–8 discuss Table 2, the proposed experiment, the conclusion and references. I read A.1 and A.2 on p. 9, A.3 and A.4 on p. 10, A.5 and A.6 on p. 11 and A.7 on p. 12. I assessed the logic and scope of the design. I did not rerun code, replicate the empirical estimates, audit page layout or independently verify priority in the literature.

## The model in one sentence

Beijing can pay for an outside option that makes a US threat less effective, and firms anticipating Washington's response can become more willing to buy the very service from which they have gained protection.

## Type of contribution

The paper isolates a political incentive to provide a second source and traces its consequences for entry into a bilateral economic relationship. Its strongest result joins three choices. A rival pays for access, the incumbent decides whether to demand alignment after investment, and firms choose the incumbent for the same task the rival could perform. The choice to finance release distinguishes a political account of who provides the option from the procurement implications of having an option. The main contribution is substantive theory in international political economy with a concrete application to AI.

## Assessment by dimension

### MD1. Quality of the question — Excellent

The hypothetical insurer on p. 1 makes the puzzle accessible. Would a Brazilian firm sign a contract with an American supplier precisely because it can keep paying claims if service stops? This question matters politically because the country could buy more from the United States and concede less to it. The stakes are intelligible even to a reader unfamiliar with model weights.

The global question is broad. The unit of analysis and denominator are specified immediately in L22–27. Every buyer has committed to AI for one task. US share measures procurement within that population. The paper answers how the prospect of coercion can change supplier choice, leaving aggregate take-up and the world distribution of sales outside the game. Table 2 appropriately illustrates the distance between a measurable country pattern and this question. Neither the narrative nor the examples need an assignment of countries to equilibria.

### MD2. Simplicity and KISS — Excellent

One page states the game and one further page reaches the expansion result. The restrictions on training, technological leadership, the generation, and the partner market let the reader concentrate on what happens after access is granted. The uniform cost distribution translates changes in expected losses directly into changes in market share. Separating the initial commercial advantage from the cost of emergency substitution is especially productive in Figure 2.

The removal test helps distinguish essential assumptions from useful elaboration.

- Set the cost of backing down to zero for sure. At every positive share, Washington will grant an exception. The partner has no reason to concede. Beijing will not pay a positive release cost for this political return. The domestic consequence of a public demand supplies an actual reason to enforce.
- Remove Beijing's valuation of alignment. A hypothetical release could still help US suppliers, but the proposed funding disappears. The Chinese developer and transfer connect this policy choice to a concrete opportunity cost. Once acceptance is solved, the entire stage reduces to one cost threshold.
- Eliminate variation in electoral values within a market while keeping the value strictly inside the region of universal demands under closed weights and no demands under open weights. The same comparison survives. Electoral uncertainty earns its place through the treatment of varying demand probabilities and the interior continuation in A.6. It need not drive the leading example.

The technology side is sparse enough that one operational premise carries substantial weight. DF1 addresses its interpretation. DF3 concerns the scope of the commercial cost that the transfer covers.

### MD3. Isolation of the mechanism — Good

There are two separate reasons why protection can attract contracts. It reduces losses upon suspension. It can also change the probability of suspension through Washington's decision to demand alignment. These forces need not reinforce each other. If certification persists, the weaker incentive to align makes failure more likely. A.1–A.2 preserve this distinction through the three events entering the probability of suspension.

The proposition on p. 4 gives sufficient conditions for a change in terms across all feasible forecasts. Within that region the closed demand equation gives an exact expansion test. This establishes when the new business compensates for competition. It does not establish how much of that business required Washington to change its policy. Even keeping certification could permit expansion in Table 1's middle market. Figure 2 and A.7 therefore do indispensable work. With a loss of 0.36, the conditional share under compulsory certification falls below the closed share, even though exceptions remain possible. Beijing, anticipating the constraint, would withhold funding. The implied share in that game remains 40%. The imposed-policy comparison at 37.19% isolates the procurement response conditional on release.

The proof of unique adoption at that endpoint goes beyond A.3. At low forecasts some administrations would demand alignment. A.7 rules out those forecasts as equilibria. This is stronger evidence of a strategically consequential demand decision than a second example in which all forecasts imply the same action. DF2 offers a compact way to carry this insight beyond the particular numbers.

The principal remaining design question is why a buyer can credibly switch even when it anticipates no suspension. The model treats the ability as available under release. That is coherent. Some natural readings of the insurer story would require an additional private decision with different incentives, as explained in DF1.

### MD4. Richness of insights — Rich

The model generates several distinct insights with the same primitives.

1. A weaker backup can leave the market just as large as a stronger one when both deter a demand. In the weaker case aggregate exposure even rises from 0.20 to 0.2016. A larger US customer base makes enforcement more costly, so the threat can weaken despite the greater aggregate damage from a cutoff. Market share, aggregate exposure and concessions have different political meanings.
2. The last two rows of Table 1 hold the commercial gain and the loss of alignment fixed. Washington's valuation of the concession changes its preference over release. The payoff threshold in A.4 has content while the certification patterns persist. A.5 separately illustrates why customer counts alone cannot determine profit outside the proposition.
3. Expectations can determine whether Beijing supplies the protection in the first place. A.6 enumerates all three closed continuations at the specified valuation. The calculation neither weights those continuations nor uses diplomatic distance to choose one. This is a valuable boundary on the unique-adoption comparisons.

The reasoning can travel to other services where integration precedes political demands and an independently usable substitute can survive interruption. The condition on infrastructure in the conclusion gives a useful criterion for deciding which applications qualify.

### MD5. Type and strength of contribution — Strong political mechanism and application

Taking the literature discussion on p. 2 on its own terms, Farrell and Gallini establish a reason for an incumbent to encourage a second source. Clayton, Maggiori and Schreger supply a reason a dominant power could value restraint. Bessler motivates the possibility of using different suppliers for different tasks. Here the rival has a political reason to finance protection even when the incumbent government would object. Suppliers compete for the same task, and the incumbent retains discretion over continued service. Table 1's final row makes this difference especially clear. The middle row alone could suggest a story of mutually desired restraint.

The model also clarifies what cannot distinguish these accounts. Conditional on the same usable fallback and access history, buyers care about expected losses and relative returns. Their purchases alone cannot establish why Beijing funded release. The funding inequality and the change in the political demand give the political mechanism its distinctive empirical content. DF4 concerns how much of that content the proposed experiment could reach. These are distinctions within the manuscript's comparison to the cited work. They do not establish a claim of historical priority.

### MD6. Model-building process — Mature

The worked market precedes the general game. A single change in the cost of interruption then separates the direct benefit of insurance from policy feedback. The analysis distinguishes an accounting exercise, a constrained government decision, the unconstrained equilibrium, and the financing decision under each institution. The profit counterexample in A.5 and the separate multiplicity treatment in A.6 are informative limits. This sequence shows refinement and discipline. The country exercise supplies motivation for better measurement. Its associations do not validate any equilibrium.

## Overall design verdict

The paper has a strong conceptual design. Its most persuasive evidence is the combination of two comparisons. The rival can fund a market expansion the incumbent government opposes, and a discretionary decision to refrain from pressure can make both procurement and funding possible. The largest remaining issue concerns the economic interpretation of readiness in a market where equilibrium protection goes unused. A narrow clarification would preserve the model. The other recommendations make its reach easier to assess without expanding the game.

## Constructive recommendations

### DF1. Explain why the fallback remains usable when equilibrium cutoff risk is zero

**Priority** High for interpretation. **Location** pp. 1, 3 and 5, L25–31, L72–76, L153–165, A.7 L393. **Claims** C01, C03, C06.

The text already requires surviving infrastructure and accounts for preparation costs in net returns. The remaining distinction concerns avoidability. Suppose a firm signing the American contract could independently save a strictly positive cost by skipping preparation whose sole benefit arises after suspension. At the open equilibrium with no demand, a negligible buyer cannot affect aggregate policy and expects zero private return from that preparation. Treating the cost as part of a net payoff would then leave open why the buyer actually incurs it. This deviation exists only in that alternative interpretation. The stated game contains no such action.

**Recommendation.** State which capability the buyer already has or acquires as part of ordinary operations. For example, existing infrastructure and routine model evaluation could make the copy usable, with the remaining emergency expense incurred only upon interruption. Alternatively, define the prepared service as an indivisible procurement package if that matches the intended application. In either case identify when readiness is observable or common knowledge before Washington decides. A separate investment game is unnecessary for the stated possibility result.

### DF2. Give a general diagnostic for when dropping certification is necessary

**Priority** Medium, optional strengthening. **Location** pp. 4–6 and 12, L135–143, L161–165, L189, A.7 L386–393. **Claims** C03, C06.

The main proposition tests expansion under discretion. The particularly informative test of whether keeping certification prevents expansion appears only in a numerical family. The same comparison can be expressed using existing objects.

**Recommendation.** For cases with unique discretionary adoption and $n_O=b_O>n_F$, suppose the imposed-certification residual $h(n)=n+Q_O(n)-b_O$ is continuous and strictly increasing on $I_O$ with a root $n^C$. If $n_F\in I_O$, then

$$
n^C\le n_F \quad\Longleftrightarrow\quad Q_O(n_F)\ge b_O-n_F.
$$

Indeed the inequality is just $h(n_F)\ge 0$. If $n_F<b_O-\ell_O$, even the lowest feasible share exceeds $n_F$. This diagnostic uses an extra condition on the open constrained residual, which A.3 does not impose. A.7 already supplies it for Figure 2. It clarifies when the change in Washington's action is pivotal conditional on release. The separate comparison of Beijing's incentives still determines whether that release occurs.

### DF3. Specify the commercial and geographic unit of the release cost

**Priority** Medium for application. **Location** pp. 2–3, 6 and 10, L60, L72–76, L169–173, A.4 L321–325. **Claims** C04, C05.

The fixed loss of exclusivity is explicit and the omission of further hosting margins is transparent. A transferable copy raises a different question. Is the one partner the entire politically consequential market for a release, or does the example hold consequences elsewhere fixed? A common publication cost and a bilateral gain must be on a comparable scale. The last two rows yield a net gain of 0.024 each in separate hypothetical worlds. They cannot support an inference about which individual countries would receive an unrestricted global release.

**Recommendation.** Identify the bilateral market as the entire relevant decision environment for each hypothetical release, or state precisely which other effects are held at zero. Explain what foreign exclusivity income the developer gives up even if the eventual hosting share changes. To convey sensitivity, note that an additional net cost of 0.024 in the same payoff units would exhaust the illustrated gain, holding the continuations and existing accounting fixed. No country aggregation or new pricing game is required.

### DF4. Link the proposed assistance contrast to a common political risk

**Priority** Low, optional empirical bridge. **Location** pp. 4 and 7, L121–128, L224–228. **Claims** C02, C09.

The paper already acknowledges shared deterrence, integration skills and the limits of an offer effect. It would help to spell out exactly which comparison disappears when two groups share the same risk. The baseline game assigns one access regime to the entire market. An individual treatment contrast requires a mapping from assistance to private returns within that market.

**Recommendation.** As an illustrative benchmark only, suppose assistance perfectly changes an individual buyer's payoff parameters from $(b_F,\ell_F)$ to $(b_O,\ell_O)$, leaves types comparable and has no other effects. At common anticipated risk $q$, the difference in US purchase shares is $q(\ell_F-\ell_O)-(b_F-b_O)$ under uniform costs. If deterrence drives $q$ to zero, only the competitive term survives in that contrast. At the same time the whole market can gain US buyers relative to a world without deterrence. This benchmark gives the existing caution a precise interpretation and keeps the actual offer effect separate from the market comparison.

## Finding index

| ID | Topic | Pages | Priority |
|---|---|---|---|
| DF1 | Operational readiness with zero equilibrium cutoff risk | 1, 3, 5, 12 | High for interpretation |
| DF2 | Conditional test of whether the policy response is necessary | 4–6, 12 | Medium, optional |
| DF3 | Unit and scope of the release cost | 2–3, 6, 10 | Medium for application |
| DF4 | Private comparison under a common risk | 4, 7 | Low, optional |


---

## Full review 2 · Technical presentation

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


---

## Full review 3 · Exposition

# Exposition review of *AI Diffusion under the Threat of Economic Coercion*

## Score — 8.5/10

The paper makes a memorable political argument by the end of page 1. China may finance a backup to reduce the concessions its trading partner makes to Washington. That protection can persuade a firm to sign the American contract for the very task the Chinese model could perform. The best further insight comes on page 5. The same gain in American sales can arise in two markets where Washington's decision to drop a demand plays quite different roles. Readers would benefit most from seeing that distinction earlier and understanding how the figure establishes it.

**Scope and source verification.** I read the full English source, including references and proofs, and inspected all 12 rendered pages of the PDF. I compared both with the Markdown and JSON versions of the argument contract. I found no material discrepancy with the contract. This assessment concerns communication under the Varian, Thomson and Board & Meyer-ter-Vehn rubric. It does not certify the mathematics, novelty, external references or data.

- Contract ID — `ia_diffusion:3f14e1996f49:round2`
- Source — `ia_diffusion.Rmd` · SHA-256 `3f14e1996f499394596e478b79fbca31b738a8ffd49d08fcb1d0849fbb65ac03`
- PDF — `output/pdf/ia_diffusion.pdf` · SHA-256 `d36d0ee174eac18e9a362463dbecfb7e3b28e680c62912dd72904a3feb26f876`

## Assessment by dimension

### ME1. Structure — Excellent

The sequence would work well in a seminar. Pages 1–2 introduce a concrete choice, place it in the literature, give a numerical example and ask whether the political response is essential. Page 3 puts the players, incentives and timing in one place. Page 4 solves the procurement problem and states the proposition. Page 5 answers the question posed on page 2. Page 6 solves the funding decision and distinguishes it from Washington's preference before turning to multiple equilibria. Pages 6–8 ask what an observer could learn, close the argument and give references. Pages 9–12 carry the proofs.

This order lets the reader grasp the economic payoff to a firm before confronting the political calculation of two governments. The timing diagram on page 3 earns its space. It distinguishes the election from the later revelation of the cost of an exception. The separate paragraph on multiplicity makes clear that the government decision can depend on expectations without attaching equilibrium probabilities to countries.

### ME2. Introduction — Excellent

The hypothetical Brazilian insurer has a specific task, a sunk integration decision and a reason to care about disrupted access. The second paragraph immediately limits the global question to supplier choice among firms committed to using AI. The next three paragraphs distinguish protection from substitution and explain why governments with opposing political interests can favor the same release. The literature enters after readers understand the puzzle.

The comparison on page 2 works because it varies who supplies the protection, who retains discretion and whether the rival model can perform the *same* task. Those distinctions explain what the paper adds to the arguments attributed here to Farrell and Gallini, Clayton and coauthors, and Bessler. The introduction makes a contribution claim a reader can evaluate without requiring a claim of priority.

**XF1 · High priority · Abstract and first example, pp. 1–2, lines 22, 41–43, 66. See also pp. 5–6, lines 153–165, 189, and A.7, lines 386–393.** The abstract correctly makes 37.2% conditional on release and says Beijing would withhold funding. The first example a reader encounters repeats the same 40% to 56% expansion under discretion. It uses a better backup, however, so keeping the demand would still allow expansion given release. The phrase “In one example” leaves the reader to identify the relevant case by matching the constrained share several pages later. Give the abstract case a verbal identifier that recurs on page 2. For example, “When switching to the backup is costly, American purchases rise from 40% to 56% only because Washington drops its demand. If Washington had to require certification of alignment, the share would be 37.2% given release. Beijing would then withhold funding, leaving the share at 40%.” The distinction is about which comparison the reader follows. The numbers agree across the paper.

### ME3. Writing and style — Adequate

| Check | Assessment |
|---|---|
| Sentence length and voice | Short active clauses usually give each decision to its owner. “Only Beijing decides” on p. 6 closes the preference comparison economically. The first person consistently marks the author's modeling choices. |
| Mathematical prose | Sentences generally start with words. The labels below the identity on p. 4 separate the reduction in expected loss from the competitive loss. A.1 and A.2 translate the key probabilities and profit change back into words. |
| Terminology | The distinction between expected alignment and alignment conditional on a demand is explicit. The text also separates a demand, failure and enforcement. XF2 concerns a local ambiguity in the appendix. |
| Notes and references | The affiliation and the data note use little space. The note on p. 7 gives the common standardization sample and dates. References fit with the conclusion on p. 8. |
| Rendered pages | The timeline, figure labels, table notes and proof displays are legible. XF3 concerns reading order across a page boundary. |

**XF2 · Minor · A.2, p. 9, line 295.** In “the cutoff implements the forecast,” *cutoff* means the threshold in buyer types. Just above, A.1 uses the same word for Washington suspending service. This double use occurs precisely where the reader moves from the probability of suspension to the mass of purchasers. Replace the clause with “the buyers' threshold rule reproduces the forecast share.”

**XF3 · Minor · Country evidence, pp. 6–7, lines 197–220.** In the PDF, page 6 ends with “Microsoft AI Economy Institute (2026, 10)” and page 7 inserts the whole of Table 2 before “reports the level.” The reader meets the estimates before finishing the definition of the second outcome. Keep the sentence and the two recovered country counts together ahead of the table, then inspect the resulting page break. A shorter introduction to the sources or moving the opening paragraph of the evidence section with the table would suffice.

### ME4. Length and stopping point — Lean

The main paper reaches its conclusion in eight pages including references. Each numerical exercise answers a different question. Table 1 explains a reversal in the American government's preference despite identical commercial gains. Figure 2 separates a political response from protection at unchanged risk. The multiple-equilibrium example explains why expectations can change funding. Each has a clear stopping point.

The appendix is navigable as an argument. A.1 resolves the political sequence and A.2 derives the general comparison on page 9. A.3 and A.4 separately establish the proposition and government preferences on page 10. A.5 checks the table and gives the lower-profit counterexample, while A.6 counts the continuations on page 11. A.7 gives the graph its own uniqueness argument on page 12. This separation preserves the different reach of the claims.

**XF4 · Moderate · End of abstract, p. 1, line 22, and evidence section, pp. 6–7, lines 195–228.** The abstract describes what the author uses the country data to examine but stops before giving the answer. The section's strongest insight is that even a randomized offer to individual firms can yield an effect of the opposite sign from the market response when political risk is shared. Close the abstract with the measurement lesson that page 7 already explains well. One possible closing sentence is “Country traffic data miss unused backups, and a firm-level test could miss protection shared by all buyers.” This keeps the proposed experiment in the conditional tense.

### ME5. Examples and intuition — Excellent

The first numerical example precedes the formal game. Table 1 cleanly separates contracted share, alignment and three different payoff changes. Returning to claims processing on page 5 gives a concrete reason why an emergency switch can be expensive even if the Chinese model competes well for new business. The comparison of aggregate losses of 0.20 and 0.2016 is particularly effective. It shows how weaker leverage can coexist with slightly greater aggregate exposure when enforcement after failure becomes less likely.

**XF5 · Moderate · Proposition, p. 4, lines 133–145, and its boundary, p. 5, line 165. See A.3, lines 310–317, and A.7, lines 382–384.** The sentence about “the bounds of the electoral support” introduces all three inequalities, including the slope restriction on closed-market expected losses. The paragraph after the proposition explains the expansion test well. An equally brief interpretation of the assumptions would explain why the later figure needs a separate argument. For example, “At every feasible forecast, every administration would demand alignment with closed weights and none would do so after release. The slope condition ensures that an increase in forecast American purchases induces a smaller increase in actual purchases, if any.” That last qualification matters because the derivative bound is one-sided. Page 5 can then refer directly to the low forecasts at which the second political condition fails.

**XF6 · Moderate · Figure 2 and surrounding text, p. 5, lines 151–165. See A.7, p. 12, lines 386–393.** The shading and two marked crossings offer a result that the prose skips as it moves from one endpoint to the other. In the interval between the dots, holding risk fixed predicts expansion even though maintaining certification precludes it. This is the clearest visual reason to distinguish an accounting exercise from an institutional counterfactual. Add one sentence beside the graph. For example, “Between the two dots, the dashed line predicts a gain at unchanged risk, but buyers would sign fewer American contracts than under closed weights if certification continued after release.” This reads directly off the figure and preserves the assumption of release. The funding decision on page 6 remains a separate step.

## Overall verdict on exposition

The prose already carries the main mechanism to an international political economy audience before the formal model begins. The most valuable revisions would help readers distinguish two examples with identical observed gains, understand exactly what the sufficient conditions buy and see why a firm-level comparison might miss a market-wide political effect. These changes fit within the existing structure. I would preserve the insurer, the bilateral scope, the separate treatment of multiplicity and the final sentence about entry and exit.

## Five highest-value improvements

1. **XF1** — Identify the costly-switch example in the abstract and distinguish the hypothetical 37.2% from the 40% under withheld funding.
2. **XF6** — Interpret the region between the two crossings in Figure 2.
3. **XF5** — Translate the two political conditions and the separate slope condition into words.
4. **XF4** — Give the abstract a substantive finding about the limits of observing protection.
5. **XF3** — Finish introducing the Microsoft measure before presenting Table 2.

## Finding index

| ID | Priority | Primary location | Subject |
|---|---|---|---|
| XF1 | High | pp. 1–2, 5–6 | Two examples with the same discretionary expansion |
| XF2 | Minor | p. 9, A.2 | Buyer threshold versus suspension |
| XF3 | Minor | pp. 6–7, Table 2 | Sentence split by the table |
| XF4 | Moderate | pp. 1, 6–7 | Measurement lesson in the abstract |
| XF5 | Moderate | pp. 4–5, proposition | Political and slope restrictions |
| XF6 | Moderate | p. 5, Figure 2 | Opposite predictions between the crossings |
