# Independent analytical check of statements S1-S5

Date: 2026-12-31. Source of the model: `quality_reports/argument_contracts/ia_diffusion/297e9d0addda/ia_diffusion.Rmd`, sections "The model" through Corollary 1 and Appendices A.1, A.2, A.4, A.5 and A.7. The rewriting plan and the live manuscript were not read.

Notation as in the paper. `lo_j = B_j - h/(1+r)`, `I_j = [lo_j, B_j]`, `f_r(q) = q/(2+r-q)`, `q_req_j(n) = (2+r)(B_j-n)/(h+B_j-n)`. Two facts from A.1 are used throughout.

- (F1) `S_j(n) > 0`, `= 0`, `< 0` exactly when the risk at `n` is below, equal to, above `q_req_j(n)`.
- (F2) With mandatory demands (frequency one) and the ratio restriction, Proposition 1 gives a unique zero `n_j^all`, with the residual strictly positive below it and strictly negative above it. The residual at any other frequency is at least the mandatory residual at the same share. Hence no equilibrium under any rule lies below `n_j^all`.

The arithmetic for S1-S4 was done by hand. The script `check_new_statements.py` repeats it in exact fractions and has NOT been run. The S5 values were computed in a throwaway file by two routes (closed formula and firm-by-firm accounting), which agree.

## Verdicts

| Statement | Verdict |
|---|---|
| S1 | True. No extra side condition. |
| S2 | True as stated. Class nonempty at r = 0.10 with the given numbers, and in fact at every finite r. |
| S3 | True. The common open share lies below the lowest feasible closed share, so the convention that extends the schedule is part of the result. |
| S4 | True for the partner's and buyers' play. Closed weights are the equilibrium choice of Beijing because K > 0. Conditions on scope and timing of the commitment are listed below. |
| S5 | Formula and values below. |

## S1

Let `n>0` lie in both `I_C` and `I_O`, with `p=p(n)>0` and `a_O(n)<1`.

1. `L_C-L_O = n(B_C+h)-n(B_O+h) = nd > 0`.
2. `L_O(n) = n(B_O+h-n/2) > 0` since `0<n<=B_O`. So `a_O = pL_O/c` lies in `(0,1)`. Also `pL_C/c = a_O + pnd/c > a_O`. If the cap does not bind, `a_C = pL_C/c > a_O`. If it binds, `a_C = 1 > a_O`. Either way `a_O<a_C`.
3. `Q_O-Q_C = p(a_C-a_O) > 0`.
4. `D(n) = E min{Z,m2 n} >= m2 n Pr(Z>m2 n) = m2 n p > 0`. So `T_O-T_C = D(1/a_O-1/a_C) > 0`.
5. `G` is nondecreasing, so `pi_O = 1-G(T_O-mu) <= 1-G(T_C-mu) = pi_C`. The inequality is strict exactly when the election puts mass on `T_C < beta <= T_O`.

Boundary cases.

- `a_C(n)=1`. Then `T_C=0`, `Q_C=0`, while `T_O>0` and `Q_O=p(1-a_O)>0`. Every claim holds.
- `D(n)=0`. This cannot occur under the hypotheses, by step 4. No condition on `D` is needed.
- `n>0` is automatic for a feasible share, since `lo_O >= B_O-h > 0`.
- Both hypotheses are needed for the strict claims. If `p(n)=0`, then `a_O=a_C=0`, `Q_O=Q_C=0` and both thresholds are infinite. If `a_O(n)=1`, then `a_C(n)=1` and all quantities coincide except the losses. The weak versions hold without either hypothesis.
- The overlap is nonempty only if `d <= h/(1+r)`. Otherwise the statement is vacuous.

## S2

**Effort and thresholds.** With `Pr(Z>m2 n)=1`, `p=1` and `D=m2 n`. `L_j'(n)=B_j+h-n>=h>0`, so on `I_j`
`0 < L_j(n) <= L_j(B_j) = B_j(B_j/2+h) <= B_C(B_C/2+h) < c`. Hence `a_j=L_j/c` lies in `(0,1)` and

`T_j(n) = m2 n(c/L_j-1) = m2[c/(B_j+h-n/2)-n]`, `T_j'(n) = m2[c/(2(B_j+h-n/2)^2)-1]`.

The derivative stated in the brief is right with the factor `m2` in front. On `I_j`, `B_j+h-n/2 >= B_j/2+h >= B_O/2+h`, so `c<2(B_O/2+h)^2` gives `T_j'<0`. The interval for `c` is nonempty when `B_O` is close enough to `B_C`, because `2(B/2+h)^2-B(B/2+h) = 2h(B/2+h) > 0`.

**Forced shares.** `(1-p)/n=0`, so Proposition 1 applies and `n_O^all<n_C^all`. As `0<Q_j=1-a_j<1`, `lo_j<n_j^all<B_j`.

**Closed share.** Write `x* = max{n_O^all, lo_C}`. Then `x*<n_C^all`. For `n` in `[n_C^all,B_C]`, `T_C(n)<T_C(x*)<=mu-e`, so `G(T_C(n)-mu)=0` and every administration demands. The residual is the mandatory one there and `n_C^all` is its only zero. By F2 there is none below. So `E_C={n_C^all}` and `pi_C=1`.

**Prior rule.** The imposed frequency is `pi_C(n_C^all)=1`. The unique open share is `n_O^all`.

**Closed schedule.** The frequency at `n` in `I_O` is `pi_C(max{n,lo_C})`, and `n<=B_O<B_C` keeps the argument in `I_C`. For `n>=n_O^all` the argument is at least `x*`, so `T_C<=mu-e` and the frequency is one (at equality, continuity of `G` gives `G(-e)=0`). The residual is the mandatory one on `[n_O^all,B_O]`, with the single zero `n_O^all`. By F2 there is none below. The share, the risk and the alignment coincide with the prior rule.

**Discretion.** `T_O(n)>=T_O(B_O)>=mu+e` on `I_O`, so `G(T_O-mu)=1`, `pi_O=0` and `S_O(n)=B_O-n`. The unique share is `B_O`.

**Six comparisons.** The quadruple is unique, so each comparison needs a single check.

1. and 2. Beijing's benefit under either imposed rule is `v(alpha_C-alpha_O)<K` by (iii).
3. Its benefit under discretion is `v alpha_C>K` by (iii).
4. `B_O>n_C^all` by (ii).
5. Alignment falls from `alpha_C>0` to 0.
6. `V_O=0`. Since every administration demands under C and the shock has mean zero, `V_C=alpha_C mu-(1-alpha_C)D=alpha_C[mu-T_C(n_C^all)]`. Then `U_O-U_C=(m1+m2)(B_O-n_C^all)-alpha_C[mu-T_C(n_C^all)]>0` is (iv).

The rate `r` entered only through `I_j` and Proposition 1, which hold for every finite `r>=0`. `v>0` is implied by the use of `K/v`. The interval in (iii) is a nonempty set of positive numbers since `0<alpha_O<alpha_C` (`n_O^all<n_C^all` and `L_O<L_C`, both increasing). No condition is missing. Conditions (ii), (iii) and (iv) are also necessary given (i). Condition (i) is sufficient only.

**Nonempty at r = 0.10.** `(h,B_C,B_O,c)=(0.265,0.55,0.52,0.42375)`, `mu=0.27`, `e=0.004`, `K/v=0.40`, `m1=m2=1`.

- `B_C(B_C/2+h)=0.297<0.42375<0.55125=2(B_O/2+h)^2`.
- `n_C^all=1/2` exactly, `alpha_C=2/3`, `T_C(1/2)=1/4`.
- `n_O^all` lies in `(0.4577,0.4578)`. At 0.4577 the mandatory choice is `0.457783>0.4577`. At 0.4578 it is `0.457798<0.4578`. So `0.6007<alpha_O<0.6008`.
- (i) `lo_C=0.30909<n_O^all`. `T_C(n_O^all)<T_C(0.4577)<0.2653<=0.266=mu-e`. `T_O(B_O)=0.42375/0.525-0.52=0.287143>=0.274=mu+e`.
- (ii) `0.50<0.52`. (iii) `0.066<0.40<0.667`. (iv) `0.04>(2/3)(0.02)=0.01333`.

Every inequality is strict. Washington gains `2/75`, as in the paper's own construction. With the paper's original `e=0.01`, (i) fails (`0.2652>0.26`), which is why the schedule there gives an intermediate frequency and a different share (0.466 to 0.467).

**Nonempty at every finite r (additional result).** Keep `B_C=0.55`, `h=0.265`, `c=0.42375`, `m1=m2=1`. Put `t=B_C-n_C^all`, `B_O=B_C-0.6t`, `mu=T_C(n_C^all)+0.525t`, `e=0.075t`.

- At `r=0` the mandatory closed residual at 0.49 is `0.4956-0.49>0`, and it rises with `r`. If 0.49 is not feasible, `lo_C>0.49`. So `0<t<0.06`, `B_O>0.514>h` and `2(B_O/2+h)^2>0.545>c>0.297`.
- `n_O^all>0.44`: `a_O(0.44)>0.5804`, so the mandatory residual at 0.44 exceeds `0.514-0.0704-0.44>0` at every rate.
- `0.659<alpha_C<0.701`, hence `Q_C(n_C^all)>0.299`, and `Q_O(n_O^all)<0.4196`. With `t_O=B_O-n_O^all`, `t_O/t = f_r(Q_O)/f_r(Q_C) < (0.4196/0.299)(1.701/1.5804) < 1.511`. So `n_C^all-n_O^all = 0.6t+t_O-t < 1.111t`.
- On `[0.44,0.55]`, `-T_C' <= 1-c/(2(0.595)^2) < 0.4016`. So `T_C(n_O^all) < T_C(n_C^all)+0.4463t < mu-e = T_C(n_C^all)+0.45t`, and `T_C(x*)<=T_C(n_O^all)`.
- `T_O(B_O)-T_C(n_C^all) = 0.8ct/((0.54-0.3t)(0.54+0.5t))-0.4t > 0.70t > 0.6t`. So `mu+e<T_O(B_O)`.
- (ii) `B_O-n_C^all=0.4t>0`. (iv) `0.8t>0.525(0.701)t`. (iii) holds for any `K/v` in the interval. `mu>=e` since `T_C(n_C^all)>=T_C(0.55)>0.23` and `0.525t>0.075t`.

All inequalities are strict. The closed-form class can therefore support an "each finite rate" claim directly. The scalar conditions are open. For openness in the laws of the shocks (which may put mass outside `[-e,e]` or on small `Z`) the compactness argument in A.4 is still needed.

## S3

Data: `B_C=0.27`, `B_O=0.21`, `h=0.17`, `c=0.23`, `r=0.10`, `p=1-n`, `D=n-n^2/2`, `e=0.05`. `lo_C=0.27-0.17/1.1=127/1100=0.115454...`. Also

`T_j(n)=c phi_j(n)-n+n^2/2`, `phi_j(n)=(1-n/2)/((1-n)(B_j+h-n/2))`.

`1/(1-n)` and `(1-n/2)/(b-n/2)=1+(1-b)/(b-n/2)` with `b=B_j+h<1` are positive, increasing and convex, so their product `phi_j` is convex. Hence `T_j` is convex. `T_C'(0.1154)=0.338>0`, so `T_C` increases strictly on `[lo_C,B_C]`.

`a_j` increases and `Q_j` decreases on the ranges used, since `(pL_j)'=-L_j+(1-n)(B_j+h-n)>0` there.

**Step 1. Forced shares.** The sign of `(B-n)(2.1-Q)-hQ` at the ends of the brackets:

| Policy | n | a | Q | value |
|---|---|---|---|---|
| C | 0.2003 | 0.236683 | 0.610424 | +0.000051 |
| C | 0.2004 | 0.236737 | 0.610305 | -0.000069 |
| O | 0.1132 | 0.141151 | 0.761627 | +0.000078 |
| O | 0.1134 | 0.141325 | 0.761301 | -0.000103 |

So `n_C^all` in `(0.2003,0.2004)`, `n_O^all` in `(0.1132,0.1134)`, `0.23668<alpha_C<0.23674`, `0.14115<alpha_O<0.14133`.

**Step 2. Where every administration demands with closed weights.** `T_C(0.204)=0.584478<0.585`. By monotonicity `T_C(n)<0.585<=mu-e` for all `n` in `[lo_C,0.204]` and all `mu>=0.635`. So `pi_C=1` on that range. In particular `T_C(lo_C)=0.532141`.

**Step 3. Unique closed share.** On `[n_C^all,0.204]` the residual is the mandatory one, with the single zero `n_C^all`. On `[0.204,0.27]` let `t=0.27-n`, in `[0,0.066]`. It suffices to show `(0.685-T_C)Q_C > 0.1 q_req_C`, since the actual risk is at least `Q_C min{1,(0.685-T_C)/0.1}` when `mu>=0.635` and `Q_C>q_req_C` above `n_C^all`.

- `T_C(0.27)=0.660005<0.66001` and `T_C(0.204)<0.58448`. By convexity `T_C<=0.66001-1.1443t`, so `0.685-T_C>=0.02499+1.1443t`.
- `Q_C=(1-n)-(1-n)^2 w/c` with `w=0.44n-n^2/2`. `((1-n)^2 w)''=2w-4(1-n)(0.44-n)-(1-n)^2<0` because `2w<=0.1647<0.5329<=(1-n)^2`. So `Q_C` is convex and lies above its tangent at `n=0.22`: `Q_C>=0.5334+1.0895t`.
- `0.1 q_req_C=0.21t/(0.17+t)`. Multiply by `0.17+t`. The difference is at least
  `C(t)=0.002266-0.088279t+0.849537t^2+1.246714t^3`
  with the constant and the coefficients of `t^2`, `t^3` rounded down and the coefficient of `t` rounded up in absolute value.
- For `t>=0`, `t(t-0.047)^2>=0` gives `t^3>=0.094t^2-0.002209t`. So `C(t)>=0.002266-0.091034t+0.966728t^2`, whose discriminant is `0.008287-0.008762<0`. Hence `C(t)>0`.

So `S_C<0` on `[0.204,0.27]` and `E_C={n_C^all}` with `pi_C=1` for every `mu` in the range.

**Step 4. Prior rule.** The imposed frequency is one. The unique open share is `n_O^all`.

**Step 5. Closed schedule. Which shares are possible.** The frequency at an open forecast `n` is `pi_C(max{n,lo_C})`.

- `n<n_O^all`: impossible, by F2.
- `n` in `[n_O^all,lo_C]`: the rule uses the closed decision at `lo_C`, where `T_C=0.532<0.585`. Every administration demands. The residual is the mandatory one and `n_O^all` is the only zero.
- `n` in `[lo_C,0.204]`: every administration demands by step 2. The mandatory residual is strictly negative here since `n>0.1134>n_O^all`. No zero.
- `n` in `[0.204,0.21]`: some administrations may abstain (for `mu` near 0.635, since `T_C(0.21)=0.589870`). The frequency is still at least `(0.685-0.58987)/0.1>0.951`, and `Q_O>=Q_O(0.21)>0.633`. The risk exceeds 0.60. Buyers would need at most `2.1(0.006)/0.176<0.072`. The residual is strictly negative. No zero.

The only open equilibrium under the schedule is `n_O^all`, between 11.32% and 11.34%, with frequency one, risk `Q_O(n_O^all)` (about 0.7615) and alignment `alpha_O`. These are the prior rule's.

**Point to disclose.** `n_O^all<0.1134<lo_C=0.11545`. The equilibrium share lies below every share that is feasible with closed weights. The closed decision that supports it is the one the convention assigns ("below the lowest feasible closed share, use the decision at that lower bound"). In A.4's construction the paper notes that the extension does not matter. In Table 1's economy it does: an extension with a frequency below one at 0.1133 would change the share. Extending the closed formula itself gives the same answer: `T_C'(0.055)>0` and convexity make `T_C` increasing from there on, so `T_C(0.1133)<0.532<0.585`.

The schedule and the prior rule agree on outcomes, although their frequencies differ on part of `(0.204,0.21]` when `mu<0.63987`.

**Step 6. Discretion.** For `mu<=0.650`, `mu+e<=0.70`. By F2 only `n>=n_O^all>0.1132` matters. Put `s=n-0.1132`.

- `T_O(0.1132)>0.64979` and `T_O'(0.1132)>0.735`. By convexity `T_O>=0.64979+0.735s`.
- For `n` in `[0.1816,0.21]`, `T_O>0.70006`. No administration demands, `S_O=0.21-n`, and the only zero is `B_O`.
- For `n` in `[n_O^all,0.1816]` it suffices that `q_req_O/Q_O>(0.70-T_O)/0.1`. The right side is at most `0.5021-7.35s`. As `Q_O<=0.76163`, the left side is at least `2.757(0.0968-s)/(0.2668-s)`, which is concave in `s`. The difference is concave, equal to `1.0002-0.5021>0` at `s=0` and to at least `0.394+0.0006>0` at `s=0.0684`. So it is positive throughout and `S_O>0`.

`E_O={0.21}` with `pi_O=0`.

**Step 7. Six comparisons**, for `0.12<=K/v<=0.23`, `v>0`.

1. and 2. `alpha_C-alpha_O<0.23674-0.14115=0.09559<0.12`.
3. `alpha_C>0.23668>0.23`.
4. `0.21-n_C^all>0.0096`.
5. Alignment falls by `alpha_C>0.23668`.
6. `T_C(n_C^all)>T_C(0.2003)>0.58128`. Washington gains more than `2(0.0096)-0.23674(0.65-0.58128)>0.0029`.

All are strict at both ends of both intervals.

## S4

**After release.** Complete deterrence means `pi_O(n_O)=0` at the open equilibrium. Then `q_O=0`, so buyers' condition gives `n_O=B_O`. `pi_O=0` also means `beta a_O<=(1-a_O)D` almost surely, so `V_O=0`. Hence `U_O=(m1+m2)B_O`.

**Commitment to ordinary service with closed weights.** No certification is ever required, so no failure, no cutoff and no exception cost arise. The partner's unique choice is `a=0` (cost `ca^2/2`, `c>0`, nothing to avert). With `q=0` the difference between an American and a Chinese start is positive for `g>0` and negative for `g<0`, so `n=B_C` up to a null set, whatever the forecasts. With access, everyone repeats: an American starter has `g>=0` and compares `g+h` with 0, a Chinese starter has `g<=0` and compares `h` with `g`. Washington earns `m1 B_C+m2 B_C`. The outcome is unique and exceeds the payoff after release by `(m1+m2)d`.

**Beijing's choice.** Alignment is zero with closed weights and nonnegative with open weights. So `v(A_C-A_O)<=0<K` and Beijing retains. "With closed weights" is therefore an equilibrium outcome of the game with commitment and need not be imposed.

**Assumptions to state.**

1. The promise is made before Beijing decides on release, or Beijing foresees it. If release is already irreversible, the promise yields only `(m1+m2)B_O`.
2. `K=(1+phi)R>0`, and other gains from release are absent, as in the baseline. With the paper's sensitivity term, Beijing would still release if `Delta H>(1+phi)R(n_C)`.
3. The promise binds after the election, for every `beta`, and buyers believe it. It gives up the option value, already counted in the payoff.
4. Margins `m1,m2`, prices and `B_C` are unaffected by the promise.
5. The claim is a payoff for this one commitment. It does not say that ordinary service is Washington's best commitment. Against closed weights without commitment the gain is `(m1+m2)(B_C-n_C)-V_C`, which can be negative when `mu` is large. In a complete deterrence pair where Washington prefers release it is positive, since `(m1+m2)B_C>(m1+m2)B_O>U_C`.

## S5

**Accounting.** Set the Chinese payoff without experience under closed weights to zero on each date. The American service pays `B_C-x` per date under both policies (its price and quality do not change). The Chinese service pays 0 under C and `d` under O. Repeating a supplier adds `h`. Let `k_C=0`, `k_O=d`, so `B_C-x-k_j=B_j-x`.

- First date: `k_j+n_jB_j-n_j^2/2`.
- Second date with access: `k_j+h+n_jB_j-n_j^2/2`.
- Second date after a cutoff: `k_j+(1-n_j)h`. The difference from the previous line is `L_j(n_j)`, as it should be.

Expected partner payoff: `W_j=2k_j+h+2(n_jB_j-n_j^2/2)-q_jL_j-pi_j c a_j^2/2`.

Since `pL_j=ca_j` when `a_j<1`, and the cutoff term is zero when `a_j=1`, in both cases `q_jL_j+pi_j c a_j^2/2 = c pi_j a_j(1-a_j/2)`. Also `n_jB_j-n_j^2/2=[B_j^2-(B_j-n_j)^2]/2`.

**Formula.**

`Delta W = d(2-B_C-B_O) + (B_C-n_C)^2-(B_O-n_O)^2 + c[ A_C(1-a_C/2) - A_O(1-a_O/2) ]`, with `A_j=pi_j a_j`, each term at its own policy's share.

- First term: gain from the cheaper fallback with secure access on both dates, `2[d(1-B_C)+d^2/2]`.
- Second term: change in the earnings lost because buyers avoid the American service in fear of a cutoff.
- Third term: change in the expected burden of demands, which adds the cost of alignment and the expected loss from a cutoff.

Under complete deterrence `Delta W=d(2-B_C-B_O)+(B_C-n_C)^2+c alpha_C(1-alpha_C/2)>0`. In general the sign is open.

**Values** (release under discretion minus retention).

| Economy | mu | n_C | n_O | first term | second term | third term | Delta W |
|---|---|---|---|---|---|---|---|
| Table 1 | 0.35 | 0.270000 | 0.210000 | 0.091200 | 0.000000 | 0.000000 | **0.091200** |
| Table 1 | 0.631 | 0.215942 | 0.210000 | 0.091200 | 0.002922 | 0.042203 | **0.136325** |
| Table 1 | 0.64 | 0.200343 | 0.210000 | 0.091200 | 0.004852 | 0.047999 | **0.144051** |
| Table 1 | 0.68 | 0.200343 | 0.210000 | 0.091200 | 0.004852 | 0.047999 | **0.144051** |
| Table 1 | 0.80 | 0.200343 | 0.113286 | 0.091200 | -0.004501 | 0.017811 | **0.104509** |
| A.7, induced demand | 0.60 | 0.628000 | 0.473237 | 0.055216 | -0.007528 | -0.163126 | **-0.115438** |

The rows at 0.64 and 0.68 coincide because the partner's payoff depends on `mu` only through shares, frequencies and concessions, which are the same. Shares are unique in all six rows (Table 5 of the paper and the monotone curves reported in A.7). In the induced-demand economy the partner loses from release.

**Discounting.** The formula is exact accounting at the shares buyers actually choose. It uses no envelope argument. At a given risk, the derivative of the undiscounted sum with respect to the share is `2(B_j-n)-q(B_j-n+h)`. Buyers' condition is `(2+r-q)(B_j-n)=qh`, so at the chosen share this derivative equals `-r(B_j-n_j)<=0`. The last firm to start with the American service is indifferent in discounted terms, and the undiscounted sum records its choice as a net loss of `r(B_j-n_j)=r h f_r(q_j)`. At `r=0` the private choice maximises the sum given the risk. With `r>0` buyers start with the American service slightly more often than would maximise undiscounted earnings, and the formula charges that difference in full. In Table 1 at `mu=0.64` the marginal closed buyer's loss is `0.1(0.069657)=0.00697`. The partner's choice of alignment is unaffected, since it depends on earnings at renewal only.

The payoff counts both dates. The objective that governs the partner's choice of alignment in the paper counts only the second, so S5's payoff should be introduced as a welfare measure of its own.
