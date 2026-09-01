from fractions import Fraction
from math import gcd
from functools import lru_cache


@lru_cache(maxsize=None)
def primes_of(n):
    ps=[]
    p=2
    while p*p<=n:
        if n%p==0:
            ps.append(p)
            while n%p==0:
                n//=p
        p += 1 if p==2 else 2
    if n>1: ps.append(n)
    return ps


def squarefree(n):
    for p in primes_of(n):
        if n%(p*p)==0:
            return False
    return True


def mu(n):
    if not squarefree(n): return 0
    return -1 if len(primes_of(n))%2 else 1


def phi(n):
    out=n
    for p in primes_of(n):
        out=out//p*(p-1)
    return out


@lru_cache(maxsize=None)
def divisors(n):
    ds=[1]
    for p in primes_of(n):
        ds += [d*p for d in ds]
    return sorted(ds)


def tau(n):
    return len(divisors(n)) if squarefree(n) else sum(1 for d in range(1,n+1) if n%d==0)


def ramanujan(n,k):
    # c_n(k)=sum_{d|(n,k)} d mu(n/d), exact integer formula.
    g=gcd(n,k)
    return sum(d*mu(n//d) for d in divisors(g) if n%d==0)


def Delta(a,M):
    z=Fraction(1,1)
    for p in primes_of(a):
        z *= Fraction(1 if M%p==0 else 0,1) - Fraction(1,p-1)
    return z


def Pi(d,M):
    return Fraction(1 if M%d==0 else 0,1) - Fraction(1,phi(d))


active_cases=0
for d in range(1,250):
    if not squarefree(d):
        continue
    for M in range(-40,61):
        lhs=Fraction(mu(d),1)*Pi(d,M)
        rhs=Fraction(0,1)
        for x in divisors(d):
            if x==1: continue
            y=d//x
            rhs += Fraction(mu(x)*mu(y),phi(y))*Delta(x,M)
        assert lhs==rhs, (d,M,lhs,rhs)
        active_cases += 1

state_cases=0
for q in range(3,180):
    if not squarefree(q):
        continue
    for j in range(1,45):
        G=gcd(q,j)
        R0=q//G
        if gcd(G,R0)!=1:
            continue
        for v in divisors(G):
            for w in divisors(R0):
                s=(G//v)*w
                d=R0//w
                r=v*d
                k=j//v
                assert s*r==q
                assert v*k==j
                assert gcd(s,r)==1
                assert gcd(d,k)==1
                assert gcd(s,k)==G//v
                assert Fraction(ramanujan(s,k),phi(s)) == Fraction(mu(w),phi(w))
                omega=Fraction(mu(r)*ramanujan(s,k), s*phi(s)*phi(v))
                omega2=Fraction(mu(R0)*mu(v)*v, G*w*phi(v)*phi(w))
                assert omega==omega2, (q,j,v,w,omega,omega2)
                lam=Fraction(mu(v)*mu(w)*v, G*w*phi(v)*phi(w))
                M=101-j*6
                rhs=Fraction(0,1)
                for x in divisors(d):
                    if x==1: continue
                    y=d//x
                    rhs += Fraction(mu(x)*mu(y),phi(y))*Delta(x,M)
                assert omega*Pi(d,M)==lam*rhs
                state_cases += 1

mean_cases=0
endpoint_cases=0
for x in [3,5,7,15,21,35,105]:
    if not squarefree(x): continue
    for N0 in range(1,30):
        if gcd(N0,x)!=1: continue
        for C in range(1,12):
            if gcd(C,x)!=1: continue
            full=sum((Delta(x,N0-C*r) for r in range(1,x+1) if gcd(r,x)==1), Fraction(0,1))
            assert full==0, (x,N0,C,full)
            l1=sum((abs(Delta(x,N0-C*r)) for r in range(1,x+1) if gcd(r,x)==1), Fraction(0,1))
            assert l1 <= 2**len(primes_of(x))
            mean_cases += 1
            for passive in [1,2,11,22,13*17]:
                if gcd(passive,x)!=1: continue
                B=Fraction(2**len(primes_of(x))*tau(passive),1)
                for X in range(0,2*x+3):
                    E=sum((Delta(x,N0-C*r) for r in range(1,X+1) if gcd(r,x*passive)==1), Fraction(0,1))
                    assert abs(E)<=B, (x,N0,C,passive,X,E,B)
                    endpoint_cases += 1

# Exact descendant/lift bookkeeping on pairwise-squarefree sample states.
desc_cases=0
pr=[2,3,5,7,11,13,17,19]
for A,t,c,v,g,w,x,y in [
    (2,3,5,7,11,13,17,19),
    (1,2,3,5,7,11,13,17),
    (2,1,3,5,7,11,13,17),
    (2,3,1,5,7,11,13,17),
]:
    vals=[z for z in [A,t,c,v,g,w,x,y] if z>1]
    assert len(set(vals))==len(vals)
    D=x*y
    s=g*w
    Gamma=A*v*g
    q=Gamma*t*c*w*D
    for ell in range(1,80):
        if gcd(ell,w*D)!=1:
            continue
        j=Gamma*ell
        k=g*ell
        assert gcd(q//(t*c),j)==Gamma
        assert gcd(s,k)==g
        assert Fraction(ramanujan(s,k),phi(s))==Fraction(mu(w),phi(w))
        assert q//(Gamma*x)==t*c*w*y
        # Choose N=A*N0 with N0 unit mod D; compare full and residual incidence.
        N0=23
        if gcd(N0,D)!=1 or gcd(v*g*6,D)!=1:
            continue
        N=A*N0
        M=N-j*6
        assert (M%(A*D)==0)==((N0-v*g*ell*6)%D==0)
        desc_cases += 1

print('G789 EXACT DIAGNOSTICS PASS')
print('active_subset_cases', active_cases)
print('mask_state_cases', state_cases)
print('reduced_mean_zero_cases', mean_cases)
print('endpoint_passive_mask_cases', endpoint_cases)
print('descendant_bookkeeping_cases', desc_cases)
print('finite checks are diagnostic only')
