"""Comparações analíticas e isolamento de todas as raízes nos exemplos."""
from fractions import Fraction as F
from decimal import Decimal as Dec
from pathlib import Path
import ia_permanente as ip

def eqcase(bf,bo,h,c,mus):
    bf,bo,h,c=map(F,(bf,bo,h,c))
    assert 0<h<bo<bf<1
    d=bf-bo
    ip.emit(f"\n## BF={float(bf)}, BO={float(bo)}, h={float(h)}, c={float(c)}\n")
    ip.emit("| B | h | c | r | L | K | mínimo M | máximo M | críticos (n, M) |")
    ip.emit("|"+"---|"*9)
    f,o=(ip.Market(B,h,c) for B in (bf,bo))
    ip.emit("\n| μ | nF | nO | πF | qF | qO | AF | AO | Δn | ΔU | ΔC | nº F | nº O |")
    ip.emit("|"+"---|"*13)
    for s in mus.split():
        mu=F(s)
        fs=f.eq(mu)
        os=o.eq(mu)
        for u in fs:
            for w in os:
                n,pi,q,a,A=u[:5]
                gain=w[0]-n
                _,us,cn=ip.changes(u,w)
                ip.emit("| "+ip.fmt(mu,n,w[0],pi,q,w[2],A,w[4],gain,us,cn)+
                        f" | {len(fs)} | {len(os)} |")
                if gain>0 and len(fs)==len(os)==1:
                    assert n<bo and q>2*d/(h+d)
                    assert q>ip.eps*A*(2-q)*(3-q)/ip.D(n)
                    assert n<F(".6")
                    if cn>0:
                        assert q>F(".128")
                    if pi==1:
                        assert q>F(".23")
    ip.emit("\nPiso direto q, piso se ganho ≥1 pp, piso se ganho ≥5 pp. Valores ≥1 excluem ganho estrito acima da meta.\n")
    ip.emit(ip.fmt(*(2*(d+k)/(h+d+k) for k in (0,F(".01"),F(".05")))))
    ip.emit("\nExtremos da faixa de dissuasão completa (vazia se invertida) e μ* de Washington.\n")
    ip.emit(ip.fmt(f.high,o.low,f.T(f.r)+2*(bo-f.r)/f.a(f.r)))
    return f,o


def local(j):
    b,h,c=j.B,j.h,j.c
    a=j.a(b)
    t=j.T(b)
    D=ip.D(b)
    p=1-b
    # Derivadas parciais em n=B com B independente de n.
    tn=p*(1/a-1)-D*j.a.deriv()(b)/(a*a)
    tb=-D/(a*(h+b/2))
    k=4*ip.eps/(h*p*(1-a))
    ip.emit("\nEm n=B, T, K, T_n, T_B, k, M_n, M_B, K', dn/dB pelo lado misto.\n")
    ip.emit(ip.fmt(t,t-ip.eps,tn,tb,k,tn-k,tb+k,tn+tb,-(tb+k)/(tn-k)))
    ip.emit("\nSinal de monotonicidade global perto de B via número de estacionários, L, K.\n")
    ip.emit(ip.fmt(len(j.stationary),j.L,j.K))


def main():
    if not __debug__:
        raise RuntimeError("Executar sem -O")
    ip.emit("# Limites de mercado e risco | cálculos teóricos")
    ip.emit("\nExecutar python3 -B model/ia_fronteira.py. Modelo comum a todas as comparações. "
            "m1=m2=1, Z uniforme [0,1], e=0,05, v=0,60, C=0,12. Diferenças abrir menos reter. "
            "Adoção relativa à massa unitária de firmas. Lucros e decisões pelo módulo ia_permanente. "
            "Intervalos isolados a 1e-16 com coeficientes racionais, resíduo de adoção até 1e-12. "
            "Em cada comparação varia só B. Os casos com múltiplas raízes são listados sem seleção.")
    ip.emit("\nPiso de financiamento e piso com exigência certa pelo polinômio cúbico.\n")
    x=ip.X
    k=ip.eps*(2-x)*(3-x)
    l,=ip.roots(F(".42")*x-k*F(".2"),F(0),F(1))
    u,=ip.roots(F(".42")*x-k*(1-x*F("2.5")),F(0),F(".4"))
    ip.emit(ip.fmt(l,u))
    eqcase(".27",".21",".16",".22",".63")
    eqcase(".47",".44",".38",".40",".534 .5345 .5346 .5348 .535 .5352 .5354")
    eqcase(".53",".51",".09",".42","1.417 1.4174 1.4175 1.418 1.419")
    eqcase(".52",".50",".12",".38","1.114 1.1141 1.1143 1.1145 1.115")
    eqcase(".51",".44",".42",".42",".519 .520")
    eqcase(".51",".48",".18",".36",".835 .836")
    f,o=eqcase(".441",".44",".38",".40",".535 .5353")
    local(o)
    for gap in (".01",".001",".0001",".00001"):
        j=ip.Market(o.B+F(gap),o.h,o.c)
        mu=o.K
        ip.emit("\nEm μ=K(BO), ΔB comercial, nF, nO, qF, Δn, ΔU, ΔC e ganho bruto chinês, contagem das duas raízes.\n")
        fs,os=j.eq(mu),o.eq(mu)
        for y in fs:
            for z in os:
                _,us,cn=ip.changes(y,z)
                ip.emit(ip.fmt(F(gap),y[0],z[0],y[2],z[0]-y[0],us,cn,cn+ip.cost,len(fs),len(os))+"\n")
    Path("quality_reports/2026-12-18_ia_fronteira_contas.md").write_text("\n".join(ip.lines)+"\n",encoding="utf-8")

if __name__=="__main__":
    main()
