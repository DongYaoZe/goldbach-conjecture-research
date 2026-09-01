from math import gcd
from cmath import exp, pi

# G782 finite diagnostics only; no asymptotic claim depends on this file.

def liouville(n):
    x=n; om=0; p=2
    while p*p<=x:
        while x%p==0:
            om += 1; x//=p
        p += 1
    if x>1: om += 1
    return -1 if om%2 else 1

# 1) complete off-diagonal autocorrelation identity
for H in range(2,20):
    b=[liouville(n) for n in range(1,H+1)]
    lhs=sum(b[t]*b[u] for t in range(H) for u in range(H) if t!=u)
    rhs=sum(b)**2-H
    assert lhs==rhs
print('PASS complete off-diagonal autocorrelation = square(first moment)-diagonal')

# 2) root-lattice small-prime transport criterion q | (p-1)x0
primes=[2,3,5,7,11,13,17,19,23,29,31]
checks=0
for q in range(2,50):
    for x0 in range(q):
        for p in primes:
            direct=((p*x0-x0)%q==0)
            criterion=(((p-1)*x0)%q==0)
            assert direct==criterion
            d=gcd(x0,q)
            reduced=q//d if d else 1
            assert direct == ((p-1)%reduced==0)
            checks += 1
print('PASS lattice transport criterion cases=', checks)

# 3) restricted fixed-target reflection Fourier identity on a finite cyclic grid.
# L(alpha)=sum_{1<=n<T} lambda(n)e(n alpha). The target coefficient of
# L(alpha+h/q)L(alpha) equals sum_{x+y=T} lambda(x)lambda(y)e(hx/q).
checks=0
for T in range(8,25):
    M=4*T+7  # DFT grid larger than degree 2(T-1), so coefficient extraction is exact numerically.
    for q in range(2,min(7,T)):
        for a in range(q):
            direct=sum(liouville(x)*liouville(T-x) for x in range(1,T) if x%q==a)
            detected=0j
            for h in range(q):
                coeff=0j
                for m in range(M):
                    alpha=m/M
                    L1=sum(liouville(n)*exp(2j*pi*n*(alpha+h/q)) for n in range(1,T))
                    L2=sum(liouville(n)*exp(2j*pi*n*alpha) for n in range(1,T))
                    coeff += L1*L2*exp(-2j*pi*T*alpha)
                coeff/=M
                detected += exp(-2j*pi*h*a/q)*coeff/q
            assert abs(detected-direct)<1e-8, (T,q,a,direct,detected)
            checks+=1
print('PASS restricted reflection Fourier identity cases=', checks)

# 4) deterministic target-gcd descendants: c2=c/(de) lies among divisor descendants.
# Enumerate squarefree pairwise-coprime d,e dividing c for examples.
for c in [30,42,70,105,210,2310]:
    desc=set()
    divs=[d for d in range(1,c+1) if c%d==0]
    for d in divs:
        for e in divs:
            if gcd(d,e)==1 and c%(d*e)==0:
                desc.add(c//(d*e))
    assert all(c%x==0 for x in desc)
print('PASS target-gcd descendants are divisor descendants')
