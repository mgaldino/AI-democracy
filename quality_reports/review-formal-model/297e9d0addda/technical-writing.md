# Technical Presentation Report (Thomson / Board)

- Manuscript: *AI Diffusion under the Threat of Economic Coercion*, `ia_diffusion.Rmd`, SHA-256 `297e9d0adddaa3754c7c8868661ab595195317b9ec57aedc2fbf08e82a65c242` (recomputed, matches the contract)
- Contract: `ia_diffusion:297e9d0addda:round1`. My reading does not diverge from it on any formal claim.
- Standards: Thomson (1999), "The Young Person's Guide to Writing Economic Theory"; Board and Meyer-ter-Vehn (2018), "Writing Economic Theory Papers".
- Locators: L = line of the Rmd, p. = page of the PDF.
- Independence: no other file in `quality_reports/`, `model/`, `notes/` or `output/` was opened.
- Scope: dimensions D2 to D9. I do not assess the empirical estimates in Table 4 or the replication code.

## Score: 6.5/10

The mathematics is in good order. I followed the proofs in A.1 to A.5 line by line, recomputed the constructions, and found no error. The model is compact (about two and a half pages) and has a clean primitive, since release changes one parameter, $B_j$. The writing of the theory keeps the paper from a higher score. The central distinction is carried by a notational convention that is easy to miss. The most useful general result has no number. Proposition 4 bundles definitions, remarks and three claims under different hypotheses. One symbol family names two different objects inside the same inequality. All of this can be repaired without touching the results.

## Structure of the model

**Players:** Beijing; a Chinese developer; a unit mass of firms with private type $x\sim U[0,1]$; Washington; a partner government. American suppliers are non-strategic, with fixed prices and margins. **Actions:** Beijing offers a transfer $\tau$ and the developer accepts or refuses; firms pick a supplier at each of two dates; Washington chooses ordinary service or certification, and after a failure grants an exception or suspends; the partner chooses alignment $a\in[0,1]$. **Information:** $x$ is private, the share $n$ is public, $\beta=\mu+\varepsilon$ becomes public at the election, and $Z$ is learned by Washington only after a failure. **Preferences:** firms value cost savings, a gain $h$ from repeating a supplier, and discount the second date at rate $r$; the partner minimizes $ca^2/2$ plus the expected loss $\mathcal L_j$ from suspension; Washington values $\beta a$ plus margins $m_1,m_2$ less $Z$ if it grants an exception; Beijing loses $v$ per unit of alignment and $(1+\phi)R$ upon release. **Timing:** the seven steps in Figure 2. **Equilibrium:** sequential optimality after every public history, correct forecasts by atomistic firms, one common adoption forecast per access regime, and stated tie rules. The paper gives this concept no standard name. All equilibrium pairs $E_{\mathrm C}\times E_{\mathrm O}$ are compared and none is selected.

## Scorecard

| Dimension | Verdict | Comment |
|---|---|---|
| D2. Model presentation | Adequate | One model, short, with a clear timeline. Payoffs are given in prose and the equilibrium concept is unnamed. |
| D3. Notation | Needs improvement | Core symbols are mnemonic, but $R$ and $R_A$ collide in one inequality, and same-share and own-share comparisons differ only by a suppressed argument. |
| D4. Definitions | Needs improvement | Key terms are italicized when defined. Several arrive after their first use, and one rule carries four names. |
| D5. Statement of results | Needs improvement | Propositions 1 and 2 have crisp cores. Proposition 4 is overloaded, and a load-bearing general result has no number. |
| D6. Proofs | Adequate (correct); organization needs improvement | No error found. The proof of Proposition 2 is spread over two sections, that of Proposition 3 is interrupted by a remark, and no proof has an end mark. |
| D7. Figures and diagrams | Needs improvement | The timeline and Figure 3 work. The paper's main distinction, a move between equilibria against a change of decision, has no picture. |
| D8. Assumptions and logic | Needs improvement | Assumptions are unnumbered and dispersed. The one controversial restriction is described by density geometry, with no political reading. |
| D9. Examples and applications | Adequate | The examples are exact and separate the cases well. The economies have no names and their parameters are hard to find. |

## Detailed analysis

### D3. Notation

**Diagnosis.** (a) L162 (p. 5) sets the rule "Unless I show an argument, quantities refer to each policy's own share in the pair." From there, $\pi_{\mathrm O}<\pi_{\mathrm C}$ and $\pi_{\mathrm O}(n)<\pi_{\mathrm C}(n)$ are different claims, and the paper's contribution is the difference between them. Proposition 1 concerns the first, Proposition 2 the second, and L395 (p. 12) has to spell out the contrast in words. (b) $R$ is the developer's forgone income (L127), while $R_A$ is the reduction in alignment (L196). Both enter $vR_A>K=(1+\phi)R$ (L200, p. 7). A reader expects $R_A$ to be a kind of $R$. (c) Smaller collisions in the body are $J$ countries (L297) against $J_{\mathrm C}(n)$ (L385), the function $D(n)$ (L145) against the superscript D for discretion (L276), the residual $S_j$ (L160) against the superscript S for schedule (L276), and $\pi_j$ frequency against $\Pi_j$ profit (L186). In the appendix, $H$ has three meanings (L620, L753, L882) besides $\Delta H$; $t$ has three (L593, L749, L935); $P$ has four (L563, L643, L882, L931); $z$ and $s$ have two each.

**Impact.** The body introduces close to sixty symbols by my count. A reader who loses the convention in (a) will read Propositions 1 and 2 as near duplicates.

**Suggestion.** Mark equilibrium values, for instance $\pi_j^*:=\pi_j(n_j)$, and always show the argument otherwise. Rename $R_A$ to $\Delta_A$ or $\Delta A$. Rename the superscripts P, S, D to words or to $\mathrm{fix},\mathrm{sch},\mathrm{dis}$. Give each appendix subsection its own letters.

**Reference.** Thomson, Section 3: "The best notation is notation that can be guessed."

### D4. Definitions

**Diagnosis.** Three rules are defined at L168-170 (p. 6), and a fourth, the closed schedule, at L274 (p. 9). L226 (p. 8) already uses "the closed rule" for that fourth object. The appendix adds "an unchanged decision rule" (L831) and "the closed decision" (L843, p. 27). The word *policy* means Beijing's access regime at L82, L92 and L228, and Washington's demand decision in the title of Proposition 2 (L214). *Regime* is a third name for access (L129, L156, L183, L344). The share under certain demands is the "mandatory" share or residual nine times and the "forced" share or residual eight times. *Guarantee* appears at L181 (p. 6) before *guaranteed* is defined at L212 (p. 7).

**Impact.** "Prior rule" and "closed schedule" both hold something fixed from the closed regime, and neither name says what. Since Proposition 3 depends on the reader keeping them apart, this is the costliest naming problem in the paper.

**Suggestion.** Define all four rules together in one table with columns *what is fixed*, *what can adjust*, *frequency at share $n$*:

| Rule | Held fixed | Frequency at open share $n$ |
|---|---|---|
| Fixed decision (now "prior rule") | each administration's decision at $n_{\mathrm C}$ | $\pi_{\mathrm C}(n_{\mathrm C})$ |
| Fixed schedule (now "closed schedule") | the closed decision at every share | $\pi_{\mathrm C}(n)$, and its value at the left end of $I_{\mathrm C}$ for lower $n$ |
| Discretion | nothing | $\pi_{\mathrm O}(n)$ |

"Common rule" then becomes the class containing the first two. Reserve *access* for Beijing's choice, *demand* for Washington's, and choose *mandatory* or *forced*.

**Reference.** Thomson, Section 4: be unambiguous when defining a term, and use one name per concept.

### D5. Statement of results

**Diagnosis.** (a) The ordering result for common rules is stated in a paragraph (L181, p. 6) and proved in a paragraph (L579-581, p. 18). It needs no ratio restriction. It delivers the sentence "can never guarantee it", closes the A.2 example (L585), supplies the multi-country result (L734) and signs the last pattern in A.5 (L849). (b) Proposition 4 runs 26 source lines (L344-369, p. 11). It holds three claims under two sets of hypotheses, defines $n_j^{\mathrm{all}},\alpha_j,\pi_j^{\mathrm{req}},M_j,\mu_j^{\mathrm{all}},\mu_j^{\mathrm{none}}$ inside the statement, and carries four remarks. The symbol $\alpha_j$ is defined there (L346) and never used in the statement; its next use in the body is L385. (c) Proposition 3 announces "all six comparisons" (L281, p. 9) without numbering them, and speaks of a "relatively open set of the remaining primitives" whose topology appears only at L716 (p. 22), although those primitives include two probability laws. (d) Propositions 1 and 2 contain an example and commentary inside the statement (L174, L220).

**Impact.** A reader cannot cite the common-rule result, cannot parse Proposition 4 on a first pass, and has to reconstruct what Proposition 3 delivers.

**Suggestion.** Number the common-rule result (wording in the constructive suggestions). Split Proposition 4 into a lemma (ordering), a proposition (finding all shares) and a corollary (complete deterrence), with the definitions placed before them. Enumerate (i) to (vi) in Proposition 3 and add the clause "in the topology of weak convergence, with convergence of the first absolute moment of the electoral shock."

**Reference.** Board and Meyer-ter-Vehn: "Define p. Define q. Theorem: Every p is q."

### D6. Proofs

**Diagnosis.** The proofs are correct and mostly verbal. By my rough character count, prose makes up 75 to 83 percent of A.2 to A.5. This is a different measure from Thomson's 52-63.5 percent, and it suggests only that the proofs do not lack words. The difficulties lie elsewhere. The necessity part of Proposition 2 is at L605-609 (p. 19), the failure of the converse at L620-622 (p. 20), and the remaining claim at L831-845 (p. 27), inside the section devoted to Proposition 4. The proof of Proposition 3 has a three-step outline (L659) that omits the fourth step it needs, "Any finite discount rate" (L724). That step comes after a remark that is no part of the proof (L722) and compresses about ten claims into one paragraph. There is no end-of-proof mark in the appendix, and only Proposition 3 has a heading "Proof of".

**Impact.** A referee checking "for each finite buyer discount rate" may conclude that the proof stopped at $r=0.10$.

**Suggestion.** Give each result one block, *Proof of Proposition k*, with numbered steps and $\blacksquare$. Move the 80/83 percent example to A.3. Move L722 after the end of the proof, or to the text. Add step 4 to the outline and split L724 into (4a) bound on $t$, (4b) thresholds fall, (4c) unique discretionary shares, (4d) positive alignment under both imposed rules, (4e) choice of $K/v$.

**Reference.** Thomson, Section 5, on dividing proofs into steps and marking their end.

### D7. Figures and diagrams

**Diagnosis.** Figure 2 is a good timeline. Figure 3 is informative. Figure 1 is a table of nine numbers with ornamental bars: its scales are unstated ("Scales differ by column", L56), the 0.97 point gain is invisible, and the fixed-risk benchmark of 14.03 percent, which the text uses at L51 and L61, is absent. No figure shows a fixed point of the adoption equation. The distinction between a move along multiple equilibria and a change of decision at a given share is geometric and is explained in words only.

**Suggestion.** See T-12 to T-14.

**Reference.** Thomson on geometric examples and diagrams for logical relations.

### D8. Assumptions and logical structure

**Diagnosis.** Assumptions are placed at L96, L98, L123-125, L147, L174 and L346, with no numbers. The body assumes $p$ continuous "on the feasible adoption intervals" at L147, before $I_j$ is defined at L160, and never says that $I_j$ is that interval. The restriction that $(1-p(n))/n$ is nonincreasing is the only assumption beyond regularity that Proposition 1 needs. The text explains it as a comparison between a density and its running average (L172, p. 6), and adds that a unimodal density rising strictly from zero fails it below the mode. The reader is told how it can fail and is given no reason to believe it.

**Suggestion.** Number the assumptions A1 to A5 in decreasing order of plausibility. State the restriction as an elasticity: where $p$ is differentiable, it says $-np'(n)/(1-p(n))\le1$, so a one percent rise in sales raises the probability of an exception by at most one percent. Give one political reason, or say that the assumption is a benchmark. Add a table of which result uses which assumption. Proposition 2 does not need the restriction, and this strength deserves display.

**Reference.** Thomson on ordering assumptions by plausibility and motivating them in proportion to how controversial they are.

## Notation inventory

| Symbol | Meaning | Introduced | Used | Problem? |
|---|---|---|---|---|
| $\mathrm C,\mathrm O$; $j$ | closed, open weights; index | L90, L92 | throughout | $\mathrm C$ next to the cost $c$; index called "policy" and "regime" |
| $\tau$ | transfer offered | L90 | A.3 | none |
| $x$ | firm type | L92 | A.1, A.6 | none |
| $B_j$ | US share with secure service; also one minus the price premium | L92 | throughout | $B$ also an argument of $N$ and, in A.4, the revised $B_{\mathrm O}$ (L749) |
| $g$ | current American advantage | L92 | model, A.1 | none |
| $h$ | gain from repeating a supplier | L94 | throughout | none |
| $d$ | $B_{\mathrm C}-B_{\mathrm O}$ | L96 | throughout | near $D$ |
| $r$; $k=2+r$ | buyer discount rate | L98; L804 | throughout | none |
| $n$, $n_j$ | initial US share | L109, L133 | throughout | called share, adoption, forecast, base, customer base |
| $\beta,\mu,\varepsilon,G$ | value of alignment, mean, shock, CDF | L123 | throughout | none |
| $a$, $a_j$; $c$ | alignment; its cost parameter | L123, L149 | throughout | none |
| $Z$, $p$, $D$ | exception cost, probability of suspension after failure, expected cost of failure | L125, L145 | throughout | $D$ clashes with superscript D |
| $v$, $R$, $\phi$, $K$ | Beijing's unit loss, forgone income, funding cost, publication cost | L127, L200 | L200 on | **$R$ clashes with $R_A$** |
| $m_1,m_2$ | margins | L127 | throughout | near $M_j$ |
| $q$, $Q_j$, $q_j$ | risk taken as given, risk given a demand, unconditional risk | L131, L153, L156 | throughout | three close symbols, defined clearly |
| $f_r$ | $q/(2+r-q)$ | L133 | throughout | no name; $h f_r(q)$ is a risk premium |
| $\mathcal L_j$ | partner's loss from a cutoff | L139 | throughout | $L(s)$ at L753 is another object |
| $T_j$ | threshold for a demand | L153 | throughout | none |
| $\pi_j$, $\pi(n)$, $\pi_j(n;\mu)$ | demand frequency | L154, L169, L348 | throughout | near $\Pi_j$; own-share or common-share depends on a suppressed argument |
| $A_j$; $A^{\mathrm P},A^{\mathrm S},A^{\mathrm D}$ | expected alignment | L156, L276 | L196 on | superscripts reuse $S$ and $D$ |
| $S_j$, $I_j$, $E_j$ | adoption residual, feasible interval, equilibrium set | L160, L162 | throughout | $I_j$ never named "feasible"; $E_j$ beside $\mathbb E$ and $e$ |
| $\lambda$, $N(B,\lambda)$ | constant demand probability, unique share | L176 | A.2, A.4 | none |
| $\Pi_j$, $U_j$, $V_j$ | supplier profit, Washington's payoff, option value | L186, L204 | throughout | none |
| $R_A$, $R_A^\pm$ | reduction in expected alignment | L196, L242 | throughout | **see $R$** |
| $X_j^\pm$, $n_{\mathrm C}^+$ | extrema over $E_j$ | L231, L240 | Table 2, A.3 | next to $(\cdot)_+$ for the positive part (L204) |
| $\delta$; $\Delta n$, $\Delta H$ | target loss; changes | L256; L185, L270 | L270, A.3 | $\Delta H$ next to three other $H$ |
| $J$; $\omega_i$, $\mu_i$ | countries; weights; means | L297-299 | A.4, A.5 | **$J$ clashes with $J_{\mathrm C}(n)$** (L385) |
| $n_j^{\mathrm{all}}$, $\alpha_j$ | share under mandatory demands, effort there | L346 | A.3 to A.7 | "forced" and "mandatory"; $\alpha_j$ unused where defined |
| $e$, $\pi_j^{\mathrm{req}}$, $M_j$, $\mu_j^{\mathrm{all}},\mu_j^{\mathrm{none}}$ | support bound, required frequency, threshold mean, its endpoints | L346-354 | A.5, A.7 | all defined inside Proposition 4 |
| $P_B^{\rm req},P^{\rm act}_{B,\lambda}$; superscript P; $P/H$; $P_b$ | service probability; prior rule; numerator; polynomial | L563; L643; L882; L931 | appendix | four uses of $P$ |
| $H$ | support bound; $\min b^{\mathrm D}$; denominator | L620; L753; L882 | appendix | three uses |
| $t$ | $B_{\mathrm C}-n_{\mathrm C}$; date; change of variable | L593, L724, L804; L749; L935 | appendix | three uses |
| $z$; $s$; $b$ | $m_2n$ or target gain; margin vector or sign; benefit or level | L549, L593; L751, L933; L646, L929 | appendix | two uses each |
| $\eta,\rho,\ell,\kappa_t,\sigma$ | local constants | L593, L810, L818, L749, L653 | appendix | none |

## Result-by-result analysis

**Proposition 1 (L174-177, p. 6)**

| Board step | Assessment |
|---|---|
| Context | Good: three rules, then the restriction |
| Statement | Two short claims; the example and "No uniformity assumption" belong outside |
| Proof | A.2, one monotonicity argument, no heading |
| Intuition | Good (L179): each additional buyer gains less and needs safer access |
| Implication | Good: L181-190 |

*Takeaway:* if exceptions rise at most proportionally with sales, the American share can be kept after release only if Washington demands less often in equilibrium.

**Common-rule ordering (L181, p. 6; unnumbered)**

| Board step | Assessment |
|---|---|
| Context | Missing |
| Statement | Embedded in a paragraph |
| Proof | A.2 (L579-581), short and general |
| Intuition | Missing |
| Implication | "Can permit a gain ... but can never guarantee it" |

*Takeaway:* under any rule that treats both access regimes alike, release lowers the smallest and the largest equilibrium share.

**Proposition 2 (L214-220, p. 7)**

| Board step | Assessment |
|---|---|
| Context | Good question at L210 |
| Statement | Excellent display; three added sentences are remarks or separate results |
| Proof | Split between A.3 (pp. 19-20) and A.5 (p. 27) |
| Intuition | Good (L222): with a better fallback the partner concedes less at the same base |
| Implication | L224-234; a diagram would help most here |

*Takeaway:* if American suppliers gain whatever buyers expect, some administrations must drop their demands at every original equilibrium share.

**Proposition 3 (L281, p. 9)**

| Board step | Assessment |
|---|---|
| Context | Good: the display at L278 states the test |
| Statement | Six conclusions, unnumbered; topology undeclared |
| Proof | A.4, well-labelled steps, then a remark interrupts the last one |
| Intuition | L283-285 argue through numbers; one general sentence on why $T_{\mathrm O}(n)>T_{\mathrm C}(n)$ drives the reversal is missing |
| Implication | Washington's test (L289) and margin limits (L293) |

*Takeaway:* there are markets where Beijing pays only because Washington can reconsider a demand at a given level of sales, and there both governments and American suppliers prefer release.

**Corollary 1 (L299-303, p. 10)**

| Board step | Assessment |
|---|---|
| Context | Good (L297) |
| Statement | An existence claim followed by two exact tests; defines $\omega_i$ and $R_{A,i}^-$ inside |
| Proof | A.4; short; depends on separability, which deserves mention in the statement |
| Intuition | Good through Table 3 |
| Implication | L305-309 |

*Takeaway:* one release can raise the American share in one country and lower it in another when only the value of a further concession differs.

**Proposition 4 (L344-369, p. 11)**

| Board step | Assessment |
|---|---|
| Context | Good question at L342 |
| Statement | Overloaded (T-02) |
| Proof | A.5, labelled (a) to (c), clear |
| Intuition | Thin: L371 points to Figure 3 and gives no reason for the interior maximum |
| Implication | L373, L383-387 |

*Takeaway:* for each forecast one can compute how much Washington must value alignment for buyers to confirm it, and this curve lists all equilibrium shares.

## Verification of the proofs

I followed each step by hand and then recomputed the constructions in 40-digit arithmetic. Script: `technical_checks/check_appendix.py`. Results: `technical_checks/check_appendix_results.md` (155 checks, no failure). A separate agent reviewed the script before it was run; I then strengthened the checks it called weak, and those additions were not reviewed again. Equilibrium shares were found by scanning the residual $S_j(n)$ directly, which tests Proposition 4 and does not presuppose it.

| Item | What was checked | Result |
|---|---|---|
| A.1, buyer choice | Three ranges of $g$; cutoff $g=hf_r(q)$; $I_j$; repeat purchases by both groups; $\mathcal L_j$ and its slope | Correct |
| A.1, politics | Partner's first- and second-order conditions; $T_j$; continuity where $p=0$; endpoint signs; bound $V_j\le\mu a_j$ | Correct |
| A.2, density form | $\frac{d}{dn}\frac{1-p}{n}=\frac{zf_Z-F_Z}{n^2}$ | Correct |
| A.2, Proposition 1 | $P_B^{\rm req}$ and $P^{\rm act}_{B,\lambda}$ (symbolic); monotonicity with the cap $a_B=1$; ordering in $B$ and $\lambda$; contrapositive for part 2 | Correct |
| A.2, common rule | $S_{\mathrm O}^\pi\le S_{\mathrm C}^\pi-d$ on the overlap; both extrema fall; case with empty overlap | Correct |
| A.2, funded gain | $q_{\mathrm C}(0.20)=0.916$; residual signs; $\max T_j\approx8.06<25$; closed share $0.1613$, open share $0.2678$, $R_A=0.0415>0.02$ | Correct; the printed bounds are conservative |
| A.2, size and margins | $q_{\mathrm C}>(2+r)d/(h+d)$; $h>(1+r)d$; bound on $n_{\mathrm C}$ through $\eta$; signs in $m_2$ | Correct |
| A.3, Proposition 2 | Same-share comparison of residuals; both single-pair implications; limiting argument for the converse; tests in Table 2 | Correct |
| A.4, construction | $n_{\mathrm C}^{\mathrm{all}}=1/2$, $\alpha_{\mathrm C}=2/3$, $T_{\mathrm C}=1/4$, $T_{\mathrm O}(B_{\mathrm O})=0.28714$; unique discretionary shares 0.50 and 0.52 | Correct |
| A.4, prior rule | Open share 0.4578, reduction 0.0659, below the stated 0.09 | Correct |
| A.4, closed schedule | One root, 0.46630; expected alignment 0.5471; reduction 0.1195, below 0.40 | Correct. The bound 0.48 at L701 is looser than its own next term, $0.89(0.60)=0.534$ |
| A.4, Washington | $2/75$ and $2/39$ | Correct |
| A.4, openness | Sequential compactness; no atom of $Z$ at the relevant margins; uniform integrability of $\beta$ | Correct |
| A.4, any finite rate | Algebra for $T_{\mathrm O}(B_{\mathrm O})-T_{\mathrm C}(n_{\mathrm C}^{\mathrm{all}})$ and the bound $0.6t$; numerically at $r=0,\,0.1,\,0.5,\,2,\,20$ | Correct |
| A.4, Corollary 1 | Separability; second country at $\mu_2=0.02$; uniqueness argument without the ratio restriction | Correct |
| A.5, Proposition 4 | Inversion, endpoint conditions, root counts, part (c); at 21 combinations of economy and $\mu$ the curve $M_j$ and the residual give the same set | Correct |
| A.5, electoral mass | $\frac{khd}{(h+t)(h+t-d)}$, $T_{\mathrm O}-T_{\mathrm C}$, final bound; $0.048$ against $61/420$ | Correct |
| A.5, 80/83 example | All printed values. Full sets: $E_{\mathrm C}=\{0.80,\,0.8138,\,0.84\}$, $E_{\mathrm O}=\{0.7893,\,0.8205,\,0.83\}$ | Correct |
| Tables 1, 3, 5 | Every model-generated number; 85.52% at $\mu=0.631$; three open shares at $\mu=0.708$ | Correct |
| A.7, region | Identity for $P_b$; nine positive coefficients in each regime, in exact rational arithmetic; 0.00249 | Correct |

Not recomputed: the locations of the stationary points of $M$ (L904; the extreme values were confirmed), the polynomial test for $J_{\mathrm C}$ (L909), and Table 4.

## Constructive suggestions, by impact

1. **Number the common-rule result and place it between Propositions 1 and 2.** Possible wording: "*Lemma 1.* Let the demand frequency be any continuous function $\pi(n)$ that is the same under both access regimes. Then the smallest and the largest equilibrium shares are strictly lower after release." Proposition 2 then answers a visible question: what must change for a gain to be guaranteed?
2. **Mark equilibrium values.** Write $\pi_{\mathrm O}^*<\pi_{\mathrm C}^*$ in Proposition 1 and $\pi_{\mathrm O}(n)<\pi_{\mathrm C}(n)$ in Proposition 2. The contribution becomes legible in the symbols.
3. **Draw the 80/83 percent example.** Plot the share $B_j-hf_r(q_j(n))$ that a forecast $n$ induces, against the 45-degree line, for both regimes. The three crossings of each curve and the coincidence of decisions at 0.80 and 0.83 show Proposition 2 at a glance. A second panel can show a guaranteed gain with Table 1's economy at $\mu=0.64$.
4. **Break up Proposition 4** into a lemma, a proposition and a corollary, with definitions before the statements.
5. **Put the rules in one table** with names that say what is held fixed (see D4).
6. **Give each result one proof block** with numbered steps and an end mark.
7. **State payoffs in displays and name the equilibrium.** A compact version, for the political stage and up to terms that do not depend on the player's action: partner, $-ca^2/2-\mathcal L_j\mathbf 1\{\text{cutoff}\}$; Washington, $\beta a+m_1n+m_2n\mathbf 1\{\text{service}\}-Z\mathbf 1\{\text{exception}\}$; Beijing, $-va-(R+\phi\tau)\mathbf 1\{\text{release}\}$; developer, $(\tau-R)\mathbf 1\{\text{release}\}$.
8. **Give the economies names** and one parameter table at the end of the model section.

## Findings

No critical finding. "Major" marks a problem that obstructs understanding or citation of a result. "Minor" marks a local repair.

| ID | Severity | Locator | Criticism | Evidence | Proposed correction |
|---|---|---|---|---|---|
| T-01 | major | L181, p. 6; L579-581, p. 18 | The general ordering result for common rules carries the paper's central distinction and has no number. | It yields "can never guarantee it" (L181) and is used at L585, L734 and L849. It needs no ratio restriction. | State it as a lemma or proposition before Proposition 2, with its own proof block. |
| T-02 | major | L344-369, p. 11 | Proposition 4 packs three claims, two sets of hypotheses, six definitions and several remarks into one statement. | $\alpha_j$ is defined at L346 and never used in the statement. "For this part and part (c), assume ..." changes hypotheses midway. | Split into lemma, proposition and corollary. Define $n_j^{\mathrm{all}},\pi_j^{\mathrm{req}},M_j$ beforehand and move $\alpha_j$ to L385. |
| T-03 | major | L162, p. 5; L177, p. 6; L218, p. 7; L395, p. 12 | Own-equilibrium and same-share comparisons are told apart only by whether an argument is printed. | "Unless I show an argument, quantities refer to each policy's own share in the pair." L395 has to restate the difference in words. | Use a mark for equilibrium values ($\pi_j^*,a_j^*,q_j^*$) and always print the argument otherwise. |
| T-04 | major | L168-170, p. 6; L226, p. 8; L274, p. 9; L831 and L843, p. 27; L92, p. 4; L214, p. 7 | One concept has several names and one name covers several concepts. | "Closed rule", "closed schedule", "unchanged decision rule" and "closed decision" name the same object. "Policy" is Beijing's access at L82, L92 and L228, and Washington's decision in the title of Proposition 2. "Forced" and "mandatory" alternate (8 and 9 uses). | One table defining the rules by what each holds fixed. One word for Beijing's choice, one for Washington's. |
| T-05 | major | L127, p. 4; L196-200, p. 7; L297, p. 10; L385, p. 12; appendix | Symbols collide, worst of all $R$ (income) and $R_A$ (alignment) in the same payment condition. | "$vR_A>K$" with "$K=(1+\phi)R$" (L200). Also $J$ and $J_{\mathrm C}$; $D(n)$ and superscript D; $S_j$ and superscript S; three meanings of $H$ and of $t$, four of $P$ in the appendix. | Rename $R_A$ to $\Delta_A$, index countries by $i\in\mathcal W$ so that $J$ is free, and give appendix objects distinct letters. |
| T-06 | major | L605-622, pp. 19-20; L831-845, p. 27 | The proof of Proposition 2 is split across two appendix sections, with its last claim proved inside the section on Proposition 4. | L622: "A.5 proves the remaining claim of Proposition 2." No end-of-proof marks; only Proposition 3 has a "Proof of" heading. | Move the 80/83 example to A.3. Give every result a headed proof with numbered steps and an end mark. |
| T-07 | major | L659, p. 21; L722-724, p. 23 | The step that proves Proposition 3 for every finite discount rate is missing from the outline, follows a remark, and is one dense paragraph. | The outline lists three steps. "Why the two restrictions differ" (L722) stands between the openness argument and "Any finite discount rate" (L724). | Announce four steps, move L722 out of the proof, and split L724 into sub-steps (4a) to (4e) as in D6. |
| T-08 | major | L123-129, p. 4; L203, p. 7; L521 and L528, pp. 16-17 | Players and payoffs are never collected, and the equilibrium concept has no name. | The partner enters the section without being introduced as a player. In the body only Washington's payoff is displayed, on p. 7, after Proposition 1. The partner's objective is at L528. Beliefs after unexpected shares are only at L521. | List the five players first, display each payoff, name the concept (for example perfect Bayesian equilibrium with a common forecast per access regime) and mention off-path beliefs in the body. |
| T-09 | major | L172-174, p. 6; L210, p. 7 | The ratio restriction, the only assumption beyond regularity behind Proposition 1, has no substantive motivation. | The text explains it by comparing a density with its running average, and notes that a unimodal density rising strictly from zero fails below the mode. | Restate it as an elasticity of at most one, give a political reason or call it a benchmark, and list which results use it (Proposition 1, uniqueness in 4(b)) and which do not (Proposition 2). |
| T-10 | major | L210-228, pp. 7-8 | The distinction between a move across equilibria and a change of decision has no diagram. | The 80/83 example takes two paragraphs. The body never reports the full sets, $\{0.80,0.8138,0.84\}$ and $\{0.7893,0.8205,0.83\}$. | Plot the induced share against the forecast, with the 45-degree line, for both regimes. |
| T-11 | minor | L281, p. 9; L716, p. 22 | Proposition 3 refers to "all six comparisons" without listing them and to an open set without a topology. | The primitives include two probability laws. Weak convergence with first moments appears only at L716. | Enumerate (i) to (vi) and name the topology in the statement or a footnote. |
| T-12 | minor | L174, p. 6; L220, p. 7 | Propositions 1 and 2 carry examples and commentary in the statement. | "For example, if $Z$ is uniform ..."; "None of these claims requires Proposition 1's restriction". | Move these sentences to the paragraph after each result. State the single-pair claim of Proposition 2 as a numbered part. |
| T-13 | minor | L377-381, p. 12 | Figure 3 hides the condition it could show. | Each panel has its own vertical scale, so the gap between $\max M_{\mathrm C}=0.631386$ and $\min M_{\mathrm O}=0.699856$ (Table 5), the condition in Proposition 4(c), cannot be seen. $n_j^{\mathrm{all}}$ and $B_j$ are unlabelled. | Plot both curves on a common $\mu$ axis, shade the band of complete deterrence, and label the endpoints. Keep the inset. |
| T-14 | minor | L53-57, p. 3 | Figure 1 repeats nine numbers with bars whose scales are not given, and omits the benchmark used in the text. | "Scales differ by column." The 14.03% fixed-risk share (L51, L61) is absent. The gain from 20.03% to 21.00% is hard to see. | Replace it with a decomposition of the share, 20.03 to 14.03 to 21.00, with the $-6.00$ and $+6.97$ points labelled. |
| T-15 | minor | L96-98, p. 4; L123-125, p. 4; L147 and L160, p. 5; L129, p. 5; L276, p. 9 | Assumptions are unnumbered and dispersed, and two terms are used without a definition. | $p$ is assumed continuous on "the feasible adoption intervals" (L147) before $I_j$ appears (L160). "Admissible" forecasts (L129, L276, L281) are never defined. | Number the assumptions. Introduce $I_j$ as the feasible interval before L147. Define an admissible forecast as an element of $E_j(\mu)$ or of the corresponding set under an imposed rule. |
| T-16 | minor | L82, p. 3; L268, p. 8; L283, p. 9; L397, p. 12; L876 and L900, p. 29 | The numerical economies have no names and their parameters are dispersed. | Table 1's $c=0.23$ appears only in the note to Table 5. The body cites "Beijing's threshold of 0.20" without giving $v,R,\phi$. "The earlier example" is the 80/83 economy, whose parameters are on p. 27. | Name the economies and give one parameter table. Add the parameters to the note of Table 1. |
| T-17 | minor | all displays | No displayed equation has a number, and cross-references are verbal. | 20 displays in the body and 45 in the appendix, with no tag. "The interval just tested" (L605), "The preceding argument" (L618), "Under A.5's inversion assumptions" inside A.5 (L849). | Number the displays that are cited again: the adoption equation, $a_j$, $T_j$, $S_j$, $R_A$, $M_j$. |
| T-18 | minor | L181, p. 6; L212, p. 7 | "Guarantee" is used as a technical term before it is defined. | L181: "can never guarantee it". The definition is at L212. | Define *guaranteed* and *possible* at the end of the model section, next to $E_{\mathrm C}\times E_{\mathrm O}$. |
| T-19 | minor | L73, p. 3 | The first row of Table 1 shows $-0.1200$ three times for unrelated reasons. | The first two entries equal $2(0.21-0.27)$. Beijing's equals $-K=-0.12$. | Change $R$ slightly, or explain the coincidence in the note. |
| T-20 | minor | L244-264, p. 8 | Table 2 mixes outcomes with release imposed and outcomes of the full game. | The note has to say "Rows one and four impose release regardless of payment." | Use two panels, *Given release* and *With Beijing's choice*, and add actual expansion (L266) to the second. |
| T-21 | minor | L92, pp. 3-4; L503-505, p. 16 | The eight common units of work play no role, and A.1 repeats the model almost verbatim. | Only $g=B_j-x$ enters any later expression. | Normalize to the unit only American AI covers, mention the common work in one clause, and cut the repetition in A.1. |
