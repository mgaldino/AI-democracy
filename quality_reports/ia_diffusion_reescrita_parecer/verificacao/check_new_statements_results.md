# Results of check_new_statements.py

Seed 20261231. Python 3.15.0. 85 checks, 0 failures.

## Electoral distributions

- PASS: uniform
- PASS: triangular
- PASS: split
- PASS: skewed
- PASS: arcsine

## S1. Same-share comparisons (exact fractions)

- Draws by case: a_C equals one: 1081; a_O close to one: 1055; cap binds in C: 1079; control a_O = 1: 1105; control p = 0: 1533; empty overlap, skipped: 13068; interior: 1079; strict fall in frequency: 305
- PASS: D > 0 (violations: 0)
- PASS: Q_O > Q_C (violations: 0)
- PASS: T_O > T_C (violations: 0)
- PASS: a_O < a_C (violations: 0)
- PASS: control a_O = 1 does not collapse (violations: 0)
- PASS: control p = 0 does not collapse (violations: 0)
- PASS: loss difference is n d (violations: 0)
- PASS: pi_O <= pi_C (violations: 0)
- PASS: case 'interior' was exercised (1079 draws)
- PASS: case 'cap binds in C' was exercised (1079 draws)
- PASS: case 'a_C equals one' was exercised (1081 draws)
- PASS: case 'a_O close to one' was exercised (1055 draws)
- PASS: case 'control a_O = 1' was exercised (1105 draws)
- PASS: case 'control p = 0' was exercised (1533 draws)

## S2. A class with closed-form conditions

### Random search

| r | economies | attempts | wrong shares | failed comparisons | failed threshold formulas | failed U_O = (m1+m2)B_O |
|---|---|---|---|---|---|---|
| 0 | 200 | 592 | 0 | 0 | 0 | 0 |
| 0.1 | 200 | 508 | 0 | 0 | 0 | 0 |
| 1 | 200 | 411 | 0 | 0 | 0 | 0 |
| 10 | 200 | 333 | 0 | 0 | 0 | 0 |
| 1000 | 200 | 223 | 0 | 0 | 0 | 0 |

- PASS: every economy in the class behaves as stated
- PASS: the target number of economies was reached at every rate
- PASS: draws satisfy the conditions as coded independently (outside: 0)
- PASS: (iii) is necessary
- PASS: (iv) is necessary (685 economies tested)

### The economy at r = 0.10

- PASS: n_C^all is exactly 1/2
- PASS: alpha_C = 2/3 and T_C = 1/4
- PASS: n_O^all lies in (0.4577, 0.4578)
- PASS: bounds on c
- PASS: (i), first part, from the bracket (T_C(0.4577) = 0.265238)
- PASS: (i), second part (T_O(B_O) = 0.287143)
- PASS: (ii)
- PASS: (iii), from the bracket
- PASS: (iv), Washington gains 2/75
- PASS: equilibrium sets of the example (closed [0.5], prior [0.4577977921756994], schedule [0.4577977921756994], discretion [0.52])
- PASS: negative control: with e = 0.01 condition (i) fails and the schedule share moves to (0.466, 0.467) (schedule [0.4662997639865426])

### A member of the class at every rate

- PASS: r = 0 (n_C = 0.496500, n_O^all = 0.450098, B_O = 0.517900)
- PASS: r = 0.05 (n_C = 0.498312, n_O^all = 0.454112, B_O = 0.518987)
- PASS: r = 0.1 (n_C = 0.500000, n_O^all = 0.457798, B_O = 0.520000)
- PASS: r = 0.5 (n_C = 0.510289, n_O^all = 0.479228, B_O = 0.526173)
- PASS: r = 1 (n_C = 0.518348, n_O^all = 0.494953, B_O = 0.531009)
- PASS: r = 3 (n_C = 0.532457, n_O^all = 0.520663, B_O = 0.539474)
- PASS: r = 5 (n_C = 0.537849, n_O^all = 0.529964, B_O = 0.542710)
- PASS: r = 10 (n_C = 0.543124, n_O^all = 0.538812, B_O = 0.545875)
- PASS: r = 100 (n_C = 0.549219, n_O^all = 0.548749, B_O = 0.549532)
- PASS: r = 1000 (n_C = 0.549921, n_O^all = 0.549873, B_O = 0.549953)

## S3. Table 1's economy

### Exact bounds

- PASS: n_C^all in (0.2003, 0.2004)
- PASS: n_O^all in (0.1132, 0.1134)
- PASS: a_C increases on its bracket
- PASS: a_O increases on its bracket
- PASS: 0.23668 < alpha_C < 0.23674
- PASS: 0.14115 < alpha_O < 0.14133
- PASS: n_O^all lies below the lowest feasible closed share 127/1100
- PASS: T_C(lo_C) < 0.5322 (0.532141)
- PASS: T_C <= 0.585 on [lo_C, 0.204] (11 subintervals)
- PASS: S_C < 0 on [0.204, 0.27] for mu >= 0.635 (30 subintervals)
- PASS: chord and tangent used by hand
- PASS: negative discriminant of the minorizing quadratic (-4.756e-04)
- PASS: schedule residual < 0 on [0.204, 0.21] for mu >= 0.635 (1 subintervals; T_C(0.21) = 0.589870)
- PASS: S_O > 0 on [0.1132, 0.21) for mu <= 0.650 (4 subintervals)
- PASS: no demand at B_O (T_O(B_O) = 0.759576)
- PASS: comparisons 1 and 2 (< 0.095586)
- PASS: comparisons 3 and 5 (> 0.236683)
- PASS: comparison 4
- PASS: comparison 6 (T_C increases on the bracket) (gain > 0.002932)

### Floating-point scan

- PASS: all four sets are singletons (31 means)
- PASS: schedule and prior rule give the same share, risk and alignment
- PASS: retention under prior rule at K/v in {0.12, 0.23} (smallest margin 0.024520)
- PASS: retention under closed schedule at K/v in {0.12, 0.23} (smallest margin 0.024520)
- PASS: release under discretion at K/v in {0.12, 0.23} (smallest margin 0.006706)
- PASS: higher American share at K/v in {0.12, 0.23} (smallest margin 0.009657)
- PASS: lower alignment at K/v in {0.12, 0.23} (smallest margin 0.236706)
- PASS: Washington gains at K/v in {0.12, 0.23} (smallest margin 0.003058)

## S4. Commitment to ordinary service

- PASS: Table 1, mu = 0.64: payoffs under complete deterrence and commitment (retained 0.414575, released 0.420000, committed 0.540000)
- PASS: Table 1, mu = 0.68: payoffs under complete deterrence and commitment (retained 0.424043, released 0.420000, committed 0.540000)
- PASS: S2 example: payoffs under complete deterrence and commitment (retained 1.013333, released 1.040000, committed 1.100000)
- PASS: with secure access firm x starts American exactly when x < B_j (4000 exact firm draws)
- PASS: with secure access every firm repeats its supplier
- Beijing: alignment is zero with closed weights and nonnegative after release, so its gross benefit is at most zero, below K > 0. It retains.

## S5. Partner's payoff

- PASS: formula equals firm-by-firm accounting (exact) (3000 draws, effort capped at one in 655)
- PASS: the marginal firm lowers the undiscounted sum by r(B_j - n_j) (exact)

| Economy | n_C | n_O | pi_C | pi_O | fallback | selection | demands | change |
|---|---|---|---|---|---|---|---|---|
| Table 1, mu = 0.35 | 0.270000 | 0.210000 | 0.000000 | 0.000000 | 0.091200 | 0.000000 | 0.000000 | 0.091200 |
| Table 1, mu = 0.631 | 0.215942 | 0.210000 | 0.855241 | 0.000000 | 0.091200 | 0.002922 | 0.042203 | 0.136325 |
| Table 1, mu = 0.64 | 0.200343 | 0.210000 | 1.000000 | 0.000000 | 0.091200 | 0.004852 | 0.047999 | 0.144051 |
| Table 1, mu = 0.68 | 0.200343 | 0.210000 | 1.000000 | 0.000000 | 0.091200 | 0.004852 | 0.047999 | 0.144051 |
| Table 1, mu = 0.80 | 0.200343 | 0.113286 | 1.000000 | 1.000000 | 0.091200 | -0.004501 | 0.017811 | 0.104509 |
| A.7 induced demand, mu = 0.60 | 0.628000 | 0.473237 | 0.000000 | 1.000000 | 0.055216 | -0.007528 | -0.163126 | -0.115438 |

- PASS: Table 1, mu = 0.35: unique shares, both routes agree, value as in the notes (direct 0.091200000, expected 0.091200)
- PASS: Table 1, mu = 0.631: unique shares, both routes agree, value as in the notes (direct 0.136325052, expected 0.136325)
- PASS: Table 1, mu = 0.64: unique shares, both routes agree, value as in the notes (direct 0.144051136, expected 0.144051)
- PASS: Table 1, mu = 0.68: unique shares, both routes agree, value as in the notes (direct 0.144051136, expected 0.144051)
- PASS: Table 1, mu = 0.80: unique shares, both routes agree, value as in the notes (direct 0.104509238, expected 0.104509)
- PASS: A.7 induced demand, mu = 0.60: unique shares, both routes agree, value as in the notes (direct -0.115437548, expected -0.115438)
