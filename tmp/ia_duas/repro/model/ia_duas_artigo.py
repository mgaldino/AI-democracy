"""Reproduce the fixed illustrations, without running the exploratory search.
From the project root: python3 -B model/ia_duas_artigo.py (Python >= 3.10).
"""
import csv
from fractions import Fraction as F
from pathlib import Path

import ia_permanente as ip
import ia_h_comum as hc

REPORT = Path("quality_reports/2026-12-18_ia_duas_contas.md")
FIG = Path("figures")


def write_csv(name, header, rows):
    with (FIG / name).open("w", newline="", encoding="utf-8") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(header)
        writer.writerows(rows)


def curve(label, market):
    """Graph only. Locate extrema separately, using the rational functions."""
    grid = {market.r + (market.B - market.r) * i / 400 for i in range(401)}
    grid.update(market.stationary)
    for n in sorted(grid):
        mu = market.num(n) / market.den(n)
        assert market.low - ip.tol * 10 <= mu <= market.high + ip.tol * 10
        yield label, f"{float(n):.12f}", f"{float(mu):.12f}"


def check_envelope(market):
    # J = 2(B-n)L / [(h+B-n)(c-pL)] on [r,B], since p>0 and 0<a<1.
    x = ip.X
    num = 2 * (market.B-x) * market.loss
    den = (market.h+market.B-x) * (market.c-ip.p*market.loss)
    deriv = num.deriv()*den-num*den.deriv()
    interior = market.valid(deriv)
    assert den(market.r) > 0 and den(market.B) > 0
    assert abs(num(market.r)/den(market.r)-market.a(market.r)) < F("1e-12")
    ip.emit("\n## Envoltória de alinhamento em F\n")
    ip.emit("Pontos críticos interiores de J, sinal da derivada em r e J(r)\n")
    ip.emit(f"{len(interior)} | {int(deriv(market.r)>0)-int(deriv(market.r)<0)} | "
            f"{float(market.a(market.r)):.10f}")
    for n in interior:
        ip.emit(ip.fmt(n, num(n)/den(n)))


def main():
    if not __debug__:
        raise RuntimeError("Run without -O")
    assert ip.eps == F(".05") and ip.cost == F(".12") and ip.v == F(".6")
    ip.lines.clear()
    ip.emit("# Duas datas | ilustrações sintéticas do artigo\n")
    ip.emit("Executar python3 -B model/ia_duas_artigo.py. Parâmetros fixados antes "
            "desta reprodução após a busca exploratória registrada na nota de h comum. "
            "Z uniforme unitário, eleição uniforme com e=0,05, margens unitárias, v=0,6 e C=0,12. "
            "Participação relativa a todas as firmas do mercado. Variações aberto menos fechado, "
            "condicionais à abertura. Múltiplas linhas por média indicam continuações distintas. "
            "Isolamento de raízes por Descartes com coeficientes racionais. A malha de desenho não conta raízes.")
    f, o = hc.check(".27", ".21", ".16", ".22", ".35 .62 .63 .68 .70 .80")
    hc.verify(f, o, F(".35"), [(F(".63"), 1), (F(".68"), -1)])
    check_envelope(f)
    assert len(f.stationary) == len(o.stationary) == 1
    assert f.K < F(".62") < f.L < f.high < o.low == o.L < F(".70") < o.K < o.high
    assert f.K == f.low and f.r < o.B
    mu = F(".63")
    closed, = f.eq(mu)
    opened, = o.eq(mu)
    forced = o.state(o.r, mu, forced=F(1))
    assert ip.changes(closed, forced)[2] < 0
    fixed_risk = closed[0] - (f.B-o.B)
    assert fixed_risk < closed[0] < opened[0] and forced[0] < fixed_risk
    ip.emit("\n## Comparações em μ=0,63\n")
    ip.emit("| Regra | n | π | q | a | A | perda | valor de condicionar sob a regra | lucro | renda EUA |")
    ip.emit("|"+"---|"*10)
    scenarios = [("Closed", closed), ("Prior", forced), ("Discretion", opened)]
    for label, state in scenarios:
        ip.emit(f"| {label} | "+ip.fmt(*state)+" |")
    ip.emit("\nParticipação com risco fixo, piso de risco para expansão, "
            "variação em pontos percentuais e ganho da China com regra anterior\n")
    d = f.B-o.B
    ip.emit(ip.fmt(fixed_risk, 2*d/(d+f.h), 100*(opened[0]-closed[0]), ip.changes(closed,forced)[2]))
    ip.emit("\n## Sinais e testes\n")
    for val, expected in [(".35",(-1,-1,-1)), (".62",(1,-1,1)), (".63",(1,1,1)),
                          (".68",(1,-1,1)), (".80",(-1,-1,-1))]:
        mu = F(val)
        u, = f.eq(mu)
        w, = o.eq(mu)
        assert all(x*s>0 for x,s in zip(ip.changes(u,w),expected))
        if val == ".62":
            assert 0<u[1]<1 and w[1]==0
        expands = w[0] > u[0]
        assert expands == (o.B > u[0] and mu > f.high and mu < o.low)
        if expands:
            assert u[2]>2*d/(f.h+d)
            assert ip.D(u[0])*u[2] > ip.eps*u[4]*(2-u[2])*(3-u[2])
        ip.emit(f"- μ {val}, πF, πO, redução de alinhamento e Δn | "
                +ip.fmt(u[1],w[1],u[4]-w[4],w[0]-u[0]))
    u, = f.eq(F(".70"))
    alternatives = o.eq(F(".70"))
    assert len(alternatives)==3 and [ip.changes(u,w)[2]>0 for w in alternatives]==[False,False,True]

    fw, ow = hc.check(".29", ".25", ".24", ".28", ".35 .61")
    hc.verify(fw, ow, F(".35"), [(F(".61"),1)], world=True)
    low, = fw.eq(F(".35"))
    high, = fw.eq(F(".61"))
    low_open, = ow.eq(F(".35"))
    high_open, = ow.eq(F(".61"))
    prior = ow.state(ow.r, F(".61"), forced=F(1))
    assert low[1]==low_open[1]==0 and high[1]==1 and high_open[1]==0
    assert low_open[0] < low[0] and prior[0] < high[0] < high_open[0]
    assert high_open[5]>high[5]
    ip.emit("\n## Dois mercados | F, O com regra anterior e O com discrição\n")
    for label, left, right in [("F",low,high),("P",low_open,prior),("D",low_open,high_open)]:
        ip.emit(f"- {label} | parcelas A, B, mundo e alinhamento total | "
                +ip.fmt(left[0],right[0],(left[0]+right[0])/2,left[4]+right[4]))
    ip.emit("\nFração limite de compradores no mercado de baixo valor\n")
    ip.emit(ip.fmt((ow.B-fw.r)/(fw.B-fw.r)))
    # A release can induce a demand. Counterfactual policy comparison only.
    fr, ore = hc.check(".628",".56",".5",".5",".60")
    u, = fr.eq(F(".60"))
    w, = ore.eq(F(".60"))
    assert u[1]==0 and w[1]==1 and ip.changes(u,w)[2]<0
    curves = [*curve("F",f), *curve("O",o)]
    REPORT.parent.mkdir(exist_ok=True)
    FIG.mkdir(exist_ok=True)
    write_csv("ia_duas_curvas.csv", ["regime","n","mu"], curves)
    write_csv("ia_duas_reacao.csv", ["rule","share","risk","alignment"],
              [(name,float(s[0]),float(s[2]),float(s[4])) for name,s in scenarios])
    ip.emit("\nVerificações das ilustrações e exportação para as figuras concluídas.")
    REPORT.write_text("\n".join(ip.lines)+"\n", encoding="utf-8")


if __name__ == "__main__":
    main()
