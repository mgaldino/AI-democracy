# Editor's mechanical checks

Script `check_editor.py`. Section A is exact. The others use floating point.
Failures: 0

## A. Closed schedule in Table 1's economy (exact, D-08 and X-03)

- PASS · polynomial equals (T_C - k)(1 - n)(B_C + h - n/2) at 25 rational points
- PASS · forced closed share in (0.2003, 0.2004)
- PASS · forced open share in (0.1132, 0.1134)
- lowest feasible closed share = 0.115455, above the forced open share, so L274's extension applies at that root
- PASS · T_C < 0.585 on [lowest closed share, 0.2004], all demand there for every mu in [0.635, 0.650]
- PASS · T_C < 0.585 also on [0.1132, lowest closed share] by the formula itself
- PASS · T_C < 0.59 on [lowest closed share, 0.21], all demand at every feasible open share at mu = 0.64
- T_C(0.21) = 0.5898698; margin to 0.59 = 0.0001302; full coverage of I_O needs mu > 0.639870
- T_C(0.2004) = 0.581369, T_O(0.2004) = 0.744705, band at mu = 0.64 is [0.59, 0.69]

## B. Commitment benchmark (D-01)

- PASS · Table 1, mu = 0.64: complete deterrence with unique shares · closed [0.2003], open [0.21], bound to ordinary service [0.27]
- PASS · Table 1, mu = 0.64: closed < release < commitment · 0.4146, 0.4200, 0.5400; share of commitment gain recovered 4.3%
- PASS · Table 1, mu = 0.64: commitment beats release by (m1+m2)d
- PASS · A.4 market: complete deterrence with unique shares · closed [0.5], open [0.52], bound to ordinary service [0.55]
- PASS · A.4 market: closed < release < commitment · 1.0133, 1.0400, 1.1000; share of commitment gain recovered 30.8%
- PASS · A.4 market: commitment beats release by (m1+m2)d

## B2. All six comparisons of Proposition 3 in Table 1's economy, mu = 0.64 (D-08, X-03)

- PASS · one share under each rule · closed [0.200343], discretion [0.21], schedule [0.113286], prior rule [0.113286]
- PASS · (1) retention under the prior rule · Beijing -0.062712
- PASS · (2) retention under the closed schedule · Beijing -0.062712, alignment 0.141226
- PASS · (3) release under discretion · Beijing +0.022024
- PASS · (4) American share rises
- PASS · (5) expected alignment falls · 0.236706 to 0.000000
- PASS · (6) Washington gains · +0.005425
- frequency of demands at the schedule's share = 1.000; it equals one at every open share, so the schedule never varies here

## C. Which ingredients Proposition 3 and the single-pair claim need (D-02)

- PASS · A.4 market, r = 0.1, half-width 0.01: all six comparisons · E_C [0.5], E_O [0.52], schedule [0.4663]
- PASS · A.4 market, r = 0.1, half-width 0.0: all six comparisons · E_C [0.5], E_O [0.52], schedule [0.4578]
- PASS · A.4 market, r = 0.0, half-width 0.0: all six comparisons · E_C [0.4965], E_O [0.52], schedule [0.4532]
- PASS · A.4 market, r = 0.0, half-width 0.01: all six comparisons · E_C [0.4965], E_O [0.52], schedule [0.4649]
- PASS · no exceptions: expansion with the same decisions at both bases · E_C [0.7208, 0.8267, 0.9], E_O [0.7148, 0.8038, 0.895]

## D. Sufficient conditions sketched by the design reader (D-03), p = 1, r = 0, beta = mu

- PASS · random markets meeting the conditions on shares and thresholds have the claimed unique share under each rule · 400 markets, 0 exceptions, seed 20261231

## E. Other claims checked by computation (D-04, D-11, X-01, T-10)

- D-04: largest weight on US profit at which Beijing still pays, Table 1 mu = 0.64: 0.156; A.4: 0.387
- PASS · X-01: a_O < a_C and T_O > T_C at a common share with a_O < 1 · 7655 markets tested out of 20,000 draws
- PASS · T-10: 80/83 example has three shares under each policy · E_C [0.8, 0.8138, 0.84], E_O [0.7893, 0.8205, 0.83]
- PASS · D-11: induced-demand economy has unique shares · [0.628], [0.47324]
- PASS · D-11: partner gains at mu = 0.64 and loses in the induced-demand economy · 0.144, -0.115
