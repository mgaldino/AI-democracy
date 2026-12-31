"""Equilíbrio com tarefas permanentes. Python >=3.10, só biblioteca padrão.
Executar da raiz. Isolamento por Descartes em intervalos, coeficientes exatos.
"""
from fractions import Fraction as F
from math import comb
from pathlib import Path

OUT = Path("quality_reports/2026-12-18_ia_permanente_contas.md")
eps, v, cost = F(".05"), F(".60"), F(".12")
tol = F(1, 10**16)


class Poly:
    """Coeficientes em potências crescentes."""
    def __init__(self, *coeff):
        a = list(map(F, coeff)) or [F(0)]
        while len(a)>1 and not a[-1]:
            a.pop()
        self.a = tuple(a)

    def __call__(self, x):
        z = F(0)
        for c in reversed(self.a):
            z = z*x+c
        return z

    def __add__(self, y):
        b = poly(y).a
        a = self.a
        k = max(len(a), len(b))
        return Poly(*(x+z for x,z in zip(a+(0,)*(k-len(a)), b+(0,)*(k-len(b)))))

    __radd__ = __add__

    def __neg__(self):
        return self*(-1)

    def __sub__(self,y):
        return self+(-y)

    def __rsub__(self,y):
        return (-self)+y

    def __mul__(self,y):
        b = poly(y).a
        c = [F(0)]*(len(self.a)+len(b)-1)
        for i,x in enumerate(self.a):
            for j,z in enumerate(b):
                c[i+j] += x*z
        return Poly(*c)

    __rmul__ = __mul__

    def deriv(self):
        return Poly(*(i*x for i,x in enumerate(self.a) if i))


def poly(x):
    return x if isinstance(x,Poly) else Poly(x)


def variation(f,l,r):
    # (1+t)^d f((l+r*t)/(1+t)), t>0, sem raízes nas extremidades
    d = len(f.a)-1
    a = [F(0)]*(d+1)
    for i,c in enumerate(f.a):
        for j in range(i+1):
            y = c*comb(i,j)*l**(i-j)*r**j
            for k in range(d-i+1):
                a[j+k] += y*comb(d-i,k)
    signs = [z>0 for z in a if z]
    if not signs:
        raise ValueError("Polinômio nulo")
    return sum(x!=y for x,y in zip(signs,signs[1:]))


def roots(f,l,r):
    """Todas as raízes abertas. Falha explicitamente se não isolar."""
    count = variation(f,l,r)
    if count == 0:
        return []
    mid = (l+r)/2
    if count > 1 or f(l)==0 or f(r)==0:
        if r-l < tol:
            raise ValueError("Possível raiz múltipla ou fronteira não resolvida")
        return roots(f,l,mid)+([mid] if not f(mid) else [])+roots(f,mid,r)
    assert f(l)*f(r)<0
    while r-l > tol:
        mid = (l+r)/2
        if not f(mid):
            return [mid]
        if f(l)*f(mid)<0:
            r = mid
        else:
            l = mid
    return [(l+r)/2]


X = Poly(0,1)
p = 1-X
D = X-X*X*F(1,2)
lines = []


def emit(s=""):
    lines.append(s)


def fmt(*values):
    return " | ".join(f"{float(z):.8f}" for z in values)


class Market:
    def __init__(self,B,h,c,*,rate=F(0)):
        self.B,self.h,self.c = B,h,c
        # Só os compradores descontam o segundo fluxo líquido. A taxa nula
        # continua sendo o padrão para a busca exploratória histórica.
        self.rate = F(rate)
        assert self.rate >= 0 and 0<h<B<1
        self.k = 2+self.rate
        self.left = l = B-h/(1+self.rate)
        self.loss = X*(B+h)-X*X*F(1,2)
        a = self.loss*p*(1/c)
        self.a = a
        assert a(l)>0 and a(B)>0
        assert not roots(1-a,l,B) and a(l)<1 and a(B)<1
        Q = (1-a)*p
        H = (B-X)*(self.k-Q)-h*Q
        assert H(l)>0>H(B)
        self.r, = roots(H,l,B)
        den = a*(h+B-X)*Q
        num = (D*(1-a)-eps*a)*(h+B-X)*Q+2*eps*self.k*(B-X)*a
        self.num,self.den = num,den
        self.L = self.T(self.r)+eps
        self.K = self.T(B)-eps
        stat = num.deriv()*den-num*den.deriv()
        assert stat(B)!=0 and stat(self.r)!=0
        self.stationary = self.valid(stat)
        limits = [self.L,self.K]+[num(n)/den(n) for n in self.stationary]
        self.low,self.high = min(limits),max(limits)
        assert abs(num(self.r)/den(self.r)-self.L)<F('1e-12')
        assert num(B)/den(B)==self.K
        emit(f"| {fmt(B,h,c,self.r,self.L,self.K,self.low,self.high)} | "
             + ("; ".join(fmt(n,num(n)/den(n)).replace(" | ", ", ") for n in self.stationary) or "nenhum")+" |")

    def valid(self,f):
        # Interior (r,B). Recusa de coincidências com r dentro da precisão.
        xs = roots(f,self.left,self.B)
        assert all(abs(n-self.r)>10*tol for n in xs)
        return [n for n in xs if n>self.r]

    def T(self,n):
        return D(n)*(1-self.a(n))/self.a(n)

    def state(self,n,mu,forced=None):
        a,t = self.a(n),self.T(n)
        pi = min(F(1),max(F(0),(mu+eps-t)/(2*eps))) if forced is None else forced
        q = pi*(1-a)*p(n)
        assert abs(n-self.B+self.h*q/(self.k-q))<F('1e-12')
        loss = self.loss(n)
        assert abs(loss-n*(self.B+self.h-n/2))<F("1e-12")
        # valor adicional de condicionar em vez de sempre servir
        V = a*pi*(mu+eps-eps*pi-t)
        assert forced is not None or V>=0
        return n,pi,q,a,pi*a,loss,V,n*(2-q),2*n+V

    def eq(self,mu):
        assert mu>=eps and abs(mu-self.L)>10*tol
        ns = ([self.r] if mu>self.L else [])+self.valid(self.num-mu*self.den)
        if mu<=self.K:
            ns.append(self.B)
        assert ns
        return [self.state(n,mu) for n in ns]


def changes(f,o):
    return o[7]-f[7],o[8]-f[8],v*(f[4]-o[4])-cost


def row(f,o,mu):
    for u in f.eq(mu):
        for w in o.eq(mu):
            emit("| "+fmt(mu,u[0],w[0],u[2],w[2],u[4],w[4],u[5],w[5],*changes(u,w))+" |")


def example(c,bo,ho,mus):
    emit(f"\n## c = {c}, B aberto = {bo}, h aberto = {ho}\n")
    emit("| B | h | c | r | L | K | mínimo M | máximo M | pontos críticos interiores (n, M) |")
    emit("|---|---|---|---|---|---|---|---|---|")
    f = Market(F(".628"),F(".5"),F(c))
    o = Market(F(bo),F(ho),F(c))
    emit("\n| μ | nF | nO | qF | qO | AF | AO | perda F | perda O | ΔΠ | ΔU | ΔC |")
    emit("|"+"---|"*12)
    for mu in mus.split():
        row(f,o,F(mu))
    emit("\nSob certificação obrigatória, colunas n, π, q, a, A, perda, V a μ=1,5, Π, U.\n")
    for j in (f,o):
        emit("- "+fmt(*j.state(j.r,F("1.5"),F(1))))
    T = f.T(f.r)
    g = o.B-f.r
    emit("\nT F, μ* com margem inicial zero e com margem inicial unitária, "
         "ganho chinês com dissuasão, ganho chinês com política anterior, "
         "ganho comercial de adoção com e sem dissuasão, respectivamente.\n")
    emit(fmt(T,T+g/f.a(f.r),T+2*g/f.a(f.r),v*f.a(f.r)-cost,
             v*(f.a(f.r)-o.a(o.r))-cost,g,o.r-f.r))
    emit("\nMundo com um mercado baixo e um intermediário (se presentes), "
         "fechado, política anterior e discrição, seguido de μ* mundial.\n")
    d = f.B-o.B
    emit(fmt((f.B+f.r)/2,(o.B+o.r)/2,o.B,T+2*(g-d)/f.a(f.r)))
    emit("\nLimiares de B aberto para expansão, ganho de Washington em algum μ "
         "intermediário único e expansão mundial com dois mercados (faixa ordenada).\n")
    emit(fmt(f.r,f.r+f.a(f.r)*(f.K-T)/2,(f.B+f.r)/2))
    for s in (".67",".70","1.38","1.50","1.80"):
        mu = F(s)
        if f.high < mu < o.low:
            u, = f.eq(mu)
            w, = o.eq(mu)
            gain = changes(u,w)[1]
            emit(f"\nμ = {s}. ΔU bilateral sem m₁, com m₁, ΔU mundial com m₁, "
                 "m₁ de indiferença bilateral, m₁ de indiferença mundial.\n")
            emit(fmt(gain-g,gain,gain-2*d,u[6]/g-1,u[6]/(g-d)-1))
    return f,o


def main():
    if not __debug__:
        raise RuntimeError("Executar sem -O")
    assert roots((X-F(".25"))*(X-F(".5"))*(X-F(".75")),F(0),F(1)) == [F(".25"),F(".5"),F(".75")]
    emit("# Equilíbrio com tarefas permanentes | contas sintéticas")
    emit("\nReprodução a partir da raiz com `python3 model/ia_permanente.py`. "
         "Parâmetros de ia_diffusion.Rmd exceto onde indicado. B fechado 0,628, h fechado 0,5, "
         "margens unitárias em cada data, Z uniforme [0,1], choque eleitoral uniforme ±0,05. "
         "Diferenças aberto menos fechado. Proporções sobre todas as firmas. "
         "Cada linha traz um par de continuações, mesmo sem financiamento. "
         "L e K são limiares de μ, não perdas. Descartes e bisseção racional a 1e-16, "
         "resíduos de adoção menores que 1e-12. Valores arredondados a oito casas. "
         "Os μ* só se aplicam na faixa de dissuasão indicada pelas duas políticas.")
    f,o = example(".5",".56",".25",".35 .60 .62 .67 .70 .80 1 1.05 1.20 1.38 1.50 1.80 2")
    assert f.L < f.K < o.L < o.K and not f.stationary and not o.stationary
    assert len(f.eq(F(".62"))) == len(o.eq(F("1.05"))) == 3
    assert o.r < f.r < o.B
    assert changes(f.eq(F(".70"))[0],o.eq(F(".70"))[0])[1]<0
    for ho in (".25",".36"):
        a,b = example(".8",".60",ho,".35 1.38 1.50 1.80 2 2.2")
        if ho == ".25":
            assert a.L<a.K<F("1.38")<F("1.80")<b.L<b.K
            assert not a.stationary and not b.stationary
            assert 0<b.r-a.r < a.B-b.B < b.B-a.r
            assert v*(a.a(a.r)-b.a(b.r))<cost<v*a.a(a.r)
            for mu,lo,hi in (("1.38",F(".056"),1),("1.50",0,F(".056")),("1.80",-1,0)):
                gain = changes(a.eq(F(mu))[0],b.eq(F(mu))[0])[1]
                assert lo < gain < hi
    for c in (".5",".75",".78",".8"):
        a,b = example(c,".605",".25",".35 .67 .70 .80 1 1.20 1.38 1.50 1.80 2")
        if c == ".5":
            assert a.K<F(".67")<b.L and a.r<b.r<b.B
            assert b.r-a.r < a.B-b.B < b.B-a.r
            assert changes(a.eq(F(".67"))[0],b.eq(F(".67"))[0])[1]>2*(a.B-b.B)
    example(".5",".56",".36",".35 .70 .80 1 1.20 1.38 1.50 1.80 2")
    for c in (".75","1"):
        example(c,".56",".25",".35 1 1.20 1.38 1.50 1.80 2")
    for bo,ho in ((".60",".10"),(".60",".15"),(".61",".15"),(".60",".20")):
        example(".5",bo,ho,".35 .70 .75 .8 1 1.38 1.5 1.8 2")
    OUT.write_text("\n".join(lines)+"\n",encoding="utf-8")


if __name__ == "__main__":
    main()
