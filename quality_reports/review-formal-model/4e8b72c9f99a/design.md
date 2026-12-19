# Model design report (Dixit, Varian, Board & Meyer-ter-Vehn)

## Score: 8/10

**Recommendation on design.** Revise and resubmit. Preserve the game. The most valuable revision would show exactly which change in Washington's behavior can be inferred from each kind of commercial gain. The model already supports a sharper answer than the one foregrounded in the paper.

**Coverage.** I read *AI Diffusion under the Threat of Economic Coercion*, including the references and A.1–A.7, in the full source (lines 1–696) and PDF (text and tables extracted from pages 1–22). I verified the SHA-256 digests of both artifacts and checked the Markdown and JSON contract `ia_diffusion:4e8b72c9f99a:round1` (PASS for interpretation). I found no material conflict with the contract. All line references below point to the Rmd. This is an independent conceptual review. I did not run the replication code, audit the maps, conduct a visual layout review or verify the priority of the contribution against external literature.

| Artifact | Verified SHA-256 |
|---|---|
| ia_diffusion.Rmd | 4e8b72c9f99af64d9f88ad0b9c28a5dcfe84496355f51c59ff82715d0b9fcba7 |
| output/pdf/ia_diffusion.pdf | 8965c9f0f848397eda052a36834ea2377cf9779f45c4037eeda5165b664e28f4 |

## The model in one sentence

Beijing can finance a cheaper Chinese fallback before firms make two purchases separated by an election, and firms' first choices determine both how much their government would concede to preserve US access and how much business Washington would sacrifice by suspending it.

## Type of contribution (Board & Meyer-ter-Vehn)

The strongest contribution is the isolation of a political force in an important application. A rival may pay to make an incumbent safer to buy from because the rival values concessions avoided by third countries. The incumbent can retain discretion over certification and enforcement. The sharp comparative question is whether greater sales reveal a change in the decision to demand alignment, holding the customer base fixed. The distinction between an imposed demand frequency and a common decision rule answers part of that question. The equilibrium analysis adds value because different political conclusions survive different comparisons. The elementary arithmetic of taking extrema is ancillary.

## Assessment by dimension

### MD1. Quality of the question — Excellent

**D01 · Strength and boundary · lines 22–45, 86–94, 380–411.** The insurer makes the puzzle intelligible. A usable local rival competes today, reduces what can be extracted tomorrow, and can win the American supplier today's contract. The specific political question emerges before the model. The supplier choice concerns an existing task. Interpreting the result as an increase in economy-wide AI uptake would exceed this design.

The connection to open weights is narrower than the opening image suggests. Even under closed weights the Chinese hosted service survives the American cutoff. Release lowers its effective alternative cost on both dates. A dependable, subsidized hosted substitute with the same price change and experience technology would give the same predictions. Independent operation matters to the application insofar as it implements this improvement. The paper can distinguish that implementation from a case where release first makes a fallback feasible. This distinction determines which buyers belong in a test.

### MD2. Simplicity and KISS — Adequate

**D02 · Strong core, one missing diagnostic · lines 86–94, 127–135, 181–192, 346–350, 481–495.** The core game and equilibrium equation fit on PDF pages 3–5. Two purchases earn their place. The first benefit survives an eventual cutoff, supplier experience links the choices, and only the second margin enters enforcement. The switch in Washington's preference at 0.63 when the first margin counts makes this last point consequential.

Consider the limiting benchmark with no production learning. With free switching and permanent types, the second decision then has the same value after either first choice. Initial share equals \(B_j\) irrespective of political risk. The private competitive loss is unavoidable. Even within the maintained domain, \(h\le d\) rules out strict expansion because \(0\le f(q)\le1\). This follows from the paper's own bound. A short explanation would tell readers why a supplier-specific return to repetition matters even when switching is free. Symmetry and invariance of \(h\) give a clean comparison. The paper does not prove that equal learning returns are necessary for every version of the phenomenon.

The developer decision compresses to a fixed cost after acceptance. Its modest complexity is justified by the question of who pays. The nine- and eight-unit technology could be abbreviated without affecting the mechanism. The inversion, density bound and three-range case are useful at different levels of generality. The last two can stay in the appendix if space is needed.

### MD3. Isolation of the mechanism — Adequate

**D03 · Main substantive reservation · lines 31–37, 43, 104–123, 137–150, 497–507.** The public act of demanding certification changes Washington's subsequent incentives. Ordinary service is available at no political cost. After failed certification, continued service costs \(Z\). This asymmetry lets Washington put future sales at risk even though it prefers to collect margins once the partner has acted. A public demand thus creates some commitment through domestic political costs. The claim that Washington retains discretion is accurate with respect to its choices. Its freedom to grant an exception has a price.

The exact limiting case is illuminating. If \(Z=0\) almost surely, then \(p=D=0\), alignment is zero, Washington chooses ordinary service by the tie rule, and \(n_j=B_j\). Beijing retains because \(C>0\). The appendix handles this case for continuity (line 513). It deserves political interpretation. Why can advocates penalize an exception after a failed public test while ordinary service attracts no equivalent cost? Line 119 supplies a premise about observability. Explain the political distinction between declining to make a public pledge and visibly waiving it after failure. Also specify what substantive alignment Washington values even when certification fails. The payoff credits effort \(a\) in both states. A reader imagining a concession paid only on success would be considering a different game. These are questions about the interpretation of the stated game. No additional domestic player is needed.

**D04 · High-value implication available within the model · lines 158–177, 237–248, 354–366, 511, 546, 558–566, 637–643.** Proposition 1 successfully holds the frequency constant while letting the partner and the exception decision adjust. Its ratio restriction limits how fast exemptions can rise with the installed base. A common share-dependent rule allows buyers to move along it. Comparing 80% with 83% is an effective counterexample to the stronger interpretation of a single realized gain. The same rule already implies no demand at 83%, and 84% is also sustainable with closed weights. The example gives no coordination mechanism and needs none.

There is a useful intermediate result. Fix an expanding pair \(x=n_F<y=n_O\). Both shares lie in the overlap of the feasible intervals. At any common feasible \(s\),

\[
S_O(s)>S_F(s)\quad\Longrightarrow\quad q_O(s)<q_F(s)
\quad\Longrightarrow\quad \pi_O(s)<\pi_F(s),
\]

because \(d>0\), \(f\) is strictly increasing and \(Q_O(s)\ge Q_F(s)\). Consequently,

* If \(x<\min E_O\), then \(S_O(x)>0=S_F(x)\). Some administrations switch at the **old** base.
* If \(y>\max E_F\), then \(S_F(y)<0=S_O(y)\). Some administrations switch at the **new** base.

The endpoint signs and continuity in A.1 suffice. Neither assertion needs the ratio restriction. Unique open adoption gives the first implication for any expanding pair, as the paper explains. Unique closed adoption gives the second even with several open shares. A gain with unchanged decisions at both compared bases therefore requires multiplicity in both regimes. This condition is necessary. It does not establish that a common rule supports every such pair or that the pair will be selected.

This distinction can also sharpen Corollary 1 (lines 260–270, 586–590). If the worldwide gain given release is guaranteed, the positively weighted sum of \(n_{Oi}^- - n_{Fi}^+\) is positive. At least one country must itself have a guaranteed gain and hence a change at every original national equilibrium share. This inference requires the separability already assumed and no exception ratio bound. A merely possible worldwide gain carries the weaker implications discussed in the paper. These are opportunities to extend the argument with its existing primitives, not defects in the statements proved.

### MD4. Richness of insights — Rich

**D05 · Funding as a source of information · lines 67–82, 194–235, 250–256, 299–301, 338–350, 573–584, 685–694.** The paper separates more initial buyers, more profit, less alignment and Washington's approval. The contrast between 0.63 and 0.68 shows why the safe first sale matters to political welfare. Table 2 separates total exposure from the concession a government can actually obtain. These are transferable insights for recurring transactions with a credible substitute and a politically costly waiver.

The 0.70 example has further political content. Given its primitives, the only funded continuation pair expands the US share. Observing a release financed by Beijing would therefore rule out the two smaller open forecasts in that example, even though expansion across all policy comparisons fails and a release is itself uncertain. Washington opposes every pair. This is inference from the offer decision under the given payoffs and information structure. It assigns no probabilities to equilibria. The distinction is particularly useful because in the bilateral game any actual costly release already implies a drop in alignment by the financing inequality. The new information concerns customers and US preferences. Globally the financing restriction applies to the sum of alignment changes.

### MD5. Type of contribution — Political mechanism and application, strong

**D06 · Scope of the strategic claim · lines 41–45, 119–123, 206–210, 250–274, 519, 573–590.** As the manuscript frames its antecedents, the appealing distinction is that a rival funds restraint for strategic reasons while the leader remains able to act. The most persuasive demonstration is the comparison at a common closed reference in which access would stay closed under the prior rule and open under discretion. That comparison makes the rival's decision consequential. It merits prominence alongside the commercial result.

The source of Beijing's gain is specified tightly. Exclusivity is worth a fixed \(R\), further hosting gains or losses are omitted, and forecasts cannot vary with a payment producing the same access regime. Beijing cannot use a larger offer to coordinate adoption. This makes the acceptance threshold transparent and delimits what the funding result explains. The case where the rival values market share or the payment conveys additional information remains outside the exercise. A concise motivation for why buyers condition on availability alone would clarify the equilibrium restriction. It is already stated explicitly.

### MD6. Model-building process — Mature

**D07 · Targeted improvement to empirical implications · lines 49–82, 188–192, 382–426, 651–657, 681–696.** The paper starts from a worked example, builds the general game, identifies sufficient structure for simpler cases, and supplies a deliberate counterexample. The examples establish logical possibilities. The disclosed exploratory search and the high initial risk in Figure 1 make the size restriction especially important. An empirical exercise could begin by asking whether measured baseline risk and the relative cost improvement leave room for expansion under \(q_F>2d/(h+d)\). That screen can reject this explanation under the maintained assumptions without identifying a change of rule.

The map regressions are candidly descriptive. Randomly offering assistance at one coverage under the stated conditions tests the private effect. Its negative sign is consistent with many competitive accounts. Even comparing universal and zero coverage across otherwise comparable markets with separate decisions would leave a distinction between a movement along a rule and a change of decisions at fixed adoption. Independent evidence on willingness to impose certification at a comparable installed base, or restrictions determining the relevant equilibrium bounds, would bear directly on the paper's strongest political inference. Observing one rise and fewer demands at the two realized shares cannot establish the universal quantifier.

## Overall verdict on design

The model passes the central isolation test. Removing either the intertemporal return to production experience or the political cost of waiving a failed test eliminates the commercial reversal in the corresponding benchmark. The most important qualification is that discretion is exercised within a particular institution that makes a public demand consequential. The main opportunity is to distinguish what can be learned at the old base, at the new base and from the fact of financing. The paper has the material to make these distinctions without adding an equilibrium selection rule, a new bargaining stage or another technology.

## Constructive suggestions in priority order

1. Explain what public certification commits Washington to politically, why an exception is costly, and what alignment survives failure. Pair the zero-cost benchmark with the zero-learning benchmark (D02–D03).
2. State the two endpoint implications together and draw the stronger worldwide implication of a guaranteed gain. Keep the constant-frequency restriction separate from these results (D04).
3. Use the funded subset at 0.70 to show what an observed intervention can reveal, conditional on the specified payoffs. Give the financing comparison against the prior rule greater prominence (D05–D06).
4. Define the applicable technology as a cheaper, continually usable substitute for the same task. Lead the empirical discussion with the baseline risk screen and identify which observations could speak to the fixed-base prediction (D01, D07).
