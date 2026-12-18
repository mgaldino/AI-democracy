"""Exemplo sintético. Executar da raiz com Python 3.10+ e ReportLab 4."""
from math import isclose
from pathlib import Path
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor

ROOT = Path(__file__).resolve().parents[1]
FIG = ROOT / "output/pdf/ia_minimo_confianca.pdf"
CHECK = ROOT / "quality_reports/2026-12-16_ia_minimo_contas.md"
REGIMES = {"F": (.628, .50), "O": (.56, .25)}
HALF = .05
ALIGNMENT_VALUE = .60
EXCLUSIVITY = .10
FISCAL_RATE = .20


def values(j, mu, n):
    """Valores por mercado, m=1, c=1/2. Domínio usado: 0<n<1."""
    b, loss = REGIMES[j]
    p = 1-n
    a = 2*n*loss*p
    d = n-n*n/2
    t = (1-a)*d/a
    pi = max(0., min(1., (mu+HALF-t)/(2*HALF)))
    v = a*pi*((mu+HALF+max(t, mu-HALF))/2-t)
    risk = pi*(1-a)*p
    return (b-risk*loss-n, t, pi, pi*a, risk, n*(1-risk), n+v)


def roots(j, mu):
    """Bisseção após varredura de mudanças de sinal, sem inferir unicidade."""
    def f(x):
        return values(j, mu, x)[0]
    result = []
    # b−ell <= n <= b. Margem externa evita raízes nos extremos da grade.
    lo = .001
    for i in range(2, 1000):
        hi = i/1000
        if f(lo) == 0:
            result.append(lo)
        elif f(lo)*f(hi) < 0:
            left, right = lo, hi
            for _ in range(50):
                mid = (left+right)/2
                if f(left)*f(mid) <= 0:
                    right = mid
                else:
                    left = mid
            result.append((left+right)/2)
        lo = hi
    return result


def check():
    """Conferir simultaneamente adoção e escolhas para cada continuação."""
    if not __debug__:
        raise RuntimeError("Execute sem -O para manter as verificações ativas.")
    equilibria = {}
    lines = ["# Conferência do modelo mínimo", "",
             "Valores sintéticos em frações por mercado. A prova de contagem está na nota.",
             "Raízes numéricas por mudança de sinal e bisseção. A varredura isolada pode perder tangências.", "",
             "| Média | Acesso | n | Limiar | Pr. condicionar | Alinhamento | Pr. corte | Lucro EUA | Valor EUA |",
             "|---:|---|---:|---:|---:|---:|---:|---:|---:|"]
    for mu in [.35, 1.20, 1.50, 1.80]:
        for j in REGIMES:
            ns = roots(j, mu)
            target = [.56] if j == "O" else ([.628] if mu == .35 else [.4])
            if j == "F" and mu == 1.20:
                assert len(ns) == 3 and .50 < ns[1] < .58
                target = [.4, ns[1], .628]
            assert len(ns) == len(target)
            equilibria[mu, j] = []
            for n, goal in zip(ns, target):
                residual, t, pi, align, risk, profit, us = values(j, mu, n)
                assert abs(residual) < 1e-10 and isclose(n, goal, abs_tol=1e-10)
                # Outra contabilidade: lucro realizado, alinhamento e exceções.
                conditional_mean = mu+HALF-HALF*pi
                alt = profit + align*conditional_mean - (pi-align)*n*n/2
                assert isclose(us, alt, abs_tol=1e-10)
                nums = [n, t, pi, align, risk, profit, us]
                equilibria[mu, j].append((n, align, profit, us))
                lines.append(f"| {mu:.2f} | {j} | " + " | ".join(f"{z:.6f}" for z in nums) + " |")
    cost = (1 + FISCAL_RATE) * EXCLUSIVITY
    lines.extend(["", "## Preferências e escolha inicial", "",
                  f"v = {ALIGNMENT_VALUE}, R = {EXCLUSIVITY}, φ = {FISCAL_RATE}, C = {cost:.4f}.",
                  "Diferenças O menos F, por mercado. Só Pequim escolhe a publicação.",
                  "Para média 1,20, as linhas comparam continuações distintas, sem lhes atribuir probabilidades.", "",
                  "| Média | n em F | n em O | Δ China | Δ EUA | Δ lucro EUA | Escolha chinesa | Preferência americana |",
                  "|---:|---:|---:|---:|---:|---:|---|---|"])
    # Ganhos da abertura para Pequim, Washington e o fornecedor americano.
    targets = {
        .35: [(-.120, -.0680, -.0680)],
        1.50: [(.024, .0432, .3424)],
        1.80: [(.024, -.0288, .3424)],
        1.20: [(.024, .1152, .3424), (-.04735, .012674, .10668), (-.120, -.068, -.068)],
    }
    for mu, expected in targets.items():
        (open_market,) = equilibria[mu, "O"]
        no, ao, profit_o, us_o = open_market
        for closed, goal in zip(equilibria[mu, "F"], expected, strict=True):
            nf, af, profit_f, us_f = closed
            china = ALIGNMENT_VALUE * (af - ao) - cost
            usa = us_o - us_f
            gains = (china, usa, profit_o - profit_f)
            assert all(isclose(x, y, abs_tol=1e-6) for x, y in zip(gains, goal, strict=True))
            choice = "publicar" if china > 0 else "reter"
            preference = "abertura" if usa > 0 else ("retenção" if usa < 0 else "indiferença")
            cells = " | ".join(f"{x:+.6f}" for x in gains)
            lines.append(f"| {mu:.2f} | {nf:.6f} | {no:.6f} | {cells} | {choice} | {preference} |")
    CHECK.write_text("\n".join(lines)+"\n", encoding="utf-8")


def figure():
    """Interseções com zero em um recorte que contém todos os equilíbrios."""
    navy, teal, red = "#183452", "#00796B", "#B54B29"
    pdf = Canvas(str(FIG), pagesize=(490, 232), invariant=1)
    pdf.setTitle("Confiança e adoção previstas")
    def label(x, y, txt, color=navy, bold=False, centered=True):
        pdf.setFillColor(HexColor(color))
        pdf.setFont("Helvetica-Bold" if bold else "Helvetica", 10)
        (pdf.drawCentredString if centered else pdf.drawString)(x, y, txt)
    def line(x1, y1, x2, y2, color, width):
        pdf.setLineWidth(width)
        pdf.setStrokeColor(HexColor(color))
        pdf.line(x1, y1, x2, y2)
    def X(n):
        return 40 + (n-.32)/.36*440
    def Y(y):
        return 99 + y*420
    label(40, 218, "Adoção desejada menos adoção prevista (pontos percentuais)", bold=True, centered=False)
    for y in [-.10, -.05, 0, .05, .10, .15, .20]:
        line(40, Y(y), 480, Y(y), "#53667B" if y == 0 else "#CCD4DC", 1 if y == 0 else .5)
        label(19, Y(y)-3, f"{100*y:.0f}")
    for n in [.32, .36, .40, .44, .48, .52, .56, .60, .64, .68]:
        label(X(n), 21, f"{100*n:.0f}%")
    label(260, 4, "Participação americana prevista pelas empresas", bold=True)
    for j, color in [("F", red), ("O", teal)]:
        path = pdf.beginPath()
        for i in range(721):
            n = .32+i*.0005
            y = values(j, 1.2, n)[0]
            (path.moveTo if i == 0 else path.lineTo)(X(n), Y(y))
        pdf.setStrokeColor(HexColor(color))
        pdf.setLineWidth(2)
        if j == "O":
            pdf.setDash(5, 3)
        pdf.drawPath(path)
        pdf.setDash()
        for n in roots(j, 1.2):
            pdf.setFillColor(HexColor(color))
            pdf.circle(X(n), Y(0), 3.4, fill=1, stroke=0)
    label(350, 195, "Pesos abertos", teal, True)
    pdf.setDash(5, 3)
    line(288, 198, 310, 198, teal, 1.8)
    pdf.setDash()
    label(443, 195, "Fechados", red, True)
    line(393, 198, 412, 198, red, 1.8)
    pdf.showPage()
    pdf.save()


if __name__ == "__main__":
    FIG.parent.mkdir(parents=True, exist_ok=True)
    CHECK.parent.mkdir(parents=True, exist_ok=True)
    check()
    figure()
