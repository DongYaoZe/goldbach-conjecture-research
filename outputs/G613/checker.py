from math import gcd
from itertools import product


def factorint(n):
    n=abs(int(n)); out={}; p=2
    while p*p<=n:
        while n%p==0:
            out[p]=out.get(p,0)+1; n//=p
        p=3 if p==2 else p+2
    if n>1: out[n]=out.get(n,0)+1
    return out


def jacobi(a,n):
    assert n>0 and n%2==1
    a%=n; ans=1
    while a:
        while a%2==0:
            a//=2
            if n%8 in (3,5): ans=-ans
        a,n=n,a
        if a%4==3 and n%4==3: ans=-ans
        a%=n
    return ans if n==1 else 0


def kronecker_positive_den(D,n):
    if n==0: return 1 if abs(D)==1 else 0
    if n<0: raise ValueError('positive denominator only')
    if n==1: return 1
    e=0; m=n
    while m%2==0:
        e+=1; m//=2
    if e:
        if D%2==0: return 0
        d8=D%8
        k2=1 if d8 in (1,7) else -1
    else:
        k2=1
    return (k2**e)*jacobi(D,m)

# Finite diagnostic for the G613 aligned outer-u Euler-factor lemma.
# This is diagnostic only, not evidence for Goldbach.

def mobius_squarefree(n):
    f=factorint(n)
    if any(e>1 for e in f.values()): return 0
    return -1 if len(f)%2 else 1

def sqfree(n):
    return all(e==1 for e in factorint(n).values())

def chi(D,n):
    if n<0:
        return (1 if D>0 else -1)*chi(D,-n)
    if n==0:
        return 0
    return kronecker_positive_den(D,n)

def weight(D,B,C,u,tau=0.0):
    mu=mobius_squarefree(u)
    if mu==0: return None
    g=gcd(B*u,C)
    if not sqfree(g): return None
    if (C//g)%abs(D)!=0: return None
    a=B*u//g
    c=C//g
    assert gcd(a,c)==1
    assert gcd(a,abs(D))==1
    return mu*mobius_squarefree(g)*chi(D,-a)*(g**(-1j*tau))

def local_options(D,B,C,p,tau=0.0):
    out=[]
    # Compare u with same other-prime support and epsilon_p=0,1.
    for eps in (0,1):
        u=p if eps else 1
        w=weight(D,B,C,u,tau)
        if w is not None:
            out.append((eps,w))
    return out

def finite_euler_check(D,B,C,primes,tau=0.37,s=1.23):
    # Brute force over squarefree u formed from primes, compare product of local factors.
    brute=0j
    count=0
    for bits in product((0,1), repeat=len(primes)):
        u=1
        for p,e in zip(primes,bits):
            if e: u*=p
        w=weight(D,B,C,u,tau)
        if w is not None:
            brute += w*(u**(-s))
            count += 1
    # Since fixed B,C can give a nontrivial baseline, construct product by ratios
    # only when the zero-choice tuple is allowed; otherwise use direct local tensor.
    # Exact tensor factorization is checked by multiplying raw local coefficient maps
    # normalized against the all-zero baseline prime by prime via recomputation.
    # We instead verify h-v factorization separately, which is independent of baseline.
    return brute,count

def hv_factor_check(D,B,C,limit=300,tau=0.51):
    tested=0
    for u in range(1,limit+1):
        w=weight(D,B,C,u,tau)
        if w is None: continue
        if mobius_squarefree(u)==0: continue
        h=1
        for p in factorint(u):
            if C%p==0: h*=p
        v=u//h
        assert gcd(v,C)==1
        gh=gcd(B*h,C)
        assert gh==gcd(B*u,C)
        A=mobius_squarefree(h)*mobius_squarefree(gh)*chi(D,-B*h//gh)*(gh**(-1j*tau))
        rhs=A*mobius_squarefree(v)*chi(D,v)
        if abs(w-rhs)>1e-10:
            raise AssertionError((D,B,C,u,w,rhs,h,v,gh))
        tested += 1
    return tested

def padic_classification_check(D,B,C,limit=300):
    q=abs(D)
    qfac=factorint(q)
    tested=0
    for u in range(1,limit+1):
        if mobius_squarefree(u)==0: continue
        g=gcd(B*u,C)
        aligned=(sqfree(g) and (C//g)%q==0)
        local=True
        for p,e in qfac.items():
            b=factorint(B).get(p,0)+factorint(u).get(p,0)
            v=factorint(C).get(p,0)
            if not (b<=1 and b<=v-e):
                local=False
                break
        if aligned!=local:
            raise AssertionError((D,B,C,u,g,aligned,local))
        tested+=1
    return tested

def nonvanishing_local_check(D,B,C,beta=0.991,tau=0.83):
    # For primes dividing C, construct exact allowed epsilon local coefficients
    # relative to all other primes absent and confirm any two-term local polynomial
    # cannot vanish numerically at beta (triangle inequality says this exactly).
    vals=[]
    for p in factorint(C):
        opts=local_options(D,B,C,p,tau)
        if not opts:
            # This does not necessarily mean global support empty because other primes
            # can alter gcd only at their own primes; hence at p it truly is empty.
            vals.append((p,'empty',None))
            continue
        z=sum(w*(p**(-eps*beta)) for eps,w in opts)
        if abs(z)<1e-8:
            raise AssertionError((D,B,C,p,opts,z))
        vals.append((p,len(opts),abs(z)))
    return vals

cases=[
    (5,1,5*7*11),
    (5,1,25*7),
    (8,1,8*3*5),
    (8,1,16*3*5),
    (12,1,12*5*7),
    (12,3,36*5),
    (13,1,13*17),
    (24,1,24*5*7),
    (-3,1,3*5*7),
    (-4,1,4*3*5),
    (-8,1,8*3*7),
    (-15,1,15*7*11),
]

hv_total=0
padic_total=0
for D,B,C in cases:
    hv_total += hv_factor_check(D,B,C)
    padic_total += padic_classification_check(D,B,C)
    vals=nonvanishing_local_check(D,B,C)
    print('case',D,B,C,'local',vals)
print('HV_FACTORIZATION_CASES',hv_total)
print('PADIC_CLASSIFICATION_CASES',padic_total)
print('ALL_G613_DIAGNOSTICS_PASSED')
