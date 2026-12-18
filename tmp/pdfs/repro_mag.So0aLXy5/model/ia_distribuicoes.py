"""Estática de distribuição, Python 3.10+. Executar da raiz com -B."""
from fractions import Fraction as F
from pathlib import Path
from ia_permanente import X, Poly, roots, tol

OUT = Path("quality_reports/2026-12-18_ia_distribuicoes_contas.md")
lines=[]
emit=lines.append
zero,one=F(0),F(1)


def fmt(*xs):
    return " | ".join(f"{float(x):.9f}" for x in xs)


def power(x,k):
    result=Poly(1)
    for _ in range(k):
        result=result*x
    return result


def legendre_int(x):
    return (7*power(x,5)-10*power(x,3)+3*x)*F(1,8)


def integral(f):
    return Poly(0,*(v/(i+1) for i,v in enumerate(f.a)))


def law(z):
    """Intervalos, probabilidade de execução e custo esperado. n<1."""
    if z in ("lacuna","cauda"):
        knots=[zero,F(".30"),F(".40"),F(".90"),one]
        # Primeiro trecho sem densidade, seguido de U[.30,.40] e U[.90,1].
        densities=[zero,F("7.5"),zero,F("2.5")]
        if z=="cauda":
            knots=[zero,F(".41"),F(".50"),F(".75"),F(".76"),one]
            densities=[zero,F(85,9),zero,F(15),zero]
        s=Poly(1)
        d=zero
        out=[]
        for l,r,f in zip(knots,knots[1:],densities):
            p=s-(X-l)*f
            J=integral(p)
            D=J+d-J(l)
            out.append((l,r,p,D))
            d,s=D(r),Poly(p(r))
        assert d==F(".5") and not s(one)
        return out
    if z in ("P+","P-"):
        lam=F(1) if z=="P+" else F(-1)
        p=1-X-lam*legendre_int(2*X-1)*F(1,2)
        assert integral(p)(one)==F(".5") and 2*integral(p*X)(one)==F(1,3)
        return [(zero,one,p,integral(p))]
    scale=F(z)
    p=1-X*(1/scale)
    out=[(zero,scale,p,integral(p))]
    if scale<1:
        out.append((scale,one,Poly(0),Poly(scale/2)))
    return out


def electoral(t,mu,e,lam):
    # Retorna π e E[(β−T)+] com x=(β−μ)/e.
    if t>=mu+e:
        return zero,zero
    if t<=mu-e:
        return one,mu-t
    x=(t-mu)/e
    prob=(1-x-lam*(7*x**5-10*x**3+3*x)/8)/2
    J=lambda y: (7*y**6/6-10*y**4/4+3*y**2/2)/8
    excess=e*((1-x)**2/4-lam*(J(one)-J(x))/2)
    assert 0<=prob<=1 and excess>=0
    return prob,excess


def solve(B,h,c,mu,e,z,lam=0):
    assert 0<h<B<1 and e>0 and mu>=e and lam in (-1,0,1)
    states=[]
    for left,right,p,D in law(z):
        l,r=max(left,B-h),min(right,B)
        if l>=r:
            continue
        loss=X*(B+h)-X*X*F(1,2)
        a=p*loss*(1/c)
        Q=(1-a)*p
        R=D*(1-a)-mu*a
        E=e*a
        H=(B-X)*(2-Q)-h*Q
        # Se π interior, 2(B−n) = (h+B−n) Q π.
        if lam:
            den=16*power(E,5)
            num=8*(E-R)*power(E,4)-lam*(7*power(R,5)-10*power(R,3)*power(E,2)+3*R*power(E,4))
        else:
            den=2*E
            num=E-R
        candidates=[l,r]
        if p((l+r)/2)>0:
            candidates+=roots(H,l,r)
            candidates+=roots(2*(B-X)*den-(h+B-X)*Q*num,l,r)
        for n in sorted(candidates):
            aa=min(one,a(n))
            if aa==0:
                pi,V=zero,zero
            else:
                pi,Y=electoral(D(n)*(1-aa)/aa,mu,e,lam)
                V=aa*Y
            q=p(n)*pi*(1-aa)
            res=abs(n-B+h*q/(2-q))
            if res>F("1e-8"):
                continue
            assert res<F("1e-12") and 0<=q<=1 and 0<=aa<=1
            if states and abs(states[-1][0]-n)<10*tol:
                continue
            states.append((n,pi,q,aa,pi*aa,V,2*n+V,p(n),D(n)))
    assert states, (B,h,c,mu,e,z,lam)
    return states


def row(params,z="1",e=".05",lam=0,mu=None):
    bf,bo,h,c,m=map(F,params)
    m=m if mu is None else F(mu)
    assert bf>bo
    fs,os=(solve(b,h,c,m,F(e),z,lam) for b in (bf,bo))
    for f in fs:
        for o in os:
            dn=o[0]-f[0]
            du=o[6]-f[6]
            dc=F(".6")*(f[4]-o[4])-F(".12")
            emit(f"| {z} | {e} | {lam} | {float(m):.8f} | {len(fs)} | {len(os)} | "
                 +fmt(f[0],o[0],dn,f[1],o[1],f[2],o[2],f[4],o[4],du,dc,f[7],f[8])+" |")
            if dn>0 and len(fs)==len(os)==1:
                assert f[2]>2*(bf-bo)/(h+bf-bo)
                if not lam:
                    assert f[8]*f[2]>F(e)*f[4]*(2-f[2])*(3-f[2])
    return fs,os


def title(params):
    emit("\n## BF, BO, h, c e μ de base = "+", ".join(params)+"\n")
    emit("| Z | e | λ eleição | μ | raízes F | raízes O | nF | nO | Δn | πF | πO | qF | qO | AF | AO | ΔU | ΔC | pF | DF |")
    emit("|"+"---|"*19)


def main():
    if not __debug__:
        raise RuntimeError("Executar sem -O")
    emit("# Estática comparativa | resultados sintéticos\n")
    emit("Rodar python3 -B model/ia_distribuicoes.py. Z numérico indica teto da uniforme. "
         "P± adiciona ±P4(2z−1) à densidade uniforme. Lacuna combina 75% U[0,30, 0,40] e "
         "25% U[0,90, 1]. Cauda combina 85% U[0,41, 0,50] e "
         "15% U[0,75, 0,76]. Eleição com densidade padronizada (1+λP4)/2. "
         "m1=m2=1. Adoção entre todas as firmas. Diferenças aberto menos fechado, "
         "C=0,12 e v=0,60. Cada combinação de raízes aparece em linha separada, sem seleção.")
    for i,params in enumerate([(".27",".21",".16",".22",".63"),
                               (".47",".44",".38",".40",".5345"),
                               (".53",".51",".09",".42","1.418"),
                               (".628",".56",".50",".5","1.50")]):
        title(params)
        fs,os=row(params)
        assert len(fs)==len(os)==1 and abs(fs[0][0]-F([".20014301",".43248446",".50858102",".55377299"][i]))<F("1e-8")
        for z in [".65",".8","1.25","2","P+","P-","lacuna"]:
            row(params,z)
        for e in [".005",".015",".025",".04",".055",".075",".1",".15"]:
            row(params,e=e)
        for lam in [-1,1]:
            row(params,lam=lam)
    for params in [(".84",".77",".72",".99","1.60"),(".84",".77",".72","1.04","1.70")]:
        title(params)
        for z in ("1","lacuna","P+","P-"):
            row(params,z)
        for m in ["1.56","1.58","1.61","1.62","1.64","1.66","1.68","1.72"]:
            row(params,"lacuna",mu=m)
    params=(".7446",".7001",".699",".571","2.006")
    title(params)
    row(params)
    for m in ["2.004","2.005","2.006","2.007","2.008","2.009"]:
        row(params,"cauda",mu=m)
    emit("\n## Família em que a incerteza e o choque comercial encolhem")
    for s in map(F,[".1",".05",".01",".001",".0001"]):
        params=(F(".3")-s,F(".3")-F("1.15")*s,F(".2"),F(".0735"),F(".93")*s)
        if params[1]<=params[2]:
            continue
        title(tuple(str(float(t)) for t in params))
        for e in [F(".03")*s,F(".10")*s]:
            row(params,e=str(float(e)))
    OUT.write_text("\n".join(lines)+"\n",encoding="utf-8")


if __name__=="__main__":
    main()
