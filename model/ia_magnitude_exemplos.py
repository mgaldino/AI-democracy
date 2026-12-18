"""Triagem determinística seguida de isolamento das raízes. Python >= 3.10."""
from pathlib import Path
from fractions import Fraction as F
from ia_distribuicoes import solve

OUT = Path("quality_reports/2026-12-18_ia_magnitude_exemplos.md")


def candidates(cap, scale, e, fine=False):
    """A triagem em ponto flutuante serve só para escolher exemplos."""
    q = cap-(.00002 if fine else .001)
    for k in (range(760, 861) if fine else range(24, 91)):
        n = k/(2000 if fine else 100)
        p = 1-n/scale
        D = n*(1-n/(2*scale))
        for j in (range(345, 457) if fine else range(k-12, k+10)):
            h = j/(1000 if fine else 100)
            t = h*q/(2-q)
            b = n+t
            if b >= min(1, scale) or b <= h:
                continue
            for A in ((.20002,.2002,.201,.203,.205,.21,.22) if fine else
                      (.201, .21, .23, .26, .30, .35, .40, .48, .55)):
                pi = A+q/p
                if pi >= 1:
                    continue
                a = A/pi
                c = n*p*(b+h-n/2)/a
                mu = D*(1-a)/a+e*(2*pi-1)
                if mu < e:
                    continue

                def gap(s, B):
                    ps = 1-s/scale
                    aa = s*ps*(B+h-s/2)/c
                    if aa >= 1:
                        return B-s
                    T = s*(1-s/(2*scale))*(1-aa)/aa
                    risk = ps*(1-aa)*max(0, min(1, (mu+e-T)/(2*e)))
                    return B-s-h*risk/(2-risk)

                if any(gap(n+i*t/12, b) >= 0 for i in (12, 1, 6, 3, 9)):
                    continue
                if any(gap(n-i*(h-t)/40, b) <= 0 for i in range(1, 40)):
                    continue
                for m in range(int(t*1000)-(0 if fine else 1), 0, -1):
                    y = m/1000
                    o = n+y
                    if o <= h or 2*y <= e*A*pi:
                        break
                    # Acesso seguro, com folga, e teste aproximado de unicidade.
                    ao = o*(1-o/scale)*(h+o/2)/c
                    if o*(1-o/(2*scale))*(1-ao)/ao <= mu+e+(.00000001 if fine else .00001):
                        continue
                    if any(gap(o-i*h/64, o) <= 0 for i in range(1, 64)):
                        continue
                    yield (y, b, o, h, c, mu)
                    break


def verify(args, scale, e):
    b, o, h, c, mu = args
    if not 0 < h < o < b < 1:
        return None
    fs, os = (solve(B, h, c, mu, e, str(scale)) for B in (b, o))
    if len(fs) != 1 or len(os) != 1:
        return None
    f, r = fs[0], os[0]
    dn, du, dc = r[0]-f[0], r[6]-f[6], F(".60")*(f[4]-r[4])-F(".12")
    return (*args, f[0], r[0], f[2], r[2], f[1], f[4], dn, du, dc)


def main():
    if not __debug__:
        raise RuntimeError("Executar sem -O")
    rows = ["# Expansão com risco limitado", "",
            "Z uniforme de zero ao teto indicado. e é a meia largura eleitoral. "
            "Adoção única nos dois regimes nas linhas numéricas. A busca favorece risco aberto nulo. "
            "A escolha por grade não implica máximo global nem prevalência. "
            "Os parâmetros dos exemplos são os cinco primeiros números após e, com doze casas decimais.\n",
            "| Cenário | teto Z | e | BF | BO | h | c | μ | nF | nO | qF | qO | πF | AF | Δn | ΔU | ΔC |",
            "|"+"---|"*17]

    def add(label, scale, e, result):
        rows.append(f"| {label} | {scale} | {e} | "+" | ".join(
            f"{float(x):.12f}" for x in result)+" |")

    for scale, e in [(1, .05), (1, .025), (1, .02), (1, .015), (1.25, .05), (1.5, .05), (2, .05), (2, .10)]:
        for cap in (.1, .2, .3):
            pool = sorted(candidates(cap, scale, e), reverse=True)
            for _, *params in pool[:80]:
                args = [F(f"{x:.9f}") for x in params]
                result = verify(args, F(str(scale)), F(str(e)))
                if result and result[7] < F(str(cap)) and min(result[-3:]) > 0:
                    add(f"q abaixo de {cap}", scale, e, result)
                    break
            else:
                rows.append(f"| Sem exemplo abaixo de {cap} | {scale} | {e} |"+" — |"*14)
    fine_pool = sorted(candidates(.2, 1, .05, True), reverse=True)
    for _, *params in fine_pool[:150]:
        args = [F(f"{x:.12f}") for x in params]
        result = verify(args, F(1), F(".05"))
        if result and result[7] < F(".20") and min(result[-3:]) > 0:
            add("Grade fina", 1, .05, result)
            break
    else:
        rows.append("| Grade fina sem exemplo | 1 | 0.05 |"+" — |"*14)
    # Homotetia dos parâmetros do cenário com teto 2 e e=0,10 para a referência.
    b, o, h, c, mu = map(F, [".882815103", ".845", ".84", "1.673165608", "1.043450894"])
    args = [b/2, o/2, h/2, c/4, mu/2]
    result = verify(args, F(1), F(".05"))
    assert result is not None and result[7] < F(".2") and min(result[-3:]) > 0
    add("Escala 1/2", 1, .05, result)
    for b, o, h, c, mu in [(".47", ".44", ".38", ".4", ".5348")]:
        result = verify(list(map(F, [b, o, h, c, mu])), F(1), F(".05"))
        assert result is not None
        add("Anterior", 1, .05, result)
    rows.extend(["", "## Restrições diretas de demanda", "",
                 "| Risco máximo | Meta | h mínimo com d=0,03 | nF estritamente acima de (d=0,03) |",
                 "|---|---|---|---|"])
    for q in map(F, [".1", ".2", ".3"]):
        for y in map(F, [".01", ".03", ".05"]):
            h = (y+F(".03"))*(2-q)/q
            rows.append("| "+" | ".join(f"{float(v):.7f}" for v in (q,y,h,h-y))+" |")
    OUT.write_text("\n".join(rows)+"\n", encoding="utf-8")


if __name__ == "__main__":
    main()
