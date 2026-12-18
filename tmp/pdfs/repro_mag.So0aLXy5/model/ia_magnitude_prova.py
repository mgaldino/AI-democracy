"""Certificado de exclusão por racionais. Requer Python 3.10+ sem -O."""
from fractions import Fraction as F
from pathlib import Path
from collections import Counter

OUT = Path("quality_reports/2026-12-18_ia_magnitude_prova.md")
E = F(1, 10)  # 2e
HALF = F(1, 2)


def exclude(n0, n1, h0, h1, t0, t1, z):
    """Extremos 0 e 1 são limites inferiores e superiores inclusivos."""
    # h >= 9t, h <= n+t, t >= z
    t1 = min(t1, h1/9, n1/8)
    h0, h1 = max(h0, 9*t0), min(h1, n1+t1)
    n0 = max(n0, h0-t1, 8*t0)
    if n0 > n1 or h0 > h1 or t0 > t1:
        return "domínio", None
    box = (n0, n1, h0, h1, t0, t1)
    y0, y1 = n0+z, n1+z
    p0, p1 = 1-n1, 1-n0
    u0, u1 = p0-z, p1-z
    H0, H1 = h0+t0, h1+t1
    K0 = H0+n0/2
    q0, q1 = 2*t0/(h1+t0), min(2*t1/(h0+t1), F(1, 5))
    # a_y = lambda a. A_y = máximo admissível para a_y na comparação em y.
    lam0 = (1+z/n1)*(1-z/p0)*(1-z/(2*K0))
    inv_ay = 1+2*E/(1+(t1-z)/h0)*(1+y0/(2*(H1-z))) / (
        u1*y1*(1-y0/2))
    ay1 = 1/inv_ay
    A = ay1/lam0
    if A >= 1:
        return None, box
    # Para as metas menores testar a expansão que paga a publicação.
    finance = p0/(p0+5*q1) if z < F(1, 20) else F(0)
    if finance >= A:
        return "financiamento", None
    # S >= C/a - R. Termo negativo usa a <= A e J >= J0.
    J0 = 1/n1-1/p0-1/(2*K0)
    C = n0/(2*p1)+n0*(1-n0/2)/(2*(H1+n1/2))
    bracket = -2/(H0*(1+t0/h1)) + q0/p1 + q1*A*min(0, J0)/(1-A)
    R = p1-E*min(0, bracket)/(p0*(1-A))
    amin = max(finance, C/R)
    if amin > A:
        return "derivada", None
    # W > T(B_F,B_F) por unicidade em F. Dividir a diferença por t/a.
    end = n0*(1/(2*(p1-t0))+(1-(n1+t1)/2)*(1+t0/(p1-t0))/(2*h1+n1+t1))
    amin = max(amin, end/(p1-t0/2+2*E/(p0*H0*(1-A))))
    if amin >= A:
        return "extremo", None
    if 2*(t1-z)/h0 >= u0*(1-ay1):
        return None, box
    # a [W - T(y,y)] >= left. O termo em z evita cancelamento.
    loss = n1*(z/(2*u0)+(1-y0/2)*(1+z/u0)*(t1-z/2)/(h0+y0/2))
    left = -loss + amin*z*(p0-z/2)+E*q0*amin/(p1*(1-amin))
    # D_y/(lambda K_y) = (1-y/2)*npK / (u Ky^2).
    npmin = min(n0*p1, n1*p0)
    inv = (1-y1/2)*npmin/(u1*(H1+n1/2-z/2))
    right = (t1-z)*max(0, 2*E*A/(h0*u0*(1-ay1))-inv)
    right = min(right, (t1-z)*2*E*A/(h0*u0*(1-ay1))*(1-(h0/(h0+t1-z))**2))
    if left > right:
        return "nível", None
    # Repetir a interseção dos três testes com limites refinados.
    # Arredondamento sempre para fora com denominador fixo.
    den = 10**10
    for _ in range(6):
        top = (loss+right)/(z*(p0-z/2)+E*q0/(p1*(1-amin)))
        A = min(A, F((top*den).__ceil__(), den))
        if A < amin:
            return "nível", None
        jterm = min(q1*A*J0/(1-A), q0*amin*J0/(1-amin))
        bracket = -2/(H0*(1+t0/h1)) + q0/p1 + jterm
        R = p1-E*min(0, bracket)/(p0*(1-A))
        low = max(C/R, end/(p1-t0/2+2*E/(p0*H0*(1-A))))
        amin = max(amin, F((low*den).__floor__(), den))
        if amin > A:
            return "conjunto", None
    return None, box


def certify(z, limit=200000):
    stack = [(0, (8*z, F(3, 5), 9*z, F(27, 40), z, F(3, 40)))]
    counts = Counter()
    deepest = 0
    for step in range(limit):
        if not stack:
            return counts, deepest, step, None
        depth, box = stack.pop()
        deepest = max(deepest, depth)
        reason, box = exclude(*box, z)
        if reason:
            counts[reason] += 1
            continue
        if depth >= 60:
            return counts, deepest, step+1, box
        i = max((0, 2, 4), key=lambda j: (box[j+1]-box[j])*(8 if j == 4 else 1))
        mid = (box[i]+box[i+1])/2
        stack.append((depth+1, box[:i]+(mid,)+box[i+1:]))
        stack.append((depth+1, box[:i+1]+(mid,)+box[i+2:]))
    return counts, deepest, limit, "limite de caixas"


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Executar sem -O")
    results = ["# Exclusão global com aritmética racional", "",
               "Z uniforme unitário. Risco até 20%. Eleição uniforme, e=0,05.",
               "Caixas fechadas divididas no ponto médio. As contagens incluem folhas descartadas após contração.\n"]
    results.append("Abaixo da meta de 5 pp exige-se também A_F>0,20.\n")
    for z in [F(1, 20), F(9, 200), F(21, 500), F(1, 25), F(7, 200), F(3, 100)]:
        counts, depth, steps, unresolved = certify(z)
        status = "inconclusivo" if unresolved else "exclusão completa"
        if unresolved is None:
            assert steps == 2*sum(counts.values())-1
        results.append(f"## Ganho de pelo menos {z} | {status}\n")
        results.append(f"Caixas visitadas {steps}. Profundidade {depth}. Folhas {dict(counts)}.\n")
        if unresolved:
            results.append(f"Primeira pendência {unresolved}.\n")
    OUT.write_text("\n".join(results), encoding="utf-8")
