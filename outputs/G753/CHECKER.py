from fractions import Fraction
from math import gcd, prod


def factor(n):
    out=[]
    p=2
    x=n
    while p*p<=x:
        if x%p==0:
            e=0
            while x%p==0:
                x//=p; e+=1
            out.append((p,e))
        p+=1
    if x>1: out.append((x,1))
    return out


def mu(n):
    fs=factor(n)
    if any(e>1 for _,e in fs): return 0
    return -1 if len(fs)%2 else 1


def phi(n):
    r=n
    for p,_ in factor(n): r=r//p*(p-1)
    return r


def omega(n):
    return len(factor(n))


def divisors(n):
    ds=[1]
    for p,e in factor(n):
        ds=[d*p**k for d in ds for k in range(e+1)]
    return sorted(ds)

# 1. F(G) and clean prime/composite incidence coefficients.
for G in range(1,150):
    if mu(G)==0: continue
    F=sum(Fraction(mu(v)*v,phi(v)) for v in divisors(G))
    assert F==Fraction(mu(G),phi(G)), (G,F)
    for d in range(1,150):
        if mu(d)==0 or gcd(G,d)!=1: continue
        S=sum(Fraction(mu(v)*v,phi(v)) for v in divisors(G) if omega(v*d)>=2)
        if omega(d)>=2:
            target=F
        elif omega(d)==1:
            target=F-1
        else:
            target=F-1+sum(Fraction(p,p-1) for p,_ in factor(G))
        assert S==target,(G,d,S,target)
print('PASS F(G)=mu(G)/phi(G) and clean S_G(d) incidence coefficients')

# 1b. Descendant-fibre generalization: if B is a fixed squarefree primitive-conductor
# cofactor (e.g. the G571 a*t*c fibre), the boundary is determined by B*d, not d alone.
for B in range(1,60):
    if mu(B)==0: continue
    for G in range(1,80):
        if mu(G)==0 or gcd(B,G)!=1: continue
        F=Fraction(mu(G),phi(G))
        for d in range(1,80):
            if mu(d)==0 or gcd(B*G,d)!=1: continue
            S=sum(Fraction(mu(v)*v,phi(v)) for v in divisors(G) if omega(B*v*d)>=2)
            if omega(B*d)>=2:
                target=F
            elif omega(B*d)==1:
                target=F-1
            else:
                target=F-1+sum(Fraction(p,p-1) for p,_ in factor(G))
            assert S==target,(B,G,d,S,target)
print('PASS descendant boundary shift: S_{G,B}(d) classified by omega(B*d)')

# 2. Clean unweighted d-shell hard zero mode.
prime_sets=[[2,3],[2,3,5],[3,5,7,11],[2,5,11,17,23]]
for G in [1,2,3,5,6,10,15,30,42,70]:
    if mu(G)==0: continue
    F=Fraction(mu(G),phi(G))
    for ps in prime_sets:
        if any(G%p==0 for p in ps): continue
        M=prod(ps); k=len(ps)
        Z=Fraction(0)
        for d in divisors(M):
            if d==1: continue
            S=F if omega(d)>=2 else F-1
            Z += mu(d)*S
        assert Z==k-F,(G,ps,Z,k-F)
print('PASS clean d-shell Z_G(M)=omega(M)-F(G)')

# 3. At fixed physical R0=wd, the apparent mu(w),mu(d) signs are not independent.
for R0 in range(1,250):
    if mu(R0)==0: continue
    for w in divisors(R0):
        d=R0//w
        assert gcd(w,d)==1
        assert mu(w)*mu(d)==mu(R0)
print('PASS fixed-R0 sign recombination mu(w)mu(d)=mu(R0)')

# 4. Scope diagnostic: Z_G is NOT the literal fixed-(q,j) full w-summed hard state.
G=1; R0=30; M=30
F=Fraction(1)
fixed_q=Fraction(0)
for w in divisors(R0):
    d=R0//w
    if d==1: continue
    S=F if omega(d)>=2 else F-1
    fixed_q += Fraction(mu(R0),G)*Fraction(S,w*phi(w))*(1 if M%d==0 else 0)
Z=sum(Fraction(mu(d))*(F if omega(d)>=2 else F-1) for d in divisors(M) if d>1)
assert Z==Fraction(2)
assert fixed_q==Fraction(-103,60), fixed_q
assert fixed_q!=Z
print('PASS scope guardrail: fixed-(q,j) full w-sum != clean d-shell zero mode', fixed_q, Z)

# 5. Exact local convolution mu/phi=(mu/n)*g.
def gcoef(n):
    z=Fraction(1)
    for p,e in factor(n):
        z *= Fraction(-1,p**e*(p-1))
    return z

for n in range(1,500):
    conv=Fraction(0)
    for d in divisors(n):
        m=n//d
        conv += gcoef(d)*Fraction(mu(m),m)
    target=Fraction(mu(n),phi(n)) if mu(n)!=0 else Fraction(0)
    assert conv==target,(n,conv,target)
print('PASS exact convolution mu/phi=(mu/n)*g through n<500')
print('G753 EXACT DIAGNOSTICS PASS')
