"""Conferência independente das quatro tabelas e das fronteiras. Python >= 3.10."""
from fractions import Fraction as F
from pathlib import Path


def check(ok, label):
    if not ok:
        raise ArithmeticError(label)


def fmt(x, d=6):
    return f"{float(x):.{d}f}"


h, c, v, R, phi = map(F, (".05", ".5", ".6", ".1", ".2"))
cost = R * (1 + phi)
closed = (F(".628"), F(".5"))
opened = (F(".56"), F(".25"))
alt = (F(".54"), F(".25"))


def base(j, n):
    _, loss = j
    p = 1 - n
    D = n * p + n**2 / 2
    a = n * loss * p / c
    T = (1 - a) * D / a
    Q = loss * p * (1 - a)
    check(T == (c / loss / p + c / loss - 1 + p**2) / 2, "T")
    return p, D, a, T, Q


def bisect(fn, lo, hi):
    check(fn(lo) <= 0 <= fn(hi), "bracket")
    for _ in range(96):
        x = (lo + hi) / 2
        if fn(x) == 0:
            return x
        if fn(x) < 0:
            lo = x
        else:
            hi = x
    check(fn(lo) < 0 < fn(hi) and hi - lo < F("1e-27"), "bracket final")
    return (lo + hi) / 2


def inverse(j, n):
    _, _, _, T, Q = base(j, n)
    return T - h + 2 * h * (j[0] - n) / Q


def endpoints(j):
    b, loss = j
    r = bisect(lambda n: n + base(j, n)[4] - b, b - loss, b)
    if j == closed:
        check(abs(r - F(".4")) < F("1e-27"), "rF")
        r = F(".4")
    lower = F(".4") if j == closed else F(".41")
    check(lower <= r < b, "r")
    u = 1 - lower
    check((c / loss / u**2 - 2 * u) / 2 > 2 * h / base(j, b)[4], "M crescente")
    L, K = base(j, r)[3] + h, base(j, b)[3] - h
    check(L < K, "intervalo")
    return r, L, K


def roots(j, mu):
    # Os testes de igualdade exata dos limites usam rF exato. Para O
    # só consultamos médias a distância positiva das duas fronteiras.
    b = j[0]
    r, L, K = endpoints(j)
    values = []
    if mu >= L:
        values.append(r)
    if L < mu < K:
        values.append(bisect(lambda n: inverse(j, n) - mu, r, b))
    if mu <= K:
        values.append(b)
    return values


def evaluate(j, n, mu):
    b, loss = j
    p, D, a, T, Q = base(j, n)
    lo, hi = mu - h, mu + h
    left = min(hi, max(lo, T))
    pi = (hi - left) / (2 * h)
    A = pi * a
    q = pi * (1 - a) * p
    profit = n * (1 - q)
    V = a * (max(0, hi - T)**2 - max(0, lo - T)**2) / (4 * h)
    # Integração direta sobre os estados de corte e de exceção.
    direct = profit + A * (hi + left) / 2 - pi * (1 - a) * n**2 / 2
    check(n + V == direct, "contabilidade")
    check(abs(n + loss * q - b) < F("1e-24"), "adoção")
    return (n, T, pi, A, q, profit, direct)


def delta(f, o):
    return v * (f[3] - o[3]) - cost, o[6] - f[6], o[5] - f[5]


def decide(dc):
    return "publicar" if dc > 0 else "reter"


def prefer(du):
    return "abertura" if du > 0 else ("retenção" if du < 0 else "indiferente")


lines = ["# Contas do fechamento analítico", "",
         "Dados sintéticos. Frações exatas nas operações. Bisseções com largura inferior a 1e-27.",
         "Decimais arredondados na impressão. Diferenças em O menos F por mercado.", "",
         "## Fronteiras da proposição 5", "",
         "| Acesso | r | L | K |", "|---|---:|---:|---:|"]
for label, j in (("F", closed), ("O", opened), ("O alternativo", alt)):
    lines.append("| " + label + " | " + " | ".join(fmt(x, 10) for x in endpoints(j)) + " |")
rF, LF, KF = endpoints(closed)
rO, LO, KO = endpoints(opened)
check(F(".436") < rO < F(".437"), "isolamento O")
check(LF < F("1.2") < KF < F("1.5") < F("1.68") < F("1.8") < LO < KO < 3, "ordem")
for mu, count in ((LF-h, 1), (LF, 2), (F("1.2"), 3), (KF, 2), (KF+h, 1)):
    check(len(roots(closed, mu)) == count, "contagem F")
    for n in roots(closed, mu):
        evaluate(closed, n, mu)
check(len(roots(opened, (LO+KO)/2)) == 3, "contagem O")
for n in roots(opened, (LO+KO)/2):
    evaluate(opened, n, (LO+KO)/2)
check(cost == F(".12") and decide(v * F(".2") - cost) == "reter", "empate China")
check(base(closed, rF)[3] + h == LF and evaluate(closed, rF, LF)[2] == 1, "piso")
check(evaluate(closed, closed[0], KF)[2] == 0, "teto")
ref = (Path(__file__).resolve().parents[1] / "quality_reports" / "2026-12-16_ia_minimo_contas.md")
reference = set(ref.read_text(encoding="utf8").splitlines())
lines += ["", "## Tabelas 1 e 2 e continuações da tabela 4", "",
          "| Média | Acesso | n | T | π | A | q | Π | U |", "|---|---|---:|---:|---:|---:|---:|---:|---:|"]
comparisons = []
for key in ("0.35", "1.50", "1.80", "1.20", "1.68", "3.00"):
    mu = F(key)
    rows = []
    original = key not in ("1.68", "3.00")
    for label, j in (("F", closed), ("O", opened)):
        group = []
        for n in roots(j, mu):
            values = evaluate(j, n, mu)
            group.append(values)
            row = f"| {key} | {label} | " + " | ".join(map(fmt, values)) + " |"
            if original:
                check(row in reference, row)
            lines.append(row)
        check(len(group) == (3 if label == "F" and key == "1.20" else 1), "raízes")
        rows.append(group)
    o = rows[1][0]
    for f in rows[0]:
        dc, du, dp = delta(f, o)
        row = (f"| {key} | {fmt(f[0])} | {fmt(o[0])} | {float(dc):+.6f} | "
               f"{float(du):+.6f} | {float(dp):+.6f} | {decide(dc)} | {prefer(du)} |")
        if original:
            check(row in reference, row)
        comparisons.append(row)
        if key == "1.68":
            check(du == 0 and dc > 0 and dp > 0, "empate EUA")
        if key == "3.00":
            check(dc < 0 and du < 0 < dp, "cauda")
        if key in ("0.35", "1.50"):
            check(o[0] - f[0] == F("-.068" if key == "0.35" else ".16"), "tabela 1")
lines += ["", "## Tabelas 3 e 4 e verificações adicionais", "",
          "| Média | n em F | n em O | Δ China | Δ EUA | Δ lucro EUA | Escolha chinesa | Preferência americana |",
          "|---|---:|---:|---:|---:|---:|---|---|", *comparisons]
ra, _, ka = endpoints(alt)
check(ka < 3 and F(".41") < ra < F(".414"), "isolamento alternativo")
fa, oa = evaluate(closed, rF, F(3)), evaluate(alt, ra, F(3))
check(oa[0] > fa[0] and oa[3] < fa[3] and oa[5] < fa[5], "contraexemplo")
lines += ["", f"Com b_O = 0,54 e μ = 3, n_O = {fmt(ra)}, A_O = {fmt(oa[3])}, Π_O = {fmt(oa[5])}.",
          "", "Controles concluídos. As dez linhas de níveis e seis de diferenças coincidem com o arquivo original.",
          "A completude da lista de raízes segue da prova de monotonicidade no relatório.", ""]
ref.with_name("2026-12-18_ia_fechamento_contas.md").write_text("\n".join(lines), encoding="utf8")
