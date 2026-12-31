# Recomputation of the appendix constructions

Script: `check_appendix.py`. Checks: 155. Failures: 0.

| Block | Item | Printed or claimed | Recomputed | Result |
|---|---|---|---|---|
| A.1/A.2 | q=(2+r)(B-n)/(B+h-n) inverts n=B-h f_r(q) | holds | True | pass |
| A.2 | P^req formula | holds | True | pass |
| A.2 | P^act interior formula | holds | True | pass |
| A.5 | required risk reduction = k h d/((h+t)(h+t-d)) | holds | True | pass |
| A.5 | T_O-T_C = D d/(a(l-d)) | holds | True | pass |
| A.5 | h+t = k h/(k-q) | holds | True | pass |
| A.5 | 1+n(k-q)/(2kh) at n/h=(k-2q)/(k-q) is (3k-2q)/(2k) | holds | True | pass |
| A.7 | P_b = (M-b)(h+B-n)Q l | holds | True | pass |
| A.2 funded gain | T_C<25 on I_C | holds | max T = 7.6584 | pass |
| A.2 funded gain | T_O<25 on I_O | holds | max T = 8.06206 | pass |
| A.2 funded gain | q_C(0.20) | 0.916 | 0.916 | pass |
| A.2 funded gain | closed root below 0.20 and open root above 0.22 | holds | E_C=['0.16129', '0.205003', '0.287923'], E_O=['0.137738', '0.2086', '0.267805'] | pass |
| A.2 funded gain | R_A > K/v = 0.02 in that pair | holds | R_A = 0.0414509 | pass |
| A.5 80/83 example | L_C(.80) | 0.992 | 0.992 | pass |
| A.5 80/83 example | a_C(.80) | 0.50 | 0.5 | pass |
| A.5 80/83 example | T_C(.80) | 0.48 | 0.48 | pass |
| A.5 80/83 example | q_C(.80) | 0.10 | 0.1 | pass |
| A.5 80/83 example | L_O(.80) | 0.984 | 0.984 | pass |
| A.5 80/83 example | L_O(.83) | 1.00845 | 1.00845 | pass |
| A.5 80/83 example | L_C(.83) | 1.01675 | 1.01675 | pass |
| A.5 80/83 example | D(.84) | 0.4872 | 0.4872 | pass |
| A.5 80/83 example | a_C(.84) | 0.41323 | 0.413225806 | pass |
| A.5 80/83 example | S_C(.80)=0, S_C(.84)=0, S_O(.83)=0 | holds | True | pass |
| A.5 80/83 example | frequencies agree across policies at .80 and .83 | holds | True | pass |
| A.5 80/83 example | multiplicity in both regimes | holds | E_C=['0.8', '0.813831', '0.84'], E_O=['0.789324', '0.820494', '0.83'] | pass |
| A.5 80/83 example | density bound, right side | 0.14524 | 0.145238095 | pass |
| A.5 80/83 example | density bound, left side | 0.048 | 0.048 | pass |
| A.4 Proposition 3 | n_C^all | 0.5 | 0.5 | pass |
| A.4 Proposition 3 | alpha_C | 0.6666666666666666666666666666666666666667 | 0.666666667 | pass |
| A.4 Proposition 3 | T_C(n_C^all) | 0.25 | 0.25 | pass |
| A.4 Proposition 3 | E_C={0.50} | holds | ['0.5'] | pass |
| A.4 Proposition 3 | E_O={0.52} | holds | ['0.52'] | pass |
| A.4 Proposition 3 | T_O(B_O)>0.28 | holds | 0.2871429 | pass |
| A.4 Proposition 3 | prior rule, n>0.44 and reduction <0.09 | holds | n=0.457798, A=0.600783, reduction=0.0658835 | pass |
| A.4 Proposition 3 | closed schedule, unique root in (0.466,0.467), 0.48<A<0.92*0.61 | holds | n=0.4662998, A=0.547126, reduction=0.11954 | pass |
| A.4 Proposition 3 | Washington's gain | 0.02666666666666666666666666666666666666667 | 0.0266666667 | pass |
| A.4 Proposition 3 | ceiling on first-period cost rise | 0.05128205128205128205128205128205128205128 | 0.0512820513 | pass |
| A.4 Proposition 3 | family at r=0: unique shares, room for K/v | holds | t=0.0535, reductions P=0.071514, S=0.12828 < alpha_C=0.66405 | pass |
| A.4 Proposition 3 | family at r=0.1: unique shares, room for K/v | holds | t=0.05, reductions P=0.065884, S=0.11954 < alpha_C=0.66667 | pass |
| A.4 Proposition 3 | family at r=0.5: unique shares, room for K/v | holds | t=0.039711, reductions P=0.05042, S=0.092213 < alpha_C=0.67419 | pass |
| A.4 Proposition 3 | family at r=2: unique shares, room for K/v | holds | t=0.022561, reductions P=0.027279, S=0.040994 < alpha_C=0.68618 | pass |
| A.4 Proposition 3 | family at r=20: unique shares, room for K/v | holds | t=0.0036813, reductions P=0.004276, S=0.004276 < alpha_C=0.69857 | pass |
| Table 1 | unique shares at mu=0.35 | holds | True | pass |
| Table 1 | n_C at 0.35 | 0.27 | 0.27 | pass |
| Table 1 | n_O at 0.35 | 0.21 | 0.21 | pass |
| Table 1 | supplier profit at 0.35 | -0.1200 | -0.12 | pass |
| Table 1 | Washington at 0.35 | -0.1200 | -0.12 | pass |
| Table 1 | Beijing at 0.35 | -0.1200 | -0.12 | pass |
| Table 1 | unique shares at mu=0.631 | holds | True | pass |
| Table 1 | n_C at 0.631 | 0.2159 | 0.215942073 | pass |
| Table 1 | n_O at 0.631 | 0.21 | 0.21 | pass |
| Table 1 | supplier profit at 0.631 | 0.0975 | 0.0975255063 | pass |
| Table 1 | Washington at 0.631 | -0.0208 | -0.0208229826 | pass |
| Table 1 | Beijing at 0.631 | 0.0054 | 0.00542194586 | pass |
| Table 1 | demand frequency at 0.631 | 0.8552 | 0.855241437 | pass |
| Table 1 | unique shares at mu=0.64 | holds | True | pass |
| Table 1 | n_C at 0.64 | 0.2003 | 0.200342592 | pass |
| Table 1 | n_O at 0.64 | 0.21 | 0.21 | pass |
| Table 1 | supplier profit at 0.64 | 0.1416 | 0.141598648 | pass |
| Table 1 | Washington at 0.64 | 0.0054 | 0.00542495688 | pass |
| Table 1 | Beijing at 0.64 | 0.0220 | 0.0220236685 | pass |
| Table 1 | unique shares at mu=0.68 | holds | True | pass |
| Table 1 | n_C at 0.68 | 0.2003 | 0.200342592 | pass |
| Table 1 | n_O at 0.68 | 0.21 | 0.21 | pass |
| Table 1 | supplier profit at 0.68 | 0.1416 | 0.141598648 | pass |
| Table 1 | Washington at 0.68 | -0.0040 | -0.00404328769 | pass |
| Table 1 | Beijing at 0.68 | 0.0220 | 0.0220236685 | pass |
| Table 1 | unique shares at mu=0.80 | holds | True | pass |
| Table 1 | n_C at 0.80 | 0.2003 | 0.200342592 | pass |
| Table 1 | n_O at 0.80 | 0.1133 | 0.113286158 | pass |
| Table 1 | supplier profit at 0.80 | -0.1381 | -0.138094949 | pass |
| Table 1 | Washington at 0.80 | -0.2047 | -0.204671464 | pass |
| Table 1 | Beijing at 0.80 | -0.0627 | -0.0627119321 | pass |
| Table 1 | three open shares at mu=0.708 | holds | ['0.113286', '0.143555', '0.21'] | pass |
| Table 1 | open share 0.1133 at mu=0.708 | 0.1133 | 0.113286158 | pass |
| Table 1 | open share 0.1436 at mu=0.708 | 0.1436 | 0.143555082 | pass |
| Table 1 | open share 0.21 at mu=0.708 | 0.21 | 0.21 | pass |
| Table 1 | alignment reduction at n_O=0.11329 | 0.0955 | 0.0954801131 | pass |
| Table 1 | alignment reduction at n_O=0.14356 | 0.1008 | 0.100782367 | pass |
| Table 1 | alignment reduction at n_O=0.21 | 0.2367 | 0.236706114 | pass |
| Table 1 | Washington opposes release at all three | holds | ['-0.1959', '-0.138', '-0.01067'] | pass |
| Table 5 | Table 1 C n^all | 0.200343 | 0.200342592 | pass |
| Table 5 | Table 1 C mu^all | 0.631320 | 0.631320232 | pass |
| Table 5 | Table 1 C mu^none | 0.610005 | 0.610004907 | pass |
| Table 5 | Table 1 C min M | 0.610005 | 0.610004907 | pass |
| Table 5 | Table 1 C max M | 0.631386 | 0.63138589 | pass |
| Table 5 | Table 1 O n^all | 0.113286 | 0.113286158 | pass |
| Table 5 | Table 1 O mu^all | 0.699856 | 0.699855972 | pass |
| Table 5 | Table 1 O mu^none | 0.709576 | 0.709575892 | pass |
| Table 5 | Table 1 O min M | 0.699856 | 0.699855972 | pass |
| Table 5 | Table 1 O max M | 0.713622 | 0.71362162 | pass |
| Table 5 | Table 3 C n^all | 0.190431 | 0.190430994 | pass |
| Table 5 | Table 3 C mu^all | 0.597440 | 0.597440351 | pass |
| Table 5 | Table 3 C mu^none | 0.577850 | 0.577850256 | pass |
| Table 5 | Table 3 C min M | 0.577850 | 0.577850256 | pass |
| Table 5 | Table 3 C max M | 0.597483 | 0.59748306 | pass |
| Table 5 | Table 3 O n^all | 0.120276 | 0.120276244 | pass |
| Table 5 | Table 3 O mu^all | 0.632857 | 0.632856908 | pass |
| Table 5 | Table 3 O mu^none | 0.626227 | 0.626227169 | pass |
| Table 5 | Table 3 O min M | 0.626227 | 0.626227169 | pass |
| Table 5 | Table 3 O max M | 0.636332 | 0.636331812 | pass |
| Table 3 | unique shares in A and B | holds | True | pass |
| Table 3 | share, A closed | 0.29 | 0.29 | pass |
| Table 3 | share, A open | 0.25 | 0.25 | pass |
| Table 3 | share, B closed | 0.1904 | 0.190430994 | pass |
| Table 3 | share, B prior rule | 0.1203 | 0.120276244 | pass |
| Table 3 | share, B open | 0.25 | 0.25 | pass |
| Table 3 | share, world closed | 0.2402 | 0.240215497 | pass |
| Table 3 | share, world prior | 0.1851 | 0.185138122 | pass |
| Table 3 | complete deterrence in B | holds | True | pass |
| Table 3 | alignment averted in B | 0.23939084 | 0.239390842 | pass |
| Table 3 | alignment under prior rule in B | 0.16244153 | 0.162441532 | pass |
| Table 3 | Beijing under discretion | 0.02363 | 0.0236345051 | pass |
| Table 3 | Beijing under prior rule | -0.07383 | -0.0738304141 | pass |
| Table 3 | Washington, sum | 0.02416 | 0.0241618053 | pass |
| Table 3 | loss from cutoff in B, closed | 0.08280 | 0.082796445 | pass |
| Table 3 | loss from cutoff in B, open | 0.09125 | 0.09125 | pass |
| A.7 induced demand | mu_C^all | 0.60893 | 0.608927 | pass |
| A.7 induced demand | mu_O^none | 0.59575 | 0.595751049 | pass |
| A.7 induced demand | sole shares B_C and n_O^all | holds | ['0.628', '0.473237'] | pass |
| A.7 induced demand | n_O^all | 0.47324 | 0.473237097 | pass |
| A.7 induced demand | expected alignment | 0.41051 | 0.410511227 | pass |
| A.7 first sale | mu* | 0.662919 | 0.662918533 | pass |
| A.7 first sale | gain without first margin | -0.00423 | -0.00423245155 | pass |
| A.7 first sale | gain with first margin | 0.00542 | 0.00542495688 | pass |
| Prop. 4(b) | Table 1 C, mu=0.61: M-curve and residual give the same set | holds | 1 from M, 1 from residual | pass |
| Prop. 4(b) | Table 1 C, mu=0.62: M-curve and residual give the same set | holds | 1 from M, 1 from residual | pass |
| Prop. 4(b) | Table 1 C, mu=0.6313: M-curve and residual give the same set | holds | 1 from M, 1 from residual | pass |
| Prop. 4(b) | Table 1 C, mu=0.63135: M-curve and residual give the same set | holds | 3 from M, 3 from residual | pass |
| Prop. 4(b) | Table 1 C, mu=0.64: M-curve and residual give the same set | holds | 1 from M, 1 from residual | pass |
| Prop. 4(b) | Table 1 C: 0<a<1 on I | holds | True | pass |
| Prop. 4(b) | Table 1 O, mu=0.69: M-curve and residual give the same set | holds | 1 from M, 1 from residual | pass |
| Prop. 4(b) | Table 1 O, mu=0.70: M-curve and residual give the same set | holds | 3 from M, 3 from residual | pass |
| Prop. 4(b) | Table 1 O, mu=0.705: M-curve and residual give the same set | holds | 3 from M, 3 from residual | pass |
| Prop. 4(b) | Table 1 O, mu=0.711: M-curve and residual give the same set | holds | 3 from M, 3 from residual | pass |
| Prop. 4(b) | Table 1 O, mu=0.72: M-curve and residual give the same set | holds | 1 from M, 1 from residual | pass |
| Prop. 4(b) | Table 1 O: 0<a<1 on I | holds | True | pass |
| Prop. 4(b) | Table 3 O, mu=0.62: M-curve and residual give the same set | holds | 1 from M, 1 from residual | pass |
| Prop. 4(b) | Table 3 O, mu=0.6265: M-curve and residual give the same set | holds | 1 from M, 1 from residual | pass |
| Prop. 4(b) | Table 3 O, mu=0.63: M-curve and residual give the same set | holds | 1 from M, 1 from residual | pass |
| Prop. 4(b) | Table 3 O, mu=0.634: M-curve and residual give the same set | holds | 3 from M, 3 from residual | pass |
| Prop. 4(b) | Table 3 O, mu=0.64: M-curve and residual give the same set | holds | 1 from M, 1 from residual | pass |
| Prop. 4(b) | Table 3 O: 0<a<1 on I | holds | True | pass |
| Prop. 4(b) | 80/83 C, mu=0.50: M-curve and residual give the same set | holds | 1 from M, 1 from residual | pass |
| Prop. 4(b) | 80/83 C, mu=0.56: M-curve and residual give the same set | holds | 3 from M, 3 from residual | pass |
| Prop. 4(b) | 80/83 C, mu=0.70: M-curve and residual give the same set | holds | 1 from M, 1 from residual | pass |
| Prop. 4(b) | 80/83 C: 0<a<1 on I | holds | True | pass |
| Prop. 4(b) | 80/83 O, mu=0.50: M-curve and residual give the same set | holds | 3 from M, 3 from residual | pass |
| Prop. 4(b) | 80/83 O, mu=0.56: M-curve and residual give the same set | holds | 3 from M, 3 from residual | pass |
| Prop. 4(b) | 80/83 O, mu=0.70: M-curve and residual give the same set | holds | 1 from M, 1 from residual | pass |
| Prop. 4(b) | 80/83 O: 0<a<1 on I | holds | True | pass |
| A.7 region | alpha brackets | holds | 0.236706, 0.141226 | pass |
| A.7 region | Washington bound | 0.00249 | 0.00249 | pass |
| A.7 region | policy C: degree <=8 and nine positive coefficients | holds | min coef = 0.0001830 | pass |
| A.7 region | policy O: degree <=8 and nine positive coefficients | holds | min coef = 0.001764 | pass |
