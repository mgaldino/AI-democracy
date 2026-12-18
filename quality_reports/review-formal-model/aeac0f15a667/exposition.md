# Model exposition review (Varian / Thomson / Board and Meyer-ter-Vehn)

## Score: 8.5/10

**AI Diffusion under the Threat of Economic Coercion**, December 18, 2026. I read all 560 lines of *ia_diffusion.Rmd* and inspected the rendered pages 1–17. Both SHA-256 digests match the supplied contract *ia_diffusion:aeac0f15a667:round1*. Line numbers refer to that source. This review evaluates communication, including the presentation of the proofs and evidence. It does not independently replicate the estimates or certify the algebra.

The paper gives readers a puzzle they can remember. Two otherwise identical markets end at 56% American market share. In one, American suppliers have lost customers. In the other, they have gained them. The hardest part to communicate is why Washington might welcome the same release that costs it a concession. The move from the bilateral example to the two-country game offers a particularly good way to explain how close that decision can be.

## Assessment by dimension

### ME1. Paper structure — Excellent

The first page gives the puzzle and the answer. The bilateral illustration precedes the game. The paper solves the procurement problem on p. 4, compares rules on p. 5 and completes the funding decision on p. 6 before assembling national markets. The principal comparative result on p. 7 and the aggregation result on p. 8 arrive well before the end of the ten pages of substantive text. The question headings make the argument easy to follow as a talk. The last paragraph returns to a consequential distinction between market share and dependence.

**X1 · Moderate · pp. 2, 7–8 and 17, lines 57–68, 211–228, 260–280 and 556–558.** The choice of 1.38 for country B appears arbitrary until A.9. Readers familiar with the 1.50 example may reasonably expect that adding country A leaves Washington in favor of release. Yet the bilateral gain of 0.0432 in Table 1 falls short of the loss of 0.068 in A. The same two national share movements can thus accompany either US preference. Give this comparison immediately after Table 2. One possible sentence is “At the valuation of 1.50 in Table 1, Washington's gain in B would fall short of its loss in A. At 1.38 the same buyers switch suppliers, but Washington gives up a less valuable concession and gains 0.004 overall.” This makes the narrow range in A.9 intelligible without adding another proposition.

### ME2. Introduction — Excellent

The insurer explains why downloading one model can prompt a contract with its competitor. The port example separates a valuable additional concession from diplomatic affinity. The two literature paragraphs locate the contribution economically and politically without a catalogue of implications. The abstract explicitly conditions the world comparison on release. The first page also makes clear that the task already uses AI.

**X2 · Moderate · pp. 1, 6–7 and 16, lines 35, 205, 219–233 and 537–541.** The unqualified sequence “At low political stakes … At intermediate stakes … At high stakes” reads like a general partition of all countries. Proposition 2 gives the partition for a specified family, leaving two bands with multiple outcomes. The scope paragraph in A.8 explains which signs depend on technology. Introduce the sequence with “In the example, consider countries where buyers settle on a unique market share under each policy.” A short qualification here protects the contribution when the introduction is read alone.

**X3 · Minor · pp. 1 and 3, lines 25–37, 84–106.** Readers meet the governments and firms early, but the reason firms must forecast political behavior arrives in Figure 1. Bring the key information constraint to the insurer's decision. For instance, “The insurer must sign before an election reveals how much Washington values Brazil's cooperation.” Keep the timing of exceptions in the model.

### ME3. Writing and style — Adequate

- **Voice and syntax.** Short sentences and present tense predominate. The body generally introduces a symbol with a word or a question. Displays have verbal explanations. The author uses the first person for modeling decisions and describes the proposed experiment conditionally.
- **Economy.** One substantive footnote carries the scaling and dates for diplomatic distance. The model's political assumptions remain in the text. The underbraces on p. 4 identify the two opposing forces at a glance.
- **Proof narrative.** A.1–A.2 explain optimal actions, consistency of forecasts and profits. A.3–A.4 connect the sign test and the two governments' preferences to the game. A.5–A.7 separate robustness, multiplicity and the policy experiments. A.8 gives the scope of the argument after the proof. A.9 explains why the common election permits separate country decisions and why Beijing pays once. These are helpful destinations for a reader following one result.
- **Visual presentation.** All three figures and all three tables fit on their respective pages with captions and readable labels. The dashed final stage in Figure 1, the two crossings in Figure 2 and the hollow endpoints in Figure 3 convey substantive distinctions. I saw no clipped equations or tables.

**X4 · Moderate · pp. 1–2, 4–6, 12 and 14, lines 35, 47, 147, 155–163, 193, 413–418 and 474.** “Would US sales still rise” introduces a corollary about contracts signed. Later “lost sales” refers to contracts that go unserved. A.5 shows why this distinction can change the conclusion about profits. Ask “Would the share signing American contracts still rise?” Reserve “contracts served” for the margin calculation. Likewise specify “the US share of buyers” in place of the bare “adoption” on p. 2. All firms already perform the task with AI.

**X5 · Minor · pp. 8, 14–17, lines 274–278, 459–465, 501, 532–535 and 549–552.** The letter \(d\) denotes the competitive loss in Corollary 2, becomes the cost ratio \(c/\ell_j\) in A.5 and A.8, then returns to the competitive loss in A.9. The definitions are local but adjacent proofs invite carrying over the wrong quantity. Give the ratio a separate symbol throughout A.5–A.8.

### ME4. Length and stopping point — Lean

The extensions earn their space. Multiplicity explains why the gaps in Figure 3 matter for funding. The world game explains why the low-stakes country receives weights it could never induce Beijing to fund on its own. Table 3 reports descriptive associations, distinguishes a change from a level and flags the limitations of the later availability list and map readings. The proposed experiment adds a useful warning about a shared policy response. An early offer can lower US purchases by 6.8 percentage points at common zero risk even as release raises the share by 16 points across policies. The text states what the offer identifies and what further political evidence is needed. I would keep both empirical sections short and retain the mechanical proofs in the appendix.

**X6 · Minor · p. 9, lines 290–315.** Table 3's headings “Chinese traffic gains” and “DeepSeek share” can make 23.1 and 8.2 look like changes in continuous market shares. The note and the prose explain the binary outcomes correctly. Bring those definitions into the column headings, for example “Moderate or large gain” and “Share above 5%,” keeping the source names and the units in the note.

### ME5. Examples and intuition — Excellent

The insurer connects the opening intuition, the cost of emergency migration, the limits of web traffic and the proposed test. Figure 2 demonstrates why imposing certification differs from holding cutoff risk fixed. Figure 3 makes the limits of a single prediction visible. Table 2 then uses the cheaper emergency switch, allowing the US share in B to rise even with certification. The table note correctly states which decisions still adjust.

**X7 · Moderate · pp. 8 and 17, lines 263–280 and 549–560.** The distinction between 49.82% and 51.40% is explicit but separated from the table by the corollary. A reader presenting Table 2 alone could take the middle column as the outcome of announcing a binding rule before Beijing acts. Move the last two sentences of p. 8 into the table note or the paragraph directly below it. For example, “The 49.82% calculation assumes release. If Beijing anticipated the prior rule before making its offer, it would retain the weights and the world share would remain 51.40%.” The existing comparison of 3.64 and 16 percentage points then explains how the global sign changes while both national signs persist.

## Overall verdict

The argument is unusually easy to reconstruct from the opening example and two pages of country results. The most valuable revision would show readers how the identical pattern of purchases can coexist with different government preferences and why the comparison holding release fixed differs from the outcome of a rule announced in advance. These points already have support in the manuscript. They require changes in emphasis and placement.

## Top five improvements

1. **X1.** Explain the switch from 1.50 to 1.38 by comparing Washington's gain in B with its loss in A.
2. **X7.** Put the funding implication beside the 49.82% column in Table 2.
3. **X4.** Name the outcome in Corollary 1 as the share signing American contracts.
4. **X2.** Qualify the opening three cases by the example and uniqueness conditions.
5. **X3.** Put the election after the insurer's commitment in the opening vignette.
