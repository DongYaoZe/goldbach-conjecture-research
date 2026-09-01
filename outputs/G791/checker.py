from fractions import Fraction
from math import gcd
from itertools import combinations


def factor(n):
    out=[]
    p=2
    while p*p<=n:
        if n%p==0:
            e=0
            while n%p==0:
                n//=p; e+=1
            out.append((p,e))
        p += 1 if p==2 else 2
    if n>1: out.append((n,1))
    return out

def mu(n):
    s=1
    for p,e in factor(n):
        if e>1: return 0
        s=-s
    return s

def phi(n):
    z=n
    for p,e in factor(n): z=z//p*(p-1)
    return z

def divisors(n):
    ds=[1]
    for p,e in factor(n):
        ds=[d*p**k for d in ds for k in range(e+1)]
    return sorted(ds)

def omega(n):
    return len(factor(n))

def sqfree(n):
    return all(e==1 for _,e in factor(n))

# 1. G740 post-boundary composite coefficient is constant*(mu(d)) at fixed G,w.
for G in range(1,80):
    if not sqfree(G): continue
    FG=Fraction(mu(G),phi(G))
    for w in range(1,50):
        if not sqfree(w) or gcd(G,w)!=1: continue
        for d in range(2,80):
            if not sqfree(d) or omega(d)<2 or gcd(G*w,d)!=1: continue
            R0=w*d
            lhs=Fraction(mu(R0),G)*FG/Fraction(w*phi(w),1)
            const=Fraction(mu(G)*mu(w),G*phi(G)*w*phi(w))
            rhs=const*mu(d)
            assert lhs==rhs,(G,w,d,lhs,rhs)
print('PASS post-G740 composite hard coefficient = constant * mu(d)')

# 2. Character-conductor coefficient factorization for d=rs squarefree/coprime.
for d in range(2,300):
    if not sqfree(d): continue
    for r in divisors(d):
        s=d//r
        assert gcd(r,s)==1
        assert Fraction(mu(d),phi(d)) == Fraction(mu(r),phi(r))*Fraction(mu(s),phi(s))
print('PASS mu(d)/phi(d) primitive-conductor lift factorization')

# 3. Ramare identities and one-count log-free version on squarefree d.
for d in range(2,400):
    if not sqfree(d): continue
    ps=[p for p,e in factor(d)]
    lhs=Fraction(mu(d),1)
    rhs=-sum(Fraction(mu(d//p),len(ps)) for p in ps)
    assert lhs==rhs,(d,lhs,rhs)
print('PASS Ramare one-count Mobius identity')

# 4. Full divisor switching identity: proper/tail sums are exact complements.
for M in range(2,500):
    ds=divisors(M)
    assert sum(mu(d) for d in ds)==0
    for U in range(1,M+1):
        hi=sum(mu(d) for d in ds if d>U)
        lo=sum(mu(d) for d in ds if d<=U)
        assert hi==-lo
print('PASS exact full-tail divisor switching identity')

# 5. Self-dual shell geometry: if M~D^2 and d~D then e=M/d~D.
# Exact examples only diagnose the scale statement.
for D in range(20,80):
    M=D*D
    for d in divisors(M):
        if D/2 <= d <= 2*D:
            e=M//d
            assert D/2 <= e <= 2*D
print('PASS model self-dual D-shell complement geometry for M=D^2')

# 6. Blomer-Pascadi exponent margins on the M2 beta strip.
def bp_margins(beta):
    return (Fraction(3,32)-beta/Fraction(8,1),
            Fraction(3,16)-5*beta/Fraction(16,1),
            Fraction(7,18)-2*beta/Fraction(3,1))
for beta in (Fraction(4,7), Fraction(23,40)):
    assert min(bp_margins(beta))>0
assert min(bp_margins(Fraction(7,12)))==0
print('PASS BP Theorem 1.1 has power room for P=Q^beta on compact beta<7/12')
print('ALL G791 EXACT/EXPONENT DIAGNOSTICS PASS')
