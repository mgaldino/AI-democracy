"""Independent recomputation of the constructions in ia_diffusion.Rmd (A.1, A.2, A.4, A.5, A.7).

Primitives are typed in from the manuscript. Equilibrium shares are found by
scanning the adoption residual S_j(n) itself on a grid with bisection, so that
the threshold-mean curve M_j of Proposition 4 is tested and not presupposed.

Run:  /usr/bin/python3 check_appendix.py      (sympy 1.13, mpmath 1.3)
Writes check_appendix_results.md next to this file.
"""
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Callable, List, Tuple

import sympy as sp
from mpmath import mp, mpf

mp.dps = 40
GRID = 8000
ROWS: List[Tuple[str, str, str, str, bool]] = []


def near(block: str, name: str, value: mpf, claim: str, tol: str) -> None:
    """Record whether a recomputed value matches a printed number."""
    ok = abs(value - mpf(claim)) <= mpf(tol)
    ROWS.append((block, name, claim, mp.nstr(value, 9), bool(ok)))


def true(block: str, name: str, ok: bool, detail: str = "") -> None:
    """Record whether an inequality or logical claim holds."""
    ROWS.append((block, name, "holds", detail or str(bool(ok)), bool(ok)))


def bisect(f: Callable[[mpf], mpf], lo: mpf, hi: mpf) -> mpf:
    """Bisection for a sign change of f on [lo, hi]."""
    flo = f(lo)
    for _ in range(110):
        mid = (lo + hi) / 2
        fm = f(mid)
        if fm == 0:
            return mid
        if (fm > 0) == (flo > 0):
            lo, flo = mid, fm
        else:
            hi = mid
    return (lo + hi) / 2


@dataclass
class Market:
    """One bilateral market under one access policy."""

    B: mpf
    h: mpf
    c: mpf
    r: mpf
    p: Callable[[mpf], mpf]
    D: Callable[[mpf], mpf]
    lo_beta: mpf  # lower end of the uniform support of beta
    hi_beta: mpf  # upper end of the uniform support of beta

    def left(self) -> mpf:
        return self.B - self.h / (1 + self.r)

    def loss(self, n: mpf) -> mpf:
        return n * (self.B + self.h) - n * n / 2

    def a(self, n: mpf) -> mpf:
        return min(mpf(1), self.p(n) * self.loss(n) / self.c)

    def T(self, n: mpf) -> mpf:
        a = self.a(n)
        return mp.inf if a == 0 else (1 - a) * self.D(n) / a

    def Q(self, n: mpf) -> mpf:
        return self.p(n) * (1 - self.a(n))

    def pi(self, n: mpf) -> mpf:
        share = (self.hi_beta - self.T(n)) / (self.hi_beta - self.lo_beta)
        return min(mpf(1), max(mpf(0), share))

    def f(self, q: mpf) -> mpf:
        return q / (2 + self.r - q)

    def residual(self, n: mpf, freq: Callable[[mpf], mpf]) -> mpf:
        return self.B - self.h * self.f(freq(n) * self.Q(n)) - n

    def roots(self, freq: Callable[[mpf], mpf]) -> List[mpf]:
        """All sign changes and exact zeros of the residual on I_j."""
        lo, hi = self.left(), self.B
        grid = [lo + (hi - lo) * i / GRID for i in range(GRID + 1)]
        vals = [self.residual(n, freq) for n in grid]
        eps = mpf(10) ** -35
        out: List[mpf] = []
        for i, v in enumerate(vals):
            if abs(v) < eps:
                out.append(grid[i])
            elif i and abs(vals[i - 1]) >= eps and (vals[i - 1] > 0) != (v > 0):
                out.append(bisect(lambda n: self.residual(n, freq), grid[i - 1], grid[i]))
        return out

    def E(self) -> List[mpf]:
        return self.roots(self.pi)

    def forced(self) -> mpf:
        rts = self.roots(lambda n: mpf(1))
        assert len(rts) == 1, rts
        return rts[0]

    def M(self, n: mpf) -> mpf:
        """Threshold mean M_j(n) for a uniform electoral shock."""
        e = (self.hi_beta - self.lo_beta) / 2
        req = (2 + self.r) * (self.B - n) / ((self.h + self.B - n) * self.Q(n))
        return self.T(n) - e + 2 * e * req

    def V(self, n: mpf) -> mpf:
        """Option value of demanding alignment, integrated over uniform beta."""
        T, a = self.T(n), self.a(n)
        lo, hi = max(T, self.lo_beta), self.hi_beta
        if lo >= hi:
            return mpf(0)
        return a * ((hi - T) ** 2 - (lo - T) ** 2) / (2 * (hi - self.lo_beta))


def uniform_market(B: str, h: str, c: str, mu: str, e: str = "0.05", r: str = "0.10") -> Market:
    """Market with m_2 = 1, Z uniform on [0,1] and beta uniform on [mu-e, mu+e]."""
    return Market(mpf(B), mpf(h), mpf(c), mpf(r), lambda n: 1 - n, lambda n: n - n * n / 2,
                  mpf(mu) - mpf(e), mpf(mu) + mpf(e))


def algebra() -> None:
    """Symbolic identities used in A.1, A.2, A.5 and A.7."""
    n, B, h, r, p, c, lam, d, t, k, q, l, D, a, b, e = sp.symbols(
        "n B h r p c lam d t k q l D a b e", positive=True)
    ok = lambda x: sp.simplify(x) == 0
    qreq = (2 + r) * (B - n) / (B + h - n)
    true("A.1/A.2", "q=(2+r)(B-n)/(B+h-n) inverts n=B-h f_r(q)", ok(B - h * qreq / (2 + r - qreq) - n))
    true("A.2", "P^req formula", ok((1 - qreq) / n - (1 + r) * (1 - (B - h / (1 + r)) / n) / (B + h - n)))
    aa = p * n * (B + h - n / 2) / c
    true("A.2", "P^act interior formula",
         ok((1 - lam * p * (1 - aa)) / n - ((1 - lam) / n + lam * (1 - p) / n + lam * p**2 * (B + h - n / 2) / c)))
    true("A.5", "required risk reduction = k h d/((h+t)(h+t-d))",
         ok(k * t / (h + t) - k * (t - d) / (h + t - d) - k * h * d / ((h + t) * (h + t - d))))
    true("A.5", "T_O-T_C = D d/(a(l-d))", ok(D * (1 / (a * (l - d) / l) - 1) - D * (1 / a - 1) - D * d / (a * (l - d))))
    true("A.5", "h+t = k h/(k-q)", ok(h + h * q / (k - q) - k * h / (k - q)))
    true("A.5", "1+n(k-q)/(2kh) at n/h=(k-2q)/(k-q) is (3k-2q)/(2k)",
         ok(1 + (k - 2 * q) / (k - q) * (k - q) / (2 * k) - (3 * k - 2 * q) / (2 * k)))
    ell = B + h - n / 2
    au = (1 - n) * n * ell / c
    Du = n - n**2 / 2
    M = (1 - au) * Du / au - e + 2 * e * (2 + r) * (B - n) / ((h + B - n) * (1 - n) * (1 - au))
    Pb = (c * (1 - n / 2) - (Du + e + b) * (1 - n) * ell) * (h + B - n) * (1 - au) + 2 * e * (2 + r) * (B - n) * ell
    true("A.7", "P_b = (M-b)(h+B-n)Q l", ok((M - b) * (h + B - n) * (1 - n) * (1 - au) * ell - Pb))


def exceptions_example() -> None:
    """A.2, a funded gain with every administration demanding."""
    blk = "A.2 funded gain"

    def p(n: mpf) -> mpf:
        if n <= mpf("0.20"):
            return mpf(1)
        if n >= mpf("0.22"):
            return mpf("0.3")
        return mpf("0.3") + mpf("0.7") * (mpf("0.22") - n) / mpf("0.02")

    def D(n: mpf) -> mpf:
        # E min(Z,n): integrate survival function of Z on [0,n]
        if n <= mpf("0.20"):
            return n
        top = min(n, mpf("0.22"))
        area = mpf("0.20") + (top - mpf("0.20")) * (1 + p(top)) / 2
        return area + max(mpf(0), n - mpf("0.22")) * mpf("0.3")

    mk = lambda B: Market(mpf(B), mpf("0.20"), mpf(1), mpf("0.10"), p, D, mpf(25), mpf(26))
    C, O = mk("0.32"), mk("0.30")
    for tag, m in (("C", C), ("O", O)):
        worst = max(m.T(m.left() + (m.B - m.left()) * i / 2000) for i in range(2001))
        true(blk, f"T_{tag}<25 on I_{tag}", worst < 25, "max T = " + mp.nstr(worst, 6))
    near(blk, "q_C(0.20)", C.Q(mpf("0.20")), "0.916", "1e-12")
    EC, EO = C.E(), O.E()
    true(blk, "closed root below 0.20 and open root above 0.22", min(EC) < mpf("0.20") and max(EO) > mpf("0.22"),
         f"E_C={[mp.nstr(x, 6) for x in EC]}, E_O={[mp.nstr(x, 6) for x in EO]}")
    gain = C.a(min(EC)) - O.a(max(EO))
    true(blk, "R_A > K/v = 0.02 in that pair", gain > mpf("0.02"), "R_A = " + mp.nstr(gain, 6))


def same_rule_example() -> None:
    """A.5 / Section on sales, the 80-83 percent example."""
    blk = "A.5 80/83 example"
    args = ("0.80", "0.3968", "0.56")
    C, O = uniform_market("0.84", *args), uniform_market("0.83", *args)
    x80, x83, x84 = mpf("0.80"), mpf("0.83"), mpf("0.84")
    for name, val, claim in (("L_C(.80)", C.loss(x80), "0.992"), ("a_C(.80)", C.a(x80), "0.50"),
                             ("T_C(.80)", C.T(x80), "0.48"), ("q_C(.80)", C.pi(x80) * C.Q(x80), "0.10"),
                             ("L_O(.80)", O.loss(x80), "0.984"), ("L_O(.83)", O.loss(x83), "1.00845"),
                             ("L_C(.83)", C.loss(x83), "1.01675"), ("D(.84)", C.D(x84), "0.4872")):
        near(blk, name, val, claim, "1e-12")
    near(blk, "a_C(.84)", C.a(x84), "0.41323", "5e-6")
    true(blk, "S_C(.80)=0, S_C(.84)=0, S_O(.83)=0",
         max(abs(C.residual(x80, C.pi)), abs(C.residual(x84, C.pi)), abs(O.residual(x83, O.pi))) < mpf("1e-30"))
    true(blk, "frequencies agree across policies at .80 and .83",
         C.pi(x80) == O.pi(x80) == 1 and C.pi(x83) == O.pi(x83) == 0)
    EC, EO = C.E(), O.E()
    true(blk, "multiplicity in both regimes", len(EC) > 1 and len(EO) > 1,
         f"E_C={[mp.nstr(x, 6) for x in EC]}, E_O={[mp.nstr(x, 6) for x in EO]}")
    k, q = 2 + C.r, C.pi(x80) * C.Q(x80)
    near(blk, "density bound, right side", C.a(x80) * (k - q) * (3 * k - 2 * q) / (2 * k * 10), "0.14524", "5e-6")
    near(blk, "density bound, left side", C.D(x80) * q, "0.048", "1e-12")


def proposition_3() -> None:
    """A.4 construction and the family for other discount rates."""
    blk = "A.4 Proposition 3"
    h, c = mpf("0.265"), mpf("0.42375")
    one, ident = (lambda n: mpf(1)), (lambda n: n)

    def build(B: mpf, r: mpf, lo: mpf, hi: mpf) -> Market:
        return Market(B, h, c, r, one, ident, lo, hi)

    C = build(mpf("0.55"), mpf("0.10"), mpf("0.26"), mpf("0.28"))
    O = build(mpf("0.52"), mpf("0.10"), mpf("0.26"), mpf("0.28"))
    near(blk, "n_C^all", C.forced(), "0.5", "1e-30")
    near(blk, "alpha_C", C.a(C.forced()), str(mpf(2) / 3), "1e-30")
    near(blk, "T_C(n_C^all)", C.T(C.forced()), "0.25", "1e-30")
    true(blk, "E_C={0.50}", len(C.E()) == 1 and abs(C.E()[0] - mpf("0.5")) < mpf("1e-30"), str([mp.nstr(x, 6) for x in C.E()]))
    true(blk, "E_O={0.52}", len(O.E()) == 1 and abs(O.E()[0] - O.B) < mpf("1e-30"), str([mp.nstr(x, 6) for x in O.E()]))
    true(blk, "T_O(B_O)>0.28", O.T(O.B) > mpf("0.28"), mp.nstr(O.T(O.B), 7))
    nP = O.forced()
    aC = mpf(2) / 3
    true(blk, "prior rule, n>0.44 and reduction <0.09", nP > mpf("0.44") and aC - O.a(nP) < mpf("0.09"),
         f"n={mp.nstr(nP, 6)}, A={mp.nstr(O.a(nP), 6)}, reduction={mp.nstr(aC - O.a(nP), 6)}")
    sched = lambda n: C.pi(max(n, C.left()))
    rs = O.roots(sched)
    AS = sched(rs[0]) * O.a(rs[0])
    true(blk, "closed schedule, unique root in (0.466,0.467), 0.48<A<0.92*0.61",
         len(rs) == 1 and mpf("0.466") < rs[0] < mpf("0.467") and mpf("0.48") < AS < mpf("0.5612"),
         f"n={mp.nstr(rs[0], 7)}, A={mp.nstr(AS, 6)}, reduction={mp.nstr(aC - AS, 6)}")
    near(blk, "Washington's gain", 2 * (O.B - mpf("0.5")) - C.V(mpf("0.5")), str(mpf(2) / 75), "1e-30")
    near(blk, "ceiling on first-period cost rise", mpf(2) / 75 / O.B, str(mpf(2) / 39), "1e-30")
    for rate in ("0", "0.1", "0.5", "2", "20"):
        r = mpf(rate)
        base = build(mpf("0.55"), r, mpf(0), mpf(1))
        nC = base.forced()
        t = mpf("0.55") - nC
        lo, hi = base.T(nC) + mpf("0.2") * t, base.T(nC) + mpf("0.6") * t
        BO = mpf("0.55") - mpf("0.6") * t
        c_, o_ = build(mpf("0.55"), r, lo, hi), build(BO, r, lo, hi)
        ec, eo = c_.E(), o_.E()
        red_p = c_.a(nC) - o_.a(o_.forced())
        rs = o_.roots(lambda n: c_.pi(max(n, c_.left())))
        red_s = max(c_.a(nC) - c_.pi(max(x, c_.left())) * o_.a(x) for x in rs)
        ok = (len(ec) == 1 and len(eo) == 1 and abs(ec[0] - nC) < mpf("1e-25") and abs(eo[0] - BO) < mpf("1e-25")
              and max(red_p, red_s) < c_.a(nC) and t < mpf("0.06") and h < BO)
        true(blk, f"family at r={rate}: unique shares, room for K/v", ok,
             f"t={mp.nstr(t, 5)}, reductions P={mp.nstr(red_p, 5)}, S={mp.nstr(red_s, 5)} < alpha_C={mp.nstr(c_.a(nC), 5)}")


def table_rows() -> None:
    """Tables 1, 3 and 5, Figure 3 and the statements built on them."""
    blk = "Table 1"
    par = ("0.17", "0.23")
    expected = {"0.35": ("0.27", "0.21", "-0.1200", "-0.1200", "-0.1200"),
                "0.631": ("0.2159", "0.21", "0.0975", "-0.0208", "0.0054"),
                "0.64": ("0.2003", "0.21", "0.1416", "0.0054", "0.0220"),
                "0.68": ("0.2003", "0.21", "0.1416", "-0.0040", "0.0220"),
                "0.80": ("0.2003", "0.1133", "-0.1381", "-0.2047", "-0.0627")}

    def outcomes(m: Market, n: mpf) -> Tuple[mpf, mpf, mpf]:
        q = m.pi(n) * m.Q(n)
        return n * (2 - q), 2 * n + m.V(n), m.pi(n) * m.a(n)

    for mu, (nc, no, dpi, du, db) in expected.items():
        C, O = uniform_market("0.27", *par, mu), uniform_market("0.21", *par, mu)
        EC, EO = C.E(), O.E()
        true(blk, f"unique shares at mu={mu}", len(EC) == len(EO) == 1)
        cX, oX = outcomes(C, EC[0]), outcomes(O, EO[0])
        near(blk, f"n_C at {mu}", EC[0], nc, "5e-5")
        near(blk, f"n_O at {mu}", EO[0], no, "5e-5")
        near(blk, f"supplier profit at {mu}", oX[0] - cX[0], dpi, "5.1e-5")
        near(blk, f"Washington at {mu}", oX[1] - cX[1], du, "5.1e-5")
        near(blk, f"Beijing at {mu}", mpf("0.6") * (cX[2] - oX[2]) - mpf("0.12"), db, "5.1e-5")
        if mu == "0.631":
            near(blk, "demand frequency at 0.631", C.pi(EC[0]), "0.8552", "5e-5")
    C, O = uniform_market("0.27", *par, "0.708"), uniform_market("0.21", *par, "0.708")
    EC, EO = C.E(), O.E()
    true(blk, "three open shares at mu=0.708", len(EO) == 3 and len(EC) == 1, str([mp.nstr(x, 6) for x in EO]))
    for x, share in zip(EO, ("0.1133", "0.1436", "0.21")):
        near(blk, f"open share {share} at mu=0.708", x, share, "5e-5")
    for x, claim in zip(EO, ("0.0955", "0.1008", "0.2367")):
        near(blk, f"alignment reduction at n_O={mp.nstr(x, 5)}", C.a(EC[0]) - O.pi(x) * O.a(x), claim, "5.1e-5")
    true(blk, "Washington opposes release at all three", all(outcomes(O, x)[1] < outcomes(C, EC[0])[1] for x in EO),
         str([mp.nstr(outcomes(O, x)[1] - outcomes(C, EC[0])[1], 4) for x in EO]))

    blk = "Table 5"
    lines = (("Table 1 C", "0.27", *par, "0.200343", "0.631320", "0.610005", "0.610005", "0.631386"),
             ("Table 1 O", "0.21", *par, "0.113286", "0.699856", "0.709576", "0.699856", "0.713622"),
             ("Table 3 C", "0.29", "0.24", "0.28", "0.190431", "0.597440", "0.577850", "0.577850", "0.597483"),
             ("Table 3 O", "0.25", "0.24", "0.28", "0.120276", "0.632857", "0.626227", "0.626227", "0.636332"))
    for name, B, h, c, nall, mall, mnone, mn, mx in lines:
        m = uniform_market(B, h, c, "0.64")
        x = m.forced()
        vals = [m.M(x + (m.B - x) * i / 40000) for i in range(40001)]
        near(blk, f"{name} n^all", x, nall, "5.1e-7")
        near(blk, f"{name} mu^all", m.M(x), mall, "5.1e-7")
        near(blk, f"{name} mu^none", m.M(m.B), mnone, "5.1e-7")
        near(blk, f"{name} min M", min(vals), mn, "6e-7")
        near(blk, f"{name} max M", max(vals), mx, "6e-7")

    blk = "Table 3"
    CB, OB = uniform_market("0.29", "0.24", "0.28", "0.61"), uniform_market("0.25", "0.24", "0.28", "0.61")
    CA, OA = uniform_market("0.29", "0.24", "0.28", "0.35"), uniform_market("0.25", "0.24", "0.28", "0.35")
    true(blk, "unique shares in A and B", all(len(m.E()) == 1 for m in (CA, OA, CB, OB)))
    nB, nBp = CB.E()[0], OB.forced()
    for tag, val, claim in (("A closed", CA.E()[0], "0.29"), ("A open", OA.E()[0], "0.25"), ("B closed", nB, "0.1904"),
                            ("B prior rule", nBp, "0.1203"), ("B open", OB.E()[0], "0.25"),
                            ("world closed", (CA.E()[0] + nB) / 2, "0.2402"), ("world prior", (OA.E()[0] + nBp) / 2, "0.1851")):
        near(blk, "share, " + tag, val, claim, "5.1e-5")
    true(blk, "complete deterrence in B", CB.pi(nB) == 1 and OB.pi(OB.E()[0]) == 0)
    near(blk, "alignment averted in B", CB.a(nB), "0.23939084", "1e-8")
    near(blk, "alignment under prior rule in B", OB.a(nBp), "0.16244153", "1e-8")
    near(blk, "Beijing under discretion", mpf("0.6") * CB.a(nB) - mpf("0.12"), "0.02363", "5.1e-6")
    near(blk, "Beijing under prior rule", mpf("0.6") * (CB.a(nB) - OB.a(nBp)) - mpf("0.12"), "-0.07383", "5.1e-6")
    near(blk, "Washington, sum", outcomes(OB, OB.E()[0])[1] - outcomes(CB, nB)[1] + outcomes(OA, OA.E()[0])[1] - outcomes(CA, CA.E()[0])[1], "0.02416", "5.1e-6")
    near(blk, "loss from cutoff in B, closed", CB.loss(nB), "0.08280", "5.1e-6")
    near(blk, "loss from cutoff in B, open", OB.loss(OB.B), "0.09125", "1e-12")

    blk = "A.7 induced demand"
    C, O = uniform_market("0.628", "0.50", "0.50", "0.60"), uniform_market("0.56", "0.50", "0.50", "0.60")
    near(blk, "mu_C^all", C.M(C.forced()), "0.60893", "5.1e-6")
    near(blk, "mu_O^none", O.M(O.B), "0.59575", "5.1e-6")
    EC, EO = C.E(), O.E()
    true(blk, "sole shares B_C and n_O^all", len(EC) == len(EO) == 1 and abs(EC[0] - C.B) < mpf("1e-30"),
         str([mp.nstr(x, 6) for x in EC + EO]))
    near(blk, "n_O^all", EO[0], "0.47324", "5.1e-6")
    near(blk, "expected alignment", O.pi(EO[0]) * O.a(EO[0]), "0.41051", "5.1e-6")

    blk = "A.7 first sale"
    C = uniform_market("0.27", *par, "0.64")
    n = C.forced()
    near(blk, "mu*", C.T(n) + 2 * (mpf("0.21") - n) / C.a(n), "0.662919", "5.1e-7")
    near(blk, "gain without first margin", mpf("0.21") - n - C.V(n), "-0.00423", "5.1e-6")
    near(blk, "gain with first margin", 2 * (mpf("0.21") - n) - C.V(n), "0.00542", "5.1e-6")


def inversion_and_bounds() -> None:
    """Proposition 4(b) against the direct root scan, plus the certified bounds of A.7."""
    sets = (("Table 1 C", "0.27", "0.17", "0.23", ("0.61", "0.62", "0.6313", "0.63135", "0.64")),
            ("Table 1 O", "0.21", "0.17", "0.23", ("0.69", "0.70", "0.705", "0.711", "0.72")),
            ("Table 3 O", "0.25", "0.24", "0.28", ("0.62", "0.6265", "0.63", "0.634", "0.64")),
            ("80/83 C", "0.84", "0.80", "0.3968", ("0.50", "0.56", "0.70")),
            ("80/83 O", "0.83", "0.80", "0.3968", ("0.50", "0.56", "0.70")))
    for name, B, h, c, means in sets:
        for mu in means:
            m = uniform_market(B, h, c, mu)
            x = m.forced()
            grid = [x + (m.B - x) * i / GRID for i in range(GRID + 1)]
            gap = [m.M(v) - mpf(mu) for v in grid]
            count = sum((u > 0) != (w > 0) for u, w in zip(gap, gap[1:])) + (gap[0] <= 0) + (gap[-1] >= 0)
            E = m.E()
            inner = [v for v in E if 0 < m.pi(v) < 1]
            true("Prop. 4(b)", f"{name}, mu={mu}: M-curve and residual give the same set",
                 count == len(E) and all(abs(m.M(v) - mpf(mu)) < mpf("1e-25") for v in inner),
                 f"{count} from M, {len(E)} from residual")
        inside = [m.left() + (m.B - m.left()) * i / 2000 for i in range(2001)]
        true("Prop. 4(b)", f"{name}: 0<a<1 on I", all(0 < m.a(v) < 1 for v in inside))
    C, O = uniform_market("0.27", "0.17", "0.23", "0.64"), uniform_market("0.21", "0.17", "0.23", "0.64")
    aC, aO = C.a(C.forced()), O.a(O.forced())
    true("A.7 region", "alpha brackets", mpf("0.236") < aC < mpf("0.237") and mpf("0.140") < aO < mpf("0.142"),
         f"{mp.nstr(aC, 6)}, {mp.nstr(aO, 6)}")
    near("A.7 region", "Washington bound", 2 * mpf("0.0096") - mpf("0.237") * mpf("0.65") + mpf("0.763") * mpf("0.18"),
         "0.00249", "1e-12")


def region() -> None:
    """A.7, signs of the nine transformed coefficients (exact rationals)."""
    n, t = sp.symbols("n t")
    R = sp.Rational
    h, c, e, r = R(17, 100), R(23, 100), R(1, 20), R(1, 10)
    for name, B, b, n0, s in (("C", R(27, 100), R(635, 1000), R(2003, 10000), -1),
                              ("O", R(21, 100), R(650, 1000), R(1132, 10000), 1)):
        ell, D = B + h - n / 2, n - n**2 / 2
        a = (1 - n) * n * ell / c
        P = sp.Poly(sp.expand((c * (1 - n / 2) - (D + e + b) * (1 - n) * ell) * (h + B - n) * (1 - a)
                              + 2 * e * (2 + r) * (B - n) * ell), n)
        coefs = P.all_coeffs()[::-1]
        G = sp.Poly(sp.expand(s * sum(k * (n0 + B * t) ** i * (1 + t) ** (8 - i) for i, k in enumerate(coefs))), t)
        cs = G.all_coeffs()
        true("A.7 region", f"policy {name}: degree <=8 and nine positive coefficients",
             P.degree() <= 8 and len(cs) == 9 and all(x > 0 for x in cs), "min coef = " + str(sp.N(min(cs), 4)))


def main() -> None:
    """Run every block and write the results table."""
    for block in (algebra, exceptions_example, same_rule_example, proposition_3, table_rows, inversion_and_bounds, region):
        try:
            block()
        except Exception as err:  # keep the other blocks' results on disk
            ROWS.append((block.__name__, "block crashed", "runs", repr(err), False))
    bad = [row for row in ROWS if not row[4]]
    out = ["# Recomputation of the appendix constructions", "",
           f"Script: `check_appendix.py`. Checks: {len(ROWS)}. Failures: {len(bad)}.", "",
           "| Block | Item | Printed or claimed | Recomputed | Result |", "|---|---|---|---|---|"]
    out += [f"| {b} | {i.replace('|', '/')} | {c} | {v} | {'pass' if ok else 'FAIL'} |" for b, i, c, v, ok in ROWS]
    Path(__file__).with_name("check_appendix_results.md").write_text("\n".join(out) + "\n", encoding="utf-8")
    print(f"{len(ROWS)} checks, {len(bad)} failures")
    for row in bad:
        print("FAIL", row[:4])


if __name__ == "__main__":
    main()
