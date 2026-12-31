"""Independent checks of statements S1-S5 for the AI Diffusion manuscript.

The model is the one in the sections "The model" through Corollary 1 and in
Appendices A.1, A.2, A.4, A.5 and A.7 of the frozen manuscript
(argument contract 297e9d0addda). The hand arguments are in
``analytical_check.md`` in this folder. This script tests them:

S1  exact fractions, random draws plus boundary and control cases;
S2  random search near every boundary, equilibrium sets by sign changes on a
    grid plus bisection, several discount rates and electoral distributions;
S3  exact fractions for the bounds, certified subdivision for uniqueness and a
    floating-point scan of the equilibrium sets;
S4  commitment to ordinary service, by equilibrium set and firm by firm;
S5  closed formula for the partner's payoff against firm-by-firm accounting.

Run with ``python3 check_new_statements.py``. Results are written to
``check_new_statements_results.md`` next to this file. The exit status is one
if any check fails.
"""

from __future__ import annotations

import math
import random
import sys
from collections import Counter
from collections.abc import Callable, Sequence
from dataclasses import dataclass, field, replace
from fractions import Fraction as F
from pathlib import Path
from typing import Union

Number = Union[int, float, F]

SEED = 20261231
RESULTS = Path(__file__).with_name("check_new_statements_results.md")

CLOSED = False
OPEN = True

# Numerical tolerances for the floating-point parts.
ZERO_TOL = 1e-15  # a residual this small counts as a zero
TANGENT_TOL = 1e-10  # relative to the interval, flags a possible tangency
MERGE_TOL = 1e-7  # relative to the interval, merges duplicate zeros


# ---------------------------------------------------------------------------
# Report
# ---------------------------------------------------------------------------


@dataclass
class Report:
    """Collects check results and the text of the results file."""

    lines: list[str] = field(default_factory=list)
    failures: int = 0
    checks: int = 0

    def section(self, title: str) -> None:
        """Start a new section."""
        self.lines += ["", f"## {title}", ""]

    def note(self, text: str) -> None:
        """Add a line that is not a check."""
        self.lines.append(f"- {text}")

    def check(self, name: str, passed: bool, detail: str = "") -> None:
        """Record one check."""
        self.checks += 1
        if not passed:
            self.failures += 1
        suffix = f" ({detail})" if detail else ""
        self.lines.append(f"- {'PASS' if passed else 'FAIL'}: {name}{suffix}")

    def raw(self, text: str) -> None:
        """Add raw markdown."""
        self.lines.append(text)

    def write(self, path: Path) -> None:
        """Write the results file."""
        header = [
            "# Results of check_new_statements.py",
            "",
            f"Seed {SEED}. Python {sys.version.split()[0]}. "
            f"{self.checks} checks, {self.failures} failures.",
        ]
        path.write_text("\n".join(header + self.lines) + "\n", encoding="utf-8")


# ---------------------------------------------------------------------------
# Distributions
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class ExceptionCost:
    """Law of Z: uniform on [0, top] with probability weight, else an atom."""

    weight: Number
    top: Number
    atom: Number

    def survival(self, z: Number) -> Number:
        """Pr(Z > z) for z >= 0."""
        uniform = max(0, 1 - z / self.top)
        point = 1 if z < self.atom else 0
        return self.weight * uniform + (1 - self.weight) * point

    def truncated_mean(self, z: Number) -> Number:
        """E min(Z, z) for z >= 0."""
        uniform = z - z * z / (2 * self.top) if z <= self.top else self.top / 2
        return self.weight * uniform + (1 - self.weight) * min(z, self.atom)


@dataclass(frozen=True)
class Election:
    """Mean-zero shock on [-1, 1], scaled by e in the economy.

    ``cdf(u)`` is the distribution function and ``excess(u)`` is the mean of
    (X - u)_+, both for u in [-1, 1]. A mean of zero requires excess(-1) = 1.
    """

    name: str
    cdf: Callable[[Number], Number]
    excess: Callable[[Number], Number]


def _triangular_cdf(u: Number) -> Number:
    """CDF of the symmetric triangular law on [-1, 1]."""
    return (1 + u) ** 2 / 2 if u <= 0 else 1 - (1 - u) ** 2 / 2


def _triangular_excess(u: Number) -> Number:
    """Mean of (X - u)_+ for the triangular law."""
    return (1 - u) ** 3 / 6 if u >= 0 else -u + (1 + u) ** 3 / 6


def _split_cdf(u: Number) -> Number:
    """Half the mass uniform on [-1, -1/2] and half on [1/2, 1]."""
    if 2 * u < -1:
        return 1 + u
    if 2 * u <= 1:
        return F(1, 2)
    return u


def _split_excess(u: Number) -> Number:
    """Mean of (X - u)_+ for the split law."""
    if 2 * u >= 1:
        return (1 - u) ** 2 / 2
    if 2 * u >= -1:
        return F(1, 8) + (F(1, 2) - u) / 2
    return -u + (1 + u) ** 2 / 2


def _skewed_cdf(u: float) -> float:
    """Asymmetric law with mean zero: a mixture of two powers on [0, 1]."""
    y = (1 + u) / 2
    return 0.4 * (1 - (1 - y) ** 3) + 0.6 * y * y


def _skewed_excess(u: float) -> float:
    """Mean of (X - u)_+ for the skewed law."""
    y = (1 + u) / 2
    return 2 * (0.6 * (1 - y) + 0.4 * (1 - y) ** 4 / 4 - 0.6 * (1 - y**3) / 3)


UNIFORM = Election("uniform", lambda u: (1 + u) / 2, lambda u: (1 - u) ** 2 / 4)
TRIANGULAR = Election("triangular", _triangular_cdf, _triangular_excess)
SPLIT = Election("split", _split_cdf, _split_excess)
SKEWED = Election("skewed", _skewed_cdf, _skewed_excess)
ARCSINE = Election(
    "arcsine",
    lambda u: 0.5 + math.asin(u) / math.pi,
    lambda u: -u / 2 + (u * math.asin(u) + math.sqrt(1 - u * u)) / math.pi,
)
ALL_ELECTIONS = (UNIFORM, TRIANGULAR, SPLIT, SKEWED, ARCSINE)


# ---------------------------------------------------------------------------
# Economy
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Economy:
    """Primitives of one market. Works with floats and with exact fractions."""

    b_closed: Number
    b_open: Number
    h: Number
    c: Number
    r: Number
    m1: Number
    m2: Number
    mu: Number
    e: Number
    z: ExceptionCost
    election: Election

    @property
    def d(self) -> Number:
        """Fall in the net price of the Chinese option upon release."""
        return self.b_closed - self.b_open

    def b(self, policy: bool) -> Number:
        """B_j."""
        return self.b_open if policy else self.b_closed

    def lower(self, policy: bool) -> Number:
        """Lower end of I_j."""
        return self.b(policy) - self.h / (1 + self.r)

    def loss(self, policy: bool, n: Number) -> Number:
        """Partner's loss from a cutoff, L_j(n)."""
        return n * (self.b(policy) + self.h) - n * n / 2

    def suspension(self, n: Number) -> Number:
        """p(n)."""
        return self.z.survival(self.m2 * n)

    def failure_cost(self, n: Number) -> Number:
        """D(n)."""
        return self.z.truncated_mean(self.m2 * n)

    def effort(self, policy: bool, n: Number) -> Number:
        """a_j(n)."""
        return min(1, self.suspension(n) * self.loss(policy, n) / self.c)

    def threshold(self, policy: bool, n: Number) -> Number:
        """T_j(n), infinite when effort is zero."""
        a = self.effort(policy, n)
        if a == 0:
            return math.inf
        return (1 - a) * self.failure_cost(n) / a

    def conditional_risk(self, policy: bool, n: Number) -> Number:
        """Q_j(n)."""
        return self.suspension(n) * (1 - self.effort(policy, n))

    def _standardized(self, policy: bool, n: Number) -> Number:
        """(T_j(n) - mu) / e."""
        threshold = self.threshold(policy, n)
        return threshold if threshold == math.inf else (threshold - self.mu) / self.e

    def frequency(self, policy: bool, n: Number) -> Number:
        """pi_j(n) under discretion."""
        u = self._standardized(policy, n)
        if u <= -1:
            return 1
        if u >= 1:
            return 0
        return 1 - self.election.cdf(u)

    def schedule(self, n: Number) -> Number:
        """Demand frequency under the closed schedule at an open forecast n."""
        return self.frequency(CLOSED, max(n, self.lower(CLOSED)))

    def residual(self, policy: bool, n: Number, frequency: Number) -> Number:
        """S_j(n) when certification is demanded with the given frequency."""
        q = frequency * self.conditional_risk(policy, n)
        return self.b(policy) - self.h * q / (2 + self.r - q) - n

    def required_risk(self, policy: bool, n: Number) -> Number:
        """Risk that makes n the buyers' choice."""
        gap = self.b(policy) - n
        return (2 + self.r) * gap / (self.h + gap)

    def option_value(self, policy: bool, n: Number) -> Number:
        """V_j(n)."""
        a = self.effort(policy, n)
        u = self._standardized(policy, n)
        if u >= 1:
            return 0
        if u <= -1:
            return a * (self.mu - self.threshold(policy, n))
        return a * self.e * self.election.excess(u)

    def washington(self, policy: bool, n: Number) -> Number:
        """U_j(n)."""
        return (self.m1 + self.m2) * n + self.option_value(policy, n)


# ---------------------------------------------------------------------------
# Equilibrium sets
# ---------------------------------------------------------------------------


def bisect(f: Callable[[float], float], lo: float, hi: float) -> float:
    """Zero of f in [lo, hi] given opposite signs (or a zero) at the ends."""
    sign_lo = f(lo) > 0
    for _ in range(200):
        mid = (lo + hi) / 2
        if mid <= lo or mid >= hi:
            break
        if (f(mid) > 0) == sign_lo:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def _golden_minimum(f: Callable[[float], float], lo: float, hi: float) -> float:
    """Approximate minimizer of f on [lo, hi] by golden-section search."""
    ratio = (math.sqrt(5) - 1) / 2
    left, right = hi - ratio * (hi - lo), lo + ratio * (hi - lo)
    f_left, f_right = f(left), f(right)
    for _ in range(80):
        if f_left <= f_right:
            hi, right, f_right = right, left, f_left
            left = hi - ratio * (hi - lo)
            f_left = f(left)
        else:
            lo, left, f_left = left, right, f_right
            right = lo + ratio * (hi - lo)
            f_right = f(right)
    return (lo + hi) / 2


def zeros(
    f: Callable[[float], float], lo: float, hi: float, points: int = 400
) -> list[float]:
    """All zeros of f found on [lo, hi].

    Sign changes on a grid are refined by bisection. Interior local minima of
    |f| without a sign change are refined as well, so that a tangency is
    reported as a zero rather than missed.
    """
    width = hi - lo
    grid = [lo + width * i / points for i in range(points)] + [hi]
    values = [f(x) for x in grid]
    found = [x for x, v in zip(grid, values) if abs(v) <= ZERO_TOL]
    for i in range(points):
        v0, v1 = values[i], values[i + 1]
        if min(abs(v0), abs(v1)) > ZERO_TOL and (v0 > 0) != (v1 > 0):
            found.append(bisect(f, grid[i], grid[i + 1]))
    for i in range(1, points):
        trio = values[i - 1 : i + 2]
        same_sign = all(v > 0 for v in trio) or all(v < 0 for v in trio)
        if same_sign and abs(trio[1]) <= min(abs(trio[0]), abs(trio[2])):
            x = _golden_minimum(lambda s: abs(f(s)), grid[i - 1], grid[i + 1])
            if abs(f(x)) <= TANGENT_TOL * width:
                found.append(x)
    merged: list[float] = []
    for x in sorted(found):
        if not merged or x - merged[-1] > MERGE_TOL * width:
            merged.append(x)
    return merged


def mandatory_share(ec: Economy, policy: bool) -> float:
    """n_j^all, the share under mandatory demands (unique by Proposition 1)."""
    return bisect(
        lambda n: ec.residual(policy, n, 1), ec.lower(policy), ec.b(policy)
    )


@dataclass(frozen=True)
class EquilibriumSets:
    """Shares under closed weights and under the three open rules."""

    closed: list[float]
    prior: list[list[float]]  # one set for each closed share
    schedule: list[float]
    discretion: list[float]


def equilibrium_sets(ec: Economy, points: int = 400) -> EquilibriumSets:
    """Equilibrium sets of A.1 and A.4 by grid and bisection."""
    lo_c, hi_c = ec.lower(CLOSED), ec.b_closed
    lo_o, hi_o = ec.lower(OPEN), ec.b_open
    closed = zeros(
        lambda n: ec.residual(CLOSED, n, ec.frequency(CLOSED, n)), lo_c, hi_c, points
    )
    prior = []
    for n_c in closed:
        fixed = ec.frequency(CLOSED, n_c)
        prior.append(
            zeros(lambda n, k=fixed: ec.residual(OPEN, n, k), lo_o, hi_o, points)
        )
    schedule = zeros(
        lambda n: ec.residual(OPEN, n, ec.schedule(n)), lo_o, hi_o, points
    )
    discretion = zeros(
        lambda n: ec.residual(OPEN, n, ec.frequency(OPEN, n)), lo_o, hi_o, points
    )
    return EquilibriumSets(closed, prior, schedule, discretion)


SIX = (
    "retention under prior rule",
    "retention under closed schedule",
    "release under discretion",
    "higher American share",
    "lower alignment",
    "Washington gains",
)


def six_margins(
    ec: Economy, cost: Number, n_c: Number, n_p: Number, n_s: Number, n_d: Number
) -> list[Number]:
    """Margins of the six comparisons of Proposition 3, with cost = K/v.

    Computed from equilibrium objects at the given shares, not from the
    closed-form conditions of S2.
    """
    a_closed = ec.frequency(CLOSED, n_c) * ec.effort(CLOSED, n_c)
    a_prior = ec.frequency(CLOSED, n_c) * ec.effort(OPEN, n_p)
    a_schedule = ec.schedule(n_s) * ec.effort(OPEN, n_s)
    a_discretion = ec.frequency(OPEN, n_d) * ec.effort(OPEN, n_d)
    return [
        cost - (a_closed - a_prior),
        cost - (a_closed - a_schedule),
        (a_closed - a_discretion) - cost,
        n_d - n_c,
        a_closed - a_discretion,
        ec.washington(OPEN, n_d) - ec.washington(CLOSED, n_c),
    ]


# ---------------------------------------------------------------------------
# S1
# ---------------------------------------------------------------------------


def random_fraction(rng: random.Random, lo: F, hi: F, steps: int = 1000) -> F:
    """Random fraction in the open interval (lo, hi)."""
    return lo + (hi - lo) * F(rng.randrange(1, steps), steps)


def check_s1(report: Report, rng: random.Random, draws: int = 20000) -> None:
    """S1 in exact arithmetic, with boundary and control cases."""
    report.section("S1. Same-share comparisons (exact fractions)")
    counts: Counter[str] = Counter()
    violations: Counter[str] = Counter()
    elections = (UNIFORM, TRIANGULAR, SPLIT)
    cases = ("interior", "cap binds in C", "a_C equals one", "a_O close to one",
             "control a_O = 1")
    for i in range(draws):
        h, b_open, b_closed = (
            F(k, 1000) for k in sorted(rng.sample(range(1, 1000), 3))
        )
        r = rng.choice((F(0), F(1, 10), F(1, 2), F(2), F(10)))
        lo, hi = b_closed - h / (1 + r), b_open
        if lo > hi:
            counts["empty overlap, skipped"] += 1
            continue
        n = lo + (hi - lo) * rng.choice((F(0), F(1), F(rng.randrange(1, 100), 100)))
        z = ExceptionCost(
            rng.choice((F(0), F(1), F(rng.randrange(1, 10), 10))),
            random_fraction(rng, F(0), F(3)),
            random_fraction(rng, F(0), F(3)),
        )
        m2 = random_fraction(rng, F(0), F(3))
        base = Economy(b_closed, b_open, h, F(1), r, F(1), m2,
                       random_fraction(rng, F(1), F(2)), random_fraction(rng, F(0), F(1)),
                       z, elections[i % 3])
        p = base.suspension(n)
        if p == 0:
            same = all(
                base.effort(j, n) == 0
                and base.conditional_risk(j, n) == 0
                and base.threshold(j, n) == math.inf
                for j in (CLOSED, OPEN)
            )
            counts["control p = 0"] += 1
            violations["control p = 0 does not collapse"] += not same
            continue
        need_o, need_c = p * base.loss(OPEN, n), p * base.loss(CLOSED, n)
        case = cases[i % len(cases)]
        c = {
            "interior": need_c * (1 + random_fraction(rng, F(0), F(5))),
            "cap binds in C": random_fraction(rng, need_o, need_c),
            "a_C equals one": need_c,
            "a_O close to one": need_o * (1 + F(1, 10**6)),
            "control a_O = 1": need_o * random_fraction(rng, F(0), F(1)),
        }[case]
        ec = replace(base, c=c)
        a_c, a_o = ec.effort(CLOSED, n), ec.effort(OPEN, n)
        q_c, q_o = ec.conditional_risk(CLOSED, n), ec.conditional_risk(OPEN, n)
        t_c, t_o = ec.threshold(CLOSED, n), ec.threshold(OPEN, n)
        pi_c, pi_o = ec.frequency(CLOSED, n), ec.frequency(OPEN, n)
        counts[case] += 1
        violations["loss difference is n d"] += (
            ec.loss(CLOSED, n) - ec.loss(OPEN, n) != n * ec.d
        )
        violations["D > 0"] += not ec.failure_cost(n) > 0
        violations["pi_O <= pi_C"] += not pi_o <= pi_c
        if case == "control a_O = 1":
            violations["control a_O = 1 does not collapse"] += not (
                a_c == a_o == 1 and q_c == q_o == 0 and t_c == t_o == 0
            )
            continue
        violations["a_O < a_C"] += not a_o < a_c
        violations["Q_O > Q_C"] += not q_o > q_c
        violations["T_O > T_C"] += not t_o > t_c
        counts["strict fall in frequency"] += pi_o < pi_c
    report.note("Draws by case: " + "; ".join(f"{k}: {v}" for k, v in sorted(counts.items())))
    for name in sorted(violations):
        report.check(name, violations[name] == 0, f"violations: {violations[name]}")
    for case in cases + ("control p = 0",):
        report.check(f"case '{case}' was exercised", counts[case] >= 100, f"{counts[case]} draws")


# ---------------------------------------------------------------------------
# S2
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class S2Draw:
    """An economy in the class of S2 with its cost K/v and forced shares."""

    economy: Economy
    cost: float
    n_closed_all: float
    n_open_all: float


def s2_conditions(ec: Economy, cost: float, n_c: float, n_o: float) -> list[bool]:
    """Conditions of S2 on c, on e and (i)-(iv), at the forced shares."""
    alpha_c, alpha_o = ec.effort(CLOSED, n_c), ec.effort(OPEN, n_o)
    t_c = ec.threshold(CLOSED, n_c)
    left = max(n_o, ec.lower(CLOSED))
    return [
        ec.b_closed * (ec.b_closed / 2 + ec.h) < ec.c < 2 * (ec.b_open / 2 + ec.h) ** 2,
        0 < ec.e <= ec.mu,
        ec.threshold(CLOSED, left) <= ec.mu - ec.e
        and ec.mu + ec.e <= ec.threshold(OPEN, ec.b_open),
        n_c < ec.b_open,
        alpha_c - alpha_o < cost < alpha_c,
        (ec.m1 + ec.m2) * (ec.b_open - n_c) > alpha_c * (ec.mu - t_c),
    ]


def draw_s2(rng: random.Random, r: float, election: Election) -> S2Draw | None:
    """Draw an economy in the class, often close to one of its boundaries."""
    b_closed = rng.uniform(0.1, 0.95)
    h = b_closed * rng.uniform(0.05, 0.95)
    c_lo, c_hi = b_closed * (b_closed / 2 + h), 2 * (b_closed / 2 + h) ** 2
    share = rng.choice((1e-4, 0.999, rng.uniform(0, 1), rng.uniform(0, 1)))
    c = c_lo + (c_hi - c_lo) * share
    m2 = 10 ** rng.uniform(-1, 1)
    never = ExceptionCost(0.0, 1.0, 10 * m2)
    ec = Economy(b_closed, b_closed, h, c, r, 1.0, m2, 1.0, 1.0, never, election)
    n_c = mandatory_share(ec, CLOSED)
    gap = b_closed - n_c
    b_open = b_closed - gap * rng.choice((0.999, rng.uniform(0.01, 1), rng.uniform(0.01, 1)))
    if not (h < b_open and c < 2 * (b_open / 2 + h) ** 2 and n_c < b_open):
        return None
    ec = replace(ec, b_open=b_open)
    n_o = mandatory_share(ec, OPEN)
    lo = ec.threshold(CLOSED, max(n_o, ec.lower(CLOSED)))
    hi = ec.threshold(OPEN, b_open)
    width = hi - lo
    if width < 1e-2 * gap * m2:
        return None
    # Stay inside by 1e-6 of the width so that rounding cannot cross (i).
    lo, hi = lo + 1e-6 * width, hi - 1e-6 * width
    mode = rng.choice(("full", "low", "high", "random"))
    if mode == "low":
        hi = lo + width * rng.uniform(0.05, 0.2)
    elif mode == "high":
        lo = hi - width * rng.uniform(0.05, 0.2)
    elif mode == "random":
        start = rng.uniform(0, 0.9)
        lo, hi = lo + start * width, lo + (start + rng.uniform(0.05, 0.99 - start)) * width
    alpha_c, alpha_o = ec.effort(CLOSED, n_c), ec.effort(OPEN, n_o)
    cost = rng.choice((
        alpha_c - alpha_o + 1e-4 * alpha_o,
        alpha_c - 1e-4 * alpha_o,
        rng.uniform(alpha_c - alpha_o + 1e-4 * alpha_o, alpha_c - 1e-4 * alpha_o),
    ))
    mu, e = (lo + hi) / 2, (hi - lo) / 2
    needed = alpha_c * (mu - ec.threshold(CLOSED, n_c)) / (b_open - n_c)
    total = max(needed, m2) * rng.choice((1 + 1e-4, rng.uniform(1.01, 3)))
    ec = replace(ec, mu=mu, e=e, m1=total - m2)
    return S2Draw(ec, cost, n_c, n_o)


def check_threshold_formulas(ec: Economy) -> bool:
    """T_j, its derivative and monotonicity on I_j when exceptions never occur."""
    for policy in (CLOSED, OPEN):
        lo, hi = ec.lower(policy), ec.b(policy)
        previous = math.inf
        for i in range(21):
            n = lo + (hi - lo) * i / 20
            reach = ec.b(policy) + ec.h - n / 2
            if abs(ec.threshold(policy, n) - ec.m2 * (ec.c / reach - n)) > 1e-10 * ec.m2:
                return False
            step = 1e-5
            slope = (ec.threshold(policy, n + step) - ec.threshold(policy, n - step)) / (2 * step)
            formula = ec.m2 * (ec.c / (2 * reach**2) - 1)
            if abs(slope - formula) > 1e-4 * ec.m2 or formula >= 0:
                return False
            if not 0 < ec.effort(policy, n) < 1:
                return False
            value = ec.m2 * (ec.c / reach - n)
            if value >= previous:
                return False
            previous = value
    return True


def check_s2_search(report: Report, rng: random.Random, target: int = 200) -> None:
    """Random search over the class of S2."""
    report.raw("### Random search")
    report.raw("")
    report.raw("| r | economies | attempts | wrong shares | failed comparisons | "
               "failed threshold formulas | failed U_O = (m1+m2)B_O |")
    report.raw("|---|---|---|---|---|---|---|")
    totals: Counter[str] = Counter()
    for r in (0.0, 0.1, 1.0, 10.0, 1000.0):
        local: Counter[str] = Counter()
        while local["economies"] < target and local["attempts"] < 200 * target:
            local["attempts"] += 1
            election = ALL_ELECTIONS[local["economies"] % len(ALL_ELECTIONS)]
            draw = draw_s2(rng, r, election)
            if draw is None:
                continue
            ec = draw.economy
            if not all(s2_conditions(ec, draw.cost, draw.n_closed_all, draw.n_open_all)):
                totals["draws outside the class"] += 1
                continue
            local["economies"] += 1
            sets = equilibrium_sets(ec)
            tolerance = 1e-6 * h_width(ec)
            shares_ok = (
                matches(sets.closed, draw.n_closed_all, tolerance)
                and matches(sets.prior[0], draw.n_open_all, tolerance)
                and matches(sets.schedule, draw.n_open_all, tolerance)
                and matches(sets.discretion, ec.b_open, tolerance)
            )
            local["wrong shares"] += not shares_ok
            local["formulas"] += not check_threshold_formulas(ec)
            if not shares_ok:
                continue
            quadruple = (sets.closed[0], sets.prior[0][0], sets.schedule[0], sets.discretion[0])
            local["comparisons"] += min(six_margins(ec, draw.cost, *quadruple)) <= 0
            u_open = ec.washington(OPEN, sets.discretion[0])
            local["payoff"] += abs(u_open - (ec.m1 + ec.m2) * ec.b_open) > 1e-9 * u_open
            # (iii) and (iv) are also necessary: step just outside each one.
            alpha_c = ec.effort(CLOSED, draw.n_closed_all)
            alpha_o = ec.effort(OPEN, draw.n_open_all)
            below = six_margins(ec, alpha_c - alpha_o - 1e-4 * alpha_o, *quadruple)
            above = six_margins(ec, alpha_c + 1e-4 * alpha_o, *quadruple)
            totals["necessity of (iii) fails"] += not (max(below[:2]) < 0 and above[2] < 0)
            needed = alpha_c * (ec.mu - ec.threshold(CLOSED, draw.n_closed_all))
            total = (1 - 1e-4) * needed / (ec.b_open - draw.n_closed_all)
            if total > ec.m2:
                totals["draws testing (iv) from outside"] += 1
                poor = replace(ec, m1=total - ec.m2)
                totals["necessity of (iv) fails"] += six_margins(poor, draw.cost, *quadruple)[5] >= 0
        report.raw(
            f"| {r:g} | {local['economies']} | {local['attempts']} | {local['wrong shares']} | "
            f"{local['comparisons']} | {local['formulas']} | {local['payoff']} |"
        )
        totals["bad"] += (local["wrong shares"] + local["comparisons"]
                          + local["formulas"] + local["payoff"])
        totals["short"] += local["economies"] < target
    report.raw("")
    report.check("every economy in the class behaves as stated", totals["bad"] == 0)
    report.check("the target number of economies was reached at every rate", totals["short"] == 0)
    report.check("draws satisfy the conditions as coded independently",
                 totals["draws outside the class"] == 0,
                 f"outside: {totals['draws outside the class']}")
    report.check("(iii) is necessary", totals["necessity of (iii) fails"] == 0)
    report.check("(iv) is necessary", totals["necessity of (iv) fails"] == 0,
                 f"{totals['draws testing (iv) from outside']} economies tested")


def h_width(ec: Economy) -> float:
    """Common width h/(1+r) of the feasible intervals."""
    return ec.h / (1 + ec.r)


def matches(found: Sequence[float], expected: float, tolerance: float) -> bool:
    """Whether the set found is the single expected share."""
    return len(found) == 1 and abs(found[0] - expected) <= tolerance


def check_s2_example(report: Report) -> None:
    """The economy at r = 0.10 given in S2, exactly, and a negative control."""
    report.raw("")
    report.raw("### The economy at r = 0.10")
    report.raw("")
    never = ExceptionCost(F(0), F(1), F(2))
    ec = Economy(F("0.55"), F("0.52"), F("0.265"), F("0.42375"), F("0.10"), F(1), F(1),
                 F("0.27"), F("0.004"), never, UNIFORM)
    cost = F("0.40")
    half, left, right = F(1, 2), F("0.4577"), F("0.4578")
    report.check("n_C^all is exactly 1/2", ec.residual(CLOSED, half, 1) == 0)
    report.check("alpha_C = 2/3 and T_C = 1/4",
                 ec.effort(CLOSED, half) == F(2, 3) and ec.threshold(CLOSED, half) == F(1, 4))
    report.check("n_O^all lies in (0.4577, 0.4578)",
                 ec.residual(OPEN, left, 1) > 0 > ec.residual(OPEN, right, 1))
    report.check("bounds on c",
                 ec.b_closed * (ec.b_closed / 2 + ec.h) < ec.c < 2 * (ec.b_open / 2 + ec.h) ** 2)
    report.check("(i), first part, from the bracket",
                 ec.lower(CLOSED) < left and ec.threshold(CLOSED, left) < ec.mu - ec.e,
                 f"T_C(0.4577) = {float(ec.threshold(CLOSED, left)):.6f}")
    report.check("(i), second part", ec.mu + ec.e < ec.threshold(OPEN, ec.b_open),
                 f"T_O(B_O) = {float(ec.threshold(OPEN, ec.b_open)):.6f}")
    report.check("(ii)", half < ec.b_open)
    report.check("(iii), from the bracket",
                 ec.effort(CLOSED, half) - ec.effort(OPEN, left) < cost < ec.effort(CLOSED, half))
    gain = 2 * (ec.b_open - half) - F(2, 3) * (ec.mu - F(1, 4))
    report.check("(iv), Washington gains 2/75", gain == F(2, 75))

    approx = Economy(0.55, 0.52, 0.265, 0.42375, 0.10, 1.0, 1.0, 0.27, 0.004,
                     ExceptionCost(0.0, 1.0, 2.0), UNIFORM)
    sets = equilibrium_sets(approx, 2000)
    n_o = mandatory_share(approx, OPEN)
    report.check("equilibrium sets of the example",
                 matches(sets.closed, 0.5, 1e-9) and matches(sets.prior[0], n_o, 1e-9)
                 and matches(sets.schedule, n_o, 1e-9) and matches(sets.discretion, 0.52, 1e-9),
                 f"closed {sets.closed}, prior {sets.prior[0]}, "
                 f"schedule {sets.schedule}, discretion {sets.discretion}")
    wide = equilibrium_sets(replace(approx, e=0.01), 2000).schedule
    report.check("negative control: with e = 0.01 condition (i) fails and the schedule "
                 "share moves to (0.466, 0.467)",
                 len(wide) == 1 and 0.466 < wide[0] < 0.467, f"schedule {wide}")


def check_s2_every_rate(report: Report) -> None:
    """A member of the class at each finite rate (construction in the notes)."""
    report.raw("")
    report.raw("### A member of the class at every rate")
    report.raw("")
    for r in (0.0, 0.05, 0.1, 0.5, 1.0, 3.0, 5.0, 10.0, 100.0, 1000.0):
        ec = Economy(0.55, 0.55, 0.265, 0.42375, r, 1.0, 1.0, 1.0, 1.0,
                     ExceptionCost(0.0, 1.0, 2.0), UNIFORM)
        n_c = mandatory_share(ec, CLOSED)
        gap, t_c = 0.55 - n_c, ec.threshold(CLOSED, n_c)
        ec = replace(ec, b_open=0.55 - 0.6 * gap, mu=t_c + 0.525 * gap, e=0.075 * gap)
        n_o = mandatory_share(ec, OPEN)
        alpha_c, alpha_o = ec.effort(CLOSED, n_c), ec.effort(OPEN, n_o)
        cost = alpha_c - alpha_o / 2
        ok = all(s2_conditions(ec, cost, n_c, n_o))
        sets = equilibrium_sets(ec)
        tolerance = 1e-6 * h_width(ec)
        ok = ok and (matches(sets.closed, n_c, tolerance)
                     and matches(sets.prior[0], n_o, tolerance)
                     and matches(sets.schedule, n_o, tolerance)
                     and matches(sets.discretion, ec.b_open, tolerance))
        report.check(f"r = {r:g}", ok, f"n_C = {n_c:.6f}, n_O^all = {n_o:.6f}, B_O = {ec.b_open:.6f}")


# ---------------------------------------------------------------------------
# S3
# ---------------------------------------------------------------------------


def table_one(mu: str, exact: bool = True) -> Economy:
    """Economy of Table 1 at a given mean valuation."""
    kind: Callable[[str], Number] = F if exact else float
    return Economy(kind("0.27"), kind("0.21"), kind("0.17"), kind("0.23"), kind("0.10"),
                   kind("1"), kind("1"), kind(mu), kind("0.05"),
                   ExceptionCost(kind("1"), kind("1"), kind("1")), UNIFORM)


@dataclass(frozen=True)
class Enclosure:
    """Bounds on model objects over a subinterval [x, y] in Table 1's economy.

    They use only the monotonicity of 1-n, L_j, D and of
    (1-n/2)/((1-n)(B_j+h-n/2)), hence need no monotonicity of T_j or a_j.
    """

    ec: Economy
    policy: bool
    x: F
    y: F

    def _ratio(self, n: F) -> F:
        """c(1-n/2)/((1-n)(B_j+h-n/2)), increasing in n; T_j = ratio - D."""
        reach = self.ec.b(self.policy) + self.ec.h - n / 2
        return self.ec.c * (1 - n / 2) / ((1 - n) * reach)

    def threshold_upper(self) -> F:
        """Upper bound on T_j."""
        return self._ratio(self.y) - (self.x - self.x**2 / 2)

    def threshold_lower(self) -> F:
        """Lower bound on T_j."""
        return self._ratio(self.x) - (self.y - self.y**2 / 2)

    def risk_lower(self) -> F:
        """Lower bound on Q_j."""
        effort = (1 - self.x) * self.ec.loss(self.policy, self.y) / self.ec.c
        return (1 - self.y) * (1 - effort)

    def risk_upper(self) -> F:
        """Upper bound on Q_j."""
        effort = (1 - self.y) * self.ec.loss(self.policy, self.x) / self.ec.c
        return (1 - self.x) * (1 - effort)


def certify(
    ec: Economy, policy: bool, lo: F, hi: F, test: Callable[[Enclosure], bool],
    max_leaves: int = 20000,
) -> int:
    """Number of subintervals on which the test certifies [lo, hi]; 0 if it fails."""
    stack, leaves = [(lo, hi)], 0
    while stack:
        x, y = stack.pop()
        if test(Enclosure(ec, policy, x, y)):
            leaves += 1
        elif y - x < F(1, 10**7) or leaves + len(stack) > max_leaves:
            return 0
        else:
            mid = (x + y) / 2
            stack += [(x, mid), (mid, y)]
    return leaves


def check_s3_exact(report: Report) -> None:
    """Exact bounds of S3."""
    report.section("S3. Table 1's economy")
    report.raw("### Exact bounds")
    report.raw("")
    ec = table_one("0.635")
    lo_c, tenth = ec.lower(CLOSED), F(1, 10)
    c1, c2, o1, o2 = F("0.2003"), F("0.2004"), F("0.1132"), F("0.1134")
    report.check("n_C^all in (0.2003, 0.2004)",
                 ec.residual(CLOSED, c1, 1) > 0 > ec.residual(CLOSED, c2, 1))
    report.check("n_O^all in (0.1132, 0.1134)",
                 ec.residual(OPEN, o1, 1) > 0 > ec.residual(OPEN, o2, 1))
    # a_j increases where -L_j + (1-n)(B_j+h-n) > 0. Bound it over the bracket.
    report.check("a_C increases on its bracket",
                 (1 - c2) * (ec.b_closed + ec.h - c2) > ec.loss(CLOSED, c2))
    report.check("a_O increases on its bracket",
                 (1 - o2) * (ec.b_open + ec.h - o2) > ec.loss(OPEN, o2))
    a_c1, a_c2 = ec.effort(CLOSED, c1), ec.effort(CLOSED, c2)
    a_o1, a_o2 = ec.effort(OPEN, o1), ec.effort(OPEN, o2)
    report.check("0.23668 < alpha_C < 0.23674", F("0.23668") < a_c1 < a_c2 < F("0.23674"))
    report.check("0.14115 < alpha_O < 0.14133", F("0.14115") < a_o1 < a_o2 < F("0.14133"))
    report.check("n_O^all lies below the lowest feasible closed share 127/1100",
                 o2 < lo_c == F(127, 1100))
    report.check("T_C(lo_C) < 0.5322", ec.threshold(CLOSED, lo_c) < F("0.5322"),
                 f"{float(ec.threshold(CLOSED, lo_c)):.6f}")

    split, top = F("0.204"), ec.b_closed
    leaves = certify(ec, CLOSED, lo_c, split, lambda s: s.threshold_upper() <= F("0.585"))
    report.check("T_C <= 0.585 on [lo_C, 0.204]", leaves > 0, f"{leaves} subintervals")

    def closed_overshoots(s: Enclosure) -> bool:
        """Actual closed risk exceeds the required risk at mu = 0.635."""
        slack = F("0.685") - s.threshold_upper()
        frequency = min(F(1), slack / tenth)
        return slack > 0 and frequency * s.risk_lower() > ec.required_risk(CLOSED, s.x)

    leaves = certify(ec, CLOSED, split, top, closed_overshoots)
    report.check("S_C < 0 on [0.204, 0.27] for mu >= 0.635", leaves > 0, f"{leaves} subintervals")

    # Hand certificate for the same claim (cubic in t = 0.27 - n).
    report.check("chord and tangent used by hand",
                 ec.threshold(CLOSED, top) <= F("0.66001")
                 and ec.threshold(CLOSED, split) <= F("0.66001") - F("1.1443") * F("0.066")
                 and all(ec.conditional_risk(CLOSED, top - t) >= F("0.5334") + F("1.0895") * t
                         for t in (F(k, 1000) for k in range(67))))
    const = F("0.17") * F("0.5334") * F("0.02499")
    linear = (F("0.5334") + F("0.17") * F("1.0895")) * F("0.02499") \
        + F("0.17") * F("0.5334") * F("1.1443") - F("0.21")
    square = F("1.0895") * F("0.02499") + (F("0.5334") + F("0.17") * F("1.0895")) * F("1.1443")
    cube = F("1.0895") * F("1.1443")
    shift = F("0.047")
    lin2, sq2 = linear - cube * shift**2, square + 2 * cube * shift
    report.check("negative discriminant of the minorizing quadratic",
                 lin2**2 - 4 * sq2 * const < 0 < sq2, f"{float(lin2**2 - 4 * sq2 * const):.3e}")

    def schedule_overshoots(s: Enclosure) -> bool:
        """Open risk at the closed frequency exceeds the required risk."""
        closed = Enclosure(ec, CLOSED, s.x, s.y)
        frequency = min(F(1), (F("0.685") - closed.threshold_upper()) / tenth)
        return frequency > 0 and frequency * s.risk_lower() > ec.required_risk(OPEN, s.x)

    leaves = certify(ec, OPEN, split, ec.b_open, schedule_overshoots)
    report.check("schedule residual < 0 on [0.204, 0.21] for mu >= 0.635", leaves > 0,
                 f"{leaves} subintervals; T_C(0.21) = {float(ec.threshold(CLOSED, ec.b_open)):.6f}")

    def open_undershoots(s: Enclosure) -> bool:
        """Open risk stays below the required risk at mu = 0.650."""
        excess = F("0.70") - s.threshold_lower()
        return excess <= 0 or excess / tenth * s.risk_upper() < ec.required_risk(OPEN, s.y)

    leaves = certify(ec, OPEN, o1, ec.b_open, open_undershoots)
    report.check("S_O > 0 on [0.1132, 0.21) for mu <= 0.650", leaves > 0, f"{leaves} subintervals")
    report.check("no demand at B_O", ec.threshold(OPEN, ec.b_open) >= F("0.70"),
                 f"T_O(B_O) = {float(ec.threshold(OPEN, ec.b_open)):.6f}")

    report.check("comparisons 1 and 2", a_c2 - a_o1 < F("0.12"), f"< {float(a_c2 - a_o1):.6f}")
    report.check("comparisons 3 and 5", a_c1 > F("0.23"), f"> {float(a_c1):.6f}")
    report.check("comparison 4", ec.b_open - c2 == F("0.0096"))
    gain = 2 * (ec.b_open - c2) - a_c2 * (F("0.650") - ec.threshold(CLOSED, c1))
    report.check("comparison 6 (T_C increases on the bracket)",
                 gain > F("0.0029") and ec.threshold(CLOSED, c2) > ec.threshold(CLOSED, c1),
                 f"gain > {float(gain):.6f}")


def check_s3_scan(report: Report, steps: int = 30) -> None:
    """Equilibrium sets of S3 by grid and bisection over the range of mu."""
    report.raw("")
    report.raw("### Floating-point scan")
    report.raw("")
    bad_sets = bad_same = 0
    smallest = [math.inf] * 6
    for i in range(steps + 1):
        ec = replace(table_one("0.635", exact=False), mu=0.635 + 0.015 * i / steps)
        sets = equilibrium_sets(ec, 2000)
        sizes = [len(sets.closed), len(sets.prior[0]), len(sets.schedule), len(sets.discretion)]
        if sizes != [1, 1, 1, 1]:
            bad_sets += 1
            continue
        n_c, n_p, n_s, n_d = sets.closed[0], sets.prior[0][0], sets.schedule[0], sets.discretion[0]
        lam = ec.frequency(CLOSED, n_c)
        same = (
            abs(n_p - n_s) < 1e-12
            and lam == 1 == ec.schedule(n_s)
            and abs(ec.effort(OPEN, n_p) - ec.effort(OPEN, n_s)) < 1e-12
            and 0.1132 < n_s < 0.1134
        )
        bad_same += not same
        for cost in (0.12, 0.23):
            for k, margin in enumerate(six_margins(ec, cost, n_c, n_p, n_s, n_d)):
                smallest[k] = min(smallest[k], margin)
    report.check("all four sets are singletons", bad_sets == 0, f"{steps + 1} means")
    report.check("schedule and prior rule give the same share, risk and alignment", bad_same == 0)
    for name, margin in zip(SIX, smallest):
        report.check(f"{name} at K/v in {{0.12, 0.23}}", margin > 0, f"smallest margin {margin:.6f}")


# ---------------------------------------------------------------------------
# Firm-by-firm payoffs, used in S4 and S5
# ---------------------------------------------------------------------------


def firm_values(
    ec: Economy, policy: bool, x: Number, starts_us: bool
) -> tuple[Number, Number, Number]:
    """First-date, second-date-with-access and second-date-after-cutoff payoffs.

    The Chinese payoff without experience under closed weights is zero. The
    American payoff B_C - x does not change with release, which adds d to the
    Chinese payoff on each date.
    """
    us = ec.b_closed - x
    chinese = ec.d if policy else 0
    if starts_us:
        return us, max(us + ec.h, chinese), chinese
    return chinese, max(us, chinese + ec.h), chinese + ec.h


def partner_payoff(ec: Economy, policy: bool, n: Number, frequency: Number) -> Number:
    """Partner's payoff in S5 by integrating over firms.

    The integrand is linear between the listed breakpoints, so the midpoint
    rule on each piece is exact.
    """
    inner = {n, ec.b_closed, ec.b_open}
    for b in (ec.b_closed, ec.b_open):
        inner |= {b - ec.h, b + ec.h}
    points = sorted({0, 1} | {x for x in inner if 0 < x < 1})
    a = ec.effort(policy, n)
    q = frequency * ec.conditional_risk(policy, n)
    total: Number = 0
    for left, right in zip(points, points[1:]):
        x = (left + right) / 2 if isinstance(left + right, (float, F)) else F(left + right, 2)
        first, access, cutoff = firm_values(ec, policy, x, x < n)
        total += (right - left) * (first + (1 - q) * access + q * cutoff)
    return total - frequency * ec.c * a * a / 2


def partner_change(
    ec: Economy, n_c: Number, n_o: Number, pi_c: Number, pi_o: Number
) -> tuple[Number, Number, Number]:
    """The three terms of the closed formula of S5."""
    a_c, a_o = ec.effort(CLOSED, n_c), ec.effort(OPEN, n_o)
    return (
        ec.d * (2 - ec.b_closed - ec.b_open),
        (ec.b_closed - n_c) ** 2 - (ec.b_open - n_o) ** 2,
        ec.c * (pi_c * a_c * (1 - a_c * F(1, 2)) - pi_o * a_o * (1 - a_o * F(1, 2))),
    )


# ---------------------------------------------------------------------------
# S4
# ---------------------------------------------------------------------------


def check_s4(report: Report, rng: random.Random, draws: int = 2000) -> None:
    """Commitment to ordinary service against release under complete deterrence."""
    report.section("S4. Commitment to ordinary service")
    never = ExceptionCost(0.0, 1.0, 2.0)
    pairs = {
        "Table 1, mu = 0.64": table_one("0.64", exact=False),
        "Table 1, mu = 0.68": table_one("0.68", exact=False),
        "S2 example": Economy(0.55, 0.52, 0.265, 0.42375, 0.10, 1.0, 1.0, 0.27, 0.004,
                              never, UNIFORM),
    }
    for name, ec in pairs.items():
        sets = equilibrium_sets(ec, 2000)
        n_c, n_d = sets.closed[0], sets.discretion[0]
        deterrence = ec.frequency(CLOSED, n_c) == 1 and ec.frequency(OPEN, n_d) == 0
        margins = ec.m1 + ec.m2
        released = ec.washington(OPEN, n_d)
        committed = zeros(lambda n: ec.residual(CLOSED, n, 0), ec.lower(CLOSED), ec.b_closed, 2000)
        report.check(
            f"{name}: payoffs under complete deterrence and commitment",
            deterrence and abs(released - margins * ec.b_open) < 1e-12
            and matches(committed, ec.b_closed, 1e-12),
            f"retained {ec.washington(CLOSED, n_c):.6f}, released {released:.6f}, "
            f"committed {margins * ec.b_closed:.6f}",
        )
    wrong_start = wrong_repeat = 0
    for _ in range(draws):
        h, b_open, b_closed = (F(k, 1000) for k in sorted(rng.sample(range(1, 1000), 3)))
        r = rng.choice((F(0), F(1, 10), F(1), F(100)))
        ec = Economy(b_closed, b_open, h, F(1), r, F(1), F(1), F(1), F(1, 2),
                     ExceptionCost(F(0), F(1), F(2)), UNIFORM)
        for policy in (CLOSED, OPEN):
            x = F(rng.randrange(0, 10**6), 10**6) + F(1, 10**7)
            us_1, us_2, _ = firm_values(ec, policy, x, True)
            cn_1, cn_2, _ = firm_values(ec, policy, x, False)
            prefers_us = us_1 + us_2 / (1 + r) > cn_1 + cn_2 / (1 + r)
            wrong_start += prefers_us != (x < ec.b(policy))
            chinese = ec.d if policy else 0
            repeats = (us_2 == b_closed - x + h) if prefers_us else (cn_2 == chinese + h)
            wrong_repeat += not repeats
    report.check("with secure access firm x starts American exactly when x < B_j",
                 wrong_start == 0, f"{2 * draws} exact firm draws")
    report.check("with secure access every firm repeats its supplier", wrong_repeat == 0)
    report.note("Beijing: alignment is zero with closed weights and nonnegative after release, "
                "so its gross benefit is at most zero, below K > 0. It retains.")


# ---------------------------------------------------------------------------
# S5
# ---------------------------------------------------------------------------

S5_EXPECTED = {
    "Table 1, mu = 0.35": "0.091200",
    "Table 1, mu = 0.631": "0.136325",
    "Table 1, mu = 0.64": "0.144051",
    "Table 1, mu = 0.68": "0.144051",
    "Table 1, mu = 0.80": "0.104509",
    "A.7 induced demand, mu = 0.60": "-0.115438",
}


def check_s5(report: Report, rng: random.Random, draws: int = 3000) -> None:
    """The formula for the partner's payoff and its six values."""
    report.section("S5. Partner's payoff")
    bad_formula = bad_marginal = capped = 0
    for i in range(draws):
        h, b_open, b_closed = (F(k, 1000) for k in sorted(rng.sample(range(1, 1000), 3)))
        r = rng.choice((F(0), F(1, 10), F(1), F(10)))
        z = ExceptionCost(rng.choice((F(0), F(1, 2), F(1))), F(1), random_fraction(rng, F(0), F(2)))
        c = random_fraction(rng, F(0), F(1))
        ec = Economy(b_closed, b_open, h, c, r, F(1), F(1), F(1), F(1, 2), z, UNIFORM)
        shares = [ec.lower(j) + (ec.b(j) - ec.lower(j)) * F(rng.randrange(0, 101), 100)
                  for j in (CLOSED, OPEN)]
        rates = [F(rng.randrange(0, 11), 10) for _ in range(2)]
        direct = (partner_payoff(ec, OPEN, shares[1], rates[1])
                  - partner_payoff(ec, CLOSED, shares[0], rates[0]))
        bad_formula += direct != sum(partner_change(ec, *shares, *rates))
        capped += ec.effort(CLOSED, shares[0]) == 1 or ec.effort(OPEN, shares[1]) == 1
        # The marginal firm lowers the undiscounted sum by r(B_j - n_j).
        policy = bool(i % 2)
        n = shares[policy]
        q = ec.required_risk(policy, n)
        us = firm_values(ec, policy, n, True)
        cn = firm_values(ec, policy, n, False)
        difference = us[0] - cn[0] + (1 - q) * (us[1] - cn[1]) + q * (us[2] - cn[2])
        bad_marginal += difference != -r * (ec.b(policy) - n)
    report.check("formula equals firm-by-firm accounting (exact)", bad_formula == 0,
                 f"{draws} draws, effort capped at one in {capped}")
    report.check("the marginal firm lowers the undiscounted sum by r(B_j - n_j) (exact)",
                 bad_marginal == 0)

    induced = Economy(0.628, 0.56, 0.50, 0.50, 0.10, 1.0, 1.0, 0.60, 0.05,
                      ExceptionCost(1.0, 1.0, 1.0), UNIFORM)
    economies = {name: table_one(name.rsplit(" ", 1)[1], exact=False)
                 for name in S5_EXPECTED if name.startswith("Table 1")}
    economies["A.7 induced demand, mu = 0.60"] = induced
    report.raw("")
    report.raw("| Economy | n_C | n_O | pi_C | pi_O | fallback | selection | demands | change |")
    report.raw("|---|---|---|---|---|---|---|---|---|")
    outcomes: list[tuple[str, bool, str]] = []
    for name, ec in economies.items():
        sets = equilibrium_sets(ec, 4000)
        single = len(sets.closed) == 1 and len(sets.discretion) == 1
        n_c, n_o = sets.closed[0], sets.discretion[0]
        pi_c, pi_o = ec.frequency(CLOSED, n_c), ec.frequency(OPEN, n_o)
        terms = partner_change(ec, n_c, n_o, pi_c, pi_o)
        change = sum(terms)
        direct = partner_payoff(ec, OPEN, n_o, pi_o) - partner_payoff(ec, CLOSED, n_c, pi_c)
        report.raw(f"| {name} | {n_c:.6f} | {n_o:.6f} | {pi_c:.6f} | {pi_o:.6f} | "
                   + " | ".join(f"{t:.6f}" for t in terms) + f" | {change:.6f} |")
        ok = single and abs(change - direct) < 1e-12 and f"{change:.6f}" == S5_EXPECTED[name]
        outcomes.append((name, ok, f"direct {direct:.9f}, expected {S5_EXPECTED[name]}"))
    report.raw("")
    for name, ok, detail in outcomes:
        report.check(f"{name}: unique shares, both routes agree, value as in the notes", ok, detail)


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------


def check_elections(report: Report) -> None:
    """The electoral laws are mean zero with matching CDF and excess function."""
    report.section("Electoral distributions")
    for law in ALL_ELECTIONS:
        ends = abs(law.cdf(-1)) < 1e-12 and abs(law.cdf(1) - 1) < 1e-12
        mean_zero = abs(law.excess(-1) - 1) < 1e-12 and abs(law.excess(1)) < 1e-12
        slopes = True
        for i in range(1, 40):
            u = -1 + 2 * (i + 0.37) / 41
            slope = (law.excess(u + 1e-6) - law.excess(u - 1e-6)) / 2e-6
            slopes = slopes and abs(slope + 1 - law.cdf(u)) < 1e-4
        report.check(f"{law.name}", ends and mean_zero and slopes)


def main() -> int:
    """Run every check, write the results file and return the exit status."""
    rng = random.Random(SEED)
    report = Report()
    check_elections(report)
    check_s1(report, rng)
    report.section("S2. A class with closed-form conditions")
    check_s2_search(report, rng)
    check_s2_example(report)
    check_s2_every_rate(report)
    check_s3_exact(report)
    check_s3_scan(report)
    check_s4(report, rng)
    check_s5(report, rng)
    report.write(RESULTS)
    print(f"{report.checks} checks, {report.failures} failures. Results in {RESULTS.name}")
    return 1 if report.failures else 0


if __name__ == "__main__":
    sys.exit(main())
