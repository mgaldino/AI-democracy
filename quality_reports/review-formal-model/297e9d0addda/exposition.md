# Report on the Exposition of the Model (Varian / Thomson / Board)

- **Manuscript**: "AI Diffusion under the Threat of Economic Coercion", `ia_diffusion.Rmd`, SHA-256 `297e9d0adddaa3754c7c8868661ab595195317b9ec57aedc2fbf08e82a65c242`, 30-page PDF
- **Contract**: `ia_diffusion:297e9d0addda:round1`. I read the paper first and the contract second. My reading does not diverge from it. X-03 adds a calculation on a point the contract records as untested.
- **Scope**: exposition and communication only. I did not audit the proofs.
- **Locators**: L = line of the Rmd, p. = page of the PDF.

## Score: 5.5/10

The paper has a good puzzle, a good opening example and a short main text, with every proposition stated by p. 11. Its central mechanism is hard to extract. The step that drives everything, namely that at a given level of sales a cheaper fallback makes some administrations stop asking, is never stated as a result in the main text. The main figure illustrates a different comparison from the headline proposition. The prose compresses several inferences into single short sentences. A theorist willing to reread pp. 5-9 will recover the argument. A typical reader in International Relations probably stops at p. 5.

### Where a first reading broke down

1. **p. 1, sixth paragraph (L35).** I did not yet know what Washington demands, who the "administrations" are, or why a forecast can "fulfill itself". The paragraph asks me to distinguish two explanations of a sales increase before I have understood one.
2. **p. 5 (L131-162).** Setup, solution and equilibrium definition run together. About fifteen objects are defined on one page, and no player's objective is displayed.
3. **p. 8, first two paragraphs (L226-228).** I needed Appendix A.5 to understand what "the closed rule" was and why the example mattered.
4. **p. 9 (L283-293).** The numbers 2/3, 0.48, 0.40, 50%, 52%, 4/15 and 2/39 belong to a market whose parameters appear only on p. 21.
5. **p. 11 (Proposition 4).** I could not tell which question about AI diffusion the result answers.

## Assessment by dimension

### ME1. Structure of the paper: Needs improvement

**What works.** The main text takes fourteen pages. Propositions 1, 2 and 3 appear on pp. 6, 7 and 9, well before Board's p. 15 mark. Section headings are questions, which helps navigation. The timeline (Figure 2, p. 4) is clear and complete. Long proofs are in the appendix.

**What does not.**

- **Two questions compete for the lead.** The abstract and L41 promise to explain why a rival would pay. The first results section (L164-234, pp. 6-8) answers another question: what a rise in American sales reveals about Washington's demands. The financing result, which answers the opening question, comes third, on p. 9. Both questions are legitimate and they share a mechanism, but the paper never tells the reader how they are ordered or why the second is needed for the first.
- **An extension precedes part of the baseline.** Corollary 1 extends the model to many countries on p. 10. Proposition 4 then returns to the single-country game on p. 11 to characterize its equilibrium shares. Its opening line, "Which shares enter the tests in Table 2?" (L342), points back three pages.
- **Generality comes before the simple case.** From p. 5 onward, results are phrased for pairs in E_C × E_O. Figure 1 and Table 1 have unique adoption, and the whole economic story can be told there. Varian's advice is to solve the simplest case first and generalize afterwards.

**A sequence that would serve the argument better**

| Section | Content | Approx. pages |
|---|---|---|
| Introduction | Puzzle, demand, mechanism, results, literature | 2 |
| Model | Players, timeline, displayed payoffs | 2 |
| What release does at a given level of sales | Backward solution, new Lemma 1, new figure, Proposition 1 | 2.5 |
| When does Beijing pay? | Figure 1 economy, Proposition 3, Washington's preference | 2 |
| What do sales reveal? | Multiple equilibria, the 80/83 example, Proposition 2 | 2 |
| One release, many countries | Corollary 1, Table 3 | 1 |
| What evidence would test the mechanism? | L432-440 | 0.75 |
| Conclusion | | 0.5 |

### ME2. Introduction: Needs improvement

**What works.** The first two paragraphs (L25-27) are excellent. "Why sign the American contract if the insurer were certain that Washington would do so?" is a concrete puzzle, and the answer teaches the role of experience without a symbol. There is no padding about the importance of AI. The line "Here a rival can make American service more reliable without any American promise of restraint" (L45) states the novelty in one sentence.

**What does not.**

- **The demand is never explained.** "Washington's willingness to demand alignment" (L31) is the first mention of the political side of the model. The reader is not told what alignment is, that service is conditioned on it, or what triggers a cutoff. The port-inspection example that would explain it appears at L43 without explanation and is developed only at L123 (p. 4).
- **"Administrations" arrive without the election.** L37 and the abstract say that "some administrations must abandon their demands". The reader learns on p. 4 that the election draws Washington's valuation, so that "some administrations" means "for some electoral outcomes".
- **The contribution comes late.** The first "I show" is in the ninth paragraph (L41, p. 2).
- **Literature interrupts the argument.** L39 (sanctions research) separates the guarantee result (L37) from the financing puzzle (L41). L43 opens with a result about two countries and closes with interwar arms transfers.
- **The worked example outgrows the introduction.** L49-86 give a numerical market, a three-row figure and a five-row table with payoffs for three actors, indexed by a parameter (μ) that is defined on p. 4.

**The abstract skips the step that makes the result intelligible.** It says release "can make American service safer by reducing what a partner would concede to avert a cutoff" (L22). A reader will infer the opposite: a partner that concedes less fails certification more often, so service becomes riskier. The introduction says exactly that at L31. The missing link is that Washington then stops asking. A version that contains it:

> Why would a rival pay to make a leading power's exports more reliable? Firms choose between American and Chinese AI before an election that determines how much Washington values political concessions from their government. Washington may then condition service on a concession and suspend it if the condition is not met. Releasing Chinese model weights gives firms a cheaper fallback, so their government would concede less to avert a cutoff. Some administrations find the smaller concession too little to justify the sales it puts at risk and stop asking. American service becomes safer, and American suppliers can gain customers. Beijing pays because the concession is averted. In an open set of markets Beijing pays if Washington reconsiders its demand at a given level of sales and keeps the weights closed if Washington responds to sales as before. When sales rise in every equilibrium comparison, some administrations must have dropped demands they would have made at the original level of sales.

### ME3. Writing and style: Needs improvement

| Criterion | Assessment | Example |
|---|---|---|
| Short sentences (Thomson) | Met, to excess. Connectives that carry the logic are missing | L228: "Multiplicity alone neither ensures a gain nor selects a pair." |
| No sentence starts with a symbol | Met, with one exception in the appendix | L533: "$A_j$ is expected additional alignment." |
| Consistent voice | Not met | "I compare" (L129), "we impose" (L212), "we can ask" (L342), "We attach" (L545) |
| One term per object | Not met | prior rule, common rule, closed rule, closed schedule, imposed rule |
| Notation economical and distinct | Not met | R, R_A and R(n_C). J and J_C. π_j and Π_j |
| Abbreviations kept out of prose | Mostly met | "iff" five times in the main text (L238, L262, L266, L270) |
| Technical detail in the appendix | Partly met | Margin tests and hosting sensitivity remain on pp. 7-9 |
| Footnotes used sparingly | Met | One substantive footnote (p. 13) |
| Narrative appendix | Partly met | Descriptive run-in headings help. The proof of Proposition 2 is split between A.3 and A.5 |

**The main stylistic problem is compression.** Sentences are short, but each one often holds a conclusion whose premise is elsewhere. Consider L226 (p. 8):

> "The entire fall in frequency survives imposing the closed rule under both policies. Its decisions coincide with discretionary choices at these two shares even though the thresholds differ. The rule need not be optimal elsewhere after release (Appendix A.5)."

The reader must recall which fall, which rule and which thresholds. A version that spells out the inference:

> In this market sales rise from 80% to 83% although, at each of those two shares, every administration makes the same decision with closed and with open weights. At 80% all of them demand alignment. At 83% none does. The gain comes from the share buyers expect. It therefore depends on which equilibria are compared. With closed weights 84% is also an equilibrium, and starting from that share release costs American suppliers one point.

The same treatment would help L228, L268, L307, L383, L395 and L440. In the conclusion, "may still face a different American demand" (L452) leaves the direction of the change unstated in the paper's closing paragraph.

**Terminology.** L166 announces "three rules". A fourth label, "the closed rule", is used at L226 (p. 8). It appears to be the "closed schedule" defined at L274 (p. 9), which is itself a special case of the "common rule". The abstract speaks of "an unchanged policy rule", and A.5 of "an unchanged decision rule". The share of American customers is also called forecast, base, customer base, adoption and, in the appendix, root.

### ME4. Length and when to stop: Long

The page count is modest. The content per page is not: four propositions, a corollary, four tables, three figures, four numerical economies, a cross-national regression and an experimental design in under fourteen pages, with 24 references to the appendix.

The point has been made by the end of p. 10. What follows adds little to it.

- **Section "Which market shares can political incentives sustain?" (L340-397, pp. 11-12)** is a method for locating equilibrium shares. Proposition 4(a) has a substantive reading: higher political stakes lower American sales at both extremes. Parts (b) and (c) are tools for constructing examples. So are the function J_C (L385) and the local test (L389-397).
- **Table 4 (L403-430, p. 13)** reports a regression that the paper itself disconnects from the model: "Voting distance measures neither beliefs nor μ" (L430). The abstract and introduction do not mention it. It is the last evidence the reader sees, and it invites referees to debate map coding and Russia instead of the mechanism.
- **Side results inside the main sections**: the US price cut (L208), hosting profits (L270) and margin compression (L293). Each is a robustness remark placed in the middle of an argument.

The trade-off in cutting is small. Moving Proposition 4(b)-(c) to A.5 costs the main text the derivation behind Figure 3, which can be replaced by one sentence and a pointer. Moving Table 4 costs a descriptive fact that may interest readers of AI policy, and it can survive in an online appendix.

### ME5. Use of examples and intuition: Adequate

**What works.** The Brazilian insurer is a model of how to open a theory paper. Table 1 separates the interests of suppliers, Washington and Beijing neatly, and the text on it (L86) is among the clearest in the paper. Table 3 makes Corollary 1 immediate. L222 and L291 explain results in plain English. L336 offers a real insight in one line: "Greater aggregate exposure to a cutoff coexists with less political influence."

**What does not.**

- **The mechanism has no display in the main text.** L141 says that release lowers the partner's loss by nd at a given share. L222, after Proposition 2, says in words that the partner then concedes less. The next step, T_O(n) > T_C(n), appears only in the appendix (L609 on p. 19, L622 on p. 20). It is the reason Washington reconsiders.
- **The headline result has no figure.** Figure 1 compares discretion with the prior rule. Its caption sends the reader elsewhere for the comparison in the abstract: "Proposition 3 also considers a rule that lets demands respond to sales as before" (L56). A.7 confirms that the illustration "does not test retention under the entire closed schedule" (L921).
- **Four economies share the main text**, and switches are signalled by phrases such as "in the earlier example" (L283, L397), "in this example" (L293) and "Return to Figure 1" (L272).
- **Examples are numerical where geometry would teach more.** The central distinction, a response to sales versus a new decision at given sales, is a movement along a curve versus a shift of the curve. Every reader knows that distinction from supply and demand, and the paper never uses it.

## General verdict on exposition

The underlying idea can be explained in a paragraph, and that is a real asset. A cheaper fallback shrinks the concession, the smaller concession no longer justifies the risk to sales, Washington stops asking, and the rival has paid to make American service safer. The manuscript makes the reader assemble that paragraph from L31, L33, L141, L222 and L609.

The problem comes from the order in which the material is presented and from how much of it is presented. The paper protects every statement against multiplicity, alternative rules and alternative margins at the moment the statement is made. Those qualifications are to its credit, and most of them belong after the simple case has been understood. I found no expository flaw that misstates a result, so no finding is rated critical. The eight major findings together explain why the paper is harder to read than its idea requires. All of them can be fixed without new theory.

## Top 5 suggestions for improvement

### 1. State the mechanism as a lemma and draw it (X-01, X-02)

Place this before Proposition 1:

> **Lemma 1 (A cheaper fallback at a given share).** Fix a share n > 0 feasible under both policies, with p(n) > 0 and a_O(n) < 1. Release lowers the partner's loss from a cutoff by nd and lowers its concession, a_O(n) < a_C(n). A demand becomes more likely to end in suspension, Q_O(n) > Q_C(n). Washington must value alignment more to make one, T_O(n) > T_C(n). Hence π_O(n) ≤ π_C(n).

Follow it with the plain statement: "At a given share, release makes each demand riskier and can make demands rarer. When the open equilibrium is unique, American suppliers gain customers exactly when, at the original share, cutoff risk falls by enough to offset the cheaper Chinese offer." The second sentence is the test already derived at L389-393.

Then plot T_C(n) and T_O(n) against n, with a horizontal band for the values of β that the election can produce. The vertical distance between the curves is the change in Washington's threshold at given sales. Movement along T_C is the response to sales under the closed schedule. In Figure 1's economy the band is [0.59, 0.69]. At the closed share of 20.03%, T_C is about 0.581, below the band, so every administration demands. T_O is about 0.745, above the band, so none does. One picture shows the mechanism, the distinction between rules and the reason Beijing pays.

### 2. Carry Proposition 3 with the Figure 1 economy (X-03, X-04)

The reader meets the headline comparison in a third economy without a table. A hand calculation suggests this is unnecessary. In Figure 1's economy (B_C = 0.27, h = 0.17, c = 0.23, μ = 0.64, e = 0.05),

T_C(n) = c(1 − n/2) / [(1 − n)(B_C + h − n/2)] − n(1 − n/2).

This rises from about 0.532 at the lowest feasible closed share (0.1155) to about 0.5899 at B_O = 0.21. The lowest possible β is 0.59. Under the closed schedule every administration therefore demands alignment at every feasible open share. The closed schedule then reproduces the prior rule: an 11.33% share, alignment of 0.1412 and a net loss of 0.0627 for Beijing. If the replication code confirms this, the six comparisons in Proposition 3 hold in Figure 1's economy. The margin at 0.21 is thin (about 0.0001), so it needs an exact check. The middle row of Figure 1 could then read "Open, demands respond to sales as before", and the main figure would illustrate the main result.

The 80/83 example would remain for the one job only it can do, showing a gain without a change of decision. The A.4 market would stay in the appendix as the construction behind the proof.

### 3. Rewrite the introduction around the demand, the mechanism and the results (X-02, X-05)

Explain the demand when it first appears (L31):

> After the election Washington may condition service on a concession. It could require Brazil to tighten inspections of Chinese cargo and suspend access if an audit fails. I call the concession alignment. Administrations differ in how much they value it, and buyers sign before knowing which one will take office.

State the contribution by the fourth or fifth paragraph:

> Beijing pays to avert a concession. A cheaper fallback lowers what Brazil would give up to keep American service. If Washington still asks, Beijing has bought a smaller concession. If Washington finds that concession too small to justify the sales at risk, it stops asking, and American service becomes safer. I show that this last step can decide whether Beijing pays, that it can leave American suppliers with more customers and Washington better off, and that a guaranteed rise in American sales always involves it.

Group the literature after the results. Keep Figure 1 in the introduction and move Table 1 to the results.

### 4. Stop after the point has been made (X-06, X-07)

Move Proposition 4(b)-(c), J_C and the local test to A.5. Keep 4(a) as a one-sentence remark beside Figure 3. Move Table 4 and its discussion to an online appendix. Rename the section "What evidence would test the mechanism?" and build it from L432-440, written out as prose. Gather the price, hosting and margin remarks (L208, L270, L293) in one robustness paragraph. This frees roughly two pages for the lemma, the figure and fuller explanations.

### 5. Present the model in standard form and solve it backward (X-08)

Open with the players: "The game has five players: Beijing, a Chinese developer, a unit mass of firms, Washington and the government of the country where the firms operate, which I call the partner." Display the objectives in the model section:

- Partner after a demand: −ca²/2 − (1 − a)p(n)L_j(n)
- Washington's gain from a demand over ordinary service: βa − (1 − a)D(n)
- Beijing: −vA_j, minus (1 + φ)R if it pays for release

Then add a subsection, "Solving the game", that works back from stage 7 and refers to the numbered stages of Figure 2: supplier renewal, exception, concession, demand, first purchase. The present order starts with the first purchase (L131), moves to the exception (L143), then the concession (L147) and the demand (L151), with no signpost.

## Findings

Severity: 0 critical, 8 major, 10 minor.

| ID | Severity | Locator | Criticism | Textual evidence | Proposed correction |
|---|---|---|---|---|---|
| X-01 | major | L141, L151-156, L170, L222 (pp. 5-7). Appendix L609, L622 (pp. 19-20) | The step that drives the paper, a higher threshold for demands at a given share after release, is never stated in the main text. The reader gets the first link at L141, the second in words after Proposition 2, and the third only in the appendix. | L170: "Even at the same share, π_C(n) and π_O(n) can differ." No direction or reason is given. | Add Lemma 1 before Proposition 1, with a figure of T_C(n) and T_O(n) against n and the band of β (Suggestion 1). |
| X-02 | major | L22 (p. 1) | The abstract omits the link between a smaller concession and safer service. As written, the sentence suggests the opposite of what L31 says about demands that Washington maintains. | "It can make American service safer by reducing what a partner would concede to avert a cutoff." | Say that Washington then stops asking. Replacement abstract under ME2. |
| X-03 | major | L53-61 (p. 3), L283-285 (p. 9), L921 (p. 30) | The main figure illustrates the prior rule, while the abstract and Proposition 3 emphasize the closed schedule. The headline comparison has no figure or table. | L56: "Proposition 3 also considers a rule that lets demands respond to sales as before." L921: "It does not test retention under the entire closed schedule." | Check the closed schedule in Figure 1's economy. My hand calculation indicates that it coincides with the prior rule there. Relabel the middle row if confirmed (Suggestion 2). |
| X-04 | major | L224-226, L238, L272, L283-293, L311-336, L397 (pp. 7-12) | The main text uses four numerical economies and switches among them with vague pointers. The parameters of the third appear only in A.4. | L285: "The partner concedes 2/3 with closed weights." L293: "falls short of 4/15 under discretion at every equilibrium". | Use the Figure 1 economy throughout. Keep 80/83 only for Proposition 2 and Table 3 only for Corollary 1. Name each economy when it is used. |
| X-05 | major | L31-47 (pp. 1-2) | The introduction relies on terms it has not explained (alignment, administrations, equilibrium forecasts), states its contribution in the ninth paragraph, and places literature between two steps of the argument. | L37: "at each share sustainable with closed weights, some administrations must abandon their demands even holding sales fixed." | Explain the demand at L31, state the results by the fifth paragraph, then the literature (Suggestion 3). |
| X-06 | major | L340-397 (pp. 11-12), with L230-264 (p. 8) | Proposition 4(b)-(c) is a method for locating equilibrium shares. It follows the multi-country extension, takes most of a page to state and has little political content. Table 2 and "How to check a guarantee" are similarly mechanical. | L342: "Which shares enter the tests in Table 2?" | Move 4(b)-(c), J_C, the local test and Table 2 to A.3 and A.5. Keep 4(a) as a remark with Figure 3, before the section on Beijing. |
| X-07 | major | L399-430, Table 4 (p. 13) | The regression is tied to no prediction of the model, and the text says its regressor measures neither relevant quantity. The abstract and introduction do not announce it. | L430: "Voting distance measures neither beliefs nor μ. Even with a direct measure of μ, a single slope could mask opposite effects". | Move Table 4 to an online appendix. Rename the section and build it on L432-440. |
| X-08 | major | L90-162 (pp. 3-5) | The players are never listed and no objective function is displayed in the model section. Setup and solution are mixed, and the order of the solution is not explained. | L123: "It values domestic firms' net earnings at renewal in the same units as the cost of alignment." The partner's objective is first written at L528 (p. 17), and Washington's ex ante payoff at L202-205 (p. 7). | List the five players, display the objectives, and add "Solving the game" keyed to the stages of Figure 2 (Suggestion 5). |
| X-09 | minor | L22, L25-41, L164-234, L281 (pp. 1-9) | The paper leads with the financing puzzle and then spends its first results section on what sales reveal. The relation between the two questions is not explained. | Section order: "What do American sales reveal about political demands?" (L164) precedes "When does Beijing pay for release?" (L236). | State the hierarchy in the introduction, or reorder as in the table under ME1. |
| X-10 | minor | L226, L228, L268, L307, L383, L395, L440, L452 (pp. 8, 10, 12, 14) | Compressed sentences omit the inference that links them, and several pronouns lack a clear referent. The closing paragraph leaves the direction of change unstated. | L226: "Its decisions coincide with discretionary choices at these two shares even though the thresholds differ." L452: "may still face a different American demand". | Write out the inference. Rewritten L226 under ME3. At L452 say whether the demand is dropped, reduced or newly made. |
| X-11 | minor | L22, L166-170, L226, L274-276 (pp. 1, 6, 8, 9), L831 (p. 27) | Several labels refer to overlapping rules, and "closed rule" is used a page before the closed schedule is defined. The American share is also called forecast, base, customer base and adoption. | L166: "Consider three rules for demands." L226: "imposing the closed rule". L274: "a common rule that preserves the entire *closed schedule*". | Define all rules once, at L166, with the closed schedule as the leading common rule. Use one name per object. |
| X-12 | minor | L90-162, L196, L270, L297, L385 (pp. 3-12) | The notation is heavy, has no summary table and reuses letters. | R is forgone rent, R_A the reduction in alignment and R(n_C) a function. J counts countries and J_C(n) is alignment. π_j is a probability and Π_j a profit. | Add a notation table. Rename the reduction in alignment (for example ΔA) and the number of countries. |
| X-13 | minor | L49-86 (pp. 2-3) | The introduction reports a five-row table of payoffs indexed by μ, which is defined on p. 4, with two rows that differ only between 0.631 and 0.64. | L56: "at a mean valuation of alignment μ = 0.64". | Keep Figure 1 and its paragraph in the introduction. Move Table 1 and L86 to the results. |
| X-14 | minor | L190, L208, L270, L293 (pp. 6-9), and 24 appendix references in the main text | Robustness remarks interrupt the main argument, and frequent pointers to the appendix break the reading. | L293: "If only first-period unit costs rise, Washington still favors release for an increase below 2/39 per customer." | Gather these remarks in one robustness paragraph and cut the pointers that do not support a claim in the text. |
| X-15 | minor | L39, L43-47 (p. 2) | Literature paragraphs list findings without saying what each implies for this model. The arms-trade citations support no claim in the paper. | L43: "Neither arms sales nor alliances measure the value of that extra concession." | Give each group of work one sentence on what it leaves open and how the model answers it. Drop the arms-trade sentences or use them to motivate μ. |
| X-16 | minor | L174-177, L214-220, L299-303, L344-369 (pp. 6, 7, 10, 11) | Formal statements are set in ordinary text, so it is unclear where they end. Definitions and comments sit inside Proposition 4. | L220, "The converse fails", reads as commentary, while L622 calls the example it announces "the remaining claim of Proposition 2". | Use theorem environments. Define n^all, π^req and M_j before the statement and move comments after it. |
| X-17 | minor | L503-505 (p. 16), L599-622 and L831-845 (pp. 19-20, 27), L874-939 (pp. 29-30) | The appendix repeats the setup, splits the proof of Proposition 2 between A.3 and A.5, and files computational checks under "Proofs". The disclosure that examples came from a search appears only on p. 29. | L876: "The synthetic examples in Table 5 were chosen after an exploratory search. They illustrate possibilities and say nothing about prevalence." | Put the whole proof of Proposition 2 in A.3. Move A.7 to the replication material or retitle the appendix. Add the disclosure to the note to Table 1. |
| X-18 | minor | L53, L192, L295, L338, L375 (pp. 2, 6, 9, 11, 12), L65 and L407 (pp. 3, 13), L129, L212, L342, L389, L238-270, L533 | Small matters of form. Forced page breaks leave blank space and separate the discussion of Figure 3 from the figure. The captions of Tables 1 and 4 touch the top rule. "I" alternates with "we", "iff" appears in prose, and one sentence starts with a symbol. | L129: "I compare all admissible forecasts". L212: "Here we impose release in every pair". L533: "$A_j$ is expected additional alignment." | Remove the manual `\newpage` commands, add `\smallskip` after the two captions as in Table 3, use "I" throughout, and write "if and only if" or "exactly when". |
