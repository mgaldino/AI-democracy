"""Triagem de exemplos com acesso seguro em O, sem certificação das raízes."""
from pathlib import Path
from math import inf
from itertools import product


def market(b,h,c):
    def info(n):
        p=1-n
        a=n*p*(b+h-n/2)/c
        return a,p*(1-a),(n-n*n/2)*(1-a)/a
    l,r=b-h,b
    for _ in range(38):
        n=(l+r)/2
        a,Q,T=info(n)
        if (b-n)*(2-Q)<h*Q:
            r=n
        else:
            l=n
    curve=[]
    for i in range(33):
        x=n+(b-n)*i/32
        ax,qx,tx=info(x)
        if ax>=1:
            return None
        prob=2*(b-x)/((h+b-x)*qx)
        curve.append((tx-.05+.1*prob, x, ax, prob, tx, qx))
    return curve


def scan():
    best={}
    def record(key,score,data):
        if score>best.get(key,(-inf,))[0]:
            best[key]=score,data
    for hi,ci in product(range(2,56),range(4,101,2)):
        h,c=hi/100,ci/100
        if c<h:
            continue
        markets={}
        for bi in range(max(hi+1,20),68):
            b=bi/100
            if b*(b+h)/4>=c:
                continue
            curve=market(b,h,c)
            if curve is None:
                continue
            markets[bi]=min(z[0] for z in curve)
            # Exclui na triagem os candidatos onde a regra segura de O
            # não pode sequer ser mais atraente que a de F.
            if not any(v>curve[-1][0] for k,v in markets.items() if k<bi):
                continue
            top=max(x[0] for x in curve)
            floor=inf
            for i,(m,n,a,pi,T,Q) in enumerate(curve[:-1]):
                if i:
                    floor=min(floor,curve[i-1][0])
                if a*pi<=.202:
                    continue
                if i and not max(z[0] for z in curve[i+1:])<m<floor:
                    continue
                mu=top+.0004 if not i else m
                V=a*pi*(mu+.05-.05*pi-T)
                for oi in range(bi-1,max(hi,int(n*100)),-1):
                    o=oi/100
                    if o<=n or markets.get(oi,-inf)<mu+.0004:
                        continue
                    risk=pi*Q
                    gain=2*(o-n)-V
                    d=b-o
                    data=(b,o,h,c,mu,n,risk,pi,a*pi,gain,o-n)
                    for key in (["publica"]+(["ambos"] if gain>.0001 else [])):
                        record(key+" menor risco",-risk,data)
                        record(key+" maior participação",n,data)
                        if n>=.45:
                            record(key+" menor risco com n>=45%",-risk,data)
                        if d>.02999:
                            record(key+" maior n com d>=.03",n,data)
                            record(key+" menor q com d>=.03",-risk,data)
                        if n>=.5:
                            record(key+" maior folga O com n>=50%",markets[oi]-mu,data)
                        if i==0:
                            record(key+" maior n com exigência certa",n,data)
                            record(key+" menor q com exigência certa",-risk,data)
                    break
    return best


if __name__=="__main__":
    rows=["# Triagem de candidatos | valores aproximados",
          "","Grade em centésimos. h de 2 a 55, c de 4 a 100 de dois em dois e pelo menos h. "
          "B de 20 a 67 acima de h. Filtros de folga e simplificação no código. "
          "Não garante unicidade nem limites globais. Valores condicionais à grade e à ordem de busca. "
          "Para cada ponto em F retém o primeiro B aberto viável em ordem decrescente.",
          "", "| Critério | BF | BO | h | c | μ | nF | qF | πF | AF | ΔU | Δn |",
          "|"+"---|"*12]
    for key,(_,data) in sorted(scan().items()):
        rows.append("| "+key+" | "+" | ".join(f"{x:.9f}" for x in data)+" |")
    Path("quality_reports/2026-12-18_ia_fronteira_busca.md").write_text("\n".join(rows)+"\n",encoding="utf-8")
