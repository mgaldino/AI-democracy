# Section read S04: "When does Beijing pay for release?" and Appendix A.4

- **Source**: `ia_diffusion.Rmd`, SHA-256 `297e9d0adddaa3754c7c8868661ab595195317b9ec57aedc2fbf08e82a65c242` (checked, matches). Rendered PDF: `ia_diffusion.pdf`, same folder.
- **Responsible for**: Rmd 236-336 (PDF pp. 8-10) and A.4, Rmd 641-770 (PDF pp. 21-25). The rest of the paper was read to resolve cross-references.
- **Not opened**: anything else under `quality_reports/`, `model/`, `notes/`, `output/`.
- **Nature of this file**: a record of what the paper says. It gives no quality judgment.
- **How the arithmetic was checked**: each inequality was followed by substitution at the stated parameters. Root locations were also recomputed numerically (grid of 40,000 intervals plus bisection, throwaway script outside the project). The numerical pass confirms values. The uniqueness claims rest on the paper's analytical arguments, which were followed separately. Numbers marked **[reader]** are this reader's computations and do not appear in the paper.
- **Locator format**: L = Rmd line, p. = PDF page.

---

## 1. Thesis of the section

Beijing pays for publication exactly when the value of the expected American concession it averts exceeds the publication cost, `vR_A > K` with `K=(1+φ)R` (L200, p. 7, used throughout L238-279). Whether that holds can depend on two things.

1. **Which equilibrium forecasts are paired.** Hence the guaranteed/possible tests of Table 2 (L240-268, p. 8).
2. **Whether Washington can reconsider its demand at a given level of sales.** Proposition 3 (L281, p. 9) states that, for every finite buyer discount rate, there is a nonempty relatively open set of the other primitives on which Beijing retains both if each administration's demand is frozen at the closed equilibrium (prior rule) and if demands respond to sales exactly as with closed weights (closed schedule), yet pays under discretion. In those markets the American share rises, expected alignment falls and Washington is better off ex ante.

Corollary 1 (L299-303, p. 10) extends the comparison to one worldwide payment. The same release can raise the American share in one country and lower it in another when only `μ_i` differs, and worldwide guarantees are tested on weighted sums of national extrema.

---

## 2. Proposition 3 and Corollary 1

### 2.1 Proposition 3: exact statement (L281, p. 9)

> **Proposition 3 (American discretion and Chinese financing).** For each finite buyer discount rate, there is a nonempty relatively open set of the remaining primitives on which Beijing strictly prefers retention under both the prior rule and the closed schedule. Under discretion Beijing strictly prefers release. Release then raises the initial American share, reduces expected additional alignment and leaves Washington strictly better off before the election. All six comparisons hold for every admissible combination of continuations with the same closed equilibrium across rules.

**Hypotheses used**

- The model's standing assumptions: `0<h<B_O<B_C<1`, `r≥0` finite, `c>0`, `m_1,m_2>0`, `R>0`, `φ≥0`, continuous `G` with mean-zero `ε`, `β=μ+ε≥0`, `Z≥0`, independence of shocks, `p` continuous on the feasible adoption intervals (L94-98, L123-129, L147, pp. 4-5; restated A.1, L503-537, pp. 16-17).
- Proposition 1's ratio restriction is not a hypothesis of the statement. The construction satisfies it, since `(1-p)/n=0` (L669, p. 21), and uses it for uniqueness of the mandatory shares and of the closed-schedule share (L669, L686).
- `v>0` is implied by payment (L200, p. 7). The construction has `v=0.30`.

**Quantifiers**

| Element | What the text says | Locator |
|---|---|---|
| Discount rate | "For each finite buyer discount rate": the set may differ by rate. "These markets vary with the rate, as the bound in A.2 requires." | L281, p. 9; L724, p. 23 |
| Primitives | Existence of a nonempty relatively open set. No claim of genericity, size or prevalence | L281; L716-720, pp. 22-23; L876, p. 29 |
| "Relatively open" | Ordinary topology for scalars. Within the admissible laws, weak convergence of both shocks plus convergence of the first absolute moment of the electoral shock | L716, p. 22 |
| Continuations | "every admissible combination", that is every quadruple `(n_C, n_O^P, n_O^S, n_O^D)`. Given `n_C` the three open shares can be chosen independently | L281; L651, p. 21 |
| Tie-breaking | All comparisons in the Proposition are strict. The display at L278 is weak on the left because Beijing retains in a tie | L276-279, p. 9; L129, p. 5 |

**Held fixed across the three rules**: the closed equilibrium `n_C` (L276, L281, L651), and hence `A_C`; the post-release technology and terms; the publication cost `K`. In the margin exercise the same revised terms also apply under all three rules (L749, p. 24). Only the decision to demand alignment differs (L643, p. 21).

**The six comparisons, one by one**

| # | Comparison | Margin in the proof (L712) | Value at the construction |
|---|---|---|---|
| 1 | Beijing strictly prefers retention under the prior rule | `K-b^P>0` | `R_A ≤ 2/3-α_O < 0.09 < 0.40`. [reader] `α_O≈0.6008`, reduction ≈0.0659 |
| 2 | Beijing strictly prefers retention under the closed schedule | `K-b^S>0` | reduction `< 2/3-0.48 < 0.40`. [reader] ≈0.1195 |
| 3 | Beijing strictly prefers release under discretion | `b^D-K>0` | `2/3 > 0.40`. [reader] net gain 0.08 |
| 4 | Release raises the initial American share | `n_O^D-n_C>0` | 0.50 to 0.52 |
| 5 | Release reduces expected additional alignment | implied by comparison 3 since `K,v>0` (L714) | 2/3 to 0 |
| 6 | Washington strictly better off before the election | `U_O(n_O^D)-U_C(n_C)>0` | `2/75` |

The proof lists five margins and derives the sixth comparison (alignment) from the third, so "five margins" (L710) and "six comparisons" (L281, L720) agree.

### 2.2 Proof of Proposition 3, step by step

`f_r(q)=q/(2+r-q)`. At `r=0.10`: `h/(1+r)=0.2409`, `I_C=[0.3091,0.55]`, `I_O=[0.2791,0.52]`.

**Step 1. Construction at r=0.10** (L661-676, p. 21)

Parameters: `Z=2` a.s., `m_1=m_2=1`, `(h,B_C,B_O,c)=(0.265,0.55,0.52,0.42375)`, `μ=0.27`, `ε~U[-0.01,0.01]`, `(v,R,φ)=(0.30,0.10,0.20)`.

| Claim | Redone | Follows? |
|---|---|---|
| `K/v=0.40` | `1.2(0.10)/0.30=0.40` | Yes |
| `p=1`, `D=n`, `(1-p)/n=0` | `m_2n≤0.55<2` | Yes |
| `L_C(B_C)=0.297<c` | `0.55(0.815)-0.15125=0.297` | Yes |
| `T_j=c/(B_j+h-n/2)-n` | from `T=(1-a)D/a` with `a=L/c` | Yes |
| `B_j+h-n/2≥0.525`; `c<2(0.525)²` | minimum at `n=B_O` in O; `2(0.525)²=0.55125` | Yes, so `T_j'<0` |
| `L_C(1/2)=0.2825`, `a=2/3` | `0.4075-0.125`; `0.2825/0.42375=0.6667` | Yes |
| Risk 1/3 reproduces 0.50 | `f_r(1/3)=0.18868`; `0.265(0.18868)=0.05` | Yes |
| `T_C(1/2)=1/4` | `0.42375/0.565-0.5=0.25` | Yes |

**Step 2. Discretion** (L678-682, p. 21)

- In C, below `1/2` the mandatory residual is strictly positive (unique zero and endpoint signs, A.1 L537), and discretion can only lower risk at a given share, so no root lies below. At and above `1/2`, `T_C≤0.25<0.26=min β`, so all demand and `1/2` is the only root. Follows.
- In O, `T_O(B_O)=0.42375/0.525-0.52=0.28714>0.28=max β`. `T_O` is decreasing, so this is its minimum and nobody demands at any open share. The unique open share is `B_O=0.52`. Follows.

**Step 3. Prior rule** (L684, p. 22)

- All demand at `n_C=1/2`, so the constant frequency is one and `n_O^P=n_O^all`. Follows.
- `a_O(0.44)=0.44(0.565)/0.42375=0.58667>0.58`, so risk is below 0.42; `f_r(0.42)=0.25`; `0.08-0.06625=0.01375>0`. Hence `n_O^all>0.44`. Since `a_O` rises with `n`, `α_O>0.5867` and `2/3-α_O<0.08<0.09`. Follows. [reader] `n_O^all≈0.45780`.
- General remark that the cost interval has width `v·min{α_C,α_O}`: strict reversal requires `max{0,v(α_C-α_O)}<K<vα_C`. The width is `vα_O` if `α_O≤α_C` and `vα_C` otherwise. Follows. This remark covers the prior rule only, as the text says.

**Step 4. Closed schedule** (L686-703, p. 22)

- Uniqueness: `T_C` falls, so `π` is nondecreasing. `N(B_O,λ)` is weakly decreasing in `λ` (Prop. 1), so the right side of `n=N(B_O,π(n))` is nonincreasing and there is one solution. Follows.
- `π(n)=(0.28-T_C(n))/0.02` gives the displayed formula. Follows.

| At | `π` | `a_O` | Implied risk (bound) | Required risk | Residual |
|---|---|---|---|---|---|
| 0.466 | 0.89536 (in 0.89-0.90) | 0.60704 (>0.607) | `<0.90(0.393)=0.3537` | `2.1(0.054)/0.319=0.35549` | positive |
| 0.467 | 0.91406 (in 0.91-0.92) | 0.60779 (<0.61) | `>0.91(0.39)=0.3549` | `2.1(0.053)/0.318=0.3500` | negative |

- So `0.466<n_O^S<0.467`, and `0.89(0.60)=0.534 < πa_O < 0.92(0.61)=0.5612`, which gives the stated `>0.48`. Reduction `<2/3-0.48=0.1867<0.40`. Follows. [reader] `n_O^S≈0.46630`, `A^S≈0.54713`.

**Step 5. American preferences** (L705-708, p. 22)

- Under complete deterrence `V_O=0` and `V_C=α_C[μ-T_C(n_C^all)]`, because the demand is certain and the expectation is linear in `β`. Follows from L204 and L541.
- `2(0.02)-(2/3)(0.02)=0.026667=2/75`. Follows. The main-text condition at L289 is the same comparison with `n_O=B_O`: `0.04>0.01333`.

**Step 6. Open set of primitives** (L710-720, pp. 22-23)

Logic as written: (i) the five margins are strictly positive at every constructed quadruple; (ii) if violations occurred arbitrarily close by, take a sequence of violating economies with the same nonpositive margin and converging quadruples; (iii) no relevant `m_2n` is an atom of `Z`, so `p` converges at moving cutoffs; `D` converges by boundedness and the Lipschitz property; `p>0` and `0<a_j<1` give convergence of thresholds; continuity of the limiting `G` gives convergence of demand probabilities; (iv) each perturbed economy uses its own closed schedule, whose argument `max{n_O^S,B_C-h/(1+r)}` converges; (v) all four residuals converge, so the limiting quadruple is admissible at the construction; (vi) option values converge by truncation and uniform integrability of `β`; (vii) the same margin would be nonpositive at a limiting quadruple, a contradiction.

Each link was followed and holds. The atom of `Z` is at 2 and relevant margins are at most 0.55. Uniqueness and complete deterrence need not persist (L720), because the argument covers all quadruples of the perturbed economies. The remark that the extension of the schedule below the closed interval is immaterial also follows: the mandatory open root exceeds 0.44, while `B_C-h/(1+r)≈0.309`.

**Side remark: why the two restrictions differ** (L722, p. 23). `R=0.0225` gives `K/v=1.2(0.0225)/0.30=0.09`. Under the prior rule the reduction is below 0.09, so Beijing retains. Under the closed schedule it exceeds `2/3-0.5612=0.1055>0.09`, so Beijing pays. Follows.

**Step 7. Any finite discount rate** (L724, p. 23)

`B_C,h,c,Z` and margins are kept. `t=B_C-n_C^all`, `B_O=B_C-0.6t`, `β~U[T_C(n_C^all)+0.2t, T_C(n_C^all)+0.6t]`.

| Claim | Redone | Follows? |
|---|---|---|
| `t>0` | risk at `B_C` is positive since `a_C(B_C)=0.7009<1` | Yes |
| `t<0.06` if 0.49 is feasible | `a_C(0.49)=0.6591`; at `r=0` residual `0.06-0.265(0.2055)=0.00555>0`; `f_r` falls in `r` | Yes |
| `t<0.06` otherwise | lowest feasible share exceeds 0.49 (occurs for `r>3.417` [reader]) | Yes |
| `B_O>0.514` | `0.55-0.036` | Yes. Also gives `h<B_O<B_C` |
| Thresholds fall | `2(0.257+0.265)²=0.54497>c` | Yes |
| `T_O(B_O)-T_C(n_C^all)` formula | denominators `B_O/2+h=0.54-0.3t`, `B_C+h-n_C/2=0.54+0.5t`; numerator `0.8tc`; share term `-0.4t` | Yes |
| `>0.6t` | `0.8(0.42375)/(0.54·0.57)-0.4=0.70136` | Yes |
| Washington gains `(0.8-0.4α_C)t` | `2(0.4t)-α_C(0.4t)` since `μ-T_C=0.4t` | Yes |
| Positive alignment under both imposed rules | prior rule: frequency one and `a_O>0`. Schedule: zero alignment requires zero demand, hence share `B_O>n_C^all`, where all demand, a contradiction | Yes |
| `K/v` can be chosen | largest reduction is `α_C-min A^σ<α_C` by compactness | Yes |

At `r=0.10` the family returns the construction: `t=0.05`, `B_O=0.52`, `β∈[0.26,0.28]`. [reader] Recomputed at rates 0, 0.1, 0.5, 1, 3, 3.4, 3.5, 10 and 100: unique roots as claimed and Washington's gain equal to the formula in each case.

**Steps that do not follow for this reader**: none found.

### 2.3 Corollary 1: exact statement (L299-303, p. 10)

> **Corollary 1 (One release, opposite national effects).** A single release can increase the initial American share in one country and reduce it in another even if only μ_i differs. Let ω_i be the fraction of buyers in country i, here 1/J. Given release, worldwide expansion is guaranteed if and only if Σ_i ω_i n⁻_{O,i} > Σ_i ω_i n⁺_{C,i}. It is possible if and only if Σ_i ω_i n⁺_{O,i} > Σ_i ω_i n⁻_{C,i}. Guaranteed expansion in the full game additionally requires v Σ_i R⁻_{A,i} > K. Here R⁻_{A,i} is the smallest reduction in expected alignment in country i. Together the two guarantees suffice.

**Hypotheses** (L297, p. 10): one payment buys worldwide publication; `J` countries, each with unit mass; only `μ_i` varies; common election `β_i=μ_i+ε`; separate terms for each partner; simultaneous decisions at a given stage; independent certification and exception shocks; additive payoffs; no common constraint on exceptions.

**Quantifiers**: the first sentence is an existence claim ("can"). The guarantee ranges over every combination of national equilibrium shares and "possible" means at least one combination. The first two tests are conditional on release. The full-game guarantee adds Beijing's payment.

**Proof steps** (L726-745, pp. 23-24)

| Step | Content | Follows? |
|---|---|---|
| Separability | additive payoffs and no cross-country constraint make optimization separate for every common election draw; each partner faces only local decisions; forecasts are combinable (L726) | Yes |
| Guarantee and possibility | over a product of compact sets the extrema of the weighted sum are the sums of national extrema, simultaneously attainable (L726-730) | Yes |
| Full game | payment in every combination iff `vΣR⁻_A>K`; `K` counted once (L730) | Yes |
| Reversal tests | sum `b_i^σ` by rule with the same closed vector, then take the larger imposed sum (L730) | Yes |
| With Prop. 1 | prior shares are strictly lower in every market, so a worldwide gain needs a national sign reversal and a strict fall in demand frequency there (L732) | Yes |
| Guaranteed worldwide gain needs a guaranteed national gain | a positive weighted sum has a positive term (L305, L732); Prop. 2 then applies in that country | Yes |
| Without the ratio restriction, unique prior root | `n_{C,i}` solves the constant-frequency problem at `λ_i`; A.2 puts the smallest open root strictly below it; in a gaining country `n_{O,i}` lies above the unique prior root, so the prior residual is negative there while the discretionary residual is zero, hence `π_{O,i}(n_{O,i})<λ_i` (L734) | Yes |
| Multiple prior roots | A.2's funded example repeated across countries gives a worldwide gain with no drop in frequency (L734) | Yes, given A.2 L583-585 |
| Opposite effects | second country `μ_2=0.02`, so `β_2≤0.03`; `T_C(B_C)=0.42375/0.54-0.55=0.23472>0.03`, `T_O(B_O)>0.28`; ordinary service; shares 0.55 to 0.52 and 0.50 to 0.52 (L745) | Yes |
| Opposite effects at any rate | shock at most `0.2t<0.012`, so `β_2<0.032`; share changes `0.4t` and `-0.6t` (L745) | Yes |

The second country contributes zero alignment under either policy, so Beijing's comparison is the same as in the one-country construction and it still pays under discretion (L745).

---

## 3. Claims table

| Claim | Locator | Evidence offered | Scope or hedge |
|---|---|---|---|
| With the open forecast at 83%, Beijing pays iff `0.5v>K` starting from 80% and retains starting from 84% | L238, p. 8 | A.5 example (L831-843, p. 27). Rechecked: `a_C(0.80)=0.1984/0.3968=0.50`, all demand; at 0.84 nobody demands | One example with multiple equilibria |
| `R_A⁻=A_C⁻-A_O⁺`, `R_A⁺=A_C⁺-A_O⁻` | L240-243, p. 8 | A.1 attainability; A.3 L631, p. 20 | Fixed `μ`. Extrema over equilibrium sets need not occur at the smallest or largest share (L543) |
| **Table 2, row 1**, more US buyers given release: guaranteed `n_O⁻>n_C⁺`; possible `n_O⁺>n_C⁻` | L254, p. 8 | A.3 L601, p. 19 | Imposes release regardless of payment (L262) |
| **Table 2, row 2**, Beijing pays: guaranteed `vR_A⁻>K`; possible `vR_A⁺>K` | L255, p. 8 | A.3 L631, p. 20 | Retains in a tie |
| **Table 2, row 3**, realized influence loss of at least `δ>0`: guaranteed `R_A⁻≥δ, vR_A⁻>K`; possible `R_A⁺≥δ, vR_A⁺>K` | L256, p. 8 | A.3 L631, p. 20 | Realized loss is zero if Beijing retains (L244) |
| **Table 2, row 4**, Washington prefers release: guaranteed `U_O⁻>U_C⁺`; possible `U_O⁺>U_C⁻` | L257, p. 8 | A.3 L633, p. 20 | Imposes release regardless of payment |
| After observing payment, infer expansion iff the set of pairs with `vR_A>K` is nonempty and `n_O>n_C` in every such pair | L262, p. 8 | A.3 L633, p. 20 | The paying set need not be compact |
| Actual expansion guaranteed iff the first two outcomes hold in every pair, possible iff one pair satisfies both | L266, p. 8 | A.3 L633, p. 20 | Same pair required for possibility |
| Beijing's choice depends on expectations exactly when `vR_A⁻≤K<vR_A⁺` | L266, p. 8 | A.3 L631, p. 20 | Includes `v=0` |
| At `μ=0.708`: Washington opposes release at all three open shares; alignment falls by 0.0955 (11.33%), 0.1008 (14.36%), 0.2367 (21%); only the last exceeds 0.20; payment reveals expansion from 20.03% to 21% | L268, p. 8 | A.7 L904, p. 29 (net gains -0.06271, -0.05953, 0.02202). Reproduced. [reader] Washington's changes ≈ -0.196, -0.138, -0.011 | Table 1's economy only. Expansion is inferred after payment and is not guaranteed |
| **Chinese hosting profits**: under each rule Beijing pays iff `vR_A+ΔH>(1+φ)R(n_C)` | L270, p. 8 | A.3 L635-639, p. 20 | "As a sensitivity check". Buyers' terms fixed. `ΔH` is not signed or estimated. Baseline omits these profits (L127) |
| Hosting losses "could rule out payment precisely where American sales rise" | L270, p. 8 | A.3 L639: a negative `ΔH` can reverse a positive baseline gain | "Could" |
| Figure 1 case: prior rule leaves 0.1412 instead of 0.2367, net gain -0.0627; discretion gives 0.0220 | L272, p. 9; Figure 1, p. 3 | A.7 L911, p. 29. Reproduced | Prior rule versus discretion only. "It does not test retention under the entire closed schedule" (L921, p. 30) |
| Beijing declines under both imposed rules and pays under discretion exactly when `v·max{A_C-A^P,A_C-A^S}≤K<v(A_C-A^D)` | L276-279, p. 9 | Payment rule applied three times; A.4 L653-657, p. 21 | For one fixed closed equilibrium and given forecasts. A.4 gives the guaranteed and possible versions |
| Proposition 3 | L281, p. 9 | A.4 L659-724, pp. 21-23 | Existence of a relatively open set, for each finite rate |
| In the constructed market the closed-schedule demand frequency can rise with sales but never falls | L283, p. 9 | `T_C` strictly decreasing, L674 and L686, pp. 21-22 | Constructed market. The 80%/83% example runs the other way (L283) |
| Partner concedes 2/3 closed; closed schedule keeps alignment above 0.48 at every open equilibrium; Beijing needs 0.40; discretion drops the demand at the original 50% share; share rises to 52% | L285, p. 9 | L676-703, pp. 21-22. Reproduced. [reader] `T_O(0.50)=0.29206>0.28` | Constructed market at `r=0.10` |
| Under complete deterrence Washington prefers release exactly when `(m_1+m_2)(B_O-n_C)>a_C(n_C)[μ-T_C(n_C)]` | L287-291, p. 9 | L705-708, p. 22; A.5 L792-796 | Only pairs with demand probability one closed and zero open |
| **Beijing's margin bound**: strict reversal survives exactly while alignment is above `4/15` under both imposed rules and below `4/15` under discretion, at every equilibrium | L293, p. 9 | L753-757, L766, pp. 24-25. `2/3-2/5=4/15` | This example, closed terms fixed. The bound is in alignment units, with roots recomputed at the new prices (L751) |
| **Washington's margin bound**: if only first-period unit costs rise, it still favors release for an increase below `2/39` per customer | L293, p. 9 | L759-766, p. 24. `(2/75)/0.52=0.051282=2/39` | Only the first margin after release changes; roots and option values stay fixed |
| Equal price cut `0≤κ<0.03`: all administrations forgo demands at every open forecast exactly when `(1-κ)[0.42375/(0.525+κ/2)-0.52-κ]≥0.28` | L766-770, pp. 24-25 | Derivative sign and substitution `n=B`. Reproduced | Tests complete deterrence only. Financing allows some demands (L770). [reader] Solves to `κ≤0.00349`; the paper states no number |
| Corollary 1 | L299-303, p. 10 | L726-745, pp. 23-24 | Additivity, separable decisions, no common constraint |
| Any combination of national equilibrium shares is feasible despite the common election; a guaranteed worldwide gain requires a guaranteed national gain, where some administrations drop demands at each original share | L305, p. 10 | L726, L732, p. 23; Prop. 2 | "whatever the shape of the exception cost density" |
| For a single worldwide gain, uniqueness under the prior rule in each country implies a national reversal and a fall in demand frequency at the two equilibrium shares | L307, p. 10 | L734, p. 23 | Without uniqueness "a single gain can reflect exceptions alone" |
| Beijing sums concessions averted and counts the cost once; no country must justify it alone | L309, p. 10 | L736-743, p. 24 | Additive payoffs |
| **Table 3**, market A (`μ_A=0.35`): 29.00 / 25.00 / 25.00 | L322, p. 10 | A.7 L917, p. 30. Reproduced | Columns: closed, prior rule, discretion. Both open columns assume publication |
| **Table 3**, market B (`μ_B=0.61`): 19.04 / 12.03 / 25.00 | L323, p. 10 | A.7 L917. Reproduced (0.190431, 0.120276, 0.25) | Technology `(0.29,0.25,0.24,0.28)` (L900, p. 29) |
| **Table 3**, world: 24.02 / 18.51 / 25.00 | L325, p. 10 | Equal-weight means. Reproduced | With the prior rule announced before the offer, Beijing retains and the world share stays at 24.02% (L330) |
| +5.96 points in B, -4 in A; release worthwhile for Beijing; Washington gains overall | L334, p. 10 | A.7 L917: Beijing 0.02363 (discretion), -0.07383 (prior rule); Washington `-0.08+0.10416=0.02416`. Reproduced | Two-market illustration |
| Cutoff loss in B rises from 0.08280 to 0.09125 while influence falls | L336, p. 10 | `L_C(0.190431)=0.08280`, `L_O(0.25)=0.09125`. Reproduced | Exposure at each policy's own equilibrium share |

---

## 4. The three rules and what each leaves free

| Rule | Definition in the text | Demand decision | Demand frequency |
|---|---|---|---|
| **Prior rule** | "imposes the decision Washington would make for each electoral outcome at a specified closed equilibrium `n_C`" (L168, p. 6); repeated at L274 and formalized at L643 | Fixed for each `β` at its value in `(C,n_C)`, whatever share buyers forecast | Constant at `π_C(n_C)` |
| **Closed schedule** | "a common rule that preserves the entire *closed schedule*. At each share, each administration makes the decision it would make there with closed weights. Below the lowest feasible closed share, use the decision at that lower bound" (L274, p. 9) | Fixed as a function of `β` and `n` | `π(n)=π_C(max{n,B_C-h/(1+r)})` on `I_O` (L643, p. 21) |
| **Discretion** | "Washington decides optimally for each policy, election and share" (L170, p. 6); "lets Washington reconsider at a given share as well" (L274) | Free | `π_O(n)` |

- **Relation to Section 3**: the closed schedule is one particular *common rule* in the sense of L169 (p. 6).
- **Free under all three rules**: the partner's choice of effort and Washington's decision on an exception after failure, both optimal under open weights (L166, p. 6; L643, p. 21). Buyers choose optimally with correct forecasts, and Beijing and the developer decide on payment (L129, L276).
- **Imposed under the first two rules**: only the decision to demand alignment, election by election (L643).
- **Timing and status**: "Specify the rule before Beijing moves. Neither imposed rule need be optimal after release." (L276, p. 9)
- **Closed schedule versus discretion**: they can differ at the same share because `T_O` and `T_C` differ there (L170; at 50% in the construction `T_C=0.25`, and `T_O` exceeds 0.28).

---

## 5. What the section explicitly does not claim

1. That the reversal is generic or common. The statement is existence of a relatively open set (L281, p. 9), and the examples "illustrate possibilities and say nothing about prevalence" (L876, p. 29).
2. That a single set of primitives works at every discount rate (L724, p. 23).
3. That the imposed rules are optimal after release (L276, p. 9; also L226, p. 8).
4. That complete deterrence or uniqueness persists throughout the open set (L720, p. 23).
5. That Figure 1's region tests the closed schedule (L921, p. 30). Table 3 also reports only the prior rule and discretion (L317-332, p. 10).
6. That expansion is guaranteed at `μ=0.708` (L268, p. 8).
7. The sign or size of the change in hosting profits. "Market shares alone do not determine `ΔH`" (L639, p. 20).
8. That payment always reveals expansion: only if every paying pair delivers it (L270, p. 8).
9. That a single worldwide gain always reveals fewer demands. Without uniqueness under the prior rule it "can reflect exceptions alone" (L307, p. 10; L734, p. 23).
10. That the price-cut inequality is the financing test. "This bound tests complete deterrence." (L770, p. 25)
11. An optimal pricing response. Prices and margins are held fixed (L208, p. 7; L597, p. 19). The margin exercise takes `κ_1,κ_2,B` as given (L749, p. 24).
12. Any selection among equilibria or probabilities over pairs (L129, p. 5; L545, p. 17).

---

## 6. Genuine textual ambiguities

None found. Candidates that another passage settles:

| Candidate | Settled by |
|---|---|
| L278 uses a weak inequality for retention, Proposition 3 says "strictly" | Tie rule (L129, L262); the Proposition claims the strict case |
| "Six comparisons" (L281) versus "five margins" (L710) | L714: the third margin implies lower alignment |
| "If only first-period unit costs rise" (L293) does not say under which policy | L749: closed terms fixed, margins change after release |
| "Relatively open set of the remaining primitives" (L281) does not state a topology | L716 |
| What the closed schedule prescribes below the closed interval, and whether that matters | L274, L643; L720 shows it is immaterial in the example |
| "Guaranteed expansion in the full game" (L303) | L730: "guaranteed actual expansion", which includes payment |
| `ΔH` could be read as common to all pairs (L270) | L635: for the chosen pair, given a closed equilibrium and a rule |

---

## 7. Questions for the synthesizer

1. **Three layers of evidence.** Figure 1 and Table 3 compare discretion with the prior rule. Retention under both imposed rules is shown in the A.4 construction and its family across rates. Should the contract tie the "responds to sales as before" claim (abstract L22; L41; L450) to Proposition 3 and A.4 only?
2. **Quantifier over `r`.** The order is "for each rate there is a set". Should the contract record this explicitly, so that a reviewer does not read a single market valid at all rates?
3. **Units of the margin answer.** For Beijing, L293 answers "How far could US margins fall?" with a bound on alignment (`4/15`), and the test in margins is implicit (L753-757). For Washington the answer is a margin number (`2/39`) for a first-period cost increase only. Should these be two separate entries?
4. **Two examples for Corollary 1.** The A.4 example is offered for opposite national signs with Beijing still paying. [reader] In it the equal-weight world share goes from 0.525 to 0.52, and Washington's two changes sum to about -0.033. The paper does not state these figures and does not claim a worldwide gain there. The worldwide gain and Washington's overall gain belong to Table 3. The contract should keep the two apart.
5. **Hosting-profit sensitivity.** With `R(n_C)` the cost can vary with the closed equilibrium, so the payment test applies pair by pair (L635-639). Should Table 2's payment rows be recorded as belonging to the baseline with constant `K`?
6. **Role of Proposition 1.** Proposition 3's statement does not assume the ratio restriction. The construction satisfies it, and the openness argument does not need it to persist. S03 may want to confirm the wording on where that restriction is used.
