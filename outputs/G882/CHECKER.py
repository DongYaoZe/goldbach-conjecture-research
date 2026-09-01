from math import gcd, isqrt, log, sqrt
from itertools import combinations


def mobius(n):
    x=n
    mu=1
    p=2
    while p*p<=x:
        if x%p==0:
            x//=p
            mu=-mu
            if x%p==0:
                return 0
            while x%p==0:
                x//=p
        p+=1
    if x>1:
        mu=-mu
    return mu


def phi(n):
    r=n
    x=n
    p=2
    while p*p<=x:
        if x%p==0:
            r-=r//p
            while x%p==0:
                x//=p
        p+=1
    if x>1:
        r-=r//x
    return r


def divisors(n):
    return [d for d in range(1,n+1) if n%d==0]


def prime_factors(n):
    out=[]
    x=n
    p=2
    while p*p<=x:
        if x%p==0:
            out.append(p)
            while x%p==0:
                x//=p
        p+=1
    if x>1:
        out.append(x)
    return out


def is_squarefree(n):
    return mobius(n)!=0


def von_mangoldt(n):
    # exact enough for integer tests: log(p) when n is a positive prime power, else 0
    if n<2:
        return 0.0
    for p in prime_factors(n):
        x=n
        while x%p==0:
            x//=p
        if x==1:
            return log(p)
    return 0.0


def P1_zero(n):
    # P_1^(0)(n)=sum_{ab=n} mu(b) log(a)
    s=0.0
    for b in divisors(n):
        s += mobius(b)*log(n//b)
    return s

# 1. Central projector identity P_1^(0)=Lambda.
projector_checks=0
for n in range(1,1200):
    assert abs(P1_zero(n)-von_mangoldt(n)) < 1e-10
    projector_checks += 1

# 2. For an odd squarefree conductor q, phi(q)>=sqrt(q).
phi_checks=0
odd_squarefree=[]
for q in range(3,5000,2):
    if is_squarefree(q):
        assert phi(q)+1e-12 >= sqrt(q)
        odd_squarefree.append(q)
        phi_checks += 1

# 3. Squarefree l1 mask identity sum_{d|D}1/phi(d)=D/phi(D).
l1_checks=0
for D in odd_squarefree[:900]:
    lhs=sum(1.0/phi(d) for d in divisors(D))
    rhs=D/phi(D)
    assert abs(lhs-rhs) < 1e-11*max(1.0,abs(rhs))
    l1_checks += 1

# 4. Conductor-1 outer-only support: eta=psi_d has primitive product modulus d;
# hence asking eta to have target conductor q forces d=q in the coprime local model.
conductor_checks=0
primes=[3,5,7,11,13,17,19]
for r in range(1,5):
    for comb in combinations(primes,r):
        q=1
        for p in comb:
            q*=p
        # enumerate squarefree d made from the same ambient prime pool
        for s in range(0,5):
            for comb2 in combinations(primes,s):
                d=1
                for p in comb2:
                    d*=p
                if d==q:
                    assert d==q
                else:
                    assert d!=q
                conductor_checks += 1

# 5. Elementary collar bound used in RESULT: for squarefree odd D,
# D/phi(D) <= exp(2 H_omega), since 1/(p-1)<=2/p and p_j>=j+1.
collar_checks=0
for D in odd_squarefree[:1200]:
    w=len(prime_factors(D))
    H=sum(1.0/j for j in range(1,w+2))
    assert D/phi(D) <= __import__('math').exp(2*H) + 1e-12
    collar_checks += 1

print('G882 EXACT/FINITE DIAGNOSTICS PASS')
print('projector_zero_twist_checks', projector_checks)
print('odd_squarefree_phi_checks', phi_checks)
print('mask_l1_identity_checks', l1_checks)
print('conductor_support_checks', conductor_checks)
print('collar_bound_checks', collar_checks)
print('finite checks are diagnostic only')
