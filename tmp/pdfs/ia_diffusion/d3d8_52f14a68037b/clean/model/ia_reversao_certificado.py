"""Certificado racional da região da Tabela 1 de ia_diffusion.Rmd.

Na raiz do projeto, execute python3 -B model/ia_reversao_certificado.py.
A expansão de polinômios usa apenas frações e interpolação exata.
"""
from fractions import Fraction as F
from pathlib import Path


REPORT = Path("quality_reports/2026-12-18_ia_reversao_certificado.md")
H, C, E = F(".16"), F(".22"), F(".05")  # experiência, custo c e meia largura
LOW, HIGH = F(".625"), F(".64")
BF, BO = F(".27"), F(".21")
DEGREE = 8


def loss(b, n):
    return n * (b + H - n / 2)


def alignment(b, n):
    return (1 - n) * loss(b, n) / C


def forced(b, n):
    q = (1 - n) * (1 - alignment(b, n))
    return b - H * q / (2 - q) - n


def numerator(b, n, mu):
    """M(n) menos mu, multiplicado por (h+B-n)(1-n)(1-a)(B+h-n/2)."""
    a = alignment(b, n)
    ell = b + H - n / 2
    cost = n - n * n / 2
    first = C * (1 - n / 2) - (cost + E + mu) * (1 - n) * ell
    result = first * (H + b - n) * (1 - a) + 4 * E * (b - n) * ell
    q = (1 - n) * (1 - a)
    w = 2 * (b - n) / ((H + b - n) * q)
    threshold = cost * (1 - a) / a
    assert result == (threshold - E + 2 * E * w - mu) * (H + b - n) * q * ell
    return result


def coefficients(fun):
    """Coeficientes em ordem crescente. Grau máximo 8 provado na nota."""
    nodes = range(DEGREE + 1)
    result = [F(0)] * (DEGREE + 1)
    for i in nodes:
        basis = [fun(F(i))]
        for j in nodes:
            if j != i:
                # Multiplicar pelo fator de Lagrange (t - j) / (i - j).
                expanded = [F(0)] * (len(basis) + 1)
                for k, value in enumerate(basis):
                    expanded[k] -= j * value / (i - j)
                    expanded[k + 1] += value / (i - j)
                basis = expanded
        result = [u + v for u, v in zip(result, basis)]
    for t in (*map(F, nodes), F("0.5"), F(11)):
        assert sum(a * t**k for k, a in enumerate(result)) == fun(t)
    return result


def certify(b, left, right, mu, sign):
    """A troca n=(left+right*t)/(1+t) cobre o intervalo para t>=0."""
    def transformed(t):
        return sign * (1 + t)**DEGREE * numerator(b, (left + right * t) / (1 + t), mu)

    coeff = coefficients(transformed)
    assert coeff[-1] == sign * numerator(b, right, mu)
    if min(coeff) > 0:
        return [(left, right, coeff)]
    if right - left < F("0.0001"):
        raise ArithmeticError("Sem certificado de sinal")
    mid = (left + right) / 2
    return certify(b, left, mid, mu, sign) + certify(b, mid, right, mu, sign)


def main():
    if not __debug__:
        raise RuntimeError("Execute sem -O")
    lines = ["# Certificado exato da reversão na economia da Tabela 1", "",
             "B fechado 0,27, B aberto 0,21, h 0,16, c 0,22, e 0,05. "
             "Margens unitárias e Z uniforme unitário. Veja a nota para a prova do grau.",
             "", "Cada vetor segue a ordem de t⁰ até t⁸. As entradas são frações exatas."]
    for label, b, lo, hi, mu, sign in [
        ("F", BF, F(".20"), F(".201"), LOW, -1),
        ("O", BO, F(".11"), F(".112"), HIGH, 1),
    ]:
        assert 0 < H < b < 1 and b - H < lo < hi < b and loss(b, b) < C
        assert forced(b, lo) > 0 > forced(b, hi)
        lower = (1 - hi) * loss(b, lo) / C
        upper = (1 - lo) * loss(b, hi) / C
        if label == "F":
            assert F(".23") < lower < upper < F(".241")
        else:
            assert F(".13") < lower < upper < F(".15")
        lines += ["", f"## {label}", "",
                  f"Resíduo forçado em {lo} e {hi} igual a {forced(b, lo)} e {forced(b, hi)}.",
                  f"Limites da concessão na raiz entre {lower} e {upper}.",
                  f"Polinômio de sinal {sign} vezes o numerador de M menos {mu}."]
        for x, y, coeff in certify(b, lo, b, mu, sign):
            lines += ["", f"Intervalo [{x}, {y}]", "", "~~~", *map(str, coeff), "~~~"]
    margin = 2 * (BO - F(".201")) - (F(".241") * HIGH - F(".759") * F(".18"))
    assert margin > 0 and F(".241") - F(".13") < F(".12") < F(".20") < F(".23")
    lines += ["", f"Ganho americano estritamente superior a {margin}.",
              "Com μ entre 0,625 e 0,64 e C/v entre 0,12 e 0,23, as cinco condições valem."]
    REPORT.write_text("\n".join(lines) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
