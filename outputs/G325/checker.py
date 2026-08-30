from fractions import Fraction
from math import gcd

def mobius(n):
    x=n; p=2; cnt=0
    while p*p<=x:
        if x%p==0:
            e=0
            while x%p==0:
                x//=p; e+=1
            if e>=2: return 0
            cnt+=1
        p+=1
    if x>1: cnt+=1
    return -1 if cnt%2 else 1

def kappa(n):
    return sum(mobius(d)*mobius(n//d) for d in range(1,n+1) if n%d==0)

def prime_divisors(n):
    out=set(); p=2
    while p*p<=n:
        while n%p==0:
            out.add(p); n//=p
        p+=1
    if n>1: out.add(n)
    return out

def hq(e,q):
    P=prime_divisors(q)
    if e==1: return 1
    for p in prime_divisors(e):
        if p not in P: return 0
    return 1

# (1) semigroup convolution identity
for q in range(1,31):
    for n in range(1,101):
        lhs=mobius(n) if gcd(n,q)==1 else 0
        rhs=sum(mobius(n//e)*hq(e,q) for e in range(1,n+1) if n%e==0)
        assert lhs==rhs,(q,n,lhs,rhs)

# (2) exact coprime inclusion-exclusion identity with arbitrary toy weights
for g in range(1,8):
    Amax=18; Mmax=17
    F={a:(3*a+1)%11-5 for a in range(1,Amax+1)}
    G={m:(5*m+2)%13-6 for m in range(1,Mmax+1)}
    left=Fraction(0)
    for a0 in range(1,Amax+1):
        for m0 in range(1,Mmax+1):
            if gcd(a0,m0)==1:
                left += Fraction(mobius(g*a0)*kappa(g*m0)*F[a0]*G[m0],a0*m0)
    right=Fraction(0)
    for d in range(1,min(Amax,Mmax)+1):
        md=mobius(d)
        if not md: continue
        for r in range(1,Amax//d+1):
            a0=d*r
            for s in range(1,Mmax//d+1):
                m0=d*s
                right += Fraction(md*mobius(g*d*r)*kappa(g*d*s)*F[a0]*G[m0],d*d*r*s)
    assert left==right,(g,left,right)

# (3) exponent ledger
eta_outer=Fraction(1,8)
eta_inner=Fraction(1,16)
semigroup_tail=1-Fraction(1,2)*eta_inner  # N * N^{-1/32}
assert semigroup_tail==Fraction(31,32)
alpha_min=Fraction(1,2)
q0_exp=alpha_min-eta_outer # 3/8
large_q=1-Fraction(1,2)*q0_exp
assert q0_exp==Fraction(3,8)
assert large_q==Fraction(13,16)
assert large_q < semigroup_tail < 1
print('G325 checker: PASS')
print('semigroup tail exponent =',semigroup_tail)
print('large-q exponent =',large_q)
