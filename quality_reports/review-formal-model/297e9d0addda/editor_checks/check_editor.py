"""Editor's mechanical checks of reviewer findings on AI Diffusion (ia-diffusion-v2.1).

Written from the formulas in the manuscript (L133-160, L176, L204, L274, L643), without
importing reviewer or project code. Standard library only. Writes check_editor_results.md
next to this file. Exits with status 1 if any check fails.

Section A uses exact rational arithmetic. The other sections use floats: equilibrium shares
come from sign changes of the residual on a grid followed by bisection, so a tangency or two
roots in one grid cell would be missed.
"""
from __future__ import annotations

import random
import sys
from collections.abc import Callable
from fractions import Fraction as Fr
from math import comb
from pathlib import Path

SEED = 20261231
Fn = Callable[[float], float]
lines: list[str] = []
failures: list[str] = []


def section(title: str) -> None:
    lines.extend(["", f"## {title}", ""])


def check(label: str, ok: bool, detail: str = "") -> None:
    lines.append(f"- {'PASS' if ok else 'FAIL'} · {label}" + (f" · {detail}" if detail else ""))
    if not ok:
        failures.append(label)


def note(text: str) -> None:
    lines.append(f"- {text}")


# --- A. Exact arithmetic: closed schedule in Table 1's economy -----------------------------

def poly_mul(p: list[Fr], q: list[Fr]) -> list[Fr]:
    out = [Fr(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            out[i + j] += a * b
    return out


def poly_sub(p: list[Fr], q: list[Fr]) -> list[Fr]:
    size = max(len(p), len(q))
    p, q = p + [Fr(0)] * (size - len(p)), q + [Fr(0)] * (size - len(q))
    return [a - b for a, b in zip(p, q)]


def poly_eval(p: list[Fr], x: Fr) -> Fr:
    acc = Fr(0)
    for a in reversed(p):
        acc = acc * x + a
    return acc


def bernstein(p: list[Fr], lo: Fr, hi: Fr) -> list[Fr]:
    """Bernstein coefficients of p on [lo, hi]. All negative implies p < 0 on [lo, hi]."""
    shifted, power = [Fr(0)], [Fr(1)]
    for a in p:  # p(lo + (hi - lo) t) in powers of t
        shifted = poly_sub(shifted, [-a * b for b in power])
        power = poly_mul(power, [lo, hi - lo])
    deg = len(p) - 1
    shifted = shifted[: deg + 1]
    return [sum((Fr(comb(i, k), comb(deg, k)) * shifted[k] for k in range(i + 1)), Fr(0)) for i in range(deg + 1)]


def negative_on(p: list[Fr], lo: Fr, hi: Fr, depth: int = 30) -> bool:
    """Certify p < 0 on [lo, hi] by subdivision. False means not certified."""
    if max(poly_eval(p, lo), poly_eval(p, hi)) >= 0:
        return False
    if all(b < 0 for b in bernstein(p, lo, hi)):
        return True
    if depth == 0:
        return False
    mid = (lo + hi) / 2
    return negative_on(p, lo, mid, depth - 1) and negative_on(p, mid, hi, depth - 1)


def exact_closed_schedule() -> None:
    section("A. Closed schedule in Table 1's economy (exact, D-08 and X-03)")
    bc, bo, h, c, r, e = Fr(27, 100), Fr(21, 100), Fr(17, 100), Fr(23, 100), Fr(1, 10), Fr(1, 20)
    lo_c = bc - h / (1 + r)
    one_minus_n, ell = [Fr(1), Fr(-1)], [bc + h, Fr(-1, 2)]

    def threshold(b: Fr, n: Fr) -> Fr:
        a = (1 - n) * n * (b + h - n / 2) / c
        return (n - n * n / 2) * (1 - a) / a

    def excess(k: Fr) -> list[Fr]:
        """Same sign as T_C(n) - k for 0 < n < 1."""
        p_ell = poly_mul(one_minus_n, ell)
        cost = poly_sub([c], poly_mul([Fr(0), Fr(1)], p_ell))
        return poly_sub(poly_mul([Fr(1), Fr(-1, 2)], cost), [k * t for t in p_ell])

    def forced_residual(b: Fr, n: Fr) -> Fr:
        risk = (1 - n) * (1 - (1 - n) * n * (b + h - n / 2) / c)
        return b - h * risk / (2 + r - risk) - n

    check("polynomial equals (T_C - k)(1 - n)(B_C + h - n/2) at 25 rational points",
          all(poly_eval(excess(k), x) == (threshold(bc, x) - k) * (1 - x) * (bc + h - x / 2)
              for k in (Fr(1, 2), Fr(585, 1000), Fr(59, 100), Fr(1), Fr(2)) for x in (Fr(i, 13) for i in (1, 2, 3, 5, 11))))
    check("forced closed share in (0.2003, 0.2004)", forced_residual(bc, Fr(2003, 10**4)) > 0 > forced_residual(bc, Fr(2004, 10**4)))
    check("forced open share in (0.1132, 0.1134)", forced_residual(bo, Fr(1132, 10**4)) > 0 > forced_residual(bo, Fr(1134, 10**4)))
    note(f"lowest feasible closed share = {float(lo_c):.6f}, above the forced open share, so L274's extension applies at that root")
    check("T_C < 0.585 on [lowest closed share, 0.2004], all demand there for every mu in [0.635, 0.650]",
          negative_on(excess(Fr(585, 1000)), lo_c, Fr(2004, 10**4)))
    check("T_C < 0.585 also on [0.1132, lowest closed share] by the formula itself",
          negative_on(excess(Fr(585, 1000)), Fr(1132, 10**4), lo_c))
    check("T_C < 0.59 on [lowest closed share, 0.21], all demand at every feasible open share at mu = 0.64",
          negative_on(excess(Fr(59, 100)), lo_c, bo))
    t_bo = threshold(bc, bo)
    note(f"T_C(0.21) = {float(t_bo):.7f}; margin to 0.59 = {float(Fr(59, 100) - t_bo):.7f}; full coverage of I_O needs mu > {float(t_bo + e):.6f}")
    note(f"T_C(0.2004) = {float(threshold(bc, Fr(2004, 10**4))):.6f}, T_O(0.2004) = {float(threshold(bo, Fr(2004, 10**4))):.6f}, band at mu = 0.64 is [0.59, 0.69]")


# --- Floating-point model ------------------------------------------------------------------

class Economy:
    """One market with m_1 = m_2 = 1. uniform: Z ~ U[0,1]; otherwise no exceptions (p = 1, D = n)."""

    def __init__(self, bc: float, bo: float, h: float, c: float, r: float, uniform: bool) -> None:
        self.b = {"C": bc, "O": bo}
        self.h, self.c, self.r, self.uniform = h, c, r, uniform

    def p(self, n: float) -> float:
        return 1 - n if self.uniform else 1.0

    def d_cost(self, n: float) -> float:
        return n - n * n / 2 if self.uniform else n

    def loss(self, j: str, n: float) -> float:
        return n * (self.b[j] + self.h) - n * n / 2

    def effort(self, j: str, n: float) -> float:
        return min(1.0, self.p(n) * self.loss(j, n) / self.c)

    def threshold(self, j: str, n: float) -> float:
        a = self.effort(j, n)
        return self.d_cost(n) * (1 - a) / a

    def interval(self, j: str) -> tuple[float, float]:
        return self.b[j] - self.h / (1 + self.r), self.b[j]

    def residual(self, j: str, n: float, freq: float) -> float:
        q = freq * self.p(n) * (1 - self.effort(j, n))
        return self.b[j] - self.h * q / (2 + self.r - q) - n

    def roots(self, j: str, freq: Fn, grid: int = 4000) -> list[float]:
        """Zeros of the adoption residual, where freq maps a share to a demand frequency."""
        lo, hi = self.interval(j)

        def s(n: float) -> float:
            return self.residual(j, n, freq(n))

        xs = [lo + (hi - lo) * i / grid for i in range(grid)] + [hi]
        out: list[float] = []
        for x0, x1 in zip(xs, xs[1:]):
            y0, y1 = s(x0), s(x1)
            if y0 == 0:
                out.append(x0)
            elif y0 * y1 < 0:
                a, b = x0, x1
                for _ in range(80):
                    m = (a + b) / 2
                    a, b = (m, b) if s(m) * y0 > 0 else (a, m)
                if abs(s((a + b) / 2)) < 1e-9:  # drops jumps of a step frequency
                    out.append((a + b) / 2)
        if abs(s(hi)) < 1e-14:
            out.append(hi)
        return out

    def forced(self, j: str) -> float:
        found = self.roots(j, lambda _n: 1.0)
        if len(found) != 1:
            raise ValueError(f"{len(found)} forced shares in regime {j}")
        return found[0]


def uniform_freq(t: Fn, mu: float, e: float) -> Fn:
    """Demand frequency Pr(beta > T(n)), beta uniform on [mu-e, mu+e], or beta = mu if e = 0."""
    if e == 0:
        return lambda n: 1.0 if mu > t(n) else 0.0
    return lambda n: min(1.0, max(0.0, (mu + e - t(n)) / (2 * e)))


def rounded(xs: list[float], k: int = 4) -> list[float]:
    return [round(x, k) for x in xs]


def commitment() -> None:
    section("B. Commitment benchmark (D-01)")
    for name, eco, mu, e in [("Table 1, mu = 0.64", Economy(.27, .21, .17, .23, .10, True), .64, .05),
                             ("A.4 market", Economy(.55, .52, .265, .42375, .10, False), .27, .01)]:
        f_c = uniform_freq(lambda s: eco.threshold("C", s), mu, e)
        f_o = uniform_freq(lambda s: eco.threshold("O", s), mu, e)
        closed_set, open_set, bound = eco.roots("C", f_c), eco.roots("O", f_o), eco.roots("C", lambda _s: 0.0)
        check(f"{name}: complete deterrence with unique shares",
              len(closed_set) == len(open_set) == len(bound) == 1 and f_c(closed_set[0]) == 1 and f_o(open_set[0]) == 0,
              f"closed {rounded(closed_set)}, open {rounded(open_set)}, bound to ordinary service {rounded(bound)}")
        n = closed_set[0]
        closed = 2 * n + eco.effort("C", n) * (mu - eco.threshold("C", n))
        release, commit = 2 * open_set[0], 2 * bound[0]
        check(f"{name}: closed < release < commitment", closed < release < commit,
              f"{closed:.4f}, {release:.4f}, {commit:.4f}; share of commitment gain recovered {(release - closed) / (commit - closed):.1%}")
        check(f"{name}: commitment beats release by (m1+m2)d", abs(commit - release - 2 * (eco.b["C"] - eco.b["O"])) < 1e-12)


def headline_in_table_1() -> None:
    section("B2. All six comparisons of Proposition 3 in Table 1's economy, mu = 0.64 (D-08, X-03)")
    eco, cost = Economy(.27, .21, .17, .23, .10, True), .20
    lo = eco.interval("C")[0]
    f_c = uniform_freq(lambda s: eco.threshold("C", s), .64, .05)
    f_o = uniform_freq(lambda s: eco.threshold("O", s), .64, .05)
    schedule: Fn = lambda s: f_c(max(s, lo))
    closed, opened, sched = eco.roots("C", f_c), eco.roots("O", f_o), eco.roots("O", schedule)
    prior = eco.roots("O", lambda _s: f_c(closed[0]))
    check("one share under each rule", len(closed) == len(opened) == len(sched) == len(prior) == 1,
          f"closed {rounded(closed, 6)}, discretion {rounded(opened, 6)}, schedule {rounded(sched, 6)}, prior rule {rounded(prior, 6)}")
    n_c, n_d, n_s, n_p = closed[0], opened[0], sched[0], prior[0]
    al_c, al_d = f_c(n_c) * eco.effort("C", n_c), f_o(n_d) * eco.effort("O", n_d)
    al_s, al_p = schedule(n_s) * eco.effort("O", n_s), f_c(n_c) * eco.effort("O", n_p)
    u_c = 2 * n_c + eco.effort("C", n_c) * (.64 - eco.threshold("C", n_c))
    check("(1) retention under the prior rule", al_c - al_p < cost, f"Beijing {.6 * (al_c - al_p) - .12:+.6f}")
    check("(2) retention under the closed schedule", al_c - al_s < cost, f"Beijing {.6 * (al_c - al_s) - .12:+.6f}, alignment {al_s:.6f}")
    check("(3) release under discretion", al_c - al_d > cost, f"Beijing {.6 * (al_c - al_d) - .12:+.6f}")
    check("(4) American share rises", n_d > n_c)
    check("(5) expected alignment falls", al_d < al_c, f"{al_c:.6f} to {al_d:.6f}")
    check("(6) Washington gains", f_o(n_d) == 0 and 2 * n_d > u_c, f"{2 * n_d - u_c:+.6f}")
    note(f"frequency of demands at the schedule's share = {schedule(n_s):.3f}; it equals one at every open share, so the schedule never varies here")


def simplified_baseline() -> None:
    section("C. Which ingredients Proposition 3 and the single-pair claim need (D-02)")
    for r, e in [(.10, .01), (.10, 0.0), (0.0, 0.0), (0.0, .01)]:
        eco = Economy(.55, .52, .265, .42375, r, False)
        lo = eco.interval("C")[0]
        t_c, t_o = (lambda n: eco.threshold("C", n)), (lambda n: eco.threshold("O", n))
        f_c, f_o = uniform_freq(t_c, .27, e), uniform_freq(t_o, .27, e)
        schedule: Fn = lambda n: f_c(max(n, lo))
        closed, opened, sched = eco.roots("C", f_c), eco.roots("O", f_o), eco.roots("O", schedule)
        ok = min(map(len, (closed, opened, sched))) > 0
        for nc in closed:
            a_c = f_c(nc) * eco.effort("C", nc)
            u_c = 2 * nc + eco.effort("C", nc) * max(.27 - t_c(nc), 0) if e == 0 or f_c(nc) == 1 else float("nan")
            prior = eco.roots("O", lambda _n: f_c(nc))
            ok &= bool(prior) and all(a_c - f_c(nc) * eco.effort("O", n_p) < .40 for n_p in prior)
            ok &= all(a_c - schedule(ns) * eco.effort("O", ns) < .40 for ns in sched)
            ok &= all(a_c - f_o(no) * eco.effort("O", no) > .40 and no > nc and f_o(no) == 0 and 2 * no > u_c for no in opened)
        check(f"A.4 market, r = {r}, half-width {e}: all six comparisons", ok, f"E_C {rounded(closed)}, E_O {rounded(opened)}, schedule {rounded(sched)}")
    eco = Economy(.90, .895, .30, 2.4, 0.0, False)
    f_c = uniform_freq(lambda n: eco.threshold("C", n), 2.225, .01)
    f_o = uniform_freq(lambda n: eco.threshold("O", n), 2.225, .01)
    e_c, e_o = eco.roots("C", f_c), eco.roots("O", f_o)
    n0, n1 = min(e_c), max(e_o)
    check("no exceptions: expansion with the same decisions at both bases", n1 > n0 and f_c(n0) == f_o(n0) == 1 and f_c(n1) == f_o(n1) == 0,
          f"E_C {rounded(e_c)}, E_O {rounded(e_o)}")


def characterization() -> None:
    section("D. Sufficient conditions sketched by the design reader (D-03), p = 1, r = 0, beta = mu")
    rng, hits, bad = random.Random(SEED), 0, 0
    for _ in range(200_000):
        if hits >= 400:
            break
        bc = rng.uniform(.2, .95)
        bo, h = bc - rng.uniform(.002, .08), rng.uniform(.02, .6)
        if not 0 < h < bo:
            continue
        low_c, high_c = bc * (bc / 2 + h), 2 * (bo / 2 + h) ** 2
        if low_c >= high_c:
            continue
        eco = Economy(bc, bo, h, rng.uniform(low_c * 1.001, high_c * .999), 0.0, False)
        nc, np, lo = eco.forced("C"), eco.forced("O"), bc - h
        t_low, t_high = eco.threshold("C", max(np, lo)), eco.threshold("O", bo)
        if not (t_low < t_high and bo > nc):
            continue
        mu = rng.uniform(t_low, t_high)
        a_c, a_o = eco.effort("C", nc), eco.effort("O", np)
        if mu <= t_low or 2 * (bo - nc) <= a_c * (mu - eco.threshold("C", nc)):
            continue
        hits += 1
        f_c = uniform_freq(lambda n: eco.threshold("C", n), mu, 0)
        e_c = eco.roots("C", f_c, 1500)
        e_o = eco.roots("O", uniform_freq(lambda n: eco.threshold("O", n), mu, 0), 1500)
        e_s = eco.roots("O", lambda n: f_c(max(n, lo)), 1500)
        same = all(len(s) == 1 and abs(s[0] - v) < 1e-7 for s, v in ((e_c, nc), (e_o, bo), (e_s, np)))
        bad += not same
    check("random markets meeting the conditions on shares and thresholds have the claimed unique share under each rule", hits >= 200 and bad == 0, f"{hits} markets, {bad} exceptions, seed {SEED}")


def other_findings() -> None:
    section("E. Other claims checked by computation (D-04, D-11, X-01, T-10)")
    eco = Economy(.27, .21, .17, .23, .10, True)
    n = eco.forced("C")
    q = eco.p(n) * (1 - eco.effort("C", n))
    d_profit = 2 * .21 - n * (2 - q)
    note(f"D-04: largest weight on US profit at which Beijing still pays, Table 1 mu = 0.64: {(.6 * eco.effort('C', n) - .12) / d_profit:.3f}; A.4: {(.3 * 2 / 3 - .12) / (2 * .52 - .5 * (2 - 1 / 3)):.3f}")
    rng, bad, tested = random.Random(SEED + 1), 0, 0
    for _ in range(20_000):
        bc = rng.uniform(.1, .95)
        bo = bc * rng.uniform(.5, .999)
        market = Economy(bc, bo, bo * rng.uniform(.01, .99), rng.uniform(.05, 3), rng.uniform(0, 2), rng.random() < .5)
        lo, hi = market.interval("C")[0], bo
        if lo >= hi:
            continue
        x = rng.uniform(lo, hi)
        if x <= 0 or market.effort("O", x) >= 1:
            continue
        tested += 1
        bad += not (market.effort("O", x) < market.effort("C", x) and market.threshold("O", x) > market.threshold("C", x))
    check("X-01: a_O < a_C and T_O > T_C at a common share with a_O < 1", bad == 0 and tested >= 5000, f"{tested} markets tested out of 20,000 draws")
    ex = Economy(.84, .83, .80, .3968, .10, True)
    e_c = ex.roots("C", uniform_freq(lambda s: ex.threshold("C", s), .56, .05), 20_000)
    e_o = ex.roots("O", uniform_freq(lambda s: ex.threshold("O", s), .56, .05), 20_000)
    check("T-10: 80/83 example has three shares under each policy", rounded(e_c) == [.8, .8138, .84] and rounded(e_o) == [.7893, .8205, .83], f"E_C {rounded(e_c)}, E_O {rounded(e_o)}")

    def partner(market: Economy, j: str, share: float, freq: float) -> float:
        """Undiscounted surplus of firms on both dates less effort cost. Chinese payoff under C is zero."""
        a, b, gain = market.effort(j, share), market.b[j], market.b["C"] - market.b[j]
        risk = freq * market.p(share) * (1 - a)
        return 2 * gain + share * b - share**2 / 2 + (1 - share) * market.h + (1 - risk) * market.loss(j, share) - freq * market.c * a * a / 2

    ind = Economy(.628, .56, .50, .50, .10, True)
    f_c = uniform_freq(lambda s: ind.threshold("C", s), .60, .05)
    f_o = uniform_freq(lambda s: ind.threshold("O", s), .60, .05)
    e_c, e_o = ind.roots("C", f_c), ind.roots("O", f_o)
    check("D-11: induced-demand economy has unique shares", len(e_c) == len(e_o) == 1, f"{rounded(e_c, 5)}, {rounded(e_o, 5)}")
    loss = partner(ind, "O", e_o[0], f_o(e_o[0])) - partner(ind, "C", e_c[0], f_c(e_c[0]))
    gain = partner(eco, "O", .21, 0) - partner(eco, "C", n, 1)
    check("D-11: partner gains at mu = 0.64 and loses in the induced-demand economy", gain > 0 > loss, f"{gain:.3f}, {loss:.3f}")


def main() -> int:
    results = Path(__file__).with_name("check_editor_results.md")
    results.unlink(missing_ok=True)
    exact_closed_schedule()
    commitment()
    headline_in_table_1()
    simplified_baseline()
    characterization()
    other_findings()
    head = ["# Editor's mechanical checks", "", "Script `check_editor.py`. Section A is exact. The others use floating point.",
            f"Failures: {len(failures)}"]
    results.write_text("\n".join(head + lines) + "\n", encoding="utf-8")
    print("\n".join(head + lines))
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
