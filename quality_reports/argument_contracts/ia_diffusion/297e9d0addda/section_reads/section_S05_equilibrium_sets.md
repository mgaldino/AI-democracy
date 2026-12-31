# Section read S05: Which market shares can political incentives sustain?

- **Paper**: "AI Diffusion under the Threat of Economic Coercion"
- **Source hash (checked)**: `297e9d0adddaa3754c7c8868661ab595195317b9ec57aedc2fbf08e82a65c242`
- **Scope**: Rmd lines 340-397 (PDF pp. 11-12, Figure 3, Proposition 4), Appendix A.5 lines 774-851 (PDF pp. 25-27), Appendix A.7 lines 874-939 (PDF pp. 29-30, Table 5)
- **Date**: 2026-12-31
- **Role**: record of what the paper says. "L" = Rmd line, "p." = PDF page.
- **Material used**: the snapshot Rmd and PDF only. The replication code (L882) and replication files (L422, L937) were not opened.
- **Checks**: algebra by hand. Decimals were recomputed with the `bc` script in the annex, which no separate agent reviewed.

## 1. Thesis of the section

The section answers which shares enter the tests of Table 2 (L342, p. 11). For each forecast share it inverts the buyers' condition to get the demand frequency that would confirm the forecast. It then finds the mean valuation of alignment that makes Washington choose that frequency. The resulting curve M_j(n), with one endpoint rule on each side, identifies every equilibrium share at a given mean mu. This yields three things:

1. an exact condition for "complete deterrence" (certain demands under closed weights, none after release), in some pair and in every pair;
2. a bound on the influence Washington can lose;
3. a test for American expansion at the original customer base when the open share is unique.

A higher mu weakly lowers the smallest and the largest share in each regime. It does not order arbitrary shares across means.

## 2. Proposition 4

### 2.0 Hypotheses

| Part | Hypotheses | Locator |
|---|---|---|
| (a) | "Under discretion", plus the standing model: p continuous on the feasible intervals, G continuous, 0<h<B_O<B_C<1, beta = mu + epsilon >= 0. No uniqueness, no ratio restriction, no strict monotonicity of G, no interior effort. | L344; standing assumptions L94-98, L123, L147, L533 |
| (b), (c) | In addition: a unique share n_j^all under mandatory demands in each regime; p>0 and 0<a_j<1 on I_j; G continuous and strictly increasing on its support [-e,e]; mu >= e > 0. Proposition 1's ratio restriction is stated as **sufficient** for the uniqueness hypothesis and is not itself assumed. | L346 |

### 2.1 Part (a), Ordering

**Statement (L344, p. 11).** "Under discretion, raising mu weakly lowers both the smallest and the largest equilibrium share in each regime. This need not order an arbitrary share at the lower mean against an arbitrary share at the higher mean."

**Quantifiers.** For each regime j and any two means mu_1 < mu_2: min E_j(mu_2) <= min E_j(mu_1) and max E_j(mu_2) <= max E_j(mu_1). Weak inequalities.

| Step | Locator | Follows? |
|---|---|---|
| 1. Higher mu weakly raises pi_j(n) = 1 - G(T_j(n) - mu) at every n; T_j and Q_j do not depend on mu. The residual S_j weakly falls. | L776, using L531, L535 | Yes |
| 2. At the old smallest root the new residual is <= 0. At the left endpoint it is >= 0, because q <= 1. Continuity gives a root weakly to the left. | L776, using L537 | Yes |
| 3. Above the old largest root the old residual was strictly negative (nonpositive at B_j, no zero in between), so the new one is too. The largest root weakly falls. | L776, using L537 | Yes |
| 4. Side remark: at a unique interior root, with S continuously differentiable nearby and S_n != 0, S_n < 0 and dn/dmu = -S_mu/S_n. | L776 | Yes |
| 5. Second sentence of (a), by example: in Table 1's open economy mu_O^all < mu_O^none, so n_O^all and B_O both solve at any two means between them. n_O^all at the lower mean against B_O at the higher mean is an increase. | L784; main text L383 (means 0.70 and 0.708) | Yes |

### 2.2 Part (b), Finding all shares

**Statement (L346-362, p. 11).** For n in [n_j^all, B_j]:

- pi_j^req(n) = (2+r)(B_j - n) / [(h + B_j - n) Q_j(n)]
- M_j(n) = T_j(n) - G^{-1}(1 - pi_j^req(n)), with the support endpoints used for the extreme quantiles
- mu_j^all = T_j(n_j^all) + e and mu_j^none = T_j(B_j) - e

E_j(mu) is the union of all qualifying rows: n_j^all if mu >= mu_j^all; B_j if mu <= mu_j^none; every interior n with M_j(n) = mu.

**Quantifiers.** For each j and every mu >= e the description is exact: these are roots, and there are no others.

| Step | Locator | Follows? |
|---|---|---|
| 1. 0<Q<1 on I. The forced residual is h/(1+r) - h f_r(Q) > 0 at the left endpoint and -h f_r(Q) < 0 at B, so n^all is strictly interior. | L778 | Yes |
| 2. Below n^all the forced residual is positive. Discretion can only lower risk at a given share, so the discretionary residual is positive and no root lies there. | L778 | Yes |
| 3. Solving B - n = h q/(2+r-q) gives the required risk (2+r)(B-n)/(h+B-n). Dividing by Q gives pi^req. | L778-781 | Yes |
| 4. pi^req = 1 at n^all, 0 at B, strictly between 0 and 1 in the interior (above n^all the forced residual is negative, so required risk is below Q). | L782 | Yes |
| 5. Interior: pi = pi^req iff G(T-mu) = 1 - pi^req iff mu = M(n). Uses strict monotonicity of G on its support. | L782 | Yes |
| 6. Endpoints: n^all is a root iff pi = 1 iff T - mu <= -e. B is a root iff pi = 0 iff T - mu >= e. Q>0 makes both conditions necessary. | L782 | Yes |
| 7. Counting. M strictly increasing: two roots at mu^all and at mu^none, three between, one elsewhere. M strictly decreasing: one root everywhere, interior for mu^none < mu < mu^all. | L784 | Yes |

### 2.3 Part (c), Complete deterrence

**Statement (L364-369, p. 11).**

- *Existence*: "At least one pair has pi_C=1 and pi_O=0 exactly when mu_C^all <= mu <= mu_O^none."
- *Every pair*: iff that interval condition holds **and** M_C(n) < mu on (n_C^all, B_C] **and** M_O(n) > mu on [n_O^all, B_O).
- *Sufficient*: max M_C < mu < min M_O. "Equality at the maximum is allowed only if n_C^all alone attains it, and at the minimum only if B_O alone attains it."

| Step | Locator | Follows? |
|---|---|---|
| 1. By (b), a closed root with pi_C = 1 must be n_C^all and an open root with pi_O = 0 must be B_O. Existence is the conjunction of the two endpoint rules. | L786 | Yes |
| 2. n_C^all alone: needs mu >= mu_C^all, mu > mu_C^none and no interior intersection. By continuity from B_C, M_C < mu on all of (n_C^all, B_C]. | L790 | Yes |
| 3. B_O alone, symmetrically: mu <= mu_O^none and M_O > mu for all n < B_O. | L790 | Yes |
| 4. max M_C < mu < min M_O implies steps 2 and 3. Equality survives only under sole attainment by n_C^all or B_O. The admissible set of means can be a singleton. | L787-790 | Yes |
| 5. "Always intersect with mu >= e." | L790 | Yes (repeats a hypothesis) |

Reader's note: by continuity the two strict curve conditions already imply the interval condition, since M_C(n_C^all) <= mu and M_O(B_O) >= mu. The paper lists all three. The equivalence is unaffected.

### 2.4 Results in A.5 attached to Proposition 4

**Influence under complete deterrence (L792-798, pp. 25-26).** R_A = alpha_C, V_O = 0 and V_C = alpha_C[mu - T_C(n_C^all)], so Washington prefers release below mu* = T_C(n_C^all) + (m_1+m_2)(B_O - n_C^all)/alpha_C and opposes it above. If J_C = pi_C^req a_C is maximized at n_C^all, R_A <= A_C <= alpha_C in all pairs. Nonincreasing pL_C on that range is stated as sufficient. *Follows.*

**Test at one forecast (L802, p. 26).** Hypothesis: O has a unique root at that mu; the closed root may be any closed root. n_O > n iff n < B_O and S_O(n) > 0, which rearranges to the displayed test. A weak target z > 0 replaces n by n+z and allows equality. The strict test requires pi_O(n) < pi_C(n), from Q_O >= Q_C. *Follows.*

**Electoral mass bound (L804-827, p. 26).** Hypotheses: n = n_C passes the strict local test; electoral density bounded by rho > 0; k = 2+r, t = B_C - n, l = L_C(n)/n.

| Step | Locator | Follows? |
|---|---|---|
| 1. q - q_O > kt/(h+t) - k(t-d)/(h+t-d) = khd/[(h+t)(h+t-d)] | L804-808 | Yes |
| 2. q - q_O <= Q_C(pi_C - pi_O), from Q_O >= Q_C; and pi_C - pi_O <= rho(T_O - T_C) | L810-814 | Yes |
| 3. l = h + t + n/2; a_O = a_C(l-d)/l; T_O - T_C = Dd/[a_C(l-d)] | L817 | Yes |
| 4. Cancel d; h + t = kh/(k-q), giving the lower bound on pT_C | L817-820 | Yes |
| 5. (l-d)/(h+t-d) = 1 + n/[2(h+t-d)] >= 1 + n(k-q)/(2kh); B_C > h gives n/h > (k-2q)/(k-q), hence the last strict inequality | L820-823 | Yes |
| 6. Multiply by A_C and use A_C p T_C = Dq: D(n_C) q_C > A_C(k-q_C)(3k-2q_C)/(2k rho) | L823-826 | Yes |

The final bound no longer contains d.

**Ordering-of-bands special case (L849-851, p. 27).** Hypotheses: the inversion assumptions, both M_j strictly increasing, and e < mu_C^all < mu_C^none < mu_O^all < mu_O^none. Outside the two closed bands the unique pairs, in order of mu, are (B_C,B_O), (n_C^all,B_O), (n_C^all,n_O^all). Influence reductions: 0, alpha_C, alpha_C - alpha_O. Share changes: -d, B_O - n_C^all, n_O^all - n_C^all, the last strictly negative by A.2. Only the middle range can show expansion, and it does so iff B_O > n_C^all. *Follows.* The aggregation formula and the limit on omega_L (L851) also follow.

**No step in the proof of Proposition 4 or in these attached results failed to follow.**

## 3. Claims table

| Claim | Locator | Evidence offered | Scope or hedge |
|---|---|---|---|
| Higher mu weakly lowers the smallest and largest share in each regime | L344, p. 11; proof L776, p. 25 | Proof | Extremes only; weak |
| E_j(mu) is given exactly by two endpoint rules and M_j(n) = mu | L346-362, p. 11; L778-784, p. 25 | Proof | Hypotheses of (b) |
| Complete deterrence: conditions for some pair and for every pair | L364-369, p. 11; L786-790, p. 25 | Proof | Hypotheses of (b); mu >= e |
| Both curves in Figure 3 peak in the interior | L371, p. 11; L904, p. 29 | Polynomial root isolation | Table 1's economy |
| At mu=0.631 demand frequency falls from 85.52% to zero, yet the US share falls from 21.59% to 21% | L373, p. 11 | Calculation (A.7) | Shows Proposition 1's response is "necessary but insufficient" |
| At mu=0.64 all demand under C and none under O; "the gain in reliability now suffices" | L373, p. 11; L911, p. 29 | Calculation | Table 1's economy |
| At mu=0.708 there are three open shares; only 21% induces Beijing to pay | L383, p. 12; L904, p. 29 | Net gains -0.06271, -0.05953, 0.02202 | Table 1's economy, K/v = 0.20 |
| Lowest open share at 0.70 to highest at 0.708 is a gain despite (a) | L383, p. 12; L784, p. 25 | Both endpoints solve at both means | Comparison within the open regime |
| Washington can lose at most alpha_C units of alignment | L385, p. 12; L798, p. 26 | Proof | Conditional on J_C being highest at n_C^all; other pairs need not attain it |
| J_C is highest at n_C^all in Table 1's economy | L904-909, p. 29 | Derivative test by the polynomial method | Table 1's economy |
| Complete deterrence with unique shares between about 0.631386 and 0.699856; loss 0.2367; Beijing pays | L385, p. 12; Table 5, p. 29 | max M_C and min M_O | "approximately"; Table 1's economy |
| **First-sale comparison**: at mu=0.64 renewals alone give Washington -0.00423, both margins +0.00542 | L387, p. 12; L911, p. 29; L915, p. 30 | Direct calculation | m_1 = m_2 = 1. Indifference threshold falls from 0.66292 to 0.62212, below mu_C^all, so counting only renewals Washington opposes release in every complete-deterrence pair |
| **Local test**: n_O > n_C iff n_C < B_O and q_O(n_C) < (2+r)(B_O-n_C)/(h+B_O-n_C) | L389-393, p. 12; L802, p. 26 | Proof | Requires a unique open share; any closed equilibrium |
| The local test requires pi_O(n_C) < pi_C(n_C); with several open equilibria Proposition 1's comparison can hold when this fails | L395, p. 12; L802, p. 26 | Proof; 80/83 example | Same forecast against two actual shares |
| The local test fails at 80% although 83% is an open equilibrium | L397, p. 12; L837-845, p. 27 | Direct substitution | A.5's separate parameters |
| **Electoral mass bound** D q_C > A_C(k-q_C)(3k-2q_C)/(2k rho) | L397 (announced), p. 12; L804-827, p. 26 | Proof | Necessary only; bounded density; strict local test passed |
| **Ordering of bands**: only intermediate stakes can gain American customers | L397, p. 12; L849, p. 27 | Proof | "special case"; unique adoption in both regimes; both M_j increasing; band ordering. "The illustrations do not assume this ordering" |
| Worldwide expansion given release iff omega_M(B_O-n_C^all) > omega_L d + omega_H(n_C^all-n_O^all) | L851, p. 27 | Algebra | Same special case, given release |
| Brackets bound R_A when demands are partial | L847, p. 27 | Monotonicity and bisection | Unique adoption in both regimes; p>0 on the brackets |
| An expanding pair can occur with no change of decision at either base (part of Proposition 2) | L831-845, p. 27 | Direct substitution | Possibility only |
| **Root counting**: M = P/H; isolate roots of P'H - PH' and P - mu H; Descartes' rule, rational coefficients, bisection to 10^-16, residuals to 10^-12 | L878-882, p. 29 | Description of code | "only the plots use a grid" |
| **Region around Figure 1**: five comparisons hold for 0.635<=mu<=0.650, 0.12<=K/v<=0.23, v>0 | L921-939, p. 30 | Rational bounds plus nine positive coefficients of a degree-8 polynomial | "sufficient region"; prior rule against discretion only |
| Release can induce a new demand: alignment would rise from 0 to 0.41051 | L919, p. 30 | Calculation | "conditional comparison since Beijing retains exclusivity" |
| Table 3's shares and payoffs | L917, p. 30 | Calculation | Equal masses; publication cost counted once |

**The five comparisons in the region** are not listed at L921. Reading L281-282 and L710-714 with L939, they are: Beijing strictly prefers retention under the prior rule; strictly prefers release under discretion; the initial US share rises; expected alignment falls; Washington is strictly better off. The sixth comparison of Proposition 3, retention under the closed schedule, is excluded (L921).

## 4. Illustrations, parameters and status

Defaults at L876: r=0.10, m_1=m_2=1, Z ~ U[0,1], epsilon ~ U[-0.05,0.05], v=0.60, R=0.10, phi=0.20, K=0.12.

| Illustration | Parameters (B_C, B_O, h, c) | Status stated by the paper |
|---|---|---|
| Table 1, Figures 1 and 3 | (0.27, 0.21, 0.17, 0.23), defaults; mu = 0.35, 0.631, 0.64, 0.68, 0.80 in Table 1, 0.708 in Figure 3B | "chosen after an exploratory search"; "illustrate possibilities and say nothing about prevalence" (L876). Roots by the certified counting method (L882) |
| Table 3 | (0.29, 0.25, 0.24, 0.28), defaults; mu_A=0.35, mu_B=0.61 | Same as above |
| Region around Figure 1 | Table 1's economy; 0.635<=mu<=0.650, 0.12<=K/v<=0.23 | "The following rational bounds certify a sufficient region" (L925) |
| Expanding pair 80/83 (and 84) | (0.84, 0.83, 0.80, 0.3968); beta ~ U[0.51,0.61]; m_2=1; Z ~ U[0,1]; r=0.10 | Separate parameters, direct substitution (L876); "proves the possibility" (L843) |
| Induced demand | (0.628, 0.56, 0.50, 0.50), mu=0.60, defaults | Conditional comparison (L919). Whether it came from the exploratory search: not found |
| A.4 construction for Proposition 3 (outside S05) | (0.55, 0.52, 0.265, 0.42375), Z=2, e=0.01, v=0.30 | Analytic bounds in A.4. L876 does not mention it |

### Numbers recomputed

All agree with the paper at its printed precision.

| Quantity | Paper | Recomputed |
|---|---|---|
| Table 5, Table 1 C: n^all, mu^all, mu^none, max M | 0.200343, 0.631320, 0.610005, 0.631386 | 0.20034259, 0.63132023, 0.61000491, 0.63138589 |
| Table 5, Table 1 O | 0.113286, 0.699856, 0.709576, 0.713622 | 0.11328616, 0.69985597, 0.70957589, 0.71362162 |
| Table 5, Table 3 C | 0.190431, 0.597440, 0.577850, 0.597483 | 0.19043099, 0.59744035, 0.57785026, 0.59748306 |
| Table 5, Table 3 O | 0.120276, 0.632857, 0.626227, 0.636332 | 0.12027624, 0.63285691, 0.62622717, 0.63633181 |
| Stationary points, Table 1 C and O | 0.20508546, 0.18395247 | 0.20508546, 0.18395247 |
| mu=0.631: share, frequency, reduction | 21.59%, 85.52%, 0.2090 | 0.215942, 0.855241, 0.209037 |
| mu=0.708: middle share; reductions | 14.36%; 0.0955, 0.1008, 0.2367 | 0.143555; 0.095480, 0.100782, 0.236706 |
| mu=0.64: Washington with both margins, renewals only | 0.00542, -0.00423 | 0.00542496, -0.00423245 |
| mu*, renewals-only threshold | 0.662919, 0.62212 | 0.66291853, 0.62211938 |
| Table 3: Beijing under D and P; Washington B and total | 0.02363, -0.07383; 0.10416, 0.02416 | 0.0236345, -0.0738304; 0.1041618, 0.0241618 |
| Limiting buyer fraction for A | 0.59827 | 0.59826856 |
| Induced demand: mu_C^all, mu_O^none, n_O^all, alignment | 0.60893, 0.59575, 0.47324, 0.41051 | 0.60892700, 0.59575105, 0.47323710, 0.41051123 |
| Density inequality at 80% | 0.048 against 61/420 = 0.14524 | 0.048 against 0.14523810 |
| Region: forced-residual signs, alpha brackets, lower bound | (+,-) in both; 0.236-0.237, 0.140-0.142; 0.00249 | (+,-) in both; 0.23665-0.23677, 0.14112-0.14136; 0.00249 |
| Region: nine coefficients in C and in O | all strictly positive | all strictly positive (smallest 0.000183 in C, 0.001764 in O) |

**Limits of this check.** The single stationary point per curve was checked by sign changes of a numerical derivative on a 1,000-point grid, which is weaker than the paper's certified method. J_C was evaluated at four points plus its slope at n_C^all (-1.41). The paper's code and its reported fractions were not seen.

**Figure 3 against the text.** The panels, vertical segments, dots and inset match L380 and Table 5: one solution at 0.631 in A, three at 0.708 in B.

## 5. What the section explicitly does not claim

- No order between arbitrary shares at different means (L344, p. 11; L776, p. 25).
- The labels "all" and "none" imply no order between the two threshold means (L354, p. 11).
- A fall in demand frequency is not sufficient for expansion (L373, p. 11).
- Pairs without complete deterrence need not attain the bound alpha_C (L385, p. 12). Attaining it in one pair does not guarantee that loss at that mean (L798, p. 26).
- With several open equilibria, Proposition 1's comparison does not imply the local test (L395, p. 12).
- Passing the electoral mass test does not ensure enough administrations switch (L827, p. 26).
- The imposed closed decisions need not be optimal elsewhere under open weights, and release is not said to coordinate buyers on the 80/83 pair (L843, p. 27).
- Tracking one sign change need not bound all solutions under multiplicity (L847, p. 27).
- The illustrations do not assume the ordering of bands (L849, p. 27).
- The examples in Table 5 say nothing about prevalence (L876, p. 29).
- The induced demand is not an equilibrium outcome with payment (L919, p. 30).
- The region around Figure 1 does not test retention under the closed schedule (L921, p. 30).
- Paper-wide: no selection among forecasts and no probabilities over them (L129, p. 5; L545, p. 17).

## 6. Genuine textual ambiguities

**One, minor.** L876 (p. 29) says the examples "in Table 5" came from an exploratory search and that A.2 and A.5 use separate parameters. The origin of the induced-demand economy (L919) and of the A.4 construction (L661-668) is not stated anywhere in the paper. This affects provenance only.

Candidates checked and settled elsewhere in the paper:

| Phrase | Settled by |
|---|---|
| "gives a gain" (L383) could read as a gain from release | L784: two means within the open regime |
| "Washington can lose at most alpha_C" (L385) could read as a payoff loss | L385, last sentence, and L798: units of expected alignment |
| "only those with intermediate political stakes can gain" (L397) could read as general | L397 "special case" and the hypotheses at L849 |
| "the five comparisons" (L921) are not listed | L281-282, L710-714, L939 |
| "forced share" (A.5, A.7) against "share under mandatory demands" (Proposition 4) | Same symbol n_j^all; L620, L778 |
| "electoral valuation curve" (Table 5) against "threshold mean" (Proposition 4) | Column headings min M, max M and L882 |

## 7. Questions for the synthesizer

1. Proposition 4 has two sets of hypotheses. Will the contract record that (a) needs none of the assumptions at L346, so that no reviewer attributes the uniqueness or interior-effort assumptions to it?
2. The uniqueness assumed in (b) and (c) concerns **mandatory demands**. The local test (L389) assumes uniqueness of the **discretionary open share**. Should the contract list these as separate conditions?
3. Should the contract label Table 1 and Table 3 as "possibility, found by search, roots certified" and the region around Figure 1 as "certified sufficient region", following L876 and L925?
4. A.5 also proves the remaining claim of Proposition 2 (L622, L831-845). Should that evidence be filed under Proposition 2's section?
5. The replication files are cited at L422 and L937, but no location for them was found in the paper. Is that recorded elsewhere in the contract?

## Annex. Calculator script (bc)

Evaluates the paper's formulas at its parameters. Run with `bc -q` on the block below.

```bc
scale=30
r=0.1; k=2+r; e=0.05
define dd(n){return n-n^2/2;}
define lo(n){return n*(bb+h)-n^2/2;}
define al(n){return (1-n)*lo(n)/c;}
define tt(n){return (1-al(n))*dd(n)/al(n);}
define qq(n){return (1-n)*(1-al(n));}
define rq(n){return k*(bb-n)/((h+bb-n)*qq(n));}
define mm(n){return tt(n)-e+2*e*rq(n);}
define fr(n){return (bb-n)*(k-qq(n))-h*qq(n);}
define dm(n){return (mm(n+10^-9)-mm(n-10^-9))/(2*10^-9);}
define jj(n){return rq(n)*al(n);}
define rf(x,y){auto i,z; for(i=0;i<70;i++){z=(x+y)/2; if(fr(z)>0){x=z;}else{y=z;}}; return x;}
/* root of M=u between x and y */
define rm(u,x,y){auto i,z,s; s=1; if(mm(x)<u){s=-1;}; for(i=0;i<70;i++){z=(x+y)/2; if(s*(mm(z)-u)>0){x=z;}else{y=z;}}; return x;}
/* maximum: derivative positive then negative */
define rs(x,y){auto i,z; for(i=0;i<60;i++){z=(x+y)/2; if(dm(z)>0){x=z;}else{y=z;}}; return x;}
/* number of sign changes of dM on a 1000-point grid (sanity check only) */
define ns(x,y){auto i,s,o,m; o=0; m=0; for(i=1;i<1000;i++){s=1; if(dm(x+(y-x)*i/1000)<0){s=-1;}; if(o!=0){if(s!=o){m=m+1;}}; o=s;}; return m;}
/* P_b polynomial of line 931 and coefficients of line 935 */
define pb(n,b){auto l; l=bb+h-n/2; return (c*(1-n/2)-(dd(n)+e+b)*(1-n)*l)*(h+bb-n)*(1-al(n))+2*e*k*(bb-n)*l;}
define ff(t,b,n){return (1+t)^8*pb((n+bb*t)/(1+t),b);}
define co(b,n,s){
  auto i,j,w[],g[],o[],f
  for(i=0;i<=8;i++){w[i]=s*ff(i,b,n); g[i]=0; o[i]=0;}
  o[9]=0
  for(j=1;j<=8;j++){for(i=8;i>=j;i--){w[i]=w[i]-w[i-1];}}
  g[0]=1; f=1
  for(j=0;j<=8;j++){
    if(j>0){f=f*j;}
    for(i=0;i<=8;i++){o[i]=o[i]+w[j]*g[i]/f;}
    for(i=8;i>=1;i--){g[i]=g[i-1]-j*g[i];}
    g[0]=-j*g[0]
  }
  for(i=0;i<=8;i++){print "   coef t^",i," = ",o[i],"\n";}
  return 0
}
define ec(x,y,z){bb=x; h=y; c=z; a0=rf(bb-h/(1+r),bb); return a0;}
define show(){auto s
  print " n_all ",a0,"\n mu_all ",mm(a0)," mu_none ",mm(bb),"\n alpha ",al(a0)," Q ",qq(a0)," T ",tt(a0),"\n sign changes of dM ",ns(a0,bb),"\n"
  return 0}

print "== Table 1 economy, C\n"; x=ec(0.27,0.17,0.23); x=show(); nc=a0; ac=al(a0); tc=tt(a0)
s=rs(a0,bb); print " stationary ",s," M ",mm(s),"\n"
v=rm(0.631,s,bb); print " root at .631 ",v," pi ",rq(v)," q ",rq(v)*qq(v)," A ",jj(v),"\n"; aq=jj(v)
print " J at n_all, +25%,50%,75% ",jj(a0)," ",jj(a0+(bb-a0)/4)," ",jj(a0+(bb-a0)/2)," ",jj(a0+3*(bb-a0)/4),"\n"
print " J slope at n_all ",(jj(a0+10^-9)-jj(a0))/10^-9,"\n"
print " residual at .2003,.2004 ",fr(0.2003)," ",fr(0.2004),"\n alpha_C bounds ",(1-0.2004)*lo(0.2003)/c," ",(1-0.2003)*lo(0.2004)/c,"\n"
print " a at endpoints of I ",al(bb-h/(1+r))," ",al(bb),"\n"
print " Bernstein-type coefficients, C (b=.635,n0=.2003,s=-1)\n"; x=co(0.635,0.2003,-1)
print "== Table 1 economy, O\n"; x=ec(0.21,0.17,0.23); x=show(); no=a0; ao=al(a0)
s=rs(a0,bb); print " stationary ",s," M ",mm(s),"\n"
v=rm(0.708,a0,s); print " middle root at .708 ",v," pi ",rq(v)," A ",jj(v),"\n"; am=jj(v)
print " residual at .1132,.1134 ",fr(0.1132)," ",fr(0.1134),"\n alpha_O bounds ",(1-0.1134)*lo(0.1132)/c," ",(1-0.1132)*lo(0.1134)/c,"\n"
print " a at endpoints of I ",al(bb-h/(1+r))," ",al(bb),"\n"
print " Bernstein-type coefficients, O (b=.650,n0=.1132,s=+1)\n"; x=co(0.650,0.1132,1)
print " R_A at .708: low ",ac-ao," mid ",ac-am," high ",ac,"\n Beijing: ",0.6*(ac-ao)-0.12," ",0.6*(ac-am)-0.12," ",0.6*ac-0.12,"\n"
print " R_A at .631 ",aq,"\n"
print " V_C at .64 ",ac*(0.64-tc)," Washington both margins ",2*(0.21-nc)-ac*(0.64-tc)," second only ",0.21-nc-ac*(0.64-tc),"\n"
print " mu* ",tc+2*(0.21-nc)/ac," renewals only ",tc+(0.21-nc)/ac,"\n"
print " region lower bound ",2*0.0096-0.237*0.65+0.763*0.18," D(.2003) ",dd(0.2003),"\n"
print "== Table 3 economy, C\n"; x=ec(0.29,0.24,0.28); x=show(); nb=a0; ab=al(a0); tb=tt(a0); s=rs(a0,bb); print " stationary ",s," M ",mm(s),"\n"
print "== Table 3 economy, O\n"; x=ec(0.25,0.24,0.28); x=show(); s=rs(a0,bb); print " stationary ",s," M ",mm(s),"\n"
print " Beijing D ",0.6*ab-0.12," P ",0.6*(ab-al(a0))-0.12,"\n Washington B ",2*(0.25-nb)-ab*(0.61-tb)," total ",2*(0.25-nb)-ab*(0.61-tb)-0.08,"\n"
print " world C ",(0.29+nb)/2," P ",(0.25+a0)/2," limiting fraction ",(0.25-nb)/(0.29-nb),"\n"
print "== Induced demand, C\n"; x=ec(0.628,0.50,0.50); x=show()
print "== Induced demand, O\n"; x=ec(0.56,0.50,0.50); x=show()
print "== A.5 pair 80/83 (e=.05, mu=.56)\n"; bb=0.84;h=0.80;c=0.3968
print " C .80: L ",lo(0.8)," a ",al(0.8)," T ",tt(0.8)," Q ",qq(0.8),"\n C .83: L ",lo(0.83)," T ",tt(0.83),"\n C .84: a ",al(0.84)," T ",tt(0.84),"\n"
bb=0.83; print " O .80: L ",lo(0.8)," a ",al(0.8)," T ",tt(0.8),"\n O .83: L ",lo(0.83)," T ",tt(0.83),"\n"
print " density test: lhs ",0.48*0.1," rhs ",0.5*(k-0.1)*(3*k-0.2)/(2*k*10),"\n"
```
