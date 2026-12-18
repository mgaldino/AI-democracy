"""Empates no ramo intermediário. Executar da raiz, depois do verificador principal."""
from fractions import Fraction as F
from pathlib import Path
from verificar_ia_fechamento import (
    base, bisect, check, closed, cost, delta, endpoints, evaluate,
    fmt, h, inverse, opened, rF, v,
)


def gains(j, n):
    mu = inverse(j, n)
    p, _, a, _, Q = base(j, n)
    b, loss = j
    w = (b - n) / Q
    check(abs(w * (1-a) * p - (b-n)/loss) == 0, "risco")
    check(abs(a*w - 2*n*(b-n)/(1-a)) == 0, "influência")
    income = n * (1 - (b - n)/loss)
    gov = n + a * h * w**2
    if j == closed:
        return v*a*w-cost, opened[0]-gov, opened[0]-income
    return v*(F(".24")-a*w)-cost, gov-F(".1568")-F(".24")*mu, income-F(".2176")


out = ["# Conferência dos empates da prova 16", "",
       "Raízes interiores no ramo misto, por bisseção racional. Médias e bases arredondadas.",
       "A unicidade dos cruzamentos é demonstrada no texto.", "",
       "| Acesso com multiplicidade | Ator | n | μ |", "|---|---|---:|---:|"]
for j, i, sign, lo, hi in (
        (closed, 0, -1, ".45", ".47"), (closed, 1, -1, ".54", ".56"),
        (closed, 2, -1, ".56", ".628"), (opened, 0, 1, ".52", ".53")):
    r, L, K = endpoints(j)
    check(r < F(lo) < F(hi) <= j[0], "intervalo")
    n = bisect(lambda x: sign * gains(j, x)[i], F(lo), F(hi))
    mu = inverse(j, n)
    check(L < mu < K and abs(gains(j, n)[i]) < F("1e-24"), "empate")
    f = evaluate(closed, n if j == closed else rF, mu)
    o = evaluate(opened, opened[0] if j == closed else n, mu)
    check(gains(j, n) == delta(f, o), "reconstrução")
    if j == opened:
        check(o[6] < f[6] and o[5] > f[5], "sinais em O")
    name = ("Pequim", "Washington", "Firmas americanas")[i]
    out.append(f"| {'F' if j == closed else 'O'} | {name} | {fmt(n, 9)} | {fmt(mu, 9)} |")
out.extend(["", "A comparação dos pagamentos diretos com as expressões do ramo misto foi exata nos quatro pontos testados.", ""])
Path("quality_reports/2026-12-18_ia_fechamento_faixas.md").write_text("\n".join(out), encoding="utf8")
