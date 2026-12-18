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
