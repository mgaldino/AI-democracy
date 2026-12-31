# Section read S03: "What do American sales reveal about political demands?" with A.2, A.3 and the Proposition 2 example in A.5

- **Source**: `ia_diffusion.Rmd`, SHA-256 `297e9d0adddaa3754c7c8868661ab595195317b9ec57aedc2fbf08e82a65c242` (checked before reading; matches).
- **Responsible for**: Rmd lines 164–234 (PDF pp. 6–8), 547–639 (pp. 17–20), 831–845 (p. 27). The rest of the paper was read to resolve cross-references.
- **Not opened**: anything else under `quality_reports/` (except this folder's `section_map.md` and `sha256.txt`), `model/`, `notes/`, `output/`.
- **How the proofs were followed**: algebra by hand. Arithmetic of the two numerical examples (A.2 funded gain, A.5 Proposition 2) recomputed with `bc`. The replication code was not run or read.
- **Locator format**: `L` = Rmd line, `p.` = PDF page.

Notation used below: `left_j = B_j − h/(1+r)` is the lower end of `I_j`; `f(q) = q/(2+r−q)`; "overlap" is `I_C ∩ I_O = [left_C, B_O]` when nonempty.

---

## 1. Thesis of the section

What a rise in American sales says about Washington's demands depends on how strong the observed or predicted gain is.

- **Gain in one pair of equilibria, with exceptions restricted.** If the probability of an exception rises at most proportionally with sales, a share that does not fall implies that demands are less frequent *at the open equilibrium share than at the closed equilibrium share* (Proposition 1.2, L177, p. 6). That fall can come entirely from movement along an unchanged rule (L181, p. 6; L226, p. 8).
- **Gain in every pair.** With no restriction on exceptions, guaranteed expansion implies that *at each closed equilibrium share, holding the share fixed*, some administrations drop a demand they would have made with closed weights (Proposition 2, L214–220, p. 7).

The stated obstacle is that release weakens the partner's reason to concede at any given customer base, so greater compliance cannot make American service safer; only fewer demands can (L222, p. 7).

---

## 2. Propositions and proofs

### 2.1 Proposition 1, part 1 (constant frequency and the prior rule)

**Statement** (L174–176, p. 6). Suppose `(1−p(n))/n` is nonincreasing on each `I_j`. For every exogenous constant probability `λ ∈ [0,1]` of requiring certification there is a unique initial share `N(B,λ)`. At fixed `λ`, `N(B_O,λ) < N(B_C,λ)` (strict). At fixed `B`, the share decreases weakly in `λ`. Under the prior rule, release strictly reduces the American share.

**Hypotheses used**
- Ratio restriction on each feasible interval (L174; L556, p. 18).
- `p` continuous (model assumption, L147, p. 5) and nonincreasing (automatic from `p(n)=Pr(Z>m_2 n)`; restated at L556).
- `0<h<B_O<B_C<1`, `r ≥ 0` finite (L96–98).
- `λ` independent of the forecast, buyer types and `Z` (L556). For the prior rule this is supplied by independence of the election shock from `Z` and types (L125, p. 4).
- *Not* used: uniformity of the election (said explicitly, L174); a density for `Z` (L554, p. 17, "does not require a density").

**Quantifiers.** All `λ` including 0 and 1; both regimes. The prior-rule claim holds for any closed equilibrium `n_C` taken as the reference; the open share it is compared with is unique.

**Proof steps** (A.2, L556–571, p. 18)

| # | Step | Follows? |
|---|---|---|
| 1 | Existence of a share for constant `λ` comes from A.1 (endpoint signs; "also applies to an imposed continuous demand probability", L537, p. 17). | Yes |
| 2 | Invert demand: `q=(2+r)(B−n)/(B+h−n)`, hence `P^req = (1−q)/n` as displayed (L560–563). | Yes |
| 3 | `P^act = (1−λp(1−a_B))/n` rewritten as a minimum of two terms, which carries the cap `a_B=1` (L564–567). | Yes |
| 4 | `P^req` strictly increases: numerator nonnegative on `I_B` and strictly increasing (`left_B>0` because `h<B`), denominator positive and strictly decreasing (L569). | Yes |
| 5 | Both terms of `P^act` are nonincreasing, using the ratio restriction for `λ(1−p)/n` and monotonicity of `p` and `B+h−n/2` for the last term (L569). | Yes. This is the only place the ratio restriction enters. |
| 6 | The difference strictly increases, so there is exactly one zero (L569). | Yes |
| 7 | `N` strictly increases in `B`: either `N(B_1)` lies below `left_{B_2}` (immediate), or it lies in both intervals, where `P^req` falls strictly and `P^act` rises weakly in `B` (L571). | Yes. The case split ensures the new numerator is nonnegative, which the strict fall needs. |
| 8 | `N` weakly decreases in `λ` because `P^act` does (L571). | Yes |
| 9 | Prior rule: `n_C = N(B_C, π_C(n_C))` and the open share is `N(B_O, π_C(n_C))`; apply step 7. | Yes. A.2 does not give this its own sentence. The ingredients are L573 ("Replacing the decision by its frequency at the root preserves the adoption equation") and A.4 L732–734 (p. 23). |

**Meaning of the restriction.** With a continuous density, it holds exactly when `f_Z(z) ≤ F_Z(z)/z` at every feasible `z=m_2 n` (L549–554, p. 17). The derivative was checked and is correct. A density strictly increasing over the whole range `[0,z]` violates it; a positive slope near `z` alone does not establish a violation (L554).

### 2.2 Proposition 1, part 2 (discretion)

**Statement** (L177, p. 6). Under discretion, for any pair of equilibrium shares, `n_O ≥ n_C` implies `π_O(n_O) < π_C(n_C)`.

**Hypotheses used.** Same as part 1, plus optimal demands by Washington (discretion), which give the frequencies.

**Quantifiers.** Every pair in `E_C × E_O`. The premise is weak (`≥`, so preserving the share is included, L179); the conclusion is strict. The two frequencies are evaluated at **two different shares**, each at its own policy's equilibrium.

**Proof steps** (L573–577, p. 18)

| # | Step | Follows? |
|---|---|---|
| 1 | At a discretionary root, replacing the rule by its frequency at that root leaves the adoption equation intact, so `n_j = N(B_j, π_j(n_j))`. | Yes |
| 2 | Contrapositive: if `π_O(n_O) ≥ π_C(n_C)` then `n_O = N(B_O,π_O) ≤ N(B_O,π_C) < N(B_C,π_C) = n_C`. | Yes (weak inequality from step 8 above, strict from step 7) |
| 3 | Insufficiency: at `μ=0.631` in Table 1 the frequency falls from 85.52% to zero but the share falls from 21.59% to 21% (L577; figures at L373, p. 11). | Yes. An approximate hand check of the 85.52% through the required-frequency formula agrees. |

**Role of the restriction.** Without it, more frequent exceptions alone can sustain a gain. The funded example (L583–585, pp. 18–19) has every administration demanding in both regimes (`T_j < 25`), a closed root below 0.20 and an open root above 0.22, with `R_A > 0.0308 > K/v = 0.02`. All bounds were recomputed and hold (closed residual at 0.20 is about −0.0347; open residual at 0.22 is at least about 0.0467).

### 2.3 Common rules (A.2 result used in the main text, not a numbered proposition)

**Statement** (L181, p. 6; L579–581, p. 18). For any **continuous** common rule `π(n)`, with **no ratio restriction**, release strictly lowers both the smallest and the largest equilibrium share. Hence such a rule can permit a gain in some pair but can never guarantee one.

**Proof steps**

| # | Step | Follows? |
|---|---|---|
| 1 | On the overlap `L_C − L_O = nd > 0`, so `a_O ≤ a_C`, `Q_O ≥ Q_C` and `S_O^π ≤ S_C^π − d`. | Yes |
| 2 | A closed extremum above `B_O` exceeds every open root; otherwise it lies in the overlap. | Yes |
| 3 | At the smallest closed root the open residual is negative while it is nonnegative at `left_O`, giving a smaller open root. | Yes |
| 4 | At and above the largest closed root the closed residual is nonpositive, so the open residual is strictly negative and there is no open root there. | Yes |
| 5 | No guarantee: `min E_O^π < min E_C^π ≤ max E_C^π`. | Yes (left implicit in the main text) |

The equilibrium sets compared here are those **under the common rule**. They coincide with the discretionary closed set when the rule is the closed schedule (defined at L274, p. 9).

### 2.4 Proposition 2, implication

**Statement** (L214–219, p. 7). `min E_O > max E_C ⟹ π_O(n) < π_C(n)` for every `n ∈ E_C`. In words: if expansion is guaranteed, then at every closed equilibrium share a positive fraction of administrations that would have demanded alignment with closed weights forgo the demand with open weights.

**Hypotheses used.** Fixed `μ` (L212); publication imposed in every pair (L212); model assumptions of A.1 (continuity of `p` and `G`, `0<h<B_O<B_C<1`). The ratio restriction is **not** used (L220).

**Quantifiers.** Premise: every pair in `E_C × E_O`. Conclusion: every closed equilibrium share. Both frequencies are evaluated at the **same** share `n`. The conclusion says nothing about shares outside `E_C`.

**Proof steps** (A.3, L603–609, p. 19)

| # | Step | Follows? |
|---|---|---|
| 1 | Guaranteed expansion is equivalent to `n_C^+ < B_O` and `S_O > 0` on `[left_O, n_C^+]`. | Yes, both directions |
| 2 | Every `n ∈ E_C` lies in that interval because `n ≥ left_C > left_O`. | Yes |
| 3 | There `0 < S_O(n) − S_C(n) = h[f(q_C(n)) − f(q_O(n))] − d`, using `S_C(n)=0`. | Yes |
| 4 | Since `f` increases strictly, `q_C(n) > q_O(n)`. | Yes |
| 5 | At the same share `Q_O(n) ≥ Q_C(n)`, so the lower risk must come from `π_O(n) < π_C(n)`. | Yes (`q_C>0` gives `Q_C>0`) |
| 6 | `q_C(n)>0` gives `p>0` and `a_C<1`, hence `0<a_O<a_C`, and the interval `T_C(n) < β ≤ T_O(n)` has positive probability. | Yes. `T_C<T_O` also needs `D>0`, which `p>0` implies. |

Step 6 supports the wording "administrations that would have demanded ... forgo": since `T_C(n)<T_O(n)`, everyone who demands with open weights at `n` also demands with closed weights at `n`, so the change is one-directional. "Fraction of administrations" means probability over electoral outcomes `β` (L155–156, L609).

### 2.5 Proposition 2, failed converse

**Statement** (L220, p. 7). "The converse fails." A lower frequency at every closed equilibrium share does not imply guaranteed expansion.

**Proof steps** (A.3, L620–622, p. 20)

| # | Step | Follows? |
|---|---|---|
| 1 | Take `m_2=1`, `Z=2` a.s., `c>L_C(B_C)`. Then `p=1`, `D=n`, `0<a_C<1`, and the forced closed share is unique and below `B_C`. | Yes |
| 2 | Choose `max{h, n_C^all} < B_O < B_C`. | Yes, always possible |
| 3 | With `β ~ U[0,H]` and `H` large, `π_C → 1` uniformly and all closed roots approach `n_C^all`, so they lie below `B_O`. | Yes (`T_C` is bounded because `a_C` is bounded away from zero) |
| 4 | On the overlap `0<T_C<T_O<H`, so the frequency falls strictly at every closed root. | Yes |
| 5 | Both frequencies approach one, so the limiting `S_O − S_C ≤ −d` and the open residual is negative at every closed root for large finite `H`. | Yes |
| 6 | Hence some open root lies below each closed root and expansion is not guaranteed. | Yes |

Intuition in the text: "Too few administrations may do so to offset the competitive loss" (L222, p. 7).

### 2.6 Proposition 2, single-pair claim

**Statement** (L220, p. 7). An expansion in a single pair can occur with no change in any administration's decision at either of the two customer bases.

**Companion result** (L228, p. 8; proof L611–618, p. 20). For a pair with `n_C<n_O`: if `n_C < min E_O`, some administrations switch at `n_C`; if `n_O > max E_C`, some switch at `n_O`. So a gain without a switch at either base requires `min E_O ≤ n_C < n_O ≤ max E_C`, that is, multiple equilibria under **both** policies. Both implications follow: each gives `S_O − S_C > 0` at the relevant base, which is all the argument of 2.4 needs. Neither uses Proposition 1 (L618).

**Worked example** (A.5, L831–845, p. 27). `r=0.10`, `m_2=1`, `Z~U[0,1]`, `β~U[0.51,0.61]`, `(B_C,B_O,h,c)=(0.84,0.83,0.80,0.3968)`.

| Share | Closed | Open | Checked |
|---|---|---|---|
| 0.80 | `a_C=0.50`, `T_C=0.48`, all demand, `q_C=0.10`; **equilibrium** | `T_O≈0.4878<0.51`, all demand; `S_O≈−0.0103`, **not** an equilibrium, so a smaller open root exists | Yes |
| 0.83 | `T_C≈0.6291>0.61`, none demand; not an equilibrium | `T_O≈0.6383>0.61`, none demand; **equilibrium** (`=B_O`) | Yes |
| 0.84 | `a_C≈0.41323`, `T_C≈0.6918>0.61`, none demand; **equilibrium** (`=B_C`) | outside `I_O` | Yes |

- Pair (0.80, 0.83) is a gain of three points; the largest shares (0.84, 0.83) give a loss of one point (L226, L841).
- The pair survives when the closed decision at every election and share is imposed under both policies; the frequency still falls from one to zero (L843).
- The strict local test fails at 0.80, and so does the necessary density inequality: `0.048` against `61/420≈0.14524` (L845; recomputed).
- `Z` is uniform here, so the example satisfies Proposition 1's restriction and is consistent with Proposition 1.2: the frequency falls *between the two equilibrium shares* while no decision changes *at either share*.

**Proof steps I could not follow: none.** Compressed steps are listed in part 7.

---

## 3. Claims table

| Claim | Locator | Evidence offered | Scope or hedge |
|---|---|---|---|
| Three rules are distinguished; under all three the partner chooses its concession and Washington decides on exceptions after failure | L166–170, p. 6 | Definitions | Only the demand decision is imposed (also L643, p. 21) |
| The restriction lets the probability of an exception rise at most proportionally with sales | L172, p. 6 | Density characterization, L549–554, p. 17 | Checked at feasible margins `m_2 n`; the density version needs a continuous density, the proof does not |
| A unimodal density rising strictly from zero to its mode fails the test below the mode | L172, p. 6 | L554, p. 17 | A positive slope near `z` alone does not establish failure |
| Proposition 1.1 | L176, p. 6 | Proof L556–571, p. 18 | Ratio restriction required |
| Proposition 1.2 | L177, p. 6 | Proof L573–577, p. 18 | Ratio restriction; any pair; two different shares |
| Even preserving the American share requires fewer demands | L179, p. 6 | Weak premise in Proposition 1.2 | "Under the restriction in Proposition 1" |
| When exceptions become sufficiently more likely, Beijing can finance a gain with every administration still demanding | L179, p. 6 | Example L583–585, pp. 18–19 | Outside the restriction; one pair; no guarantee |
| Release strictly lowers the smallest and largest shares under any continuous common rule | L181, p. 6 | L579–581, p. 18 | No ratio restriction; orders extrema, not every pair |
| A common rule can permit a gain but never guarantee it | L181, p. 6 | A.2 as above; A.5 example, p. 27 | Continuous common rules |
| `Δn = h[f_r(q_C) − f_r(q_O)] − d` | L183–186, p. 6 | L587–591, p. 19 | For any pair; `q_j` at each policy's own share |
| Expansion requires lower cutoff risk and raises supplier profit | L188, p. 6 | L591, p. 19 | Fixed prices and margins (L208, p. 7) |
| Suppliers can profit with fewer initial buyers if enough retain service | L188, p. 6 | Table 1, `μ=0.631` (L74, p. 3): share 21.59% to 21%, profit +0.0975 | Possibility |
| **Size bound 1**: no expansion unless `q_C > (2+r)d/(h+d)`, even if release eliminates all risk | L190, p. 6 | L591, p. 19 | Necessary, not sufficient |
| **Size bound 2**: a gain is impossible if `h ≤ (1+r)d` | L190, p. 6 | L591, p. 19 | Strict gain |
| **Size bound 3**: a higher cost of capital makes a given reduction in risk worth less at the first purchase | L190, p. 6 | L591, p. 19: `f_r(q_C) − f_r(q_O)` falls with `r` | Fixed `q_C>q_O`; "Equilibrium risks can change as well" |
| **Size bound 4**: a low initial share restricts the gain. If `q_C ≤ q̄` and `Δn ≥ z > 0`, then `n_C > (η−1)z + ηd` with `η=(2+r−q̄)/q̄`, and `d+z<1/η` | L190, p. 6 (announced); L593, p. 19 (derived) | Algebra from `h<B_O` and `h<1` | Conditional on an upper bound `q̄` for closed risk |
| **Influence** is expected additional alignment, `R_A = a_C(π_C−π_O) + π_O(a_C−a_O)` | L194–198, p. 7 | Identity; test in L624–629, p. 20 | First term at the original concession, second at the new frequency; each at its own policy's share; exposure can change both |
| `R_A ≥ δ` iff `A_C ≥ δ` and, if `a_O>0`, `π_O ≤ (A_C−δ)/a_O` | L629, p. 20 | Rearrangement | `δ ∈ [0,1]` |
| Influence can rise after release | L198, p. 7 | "An induced demand", L919, p. 30 | Conditional on release; Beijing retains in that example |
| Beijing pays `τ=R` exactly when `vR_A > K=(1+φ)R` | L200, p. 7 | L629, p. 20 | Tie goes to retention; other hosting profits omitted (relaxed at L270, L635–639) |
| Payment implies `v>0` and `R_A>K/v`, but American sales can rise or fall | L200, p. 7 | Follows from the payment rule | "in a given market payment can reveal which way they move" (example at L268, p. 8) |
| Washington prefers release exactly when `(m_1+m_2)Δn > V_C − V_O` | L202–206, p. 7 | L633, p. 20 | Before the election; Washington has no veto |
| **Margins**: a US price cut after release narrows `d`; at a given share lower `m_2` weakly raises `p` and lowers `D`, and higher `B_O` raises the loss from suspension; both can lower the demand threshold | L208, p. 7 | L595, p. 19 | "At a given share"; "can" |
| Even with more customers, suppliers may earn less once margins change | L208, p. 7 | L597, p. 19: large `m_{1,C}` relative to `m_{1,O}` | Given margins, "without an optimal pricing assumption" |
| Proposition 2, implication | L214–219, p. 7 | L605–609, p. 19 | Release imposed; every closed equilibrium share; no ratio restriction |
| Proposition 2, converse fails | L220, p. 7 | L620–622, p. 20 | Existence of a counterexample |
| Proposition 2, single-pair gain without any switch | L220, p. 7 | L831–845, p. 27 | One pair; requires multiplicity under both policies (L228, p. 8) |
| A switch at the original base if `n_C<min E_O`; at the new base if `n_O>max E_C` | L228, p. 8 | L611–618, p. 20 | For a pair with `n_C<n_O` |
| **How to check a guarantee**: `n_C^+ < B_O` and `S_O(n)>0` for every `n ∈ [B_O−h/(1+r), n_C^+]` | L230–234, p. 8 | L603, p. 19 | Exact ("exactly when"), given release. A single zero, even a tangency, defeats it |
| Minimum gain `z>0`: `n_C^+ + z ≤ B_O` and strict positivity on `[B_O−h/(1+r), n_C^+ + z)` | L234, p. 8 (announced); L603, p. 19 | Same argument | Weak target; a root at `n_C^+ + z` is allowed |
| Possible expansion iff `n_O^+ > n_C^-` | L601, p. 19; Table 2, p. 8 | Attained extrema | Release imposed |

---

## 4. Distinctions a careless reader would blur

1. **Frequency at two equilibrium shares versus at the same share.** Proposition 1.2 compares `π_O(n_O)` with `π_C(n_C)`. Proposition 2 compares `π_O(n)` with `π_C(n)` at one `n ∈ E_C`. The paper states the contrast at L395 (p. 12). In the 80%/83% example the first comparison falls from one to zero and the second shows no change at 0.80 or at 0.83.
2. **Guaranteed versus possible.** Guaranteed means every pair in `E_C × E_O`; possible means at least one (L212, p. 7). Proposition 1.2 is a statement about each pair that shows a gain. Proposition 2's implication needs a gain in all pairs.
3. **Imposed release versus realized release.** Section S03 imposes publication in every pair (L212). If payment is observed, the relevant pairs are only those with `vR_A>K` (L212; L633, p. 20). "Actual" expansion needs both the gain and the payment (L266; L633).
4. **Prior rule, common rule, discretion** (L166–170, p. 6).
   - Prior rule: decisions for each electoral outcome frozen at a specified closed equilibrium; frequency constant at `π_C(n_C)`, whatever the open forecast.
   - Common rule: same mapping from election and share to decision under both policies; its frequency can move with the share. The closed schedule (L274, p. 9) is one such rule.
   - Discretion: optimal for each policy, election and share, so the mappings can differ at the same share.
   - After release the prior rule acts as a constant-frequency rule (L734, p. 23), so the A.2 result on extrema applies to it as well.
5. **Two separate routes to a single-pair gain without a new decision at a given share.**
   - More frequent exceptions at constant demands. This needs a violation of the ratio restriction (L583–585).
   - A change of equilibrium along an unchanged rule, with demands falling as the share rises. This is compatible with the restriction (L831–845, where `Z` is uniform).
6. **What each result needs.** The ratio restriction is needed for Proposition 1. It is not needed for the ordering of extrema under a common rule, nor for Proposition 2 (L181, L220).
7. **Conditional versus unconditional risk.** `Q_j` is cutoff risk if certification is required; `q_j=π_jQ_j` is unconditional (L156, p. 5). At a common share release weakly raises `Q`. The bounds in part 3 concern `q`.
8. **Share, profit and Washington's payoff.** Expansion implies higher supplier profit at fixed margins; the reverse implication fails (Table 1, `μ=0.631`). Washington's preference also depends on `V_C − V_O` (L206).

---

## 5. What the section explicitly does not claim

- That fewer demands suffice for a gain. "Insufficiency follows at `μ=0.631`" (L577, p. 18; also L373, p. 11).
- That a gain in one pair reveals a change of decision at a fixed share (L210, p. 7; L220, p. 7).
- That the common-rule result orders every pair of shares; it "orders corresponding extrema without ordering every pair" (L581, p. 18).
- That discretionary roots are ordered within a regime (L577, p. 18).
- That multiplicity ensures a gain or selects a pair (L228, p. 8), or that release coordinates buyers on the 80%/83% pair (L843, p. 27).
- That the imposed closed rule is optimal elsewhere after release (L226, p. 8; L843, p. 27).
- That a positive slope of the density near `z` violates the restriction (L554, p. 17).
- That a higher cost of capital lowers the equilibrium gain once risks adjust (L591, p. 19).
- That the comparisons survive changes in US prices and margins (L208, p. 7), or that the margin example reflects optimal pricing (L597, p. 19).
- That Beijing pays in the pairs considered: release is imposed (L212, p. 7).
- That Washington can block release (L202, p. 7).
- That the set of pairs in which Beijing pays is compact (L633, p. 20), or that every intermediate difference between extrema is attained (L601, p. 19).
- That market shares alone determine changes in other Chinese providers' profits (L639, p. 20).
- Any probability over equilibria (L129; L545).

---

## 6. Genuine textual ambiguities

None found. Four candidates were checked and are settled elsewhere in the paper:

- **"the closed rule"** (L226, p. 8) is not one of the three labels at L166–170. L843 (p. 27) defines it as the closed decision at every election and share, and L283 (p. 9) calls it the "closed schedule" when referring back to this example. It is therefore a common rule, not the prior rule.
- **"Expansion ... raises American supplier profit"** (L188) against **"Even with more customers, suppliers may earn less"** (L208). The first holds at fixed margins, the second after margins change; L208 opens by saying so.
- **"the further restriction imposed by a low initial share"** (L190) is not stated in the main text. L593 (p. 19) gives it, conditional on an upper bound for closed risk.
- **"fraction of administrations"** (L214) means probability over electoral outcomes (L155–156, L609).

---

## 7. Questions for the synthesizer

1. Should the contract carry Propositions 1.2 and 2 as two separate entries, with the evaluation point written into each ("at the two equilibrium shares" and "at the same closed equilibrium share")? Dropping it would make the 80%/83% example look like a contradiction of Proposition 1.
2. Should the contract record that the single-pair example (uniform `Z`) and the failed-converse example (`Z=2` a.s.) both satisfy Proposition 1's restriction? The paper says only that none of Proposition 2's claims requires it. That the two counterexamples also live inside the restriction is my reading of the parameters.
3. These steps are compressed in the text. Each follows, and a reviewer may stop at them:
   - The prior-rule sentence in Proposition 1.1 has no separate line in A.2 (see 2.1, step 9).
   - L593 uses `η ≥ 1` in its last inequality without saying so; it holds because `η=(2+r)/q̄ − 1 ≥ 1+r`.
   - L609 uses `D(n)>0` for `T_C<T_O`; it follows from `p(n)>0`.
   - "Never guarantee" at L181 follows from the ordering of the smallest shares; A.2 does not write out that last step.
4. The 85.52% used for insufficiency (L577 through L373) belongs to S05. I checked it only approximately by hand. Can the S05 reader confirm it?
