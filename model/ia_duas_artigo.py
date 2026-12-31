"""Reproduce the fixed illustrations, without running the exploratory search.
From the project root: python3 -B model/ia_duas_artigo.py (Python >= 3.10).
"""
import csv
from fractions import Fraction as F
from pathlib import Path

import ia_permanente as ip
import ia_h_comum as hc

REPORT = Path("quality_reports/2026-12-31_ia_duas_contas.md")
FIG = Path("figures")
RATE = F(".10")
KAPPA = 2 + RATE


def write_csv(name, header, rows):
    with (FIG / name).open("w", newline="", encoding="utf-8") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(header)
        writer.writerows(rows)


def article_labels(line):
    """Render labels emitted by the shared, historical ia_h_comum module."""
    replacements = (
        ("| r | L | K |",
         r"| $n_j^{\mathrm{all}}$ | $\mu_j^{\mathrm{all}}$ | $\mu_j^{\mathrm{none}}$ |"),
        ("| nF | nO | qF | qO | AF | AO | perda F | perda O |",
         r"| $n_{\mathrm C}$ | $n_{\mathrm O}$ | $q_{\mathrm C}$ | $q_{\mathrm O}$ | "
         r"$A_{\mathrm C}$ | $A_{\mathrm O}$ | perda C | perda O |"),
        ("T fechado na raiz r, T aberto na raiz r, T fechado em B, T aberto em B.",
         r"$T_{\mathrm C}(n_{\mathrm C}^{\mathrm{all}})$, "
         r"$T_{\mathrm O}(n_{\mathrm O}^{\mathrm{all}})$, "
         r"$T_{\mathrm C}(B_{\mathrm C})$, $T_{\mathrm O}(B_{\mathrm O})$."),
        ("em F e nenhuma em O", "em C e nenhuma em O"),
        ("mundiais em F,", "mundiais em C,"),
        ("ΔC mundo", "ganho líquido mundial de Pequim"),
        ("ΔC", "ganho líquido de Pequim"),
    )
    for old, new in replacements:
        line = line.replace(old, new)
    return line


def curve(label, market):
    """Graph only. Locate extrema separately, using the rational functions."""
    grid = {market.r + (market.B - market.r) * i / 400 for i in range(401)}
    grid.update(market.stationary)
    for n in sorted(grid):
        mu = market.num(n) / market.den(n)
        assert market.low - ip.tol * 10 <= mu <= market.high + ip.tol * 10
        yield label, f"{float(n):.12f}", f"{float(mu):.12f}"


def partner_payoff(market, state, gain):
    """Firms' undiscounted net earnings on both dates less the cost of alignment.

    ``gain`` is the improvement of the Chinese offer on each date (zero with
    closed weights, B_C - B_O with open weights). The reference is a Chinese
    start without experience under closed weights. Uniform Z, m2 = 1.
    """
    n, pi, q, a, loss = state[0], state[1], state[2], state[3], state[5]
    return (2 * gain + n * market.B - n * n / 2 + (1 - n) * market.h
            + (1 - q) * loss - pi * market.c * a * a / 2)


def partner_change(closed_market, open_market, closed_state, open_state):
    """Open minus closed partner payoff."""
    gain = closed_market.B - open_market.B
    return (partner_payoff(open_market, open_state, gain)
            - partner_payoff(closed_market, closed_state, F(0)))


def write_thresholds(main_closed, main_open, main_mu, closed_share, open_share):
    """Data for the figure of the thresholds T_C(n) and T_O(n).

    Panel A is the main market at ``main_mu``. Panel B is the
    unchanged-decision market. Columns give the band of values of alignment
    that the election can produce and the two shares marked in each panel.
    """
    # Market construction writes to the report; keep those rows out of it.
    mark = len(ip.lines)
    closed_b, open_b = (ip.Market(F(b), F(".80"), F(".3968"), rate=RATE)
                        for b in (".84", ".83"))
    mu_b = F(".56")
    panels = (
        ("A", main_closed, main_open, main_mu, closed_share, open_share,
         main_closed.left, F(".235"), main_open.B),
        ("B", closed_b, open_b, mu_b, F(".80"), F(".83"),
         F(".775"), closed_b.B, open_b.B),
    )
    rows = []
    for panel, c_m, o_m, mu, n_closed, n_open, start, end_c, end_o in panels:
        low, high = mu - ip.eps, mu + ip.eps
        assert c_m.left <= start and o_m.left <= start
        for regime, market, end in (("C", c_m, end_c), ("O", o_m, end_o)):
            grid = {start + (end - start) * i / 200 for i in range(201)}
            grid.update(n for n in (n_closed, n_open) if start <= n <= end)
            for n in sorted(grid):
                rows.append([panel, regime, f"{float(n):.12f}",
                             f"{float(market.T(n)):.12f}",
                             f"{float(low):.2f}", f"{float(high):.2f}",
                             f"{float(n_closed):.12f}", f"{float(n_open):.12f}"])
        if panel == "A":
            assert c_m.T(n_closed) < low and o_m.T(n_closed) > high
        else:
            assert c_m.T(n_closed) < low and o_m.T(n_closed) < low
            assert c_m.T(n_open) > high and o_m.T(n_open) > high
    del ip.lines[mark:]
    write_csv("ia_duas_limiares.csv",
              ["panel", "regime", "n", "threshold", "band_low", "band_high",
               "closed_share", "open_share"], rows)


def verify_full_sets():
    """All equilibrium shares of the unchanged-decision market at mu = 0.56."""
    closed, opened = hc.check(".84", ".83", ".80", ".3968", ".56", rate=RATE)
    for market, expected in ((closed, (".80", ".8138", ".84")),
                             (opened, (".7893", ".8205", ".83"))):
        shares = sorted(state[0] for state in market.eq(F(".56")))
        assert len(shares) == 3
        assert all(abs(n - F(x)) < F("0.00005") for n, x in zip(shares, expected))
        ip.emit("\nParticipações de equilíbrio do mercado de decisões inalteradas | "
                + ip.fmt(*shares))


def verify_closed_form_instance():
    """Lemma 3 at the schedule market with mu = 0.27 and e = 0.004."""
    bf, bo, h, c = map(F, (".55", ".52", ".265", ".42375"))
    mu, e, ratio = F(".27"), F(".004"), F(".40")
    low_n, high_n = F(".457"), F(".459")

    def alignment(b, n):
        return n * (b + h - n / 2) / c

    def threshold(b, n):
        return c / (b + h - n / 2) - n

    def forced(n):
        q = 1 - alignment(bo, n)
        return bo - n - h * q / (KAPPA - q)

    assert bf * (bf / 2 + h) < c < 2 * (bo / 2 + h) ** 2
    assert alignment(bf, F(".5")) == F(2, 3)
    assert forced(low_n) > 0 > forced(high_n)
    assert low_n > bf - h / (1 + RATE)
    assert threshold(bf, low_n) <= mu - e
    assert mu + e <= threshold(bo, bo)
    assert F(".5") < bo
    # alpha_O lies between its values at the two ends of the bracket.
    assert F(2, 3) - alignment(bo, low_n) < ratio < F(2, 3)
    assert 2 * (bo - F(".5")) > F(2, 3) * (mu - threshold(bf, F(".5")))
    ip.emit("\n## Caso em forma fechada\n")
    ip.emit("Condições do Lema 3 verificadas com μ=0,27 e e=0,004.")


def check_envelope(market):
    # J = (2+rate)(B-n)L / [(h+B-n)(c-pL)] on [n_all,B], since p>0 and 0<a<1.
    x = ip.X
    num = market.k * (market.B-x) * market.loss
    den = (market.h+market.B-x) * (market.c-ip.p*market.loss)
    deriv = num.deriv()*den-num*den.deriv()
    interior = market.valid(deriv)
    assert den(market.r) > 0 and den(market.B) > 0
    assert not interior and deriv(market.r) < 0
    assert abs(num(market.r)/den(market.r)-market.a(market.r)) < F("1e-12")
    ip.emit("\n## Envoltória de alinhamento em C\n")
    ip.emit(r"Pontos críticos interiores de $J_{\mathrm C}=\pi_{\mathrm C}^{\mathrm{req}}a_{\mathrm C}$, "
            r"sinal da derivada e valor da função em $n_{\mathrm C}^{\mathrm{all}}$"+"\n")
    ip.emit(f"{len(interior)} | {int(deriv(market.r)>0)-int(deriv(market.r)<0)} | "
            f"{float(market.a(market.r)):.10f}")
    for n in interior:
        ip.emit(ip.fmt(n, num(n)/den(n)))


def verify_exceptions():
    """A.2. Bracket one funded pair without assuming unique shares."""
    bf, bo, h = map(F, (".32", ".30", ".20"))
    left = bf-h/(1+RATE)
    band_lo, band_hi = F(".20"), F(".22")
    p_min = F(".30")

    def loss(b, n):
        return n*(b+h-n/2)

    def residual(b, n, p):
        q = p*(1-p*loss(b, n))
        return b-n-h*q/(KAPPA-q)

    # D ≤ B_C. Across both intervals the effort is at least min_a.
    min_a = p_min*loss(bo, bo-h/(1+RATE))
    assert 0 < min_a < loss(bf,bf) < 1 and bf*(1-min_a)/min_a < 25
    assert left < band_lo < band_hi < bo
    rf = residual(bf,left,1), residual(bf,band_lo,1)
    ro = residual(bo,band_hi,p_min), residual(bo,bo,p_min)
    assert rf[0] > 0 > rf[1] and ro[0] > 0 > ro[1]
    assert loss(bf,left) > F(".0552") and p_min*loss(bo,bo)==F(".0315")
    reduction = loss(bf,left)-p_min*loss(bo,bo)
    assert reduction > F(".02")
    ip.emit("\n## A.2. Expansão financiada por exceções\n")
    ip.emit("B fechado 0,32, B aberto 0,30, h=0,20, c=v=1 e K=0,02. "
            "Z uniforme em [0,20, 0,22] com probabilidade 0,70 e unitário no restante. "
            "β uniforme em [25, 26]. Em cada linha, pontas do intervalo e resíduos.\n")
    ip.emit("- C | "+ip.fmt(left,band_lo,*rf))
    ip.emit("- O | "+ip.fmt(band_hi,bo,*ro))
    ip.emit("- Limite inferior da queda de alinhamento no par | "+ip.fmt(reduction))


def verify_financing():
    """A.4. Fixed strict comparisons, including the entire closed schedule."""
    bf, bo, h, c = map(F, (".55", ".52", ".265", ".42375"))
    bottom, top, mu = map(F, (".26", ".28", ".27"))
    n = F(".50")
    left = bo-h/(1+RATE)
    x = ip.X
    ell = bf+h-x*F(1,2)
    af = x*ell*(1/c)
    ao = x*(bo+h-x*F(1,2))*(1/c)
    # Z=2, renewal margin 1. D=n, p=1. Both T schedules decrease.
    assert af(bf)<1 and c<2*(bo/2+h)**2
    assert af(n)==F(2,3) and bf-n==h*(1-af(n))/(KAPPA-1+af(n))
    tf = c/ell(n)-n
    to = c/(bo/2+h)-bo
    assert F(".03") < c/ell(bf)-bf < tf == F(".25") < bottom < top < to
    gain = 2*(bo-n)-af(n)*(mu-tf)
    assert gain==F(2,75) and gain/bo==F(2,39)
    assert af(n)-F(".40")==F(4,15)
    # P1 gives uniqueness under mandatory demands. Under the schedule
    # no root can lie below the forced share, where even the forced
    # residual is positive. The extension at the left end is inactive.
    full = (bo-x)*KAPPA-(h+bo-x)*(1-ao)
    prior, = ip.roots(full,left,bo)
    assert left < F(".44") < prior and full(F(".44"))>0
    assert ao(left)>F(".40") and ao(F(".44"))>F(".58")
    assert af(n)-ao(prior) < F(".09")
    assert prior > bf-h/(1+RATE)
    # The untruncated frequency equals rhs / ((top-bottom)*ell).
    rhs = (top+x)*ell-c

    def freq(w):
        return rhs(w)/((top-bottom)*ell(w))

    partial = (bo-x)*KAPPA*(top-bottom)*ell-(h+bo-x)*(1-ao)*rhs
    # Neither saturated branch supplies a root: at B_O frequency is
    # positive, and at the mandatory share frequency is below one.
    assert freq(bo)>1 and 0<freq(prior)<1
    roots = []
    for w in ip.roots(partial,left,bo):
        assert min(abs(freq(w)),abs(freq(w)-1))>F("1e-12")
        if 0<freq(w)<1:
            assert w>prior
            roots.append(w)
    assert roots
    ip.emit("\n## A.4. Reversão sob as duas regras impostas\n")
    ip.emit("Z=2, margens unitárias, h=0,265, c=0,42375, β uniforme de 0,26 a 0,28. "
            "B fechado 0,55 e aberto 0,52. Sob discrição há exigência certa em C e nenhuma em O.\n")
    ip.emit(r"- Participações $n_{\mathrm C}$ e $n_{\mathrm O}^{\mathrm{D}}$, concessão em C, limiares em C e O, ΔU, "
            "teto de custo inicial | "+ip.fmt(n,bo,af(n),tf,to,gain,gain/bo))
    ip.emit(r"- Regra anterior, $n_{\mathrm O}^{\mathrm{P}}$, concessão, benefício bruto dividido por v | "
            +ip.fmt(prior,ao(prior),af(n)-ao(prior)))
    ip.emit("\n"+r"| Função fechada, $n_{\mathrm O}^{\mathrm{S}}$ | π | A | benefício bruto dividido por v |")
    ip.emit("|---|---|---|---|")
    for w in sorted(roots):
        pi = max(F(0),min(F(1),freq(w)))
        risk = pi*(1-ao(w))
        assert abs(bo-w-h*risk/(KAPPA-risk))<F("1e-12")
        benefit = af(n)-pi*ao(w)
        assert pi*ao(w)>F(".48") and benefit<F(".40")<af(n)
        ip.emit("| "+ip.fmt(w,pi,pi*ao(w),benefit)+" |")
    assert any(af(n)-ao(w)*min(F(1),freq(w))>F(".09") for w in roots)
    ip.emit("\nCom K/v=0,40 as duas restrições preservam a exclusividade. "
            "Com K/v=0,09 só a regra anterior garante retenção.")


def verify_counterexample():
    """Exact witnesses for Appendix A.3, without isolating all roots."""
    bf, bo, h, c = map(F, (".84", ".83", ".80", ".3968"))
    mu, e = F(".56"), F(".05")
    rho = 1 / (2*e)
    n0 = F(".80")

    def point(B, n):
        assert 0 < h < B < 1 and B-h/(1+RATE) <= n <= B
        p = 1-n
        loss = n*(B+h-n/2)
        a = min(F(1), p*loss/c)
        D = n-n*n/2
        T = D*(1-a)/a
        pi = min(F(1), max(F(0), (mu+e-T)/(2*e)))
        q = pi*p*(1-a)
        residual = B-h*q/(KAPPA-q)-n
        return p, loss, a, D, T, pi, q, residual

    closed = point(bf, n0)
    same = point(bo, n0)
    upper = point(bo, bo)
    prior_at_upper = point(bf, bo)
    prior_max = point(bf, bf)
    assert prior_at_upper[4] > mu+e and prior_at_upper[5] == 0
    assert prior_at_upper[-1] == bf-bo > 0
    assert prior_max[4] > mu+e and prior_max[5] == prior_max[-1] == 0
    assert closed == tuple(map(F, (".20", ".992", ".50", ".48", ".48", "1", ".10", "0")))
    assert same[1] == F(".984") and same[2] == F(".1968")/c
    assert same[4] < mu-e and same[5] == 1 and same[-1] <= -(bf-bo)
    lower = bo-h/(1+RATE)
    assert point(bo, lower)[-1] > 0
    assert upper[1] == F("1.00845") and upper[3] == F(".48555")
    assert upper[4] > mu+e and upper[5] == 0 and upper[-1] == 0
    q = closed[6]
    lhs = closed[3]*q
    common = closed[5]*closed[2]*(KAPPA-q)/rho
    rhs = common*(3*KAPPA-2*q)/(2*KAPPA)
    at_n = common*(1+n0*(KAPPA-q)/(2*KAPPA*h))
    assert lhs == F(".048") < rhs == F(61,420) < at_n
    ip.emit("\n## Contraexemplo analítico da seção A.3\n")
    ip.emit("Z uniforme unitário, margem final 1, B em C e O de 0,84 e 0,83, "
            "h=0,80, c=0,3968, μ=0,56, e=0,05. Comparações com frações exatas, "
            "exibição arredondada. As linhas com resíduo não nulo são previsões fora do equilíbrio.\n")
    ip.emit("| Regime e base | p | perda | a | D | T | π | q | resíduo |")
    ip.emit("|"+"---|"*9)
    for label, row in (("C 0,80",closed), ("O 0,80",same), ("O 0,83",upper),
                       ("C 0,83",prior_at_upper), ("C 0,84",prior_max)):
        ip.emit("| "+label+" | "+ip.fmt(*row)+" |")
    ip.emit("\nResíduo na borda inferior aberta e lados esquerdo e direito "
            "da desigualdade de densidade, seguidos do limite usando n observado\n")
    ip.emit(ip.fmt(point(bo,lower)[-1], lhs, rhs, at_n))


def main():
    if not __debug__:
        raise RuntimeError("Run without -O")
    assert ip.eps == F(".05") and ip.cost == F(".12") and ip.v == F(".6")
    ip.lines.clear()
    FIG.mkdir(exist_ok=True)
    ip.emit("# Duas datas | ilustrações sintéticas do artigo\n")
    ip.emit("Executar python3 -B model/ia_duas_artigo.py. Exemplos sintéticos. "
            "Apenas as firmas compradoras descontam o segundo fluxo líquido à taxa r de 10%. "
            "C indica pesos fechados e O indica pesos abertos. "
            r"$n_j^{\mathrm{all}}$ indica a participação com exigência obrigatória. "
            r"$\mu_j^{\mathrm{all}}$ e $\mu_j^{\mathrm{none}}$ são as médias limítrofes "
            "para exigência certa e nenhuma exigência, respectivamente. "
            "Z uniforme unitário, eleição uniforme com e=0,05, margens unitárias, v=0,6 e K=0,12. "
            "Participação relativa a todas as firmas do mercado. Variações aberto menos fechado, "
            "condicionais à abertura. Múltiplas linhas por média indicam continuações distintas. "
            "Isolamento de raízes por Descartes com coeficientes racionais. A malha de desenho não conta raízes.")
    f, o = hc.check(".27", ".21", ".17", ".23",
                    ".35 .631 .635 .64 .65 .68 .70 .708 .80", rate=RATE)
    hc.verify(f, o, F(".35"), [(F(".64"), 1), (F(".68"), -1)])
    check_envelope(f)
    assert len(f.stationary) == len(o.stationary) == 1
    assert f.K < F(".631") < f.L < f.high < F(".635") < F(".65") < o.low == o.L
    assert o.L < F(".70") < F(".708") < o.K < o.high
    assert f.K == f.low and f.r < o.B
    mu = F(".64")
    closed, = f.eq(mu)
    opened, = o.eq(mu)
    forced = o.state(o.r, mu, forced=F(1))
    assert ip.changes(closed, forced)[2] < 0
    fixed_risk = closed[0] - (f.B-o.B)
    assert fixed_risk < closed[0] < opened[0] and forced[0] < fixed_risk
    write_thresholds(f, o, mu, closed[0], opened[0])
    ip.emit("\n## Comparações em μ=0,64\n")
    ip.emit("| Regra | n | π | q | a | A | perda | valor de condicionar sob a regra | lucro | renda EUA |")
    ip.emit("|"+"---|"*10)
    scenarios = [("Closed", closed), ("Prior", forced), ("Discretion", opened)]
    for label, state in scenarios:
        ip.emit(f"| {label} | "+ip.fmt(*state)+" |")
    ip.emit("\nParticipação com risco fixo, piso de risco para expansão, "
            "variação em pontos percentuais e ganho da China com regra anterior\n")
    d = f.B-o.B
    ip.emit(ip.fmt(fixed_risk, KAPPA*d/(d+f.h), 100*(opened[0]-closed[0]), ip.changes(closed,forced)[2]))
    gain = ip.changes(closed, opened)[1]
    assert 0 < gain < opened[0]-closed[0]
    ip.emit("\nVariações de Washington com e sem primeira margem, seguidas do valor da opção perdida\n")
    ip.emit(ip.fmt(gain, gain-(opened[0]-closed[0]), closed[6]))
    ip.emit("\n## Sinais e testes\n")
    for val, expected in [(".35",(-1,-1,-1)), (".631",(1,-1,1)), (".64",(1,1,1)),
                          (".68",(1,-1,1)), (".80",(-1,-1,-1))]:
        mu = F(val)
        u, = f.eq(mu)
        w, = o.eq(mu)
        assert all(x*s>0 for x,s in zip(ip.changes(u,w),expected))
        if val == ".631":
            assert 0<u[1]<1 and w[1]==0 and w[0]<u[0]
        expands = w[0] > u[0]
        assert expands == (o.B > u[0] and mu > f.high and mu < o.low)
        if expands:
            assert u[2]>KAPPA*d/(f.h+d)
            assert ip.D(u[0])*u[2] > ip.eps*u[4]*(KAPPA-u[2])*(3*KAPPA-2*u[2])/KAPPA
        ip.emit(f"- μ {val}, "+r"$\pi_{\mathrm C}$, $\pi_{\mathrm O}$, redução de alinhamento e Δn | "
                +ip.fmt(u[1],w[1],u[4]-w[4],w[0]-u[0]))
    ip.emit("\n## Variação do ganho do parceiro\n")
    for val, expected in ((".35", ".091200"), (".631", ".136325"), (".64", ".144051"),
                          (".68", ".144051"), (".80", ".104509")):
        u, = f.eq(F(val))
        w, = o.eq(F(val))
        change = partner_change(f, o, u, w)
        assert abs(change - F(expected)) < F("0.000001")
        ip.emit(f"- μ {val} | "+ip.fmt(change))
    for mu in (F(".70"), F(".708")):
        u, = f.eq(mu)
        alternatives = o.eq(mu)
        assert len(alternatives)==3 and [ip.changes(u,w)[2]>0 for w in alternatives]==[False,False,True]
        ip.emit(f"\n## Efeitos possíveis em μ={float(mu)}\n")
        ip.emit(r"| $n_{\mathrm O}$ | redução de alinhamento | Δn | ΔU | ganho líquido de Pequim |")
        ip.emit("|---|---|---|---|---|")
        for w in alternatives:
            ip.emit("| "+ip.fmt(w[0],u[4]-w[4],w[0]-u[0],*ip.changes(u,w)[1:])+" |")
        assert alternatives[0][0] < alternatives[1][0] < u[0] < alternatives[2][0]
        assert alternatives[2][4] == 0 and all(w[8]<u[8] for w in alternatives)
        if mu == F(".708"):
            assert alternatives[1][4] < alternatives[0][4]
        else:
            assert alternatives[1][4] > alternatives[0][4]

    fw, ow = hc.check(".29", ".25", ".24", ".28", ".35 .61", rate=RATE)
    hc.verify(fw, ow, F(".35"), [(F(".61"),1)], world=True)
    low, = fw.eq(F(".35"))
    high, = fw.eq(F(".61"))
    low_open, = ow.eq(F(".35"))
    high_open, = ow.eq(F(".61"))
    prior = ow.state(ow.r, F(".61"), forced=F(1))
    assert low[1]==low_open[1]==0 and high[1]==1 and high_open[1]==0
    assert low_open[0] < low[0] and prior[0] < high[0] < high_open[0]
    assert high_open[5]>high[5]
    ip.emit("\n## Dois mercados | C, O com regra anterior e O com discrição\n")
    for label, left, right in [(r"$n_{\mathrm C}$",low,high),
                               (r"$n_{\mathrm O}^{\mathrm{P}}$",low_open,prior),
                               (r"$n_{\mathrm O}^{\mathrm{D}}$",low_open,high_open)]:
        ip.emit(f"- {label} | parcelas no país A, no país B e no mundo, alinhamento total | "
                +ip.fmt(left[0],right[0],(left[0]+right[0])/2,left[4]+right[4]))
    ip.emit("\nFração limite de compradores no mercado de baixo valor\n")
    ip.emit(ip.fmt((ow.B-fw.r)/(fw.B-fw.r)))
    # A release can induce a demand. Counterfactual policy comparison only.
    fr, ore = hc.check(".628",".56",".5",".5",".60",rate=RATE)
    u, = fr.eq(F(".60"))
    w, = ore.eq(F(".60"))
    assert u[1]==0 and w[1]==1 and ip.changes(u,w)[2]<0
    induced = partner_change(fr, ore, u, w)
    assert abs(induced - F("-.115438")) < F("0.000001")
    ip.emit("\nVariação do ganho do parceiro na exigência induzida | "+ip.fmt(induced))
    verify_full_sets()
    verify_closed_form_instance()
    verify_exceptions()
    verify_financing()
    verify_counterexample()
    curves = [*curve("C",f), *curve("O",o)]
    REPORT.parent.mkdir(exist_ok=True)
    write_csv("ia_duas_curvas.csv", ["regime","n","mu"], curves)
    reaction = [(name,float(s[0]),float(s[2]),float(s[4])) for name,s in scenarios]
    # Benchmark: release with risk held at its closed-weights level.
    reaction.insert(1, ("FixedRisk", float(fixed_risk), float(closed[2]), "NA"))
    write_csv("ia_duas_reacao.csv", ["rule","share","risk","alignment"], reaction)
    ip.emit("\nVerificações das ilustrações e exportação para as figuras concluídas.")
    REPORT.write_text("\n".join(map(article_labels, ip.lines))+"\n", encoding="utf-8")


if __name__ == "__main__":
    main()
