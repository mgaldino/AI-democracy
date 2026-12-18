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
