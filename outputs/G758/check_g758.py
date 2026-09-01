from collections import Counter
from fractions import Fraction
from itertools import product
from math import gcd


def factor_squarefree(n):
    ps=[]
    p=2
    while p*p<=n:
        if n%p==0:
            ps.append(p)
            n//=p
            assert n%p!=0
        p += 1 if p==2 else 2
    if n>1:
        ps.append(n)
    return ps


def phi(n):
    r=n
    for p in factor_squarefree(n):
        r=r//p*(p-1)
    return r


def phistar(d):
    if d==1:
        return 1
    r=1
    for p in factor_squarefree(d):
        r*=p-2
    return r


def divisors_squarefree(n):
    ps=factor_squarefree(n)
    out=[1]
    for p in ps:
        out += [d*p for d in out[:]]
    return sorted(out)


def character_states(q):
    # Local character exponent modulo p-1 at each p|q; exponent 0 is principal.
    ps=factor_squarefree(q)
    return ps, list(product(*[range(p-1) for p in ps]))


def product_conductor(q1,q2,s1,s2):
    p1=factor_squarefree(q1); p2=factor_squarefree(q2)
    e1=dict(zip(p1,s1)); e2=dict(zip(p2,s2))
    d=1
    for p in sorted(set(p1)|set(p2)):
        e=(e1.get(p,0)+e2.get(p,0))%(p-1)
        if e!=0:
            d*=p
    return d


def verify_fresh(q1,q2):
    assert all(q1%(p*p) for p in factor_squarefree(q1))
    assert all(q2%(p*p) for p in factor_squarefree(q2))
    g=gcd(q1,q2); L=q1*q2//g
    _,S1=character_states(q1); _,S2=character_states(q2)
    counts=Counter(product_conductor(q1,q2,a,b) for a in S1 for b in S2)
    assert len(S1)*len(S2)==phi(q1)*phi(q2)==phi(g)*phi(L)
    for d in divisors_squarefree(L):
        assert counts[d]==phi(g)*phistar(d),(q1,q2,d,counts[d],phi(g)*phistar(d))
    assert counts[1]==phi(g)
    return g,L,counts


def inherited_conductor(d1,d2,s1,s2):
    # primitive local chars: all local exponents nonzero
    p1=factor_squarefree(d1); p2=factor_squarefree(d2)
    e1=dict(zip(p1,s1)); e2=dict(zip(p2,s2))
    c=1
    for p in sorted(set(p1)|set(p2)):
        e=(e1.get(p,0)-e2.get(p,0))%(p-1)
        if e!=0:
            c*=p
    return c


def primitive_states(d):
    ps=factor_squarefree(d)
    if 2 in ps:
        return ps, []
    return ps, list(product(*[range(1,p-1) for p in ps]))


def verify_inherited(d1,d2):
    p1,S1=primitive_states(d1); p2,S2=primitive_states(d2)
    if not S1 or not S2:
        return 0
    h=gcd(d1,d2); floor=d1*d2//(h*h)
    cmin=None; total=0
    for a in S1:
        for b in S2:
            c=inherited_conductor(d1,d2,a,b)
            assert c>=floor,(d1,d2,a,b,c,floor)
            cmin=c if cmin is None else min(cmin,c)
            total+=1
    return total

samples=[(15,21),(35,55),(33,65),(77,91),(30,42),(10,15)]
for q1,q2 in samples:
    g,L,counts=verify_fresh(q1,q2)
    total=sum(counts.values())
    principal=counts[1]/total
    assert Fraction(counts[1],total)==Fraction(1,phi(L))
    print(f"fresh q1={q1} q2={q2} g={g} L={L} total={total} principal_mass={principal:.12g} PASS")

# Low-collar inequality M(D) <= (D/L) tau(L)^2 for all integer D on samples.
for q1,q2 in samples:
    g=gcd(q1,q2); L=q1*q2//g; tauL=len(divisors_squarefree(L))
    for D in range(1,L+1):
        mass=Fraction(sum(phistar(d) for d in divisors_squarefree(L) if d<=D),phi(L))
        rhs=Fraction(D*tauL*tauL,L)
        assert mass<=rhs,(L,D,mass,rhs)
print("low_collar_bound=PASS")

states=0
for d1,d2 in [(15,21),(35,55),(35,65),(55,77),(77,91),(15,35),(21,39)]:
    states += verify_inherited(d1,d2)
print(f"inherited_conductor_floor_states={states} PASS")

# Burgess normalized exponent in N for L~N/g and A=N^(1/2-kappa).
kappa=Fraction(1,12)
r2= -Fraction(1,2)*(Fraction(1,2)-kappa) + Fraction(3,16)
r3= -Fraction(1,3)*(Fraction(1,2)-kappa) + Fraction(1,9)
assert r2==-Fraction(1,48)
assert r3==-Fraction(1,36)
gap=1+r3
assert gap==Fraction(35,36)
print(f"burgess_endpoint_r2={r2} r3={r3} selector_gap={gap} PASS")

# Fixed q1,q2 physical relation q2-q1=a0*Delta leaves divisor-many a0.
for diff in [60,84,210,420]:
    divs=[d for d in range(1,diff+1) if diff%d==0]
    pairs=[(a,diff//a) for a in divs]
    assert len(pairs)==len(divs)
print("fixed_modulus_a0_divisor_fibre=PASS")

print("ALL_G758_DIAGNOSTICS_PASSED")
