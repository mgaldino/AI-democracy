import math
s0, sigma, rho = 0.25, 0.60, 0.50
r = 1 - sigma
def share(a, eta):
    f = lambda s: (1-s) - (1-s0)*(1-a)**r*(s/s0)**(1/eta)
    lo, hi = s0, 1-1e-12
    if a == 0: return s0
    for _ in range(200):
        mid = (lo+hi)/2
        if f(mid) > 0: lo = mid
        else: hi = mid
    return (lo+hi)/2
def M(a, eta, b0, bS):
    s = share(a, eta); bA = b0*(1-rho*a)**2
    return (1-s)*bA + s*bS
b0, bS = 6.0, 1.0          # hipótese invertida: serviços se organizam menos
M0 = (1-s0)*b0 + s0*bS
print("M0 =", M0, " a* (b_A = b_S) =", (1-math.sqrt(bS/b0))/rho)
for a in [0, .05, .1, .2, .3, .4, .5, .6, .8, .95]:
    mh, mn = M(a,1,b0,bS), M(a,6,b0,bS)
    print(f"a={a:.2f}  s_H={share(a,1):.3f} s_N={share(a,6):.3f}  M_H={mh:.3f}  M_N={mn:.3f}  M_N-M_H={mn-mh:+.3f}")
# derivadas na origem
h=1e-6
for eta in (1,6):
    print("M'(0), eta=",eta, (M(h,eta,b0,bS)-M(0,eta,b0,bS))/h)
# limiar tau=3.5: choque crítico em cada cenário
tau=3.5
def acrit(eta):
    lo,hi=0,0.999
    if M(hi,eta,b0,bS)>tau: return None
    for _ in range(100):
        mid=(lo+hi)/2
        if M(mid,eta,b0,bS)>tau: lo=mid
        else: hi=mid
    return (lo+hi)/2
print("tau=3.5: a critico H =", acrit(1), " N =", acrit(6))
