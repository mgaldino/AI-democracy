# Code review: check_editor.py and build_adjudication.py

Reviewer role only. Neither script was run, imported or edited. Checks were made by reading both files against the frozen manuscript (SHA-256 `297e9d0addda...`) and with independent computations in a scratch folder.

# Part 1. check_editor.py

## Summary

Every formula matches the manuscript, and my independent computations reproduce every claim the script tests. I expect all checks to PASS, in well under a few minutes. Two PASS lines need a one-line fix before they are quoted as evidence: one cannot fail, and one prints a sample size that is not the number of cases tested. Neither changes a verdict.

## (a) Blocking

**B1. L205, "commitment beats release by (m1+m2)d": cannot fail.** L202 sets `release = 2*b["O"]` and `commit = 2*b["C"]`. L205 then tests that their difference is `2*(b["C"]-b["O"])`, an identity for any parameters. The claim is true, but this PASS is no evidence for it. L201-203 also assume, without testing, that every administration demands at the closed share and none does after release. Fix: get all three shares from the adoption equation. Add the half-width to the tuples (`.05` for Table 1, `.01` for A.4) and replace L200-202 and L205 with

```python
f_c = uniform_freq(lambda s: eco.threshold("C", s), mu, e)
f_o = uniform_freq(lambda s: eco.threshold("O", s), mu, e)
closed_set, open_set, bound = eco.roots("C", f_c), eco.roots("O", f_o), eco.roots("C", lambda _s: 0.0)
check(f"{name}: complete deterrence with unique shares",
      len(closed_set) == len(open_set) == len(bound) == 1 and f_c(closed_set[0]) == 1 and f_o(open_set[0]) == 0)
n = closed_set[0]
closed = 2 * n + eco.effort("C", n) * (mu - eco.threshold("C", n))
release, commit = 2 * open_set[0], 2 * bound[0]
check(f"{name}: commitment beats release by (m1+m2)d", abs(commit - release - 2 * (eco.b["C"] - eco.b["O"])) < 1e-12)
```

My own solver gives unique shares (0.200343, 0.21, 0.27) and (0.50, 0.52, 0.55), with frequencies 1 and 0, so the corrected checks should pass.

**B2. L286, X-01: "20,000 draws" is not the number tested.** The `continue` at L280-284 drops most draws. Replaying the same seed and draw order, 11,965 have an empty overlap, 380 have a_O = 1, and 7,655 are tested. The check would also pass if none were tested. Fix: set `tested = 0` at L274, add `tested += 1` before L285, and use `check(..., bad == 0 and tested >= 5000, f"{tested} markets tested out of 20,000 draws")`.

## (b) Non-blocking

1. **Section A covers only part of D-08 and X-03.** It certifies that the closed schedule demands for sure. It never computes the schedule's share, alignment, Beijing's net gain or the six comparisons, and `simplified_baseline` does so only for A.4. Add to `other_findings`, after L271, a check with `f_c`, `f_o` at mu = .64, e = .05, `schedule = lambda s: f_c(max(s, eco.interval("C")[0]))` and K/v = .20: one root each, schedule root equal to `eco.forced("O")`, `a_c - a_s < .20 < a_c`, share up, Washington better off. My values: shares 0.200343, 0.21, 0.113286; schedule alignment 0.141226; Beijing -0.062712 under the schedule and +0.022024 under discretion; Washington +0.00542. All six hold.
2. **L107** tests the polynomial at one point and one sign, while its label is general. Replace with the exact identity `poly_eval(excess(k), n) == (threshold(bc, n) - k) * (1 - n) * (bc + h - n / 2)` for several n and k.
3. **L264** says "the conditions", but the K/v line of D-03 is not sampled. Say "the conditions on mu, B_O and Washington's gain". In L263, `a_c - a_o < a_c` and `nc < bo` are always true at that point and can go.
4. **L221** would pass vacuously if the prior rule had no root. This cannot happen here because the residual is continuous, but add `ok &= bool(prior_roots)`.
5. **L210** loops over three cases and omits (r = .10, e = .01), the paper's own A.4 market. Add it as an anchor.
6. **L268** "Remaining computable claims" is too broad. D-10 and the D-04 bound at mu = 0.631 are not computed. I get 0.0556 for the latter, as the referee says.
7. **L316** writes only at the end. After an exception, an old results file would survive. Delete it at the start of `main`.
8. **L118** relies on T_C increasing on [lowest closed share, 0.21]. True at 2,001 exact rational points, but the script does not check it.
9. Style: `np` as a share name, long lines at L204, L225, L273, L290, and `roots` evaluates each grid point twice.

## (c) Verified as correct

- **Formulas**: I_j, S(n), L_j, a_j, T_j, p, D, Q_j, demand frequency f, closed schedule f_C(max(n, lowest closed share)), Pi_j, U_j = (m1+m2)n + V_j, V_j = 0 with no demand, V_C = a_C(mu - T_C) when all demand, K = 0.12, K/v = 0.20 and 0.40.
- **Discounting**: as in the manuscript (L98, L505), r enters only the adoption equation and I_j. L_j, Washington, Beijing and suppliers are undiscounted. The partner's welfare is not defined in the manuscript; the script labels its measure as undiscounted. Both signs in D-11 survive discounting the second date at 10% (-0.103 and +0.135) and counting renewal only (-0.139 and +0.096).
- **`excess`**: exactly (T_C - k)(1 - n)(B_C + h - n/2). Both factors are positive for 0 < n < 1, so the sign is right wherever effort is below 1, as it is throughout Table 1's economy.
- **`poly_mul`, `poly_sub`, `bernstein`, `negative_on`, `forced_residual`**: correct. My own exact version certifies the three bounds at L111-116 and rejects a false one (0.585 up to 0.21).
- **`roots`**: jumps of a step frequency are dropped, the upper corner is added once because the residual there is exactly zero when nobody demands, and no duplicates arise. The missed-tangency limit is disclosed in the docstring.
- **`characterization`**: samples the conditions of D-03 other than K/v. Replay gives 400 markets after 2,510 draws and no exception.
- **`simplified_baseline`**: all six comparisons hold in the three cases. The no-exceptions example has shares {0.7208, 0.8267, 0.9} and {0.7148, 0.8038, 0.895}.
- **T-10 and D-11**: {0.8, 0.8138, 0.84}, {0.7893, 0.8205, 0.83}; shares 0.628 and 0.47324; partner +0.144 and -0.115.
- **Anchors**: the same formulas reproduce all five rows of Table 1 and the forced shares and endpoint thresholds of Table 5 for both economies, including Table 3's.

## (d) Not verified

- The script's actual output and exact running time, since it was not run.
- Uniqueness of roots beyond grid scans, except where the manuscript proves it.
- The extrema of M in Table 5 and the certificates at L921-939, which the script does not use.

## (e) Grade: B

A once B1 and B2 are fixed. Strengths: exact arithmetic where the margin is thin (0.00013 at n = 0.21), fixed seeds, no dependency on referee code, non-zero exit on failure, stated limits.

# Part 2. build_adjudication.py

## Verdict: no blocking problems. Grade: A

1. **Table parsing: correct.** All 53 rows have exactly seven pipes, so no cell contains one, and column 4 is the criticism in all three reports. A cell containing " | " would raise an error; a bare pipe would stay in the cell verbatim.
2. **Missing or duplicated decisions: caught** (L61). Now: 53 rows, 53 matching decisions, plus E-01 to E-03.
3. **Counts and hashes: correct.** 56 findings: 45 confirmed, 11 partial, 0 refuted, 0 unresolved, 9 held. Frozen copy, live manuscript and contract share one hash; the gate status is PASS.
4. **Schema: satisfied.** A record I assembled separately from the same inputs, with the same field mapping, passes `validate_adjudication.py`. The Markdown has the seven required sections in order.
5. **Files written: only `adjudication.json` and `adjudication.md`** (L120, L158), overwritten without warning.

Non-blocking:

- **L46**: a finding ID repeated within a report would silently overwrite the first row, although the docstring promises exactly one decision per finding. Raise if `cells[0] in rows`. None is repeated now.
- **L62**: for a duplicated decision the message shows an empty set. Print the repeated IDs.
- **L105**: `stale` is fixed at False and a gate status other than PASS does not stop the script. The validator would catch the latter. Add `if contract["gate"]["status"] != "PASS": raise`.
- **Order of work**: nine decisions cite `check_editor.py`, which had no results file when I reviewed it. Run it first and require `Failures: 0`.
- **L133-134**: the list of overlapping findings omits pairs the decisions themselves note: D-14/T-21, X-04/T-16, X-06/T-02, X-17/T-06.
- **L124**: the title says three reports, but E-01 to E-03 come from the contract's section reads and are the editor's wording.

# Part 3. Content of adjudication_decisions.json

I compared `defect` and `refute` in all 56 entries with the cited lines. No status needs to change. These entries say something the lines do not:

| Entry | Problem | Fix |
|---|---|---|
| X-08 | Says the partner's objective "is displayed at L528". It is inline there, not displayed. | "is written inline at L528" |
| D-03 (refute) | Presents L287-L291 as an exact condition for Washington's preference. Those lines cover complete-deterrence pairs only. The general condition is at L206. | Add the scope and cite L206 |
| X-18 | Says Tables 1 and 4 lack the space after the caption. Table 2 (L248-249) and Table 5 (L886-887) lack it too, so the fix would be incomplete. L533 is cited but has no "I", "we" or "us"; the referee cited it for a sentence that starts with a symbol. | Add Tables 2 and 5; drop L533 or state its point |
| D-08 (checks) | The statement is true, but section A of `check_editor.py` does not test "all six comparisons". | Add the check in Part 1 (b)1, or narrow the citation |

Smaller points:

- **T-02**: "four remarks". I count five (L344, L346, L354, L362, L369). "Several" is safer.
- **T-04**: "forced 8" misses the capitalized use in the caption of Table 5 (L886). L228 is cited in the text but not in `loc`.
- **T-15 (checks)**: "admissible" also appears at L659, L716, L718 and L798. The three lines listed are those in the body.
- **D-02 (why)**: 'the failure of the converse' is in quotation marks but is not the referee's wording, which is "The failure of Proposition 2's converse".

Author decisions cited as evidence. Found in the project plans: keeping exceptions, 18 December (D-02); notation, 31 December, with no mention of R, R_A or J (X-12); the paper's centre (X-09); the common units added after a report (T-21). Not found as stated: approval of the order "every pair, then some pair" (D-05, X-06). The closest records keep the order of results and the contrast between possible and guaranteed shares. I did not trace the record behind D-04. Page numbers in the PDF were not checked. For T-13 and T-14 I inspected the live figure files, not the PDF pages.
