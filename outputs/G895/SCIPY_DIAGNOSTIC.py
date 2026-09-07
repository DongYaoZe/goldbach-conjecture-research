import math
from scipy.integrate import quad
S=19/96; B=25/128

def theta(s): return min((1+s)/2,(32-34*s)/39,57/64-1.5*s)
def h(u): return 0.0 if u<=2 else math.log(u-1)/u
def sigma(L): return max(1/9,2*L-1)
def Delta(L):
    lo=sigma(L); pts=[lo]
    if lo<B<S: pts.append(B)
    pts.append(S)
    return 4*sum(quad(lambda s:(h(theta(s)/s-1)-h(L/s-1))/s**2,u,v,epsabs=2e-13,epsrel=2e-13,limit=200)[0] for u,v in zip(pts,pts[1:]))
def K(a):
    U=1/a; pts=[.5]
    if .5<5/9<U: pts.append(5/9)
    pts.append(U)
    E=sum(quad(lambda L:Delta(L)/(L*(1-L)),u,v,epsabs=3e-11,epsrel=3e-11,limit=200)[0] for u,v in zip(pts,pts[1:]))
    return 4*(2-a-math.log(a-1))-E
for a in [1.7510558011,1.7510558012,1.752]: print(a,K(a),K(a)-1.9728)
