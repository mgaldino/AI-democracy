"""Executar com python3 model/ia_h_comum.py a partir da raiz, sem -O.
Triagem aproximada em grade e certificação independente da grade, com frações.
"""
from fractions import Fraction as F
from pathlib import Path
import ia_permanente as ip

out = Path("quality_reports/2026-12-18_ia_h_comum_contas.md")


def scan(B,h,c):
    # Só triagem. H(l)>0>H(B). Estima M em 25 pontos, sem afirmar unicidade.
    def values(n):
        a = n*(1-n)*(B+h-n/2)/c
        t = (n-n*n/2)*(1-a)/a
        Q = (1-n)*(1-a)
        return a,t,Q
    l,r = B-h,B
    for _ in range(32):
        n = (l+r)/2
        a,t,Q = values(n)
        if (2-Q)*(B-n)>h*Q:
            l=n
        else:
            r=n
    if not 0<a<1:
        return None
    curve=[]
    for k in range(25):
        x = n+(B-n)*k/24
        ax,tx,qx = values(x)
        if not 0<ax<1:
            return None
        curve.append(tx-.05+.2*(B-x)/(h+B-x)/qx)
    return n,a,t,min(curve),max(curve),min(y-x for x,y in zip(curve,curve[1:]))


def screen():
    results = {name:[] for name in ("ambos","divergência","duas preferências","duas com M crescente","mundial","mundial com ganho EUA")}
    for hi in range(4,41,2):
        for ci in range(hi,101,2):
            h,c=hi/100,ci/100
            options={i:scan(i/100,h,c) for i in range(hi+1,63)}
            for bf,f in options.items():
                if not f or f[1]<=.2:
                    continue
                r,a,t,_,lo,slope=f
                for bo in range(hi+1,bf):
                    o=options[bo]
                    if not o or bo/100<=r or lo>=o[3]:
                        continue
                    top=o[3]
                    star=t+2*(bo/100-r)/a
                    up=min(top,star)-lo
                    down=top-max(lo,star)
                    both=min(up,down)
                    gd=(bo/100-r)-(bf-bo)/100
                    for name,score in (("ambos",up),("divergência",down),
                                       ("duas preferências",both),
                                       ("duas com M crescente",both if min(slope,o[5])>0 else -1),
                                       ("mundial",min(gd,top-lo)),
                                       ("mundial com ganho EUA",min(top-lo,t+2*gd/a-lo))):
                        if score>0:
                            results[name].append((score,bf,bo,hi,ci,r,a,lo,star,top))
    ip.emit("\n## Triagem exploratória sem inferência\n")
    ip.emit("Centésimos para B, h e c. h de 4 a 40 e c de h a 100, passo 2. "
            "h < B aberto < B fechado ≤ 62, passo 1. Frações das firmas no denominador. "
            "M em 25 pontos na faixa entre r e B. Apenas candidaturas com a fechado > 0,20, "
            "dissuasão completa e expansão. A grade não demonstra existência ou impossibilidade. "
            "Colunas pontuação, B fechado, B aberto, h, c, r fechado, a fechado, "
            "limite superior fechado, μ* bilateral, limite inferior aberto. "
            "Pontuações medem larguras de intervalos ou, em mundial, o menor entre ganho somado e largura.")
    for name,rows in results.items():
        ip.emit(f"\n### {name} ({len(rows)} candidatos)\n")
        for row in sorted(rows,reverse=True)[:8]:
            ip.emit("- "+ip.fmt(*row))


def check(bf,bo,h,c,values,*,rate=F(0)):
    bf,bo,h,c=map(F,(bf,bo,h,c))
    assert h<bo<bf<1
    ip.emit(f"\n## B fechado {float(bf)}, B aberto {float(bo)}, h {float(h)}, c {float(c)}\n")
    ip.emit("| B | h | c | r | L | K | mínimo M | máximo M | críticos (n, M) |")
    ip.emit("|"+"---|"*9)
    f,o = (ip.Market(B,h,c,rate=rate) for B in (bf,bo))
    assert o.r<f.r
    ip.emit("\n| μ | nF | nO | qF | qO | AF | AO | perda F | perda O | ΔΠ | ΔU | ΔC |")
    ip.emit("|"+"---|"*12)
    for val in values.split():
        mu=F(val)
        ip.row(f,o,mu)
        for j in (f,o):
            for n,pi,q,a,A,loss,V,profit,U in j.eq(mu):
                assert abs((j.k-q)*(j.B-n)-h*q)<F("1e-12")
                assert abs(a-loss*(1-n)/c)<F("1e-12")
                assert abs(U-profit-(A*(mu+ip.eps-ip.eps*pi)-pi*(1-a)*n*n/2))<F("1e-12")
                # Z uniforme. O custo das exceções é a integral de z de 0 a n.
    g=bo-f.r
    d=bf-bo
    a=f.a(f.r)
    t=f.T(f.r)
    ip.emit("\nT fechado na raiz r, T aberto na raiz r, T fechado em B, T aberto em B.\n")
    ip.emit(ip.fmt(t,o.T(o.r),f.T(bf),o.T(bo)))
    if f.high<o.low:
        ip.emit("\nCom exigência certa em F e nenhuma em O, "
                "μ* sem e com margem inicial, ΔC, ganho em adoção e dano competitivo.\n")
        ip.emit(ip.fmt(t+g/a,t+2*g/a,ip.v*a-ip.cost,g,d))
        ip.emit("\nPara um baixo e um intermediário, participações "
                "mundiais em F, política anterior, discrição, μ* mundial e ΔC com regra anterior.\n")
        ip.emit(ip.fmt((bf+f.r)/2,(bo+o.r)/2,bo,t+2*(g-d)/a,ip.v*(a-o.a(o.r))-ip.cost))
    return f,o


def verify(f,o,low,mids,world=False):
    assert ip.eps<=low<min(f.low,o.low)
    assert len(f.eq(low))==len(o.eq(low))==1
    assert f.r<o.B and f.r>o.r
    low_gain=ip.changes(f.eq(low)[0],o.eq(low)[0])[1]
    assert low_gain<0
    for mu,sign in mids:
        assert f.high<mu<o.low
        u,=f.eq(mu)
        w,=o.eq(mu)
        pi,us,cn=ip.changes(u,w)
        assert u[1]==1 and w[1]==0 and cn>0 and pi>0 and sign*us>0
        ip.emit("\nμ intermediário, ΔU bilateral sem margem inicial, ΔU mundo com margem "
                "inicial, ΔC mundo e ΔΠ mundo. Um parceiro baixo mais um intermediário.\n")
        ip.emit(ip.fmt(mu,us-w[0]+u[0],us+low_gain,cn,pi+low_gain))
        if world:
            assert us+low_gain>0 and f.B+f.r<2*o.B
            assert ip.v*(u[4]-o.a(o.r))<ip.cost


def main():
    if not __debug__:
        raise RuntimeError("Executar sem -O")
    ip.emit("# Tarefas permanentes com h comum | resultados sintéticos\n")
    ip.emit("Reprodução com python3 model/ia_h_comum.py. Usa ia_permanente.py. "
            "Margens unitárias. Choque eleitoral uniforme ±0,05, Z uniforme em [0,1], "
            "v=0,6 e custo de publicação 0,12. Apenas B muda na abertura. "
            "Resultados de abrir menos reter. Linhas repetidas para μ indicam continuações distintas. "
            "Contagem de raízes do modelo por Descartes, salvo a seção exploratória.")
    for bo,c in ((".56",".5"),(".60",".8")):
        for h in (".5",".25"):
            check(".628",bo,h,c,".35 .60 .62 .67 .70 .8 1 1.20 1.38 1.50 1.80 2")
    f,o=check(".38",".30",".26",".38",".35 .70 .73 .74 .75 .76 .765 .77 .78 .8 .85 1.50")
    # Os extremos de M podem estar no interior. Certifica separação das
    # imagens inteiras, sem pressupor monotonicidade a partir da triagem.
    assert ip.eps<f.low<=f.high<o.low<=o.high, ip.lines[-26:]
    verify(f,o,F(".35"),[(F(".75"),1),(F(".765"),-1)])
    f,o=check(".27",".21",".16",".22",".35 .62 .63 .64 .67 .68 .7 .8")
    verify(f,o,F(".35"),[(F(".63"),1),(F(".68"),-1)])
    f,o=check(".29",".25",".24",".28",".35 .58 .60 .61 .62 .65 .7")
    verify(f,o,F(".35"),[(F(".61"),1)],world=True)
    screen()
    out.write_text("\n".join(ip.lines)+"\n",encoding="utf-8")


if __name__=="__main__":
    main()
