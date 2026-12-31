# Model Design Report (Dixit / Varian / Board)

- Manuscript: "AI Diffusion under the Threat of Economic Coercion"
- Source: `ia_diffusion.Rmd`, SHA-256 `297e9d0adddaa3754c7c8868661ab595195317b9ec57aedc2fbf08e82a65c242`
- Contract: `ia_diffusion:297e9d0addda:round1`
- Dimension: conceptual design only. Proof technique and exposition are touched only where they bear on design.
- L = line of the Rmd, p. = page of the PDF. My own calculations are labelled as such and can be reproduced with the script at the end.

## Score: 6.5/10

The core mechanism is good and genuinely political. A better outside option can lower a coercer's take so far that it stops coercing, which makes its own exports safer. The game itself is stated in about two and a half pages. Three things hold the score down. The baseline carries machinery that the headline result does not use. The headline is an existence claim although a characterization in primitives is within reach. The model leaves out the benchmark that explains its most striking finding, namely that Washington would do better still by tying its own hands.

## The model in one sentence

Firms choose a supplier before knowing whether Washington will put renewal at risk to extract alignment from their government. A cheaper Chinese fallback lowers what that government would concede, and this can make the demand not worth the sales it endangers. Beijing may therefore pay for the fallback, American service becomes safer, and American suppliers can gain customers.

## Type of contribution (Board & Meyer-ter-Vehn)

Primary: a political force isolated in a new application. Partial insurance of the target can switch coercion off, and the coercer's own exporters collect part of the benefit.

Secondary: a decomposition of a sales gain into a move between equilibria under a fixed rule and a change of decision at a fixed customer base (Proposition 2, Appendix A.3). This is a useful conceptual distinction with little observable content so far (D-05).

The technical contribution (Proposition 4's inversion, the root-counting in A.7) is competent and instrumental. The empirical contribution is negligible by the paper's own account (D-06).

## Assessment by dimension

### MD1. Quality of the question [Adequate, close to Excellent]

"Why would a rival pay to make a leading power's exports more reliable?" is a real puzzle, stated in one line and intelligible to a non-specialist. The Brazilian insurer (L25-27, p. 1) passes Varian's interest test. The paper also says why one should care: technological leadership need not convert into influence (L452, p. 14).

Two weaknesses.

*The premise is undocumented.* The introduction contains no instance of Beijing paying for, or even encouraging, a release, and no instance of Washington conditioning AI access on alignment. The one release discussed is DeepSeek R1 (L403, p. 13), and nothing is said about who bore its cost. The model assumes $R>0$ (L127, p. 4), so a developer must be paid to publish. If developers publish for commercial reasons ($R\le0$), release happens without Beijing and the title question disappears. A reader needs a reason to believe the $R>0$ case is the relevant one (D-07).

*The puzzle is easier inside the model than in the question.* A rival paying to help American exporters is puzzling because rivals dislike each other's commercial success. Beijing's payoff contains $v$ times alignment and the publication cost, and nothing else (L127, L200). American sales enter it nowhere. The sensitivity check at L270 (p. 8) adds Chinese hosting profits, which is a different object. So the model answers "Beijing cares about alignment and is indifferent to American sales". That may be right, but it should be a result with a bound (D-04).

### MD2. Simplicity and KISS [Needs simplification]

What is done well. The effect of release is a single parameter shift, $B_{\mathrm C}\to B_{\mathrm O}$. The text says candidly that "an equally cheap, independent hosted offer would have the same effect" (L90, p. 3). The learning return $h$ passes the Schelling-Spence test, and the paper runs it: with $h=0$ or transferable experience the share is $B_j$ whatever the risk (L135, L513). Free switching is a stark and clarifying assumption.

What fails the test. I removed components one at a time and asked whether Proposition 3 survives.

| Component | Needed for the headline (Prop. 3)? | Evidence |
|---|---|---|
| Learning return $h$ | Yes | L135: without it risk is irrelevant to the first purchase |
| Exceptions ($Z$, $p$, $D$) | No | The paper's own construction sets $Z=2$ almost surely, so exceptions never occur (L661-669, p. 21) |
| Electoral shock $\varepsilon$ | No | With $\beta\equiv0.27$ in the A.4 economy all six comparisons still hold (my calculation) |
| Buyer discount rate $r$ | No | With $r=0$ in the A.4 economy they still hold (my calculation). The rate then needs its own existence paragraph (L724) |
| Developer and $\tau$ | No | Collapses to one number, $K=(1+\phi)R$ (L200) |

The exception stage is the costly one. It creates the need for the ratio restriction in Proposition 1. That restriction then generates the caveats in the text (L172, L179, L181, L210, L220, L305, L307) and the counterexample in A.2 (L583-585). With $p\equiv1$ the ratio $(1-p)/n$ is identically zero, so Proposition 1 holds with no side condition at all.

The election is a subtler case. The opening frames the buyer's risk as electoral (L25). Yet in every worked comparison where the paper reports a gain in American customers, each regime's decision is the same after every electoral outcome (Figure 1, Table 3 market B, the A.4 market, the 80/83 example, the A.2 example). The buyer's risk there comes from certification failure. The shock serves existence and the language of frequencies, which is a legitimate technical role that the text should name.

"One paper, one model" holds for the game and fails for the apparatus around it: four propositions, a corollary, three demand rules, a guaranteed/possible calculus, six separately parameterized numerical economies, a cross-country regression and a field-experiment design.

### MD3. Isolation of the mechanism [Adequate]

The mechanism is identifiable and the paper isolates it at a common share: $\mathcal L_{\mathrm C}-\mathcal L_{\mathrm O}=nd$, hence lower $a$, hence higher $T$ (L141, L605-609). The fixed-risk benchmark in the introduction (14.03% against 21%, L51-61) separates the competitive loss from the reliability gain very effectively.

Two gaps.

*The commitment problem is never named.* Washington moves after the first purchase, so it cannot promise restraint. That is why release can help it. In any complete-deterrence pair, release yields Washington $(m_1+m_2)B_{\mathrm O}$. Binding itself to ordinary service with closed weights would yield $(m_1+m_2)B_{\mathrm C}$, which is larger by exactly $(m_1+m_2)d$. So whenever Washington welcomes release in such a pair, it would have preferred to tie its own hands. The paper gestures at this ("without any American promise of restraint", L45, p. 2) and cites Ikenberry (1998) and Farrell and Gallini (1988). It neither states the benchmark nor says why Washington cannot commit. This is the deepest insight in the model (D-01).

*The counterfactual behind the headline lacks a referent.* The "closed schedule" conditions Washington's demand on the election and on sales and ignores the Chinese fallback. The text says such rules "need not be optimal after release" (L276). No institution is offered that would behave this way, so the reader cannot tell whether the reversal compares two possible worlds or decomposes one (D-09).

### MD4. Richness of insights [Adequate, with unexploited potential]

Good insights already present:

- Expansion and supplier profit can move in opposite directions (Table 1, $\mu=0.631$).
- The same firms and the same shares can come with opposite Washington preferences ($\mu=0.64$ against $0.68$).
- Greater exposure can coexist with less influence (L336, p. 10).
- One release can have opposite national effects (Corollary 1).

Insights the model contains and the paper leaves out or buries:

- *Release as a substitute for commitment*, just described.
- *Who protects the partner?* The partner's welfare is never reported. I computed it for the paper's economies. The partner gains in all five rows of Table 1 and in the A.4 market. In the "induced demand" economy (L919, p. 30) it loses about 0.115: a cheaper fallback provokes a demand and leaves the country it was meant to insure worse off. That paradox currently occupies a few lines on the last page.
- *When do sales restrain Washington?* The central distinction depends on whether more sales discourage demands. The 80/83 example has one sign and the A.4 market the other (L283). Without exceptions the sign has a one-line condition (D-10).
- *Transfer to other settings.* The model is about any fallback that lowers $B$: payment systems, pipelines, telecom equipment, chips. The paper never says so.

### MD5. Type of contribution

See above. The paper should choose. As written it presents the inference question ("What do American sales reveal?") and the financing question ("When does Beijing pay?") as equals. The second is the puzzle and the stronger result. The first is mostly a caution about multiplicity.

### MD6. Construction process [Adequate]

Signs of maturity: a worked example comes before the model, fixed-risk and fixed-rule benchmarks are used, limits are stated plainly (L373, L430, L876), and the exploratory search behind the examples is disclosed (L876, p. 29). Sensitivity to American margins and to Chinese hosting profits is addressed.

Signs that a simplification round is missing. The model went from an example to a general version, and the general version was never cut back to what the results use. Each result has its own economy. The flagship economy is explicitly disclaimed for the paper's headline comparison (L56, L921), although the comparison in fact holds there (D-08).

## Overall verdict on design

There is a publishable idea here and the game is close to the right size. I would not recommend a different model. I would recommend a smaller one, with the freed space used for the commitment benchmark, the partner's welfare and a closed-form version of the headline.

To show that this is feasible, here is a candidate statement. Set $r=0$, no exceptions ($p\equiv1$, $D=m_2n$) and $\beta=\mu$ known. Write $\ell_j(n)=B_j+h-n/2$, so that
$$
a_j=\frac{n\ell_j}{c},\qquad T_j=m_2\left[\frac{c}{\ell_j}-n\right],\qquad T_{\mathrm O}-T_{\mathrm C}=\frac{m_2\,c\,d}{\ell_{\mathrm C}(\ell_{\mathrm C}-d)}>0 .
$$
Assume $B_{\mathrm C}(B_{\mathrm C}/2+h)<c<2(B_{\mathrm O}/2+h)^2$. The first inequality gives $a_j<1$ and the second makes both thresholds decrease in $n$. Let $\underline n_{\mathrm C}=B_{\mathrm C}-h$. Then the whole of Proposition 3 follows from
$$
\begin{aligned}
&T_{\mathrm C}(\max\{n_{\mathrm O}^{\mathrm{all}},\underline n_{\mathrm C}\})<\mu\le T_{\mathrm O}(B_{\mathrm O}), &&\text{demands made under C and the closed schedule, dropped under discretion}\\
&B_{\mathrm O}>n_{\mathrm C}^{\mathrm{all}}, &&\text{American share rises}\\
&\alpha_{\mathrm C}-\alpha_{\mathrm O}<K/v<\alpha_{\mathrm C}, &&\text{Beijing's decision reverses}\\
&(m_1+m_2)(B_{\mathrm O}-n_{\mathrm C}^{\mathrm{all}})>\alpha_{\mathrm C}[\mu-T_{\mathrm C}(n_{\mathrm C}^{\mathrm{all}})], &&\text{Washington gains.}
\end{aligned}
$$

*Sketch.* Below $n_{\mathrm C}^{\mathrm{all}}$ the residual under mandatory demands is positive and discretion only lowers risk, so there is no closed root there. At and above it $T_{\mathrm C}(n)\le T_{\mathrm C}(n_{\mathrm C}^{\mathrm{all}})<\mu$, so the demand is made and $n_{\mathrm C}^{\mathrm{all}}$ is the only root. (Here $n_{\mathrm O}^{\mathrm{all}}<n_{\mathrm C}^{\mathrm{all}}$ and $T_{\mathrm C}$ is decreasing, so the first condition covers $n_{\mathrm C}^{\mathrm{all}}$ too.) With open weights $T_{\mathrm O}(n)\ge T_{\mathrm O}(B_{\mathrm O})\ge\mu$ for every $n\le B_{\mathrm O}$, so no demand is made and $B_{\mathrm O}$ is the only root. Under the closed schedule the same argument at $n_{\mathrm O}^{\mathrm{all}}$ gives $n_{\mathrm O}^{\mathrm{all}}$ as the only root, so the prior rule and the closed schedule coincide. The remaining lines are the paper's own payoff comparisons. The author should check this independently before using it.

The A.4 parameters with $r=0$ and $\beta\equiv0.27$ satisfy every line: $T_{\mathrm C}=0.2670<0.27\le0.2871$, $0.52>0.4965$, $0.0669<0.40<0.6640$, and Washington gains $0.0345$.

This turns "there exists an open set" into conditions a reader can interpret, and it needs no compactness argument.

## Constructive suggestions (numbered)

1. **State the commitment benchmark as a result.** Add Washington's payoff from binding itself to ordinary service before the first purchase, with closed weights. Show that in a complete-deterrence pair the gain from release equals the gain from self-restraint minus $(m_1+m_2)d$. Then say why Washington cannot commit (turnover in office is the natural answer, and it would give the election a real job). This links the paper to the literature it already cites on strategic restraint and second-sourcing.
2. **Cut the baseline to what the headline uses.** Baseline without exceptions and with $r=0$. Keep the electoral shock only as the device that yields existence and frequencies, and say so. Move exceptions to one extension that reports what they add: gains with no fall in demands (A.2) and a uniquely induced demand (A.7).
3. **Replace or precede Proposition 3 with a characterization** along the lines above. Keep the open-set argument as a robustness remark.
4. **Give Beijing a distaste for American sales.** Add $-w\Pi_j$ and report the largest $w$ at which Beijing still pays.
5. **Use one economy throughout the main text.** Table 1's economy at $\mu=0.64$ delivers every comparison in Proposition 3, including the closed schedule.
6. **Demote Proposition 2** to a lemma or remark on multiplicity, and retitle the section so that it does not promise an inference from observed sales.
7. **Report the partner's payoff** and bring the induced-demand case into the main text as the paradoxical counterpart of the headline.
8. **Cut Table 4 and the regression.** Keep half a page on what would have to be measured.
9. **Document the premise** with one case of Washington conditioning technology access on alignment and one of Chinese official support for open release, or present both openly as scenarios.
10. **Add a paragraph on transfer** to other fallbacks, listing what must hold: relationship-specific experience, a coercer that moves after adoption, and a third party that values the averted concession.

## Findings

| ID | Severity | Location | Criticism | Evidence | Proposed fix |
|---|---|---|---|---|---|
| D-01 | major | L45, L202-206, L287-291; pp. 2, 7, 9 | The commitment problem that makes release valuable to Washington is never stated, and no commitment benchmark is given. | In a complete-deterrence pair $U_{\mathrm O}=(m_1+m_2)B_{\mathrm O}$. Binding itself to ordinary service with closed weights gives $(m_1+m_2)B_{\mathrm C}$, larger by $(m_1+m_2)d$. Figure 1's economy: 0.4146 with closed weights, 0.4200 with release, 0.5400 with commitment, so release recovers about 4% of the commitment gain. A.4 market: 1.0133, 1.0400, 1.1000 (about 31%). | Add the benchmark as a short result and state why Washington cannot commit. |
| D-02 | major | L123-127, L143-156, L172-181; pp. 4-6 | The baseline contains components the headline does not need, and the exception stage generates most of the paper's side conditions. | Exceptions never occur in the proof of Proposition 3 ($Z=2$, L661-669). With $p\equiv1$, $(1-p)/n=0$ and Proposition 1 needs no restriction. The failure of Proposition 2's converse also survives without them: with $r=0$, no exceptions, $(B_{\mathrm C},B_{\mathrm O},h,c)=(0.90,0.895,0.30,2.4)$ and $\beta\sim U[2.215,2.235]$, the pair $(0.7208,0.895)$ is an expansion in which all demand at the first base and none at the second under both policies. The A.4 reversal survives $\beta\equiv0.27$ and, separately, $r=0$. | Baseline with $p\equiv1$ and $r=0$. Exceptions as one extension, credited with what they do add: gains with no fall in demands (A.2) and a unique equilibrium with an induced demand (A.7). The latter is impossible when $p\equiv1$ and $a_j<1$, since $T_j(B_j)=m_2[c/(B_j/2+h)-B_j]$ falls in $B_j$, so no demand at $B_{\mathrm C}$ implies $B_{\mathrm O}$ is an open equilibrium. |
| D-03 | major | L22, L276-281, L710-724; pp. 1, 9, 22-23 | The abstract says "I identify conditions" for the reversal. The paper gives a restatement in endogenous alignment levels and an existence result on an unspecified open set. | L278 is written in $A_{\mathrm C},A^{\mathrm P},A^{\mathrm S},A^{\mathrm D}$, all equilibrium objects. Proposition 3 asserts "a nonempty relatively open set". The one interpretable bound, the cost interval of width $v\min\{\alpha_{\mathrm C},\alpha_{\mathrm O}\}$, is inside a proof (L684). | State sufficient conditions in primitives (see the verdict section) or change the abstract to an existence claim. |
| D-04 | major | L127, L200, L270; pp. 4, 7-8 | Beijing's payoff omits any distaste for American commercial success, the feature that makes the title question a puzzle. | Baseline payoff is $-vA_j$ minus cost. $\Delta H$ (L270) covers Chinese hosts' profits only. With an added term $-w\Pi_j$ Beijing still pays iff $vR_A-K>w\,\Delta\Pi$. From the paper's own figures: $w<0.0220/0.1416\approx0.155$ at $\mu=0.64$ and $w<0.0054/0.0975\approx0.056$ at $\mu=0.631$. In the A.4 market, $w<0.08/0.2067\approx0.387$. | Add $w$ and report the tolerated range. The answer becomes a bound on how zero-sum the rivalry can be. |
| D-05 | major | L164, L212-234, L440; pp. 6-8, 14 | Proposition 2 is presented as telling what sales reveal, but its antecedent is not observable and its conclusion follows by eliminating the only other channel. | At a common share $S_{\mathrm O}-S_{\mathrm C}=h[f_r(q_{\mathrm C})-f_r(q_{\mathrm O})]-d$ and $Q_{\mathrm O}\ge Q_{\mathrm C}$ by construction, so a higher residual can only come from $\pi_{\mathrm O}<\pi_{\mathrm C}$ (L605-609). "Guaranteed" quantifies over all pairs, and the text concedes that establishing it "requires bounds on both equilibrium sets" (L440). The paper correctly says a single gain is uninformative on this point (L210, L220). | Present it as a lemma about multiplicity. Retitle the section. Give the space to the financing result. |
| D-06 | major | L399-430, Table 4; p. 13 | The regression does not bear on the model and dilutes a one-model paper. | By the paper's own account distance "measures neither beliefs nor $\mu$", "existing restrictions alone could explain the pattern", and even a direct measure of $\mu$ "could mask opposite effects" (L430). The outcome is Chinese web traffic, while the model speaks of initial American share, demands and concessions. No predicted slope is stated. | Cut the table. Keep the measurement paragraph (L432) and the distinction between private and public effects (L434-438), shortened. |
| D-07 | major | L25-47, L127, L403; pp. 1-2, 4, 13 | The empirical premise of the question is not documented. | No case is given of Beijing paying for or promoting a release, or of Washington conditioning AI access on alignment. The model needs $R>0$. If $R\le0$ developers publish unpaid and the title question lapses. The only release mentioned, DeepSeek R1, comes with no statement about who financed it. | One documented case for each side, or an explicit statement that both are scenarios. Discuss $R\le0$ in a sentence. |
| D-08 | major | L56, L272, L661-703, L921; pp. 3, 9, 21-22, 30 | The flagship economy is disclaimed for the headline comparison, and a second economy is introduced to carry it, although the first already does. | In Table 1's economy at $\mu=0.64$, the closed schedule demands alignment for sure wherever $T_{\mathrm C}(\max\{n,\underline n_{\mathrm C}\})\le0.59$. On $[\underline n_{\mathrm C},n_{\mathrm C}]=[0.1155,0.2003]$ the maximum of $T_{\mathrm C}$ is 0.5813, so $\pi=1$ at every open share up to $n_{\mathrm C}$. Above $n_{\mathrm C}$ there is no open root (L581). The unique schedule share is therefore 11.33%, alignment is 0.1412 and Beijing's net gain is $-0.0627$, as under the prior rule. All six comparisons in Proposition 3 hold. | Report this, use one economy in the main text, and move the A.4 market to the appendix. |
| D-09 | minor | L166-170, L274-279; pp. 6, 9 | The closed schedule has no institutional interpretation, so the meaning of "if Washington responds to sales as before" is unclear. | The rule reacts to sales and elections, ignores the fallback, and "need not be optimal after release" (L276). | Tie it to an institution (for instance a statute or agency rule keyed to American commercial exposure), or call it a decomposition. |
| D-10 | minor | L181, L283, L448; pp. 6, 9, 14 | Whether higher sales discourage demands under a fixed rule is central to the argument and is shown only by examples with opposite signs. | 80/83 example: demands fall with sales. A.4 market: they "can rise but never" fall (L283). With $p\equiv1$, $T_j'(n)=m_2[c/(2\ell_j^2)-1]$, so sales discourage demands iff $c>2\ell_j(n)^2$. | Add this as a one-line lemma: sales restrain Washington when alignment is costly for the partner relative to its per-customer exposure. |
| D-11 | minor | L123, L202, L919; pp. 4, 7, 30 | The target of coercion has a payoff function and its welfare is never reported. | My calculation (firms' undiscounted surplus on both dates minus alignment cost): the partner gains 0.144 at $\mu=0.64$ and loses 0.115 in the induced-demand economy, where release would trigger the demand. | Add a partner column to Table 1 and bring the induced-demand case into the main text. |
| D-12 | minor | L131-141; p. 5 | The partner government is passive before the first purchase, although each adoption raises national exposure in a way the firm ignores. | $\mathcal L_j$ is increasing in $n$ and firms take $n$ as given (L129). Procurement rules or taxes on American service are the obvious domestic alternative to a Chinese release. | One paragraph justifying the omission, or a remark comparing the two instruments. |
| D-13 | minor | L90, L444-452; pp. 3, 14 | The generality of the mechanism is conceded in one sentence and never used. | "An equally cheap, independent hosted offer would have the same effect" (L90). Open weights matter only as a fall in $B$ and, in Corollary 1, as a cost paid once. | Add a paragraph on other settings and on what is specific to weights: non-excludability across countries and irreversibility. |
| D-14 | minor | L92, L127, L200; pp. 3-4, 7 | Two microfoundations add objects that vanish immediately. | Eight common units and a fraction of a ninth serve only to define $g=B_j-x$. The developer, $\tau$, $R$ and $\phi$ serve only to define $K$. | State $g=B_j-x$ with a one-line motivation, and a publication cost $K$ with the financing detail in a footnote. |

No finding is rated critical. I found no error in a proposition that would undermine the design. I did not audit the proofs line by line, which is outside this dimension.

## Relation to the argument contract

I agree with the contract's reading and use its terminology. Three clarifications.

- D-03 concerns the word "conditions" in the abstract. The contract classifies C06 as existence, which is also my reading of Proposition 3.
- D-08 adds to the contract's non-claim that Figure 1 does not test the closed schedule. The manuscript indeed does not test it. My calculation shows that the test, if run, is passed.
- D-05 accepts every limit the paper states about Proposition 2. The criticism concerns its prominence and the section title.

## Verification script

Self-contained Python (standard library) for the calculations marked as mine.

```python
def f(q, r): return q / (2 + r - q)

def solve(g, a, b):
    ya = g(a)
    for _ in range(100):
        m = (a + b) / 2
        if g(m) * ya > 0: a = m
        else: b = m
    return (a + b) / 2

def econ(BC, BO, h, c, r, uniform):
    """uniform=True: Z ~ U[0,1]; False: exceptions never occur. m2 = 1."""
    B = {"C": BC, "O": BO}
    p = (lambda n: 1 - n) if uniform else (lambda n: 1.0)
    D = (lambda n: n - n * n / 2) if uniform else (lambda n: n)
    L = lambda j, n: n * (B[j] + h) - n * n / 2
    a = lambda j, n: min(1.0, p(n) * L(j, n) / c)
    T = lambda j, n: (1 - a(j, n)) * D(n) / a(j, n)
    nall = {j: solve(lambda n: B[j] - h * f(p(n) * (1 - a(j, n)), r) - n,
                     B[j] - h / (1 + r), B[j]) for j in "CO"}
    return p, L, a, T, nall

# D-08: Table 1's economy under the closed schedule
p, L, a, T, nall = econ(.27, .21, .17, .23, .10, True)
lo = .27 - .17 / 1.10
grid = [lo + (nall["C"] - lo) * i / 20000 for i in range(20001)]
print("D-08 max T_C on [lo, nC]:", max(T("C", n) for n in grid), "< 0.59; schedule share", nall["O"])

# D-02, D-03: A.4 economy with beta = 0.27 for sure, at r = 0.10 and r = 0
for r in (.10, 0.0):
    p, L, a, T, nall = econ(.55, .52, .265, .42375, r, False)
    lo = .55 - .265 / (1 + r)
    aC, aO = a("C", nall["C"]), a("O", nall["O"])
    print("A.4, r =", r, "| T_C(sched)", T("C", max(nall["O"], lo)), "T_O(BO)", T("O", .52),
          "| nC", nall["C"], "| aC-aO", aC - aO, "aC", aC,
          "| dW", 2 * (.52 - nall["C"]) - aC * (.27 - T("C", nall["C"])))

# D-02: expansion with unchanged decisions, no exceptions, r = 0, beta ~ U[2.215, 2.235]
p, L, a, T, nall = econ(.90, .895, .30, 2.4, 0.0, False)
n0, n1 = nall["C"], .895
print("no-exception pair", n0, n1, "| thresholds at n0", T("C", n0), T("O", n0),
      "at n1", T("C", n1), T("O", n1), "at BC", T("C", .90))

# D-01: commitment benchmark
print("Table 1:", 2 * .20034259 + .01388986, 2 * .21, 2 * .27, "| A.4:", 1 + 2 / 3 * .02, 1.04, 1.10)

# D-11: partner payoff (Chinese payoff without experience under C normalized to zero)
def partner(BC, BO, h, c, nC, piC, nO, piO, uniform=True):
    p, L, a, T, _ = econ(BC, BO, h, c, 0.0, uniform)
    def W(j, n, pi, dd):
        B = BC if j == "C" else BO
        q = pi * p(n) * (1 - a(j, n))
        return 2 * dd + n * B - n * n / 2 + (1 - n) * h + (1 - q) * L(j, n) - pi * c * a(j, n) ** 2 / 2
    return W("O", nO, piO, BC - BO) - W("C", nC, piC, 0.0)
t = (.27, .21, .17, .23)
print("partner, Table 1:", partner(*t, .27, 0, .21, 0), partner(*t, .21594, .8552, .21, 0),
      partner(*t, .200343, 1, .21, 0), partner(*t, .200343, 1, .113286, 1))
print("partner, A.4:", partner(.55, .52, .265, .42375, .5, 1, .52, 0, False))
print("partner, induced demand:", partner(.628, .56, .50, .50, .628, 0, .47324, 1))
```
