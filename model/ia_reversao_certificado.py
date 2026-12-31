"""Certificado racional da região da Tabela 1 de ia_diffusion.Rmd.

Na raiz do projeto, execute python3 -B model/ia_reversao_certificado.py.
A expansão de polinômios usa apenas frações e interpolação exata.
"""
from fractions import Fraction as F
from pathlib import Path


REPORT = Path("quality_reports/2026-12-31_ia_reversao_certificado.md")
RATE = F(".10")
KAPPA = 2 + RATE
H, C, E = F(".17"), F(".23"), F(".05")  # experiência, custo c e meia largura
LOW, HIGH = F(".635"), F(".65")
BF, BO = F(".27"), F(".21")
DEGREE = 8


def loss(b, n):
    return n * (b + H - n / 2)


def alignment(b, n):
    return (1 - n) * loss(b, n) / C


def forced(b, n):
    q = (1 - n) * (1 - alignment(b, n))
    return b - H * q / (KAPPA - q) - n


def numerator(b, n, mu):
    """M(n) menos mu, multiplicado por (h+B-n)(1-n)(1-a)(B+h-n/2)."""
    a = alignment(b, n)
    ell = b + H - n / 2
    cost = n - n * n / 2
    first = C * (1 - n / 2) - (cost + E + mu) * (1 - n) * ell
    result = first * (H + b - n) * (1 - a) + 2 * KAPPA * E * (b - n) * ell
    q = (1 - n) * (1 - a)
    w = KAPPA * (b - n) / ((H + b - n) * q)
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


def closed_schedule():
    """Appendix A.7: the closed schedule reproduces the prior rule.

    T_C(n) = F(n) - n(1-n/2), with F = c(1-n/2)/((1-n)(B_C+h-n/2)).
    F'/F = 1/((1-n)(2-n)) + 1/(2(B_C+h)-n). F and F'/F increase with n,
    so bounds at n = 0.1 show that T_C increases on [0.1, 0.21]. This interval
    covers the shares between the mandatory open share and the lowest
    feasible closed share.
    """
    start, top, share = F("0.1"), F(".21"), F(".2004")
    left = BF - H / (1 + RATE)
    assert start < left < share < top

    def big_f(n):
        return C * (1 - n / 2) / ((1 - n) * (BF + H - n / 2))

    def log_derivative(n):
        return 1 / ((1 - n) * (2 - n)) + 1 / (2 * (BF + H) - n)

    assert big_f(start) > F(3, 5) and log_derivative(start) > F(9, 5)
    # F' > 27/25 > 1 > 1 - n, the derivative of n(1-n/2).
    assert F(3, 5) * F(9, 5) == F(27, 25) > 1
    threshold = big_f(share) - share * (1 - share / 2)
    a = alignment(BF, share)
    assert threshold == (share - share * share / 2) * (1 - a) / a
    assert threshold < LOW - E
    # Mandatory shares: closed below 0.2004, open below the closed schedule's
    # lowest feasible closed share.
    assert forced(BF, share) < 0
    assert forced(BO, F(".1134")) < 0
    assert F(".1134") < left
    return left, threshold


def main():
    if not __debug__:
        raise RuntimeError("Execute sem -O")
    lines = ["# Certificado exato da reversão na economia da Tabela 1", "",
             "B fechado 0,27, B aberto 0,21, h 0,17, c 0,23, e 0,05. "
             "Margens unitárias e Z uniforme unitário. Taxa r de 10% entre compras para as firmas. "
             r"Para pesos fechados (C) e abertos (O), $n_j^{\mathrm{all}}$ é a participação "
             r"com exigência obrigatória e $\pi_j^{\mathrm{req}}$ é a frequência de exigências de Washington "
             "necessária para sustentar a participação prevista. "
             r"Usamos $M_j=T_j-e+2e\pi_j^{\mathrm{req}}$. "
             "O primeiro termo é produto de polinômios de graus 4, 1 e 3. "
             "O segundo é 2(2+0,10)e(B−n)(B+h−n/2), de grau 2.",
             "", "Cada vetor segue a ordem de t⁰ até t⁸. As entradas são frações exatas."]
    for label, b, lo, hi, mu, sign in [
        ("C", BF, F(".2003"), F(".2004"), LOW, -1),
        ("O", BO, F(".1132"), F(".1134"), HIGH, 1),
    ]:
        assert 0 < H < b < 1 and b - H / (1 + RATE) < lo < hi < b and loss(b, b) < C
        assert forced(b, lo) > 0 > forced(b, hi)
        lower = (1 - hi) * loss(b, lo) / C
        upper = (1 - lo) * loss(b, hi) / C
        if label == "C":
            assert F(".236") < lower < upper < F(".237")
        else:
            assert F(".14") < lower < upper < F(".142")
        lines += ["", f"## {label}", "",
                  f"Resíduo obrigatório em {lo} e {hi} igual a {forced(b, lo)} e {forced(b, hi)}.",
                  rf"Limites da concessão em $n_{{\mathrm {label}}}^{{\mathrm{{all}}}}$ entre {lower} e {upper}.",
                  f"Polinômio de sinal {sign} vezes o numerador de M menos {mu}."]
        for x, y, coeff in certify(b, lo, b, mu, sign):
            lines += ["", f"Intervalo [{x}, {y}]", "", "~~~", *map(str, coeff), "~~~"]
    assert F(".2003") * (1 - F(".2003") / 2) > F(".18")
    margin = 2 * (BO - F(".2004")) - F(".237") * HIGH + F(".763") * F(".18")
    assert margin == F(".00249")
    assert F(".237") - F(".14") < F(".12") < F(".23") < F(".236")
    left, threshold = closed_schedule()
    lines += ["", "## Função fechada",
              "",
              f"T_C crescente em [{left}, 0,21]. T_C(0,2004) = {threshold}, "
              "inferior a 0,585. A participação obrigatória aberta fica abaixo "
              f"de 0,1134, menor que a borda inferior {left}. Com o Lema 2, "
              "a função fechada reproduz a regra anterior."]
    lines += ["", f"Ganho americano estritamente superior a {margin}, por "
              "2(0,21−0,2004)−0,237×0,65+0,763×0,18 = 0,00249.",
              "A diferença de concessões sob a regra anterior é inferior a 0,097. "
              "A redução sob discrição supera 0,236.",
              "Com μ entre 0,635 e 0,65 e K/v entre 0,12 e 0,23, as seis comparações valem."]
    REPORT.write_text("\n".join(lines) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
