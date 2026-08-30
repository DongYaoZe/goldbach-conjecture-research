from fractions import Fraction as F
from math import factorial, comb
from itertools import permutations, combinations

# --- rational beta geometry ---

def geom(beta):
    a = 3*beta - F(3,2)
    b = F(3,2) - 2*beta
    T = F(3,4) - beta
    U = T + a
    return a,b,T,U

# symmetric first-crossing identities
for beta in [F(10,19), F(8,15), F(13,24), F(11,20), F(9,16)-F(1,1000)]:
    a,b,T,U = geom(beta)
    assert U == 2*beta - F(3,4)
    assert beta-U == T
    assert beta-T == U
    assert T-a == b-U == F(9,4)-4*beta
    assert beta < F(9,16)
    assert a < T < U < b

# General threshold feasibility for both factors to lie in (a,b):
# max(a,beta-b) < T < min(b-a,beta-2a), and the two pairs coincide.
beta = F(11,20)
a,b,_,_ = geom(beta)
assert beta-b == a
assert b-a == 3-5*beta
assert beta-2*a == 3-5*beta

# Feasible iff beta<9/16.
for beta in [F(11,20), F(9,16)-F(1,10000), F(9,16), F(113,200)]:
    a,b,_,_ = geom(beta)
    feasible = a < 3-5*beta
    assert feasible == (beta < F(9,16))

# Branch split at delta=beta/2 in the continuous Route153 union.
# Lower half uses branch I3=(a,2-3beta), upper half I2=(4beta-2,b).
for beta in [F(10,19), F(8,15), F(13,24), F(11,20), F(9,16)-F(1,1000)]:
    a,b,T,U = geom(beta)
    mid = beta/2
    assert T < mid < U
    assert a < T
    assert mid < 2-3*beta
    assert 4*beta-2 < mid
    assert U < b
    m = F(9,4)-4*beta
    n = 2-F(7,2)*beta
    assert m > 0 and n > 0 and m < n
    # G381 source power margin is 1/4 times distance to the active branch endpoints.
    assert m/4 == F(9,16)-beta

# Exact wall and three-equal-prime obstruction.
beta = F(9,16)
a,b,T,U = geom(beta)
assert T == a == F(3,16)
assert U == b == F(3,8)
assert beta/3 == a
assert 2*beta/3 == b

for beta in [F(113,200), F(4,7)-F(1,10000), F(23,40)]:
    a,b,_,_ = geom(beta)
    assert beta > F(9,16)
    assert beta/3 < a
    assert 2*beta/3 > b

# Multi-stage freezing one ~N^(beta/3) factor and applying existing bilinear FS
# to the other two equal factors is already too large at and above 9/16.
# Derived representative exponents after restoring the frozen family:
def frozen_third_exponents(beta):
    # Cor. 2.6 third-branch terms, L=M=N^(beta/3), plus frozen N^(beta/3)
    e1 = F(5,8) + F(3,4)*beta
    e2 = F(1,2) + F(11,12)*beta
    # Cor. 2.5(a) summed over q plus frozen family
    e25 = F(1,2) + F(23,24)*beta
    # first Lemma-2.4/Cayley-energy leading symmetric term plus frozen family
    efirst = F(9,16) + F(5,6)*beta
    return e1,e2,e25,efirst
for beta in [F(9,16), F(113,200), F(4,7)]:
    assert min(frozen_third_exponents(beta)) > 1

# Route156 large-numerator-descent complement for the new symmetric D,E envelope:
# M*max(D,E) <= N^(beta + 2beta-3/4) = N^(3beta-3/4),
# which is saving throughout beta<7/12, hence throughout beta<9/16.
for beta in [F(10,19), F(15,28), F(11,20), F(9,16)-F(1,10000)]:
    assert 3*beta-F(3,4) < 1
assert 3*F(9,16)-F(3,4) == F(15,16)

# --- exact symmetrized first-crossing selector combinatorics ---

def prime_factors_squarefree(n):
    ps=[]
    p=2
    x=n
    while p*p<=x:
        if x%p==0:
            ps.append(p); x//=p
            assert x%p != 0
        p += 1
    if x>1: ps.append(x)
    prod=1
    for p in ps: prod*=p
    assert prod==n
    return ps

def cY(d, ps_d, Y):
    if not (d>Y):
        return 0
    return sum(1 for p in ps_d if d//p <= Y)

def grouped_weight_sum(ps, Y):
    k=len(ps)
    total=F(0)
    prod_all=1
    for p in ps: prod_all*=p
    # sum over all nonempty proper/whole selected divisors with cY>0
    for r in range(1,k+1):
        for idxs in combinations(range(k),r):
            d=1
            pds=[]
            for i in idxs:
                d*=ps[i]; pds.append(ps[i])
            c=cY(d,pds,Y)
            if c:
                s=k-r
                # c*(r-1)!s!/k! = c * Beta(r,s+1)
                w=F(c*factorial(r-1)*factorial(s), factorial(k))
                # Equivalent to the fixed-r separation later found in G395/G400:
                # c/[r * binom(r+s,r)] = c * Beta(r,s+1).
                assert w == F(c, r*comb(r+s,r))
                total += w
    return total

def permutation_weight_counts(ps, Y):
    k=len(ps)
    counts={}
    for perm in permutations(ps):
        d=1
        for p in perm:
            d*=p
            if d>Y:
                break
        counts[d]=counts.get(d,0)+1
    return counts

# Test exact grouping for several squarefree u and several thresholds Y<u.
for n in [30,42,70,105,210,330,462,2310]:
    ps=prime_factors_squarefree(n)
    if len(ps)>7: continue
    for Y in [2,3,5,7,11,13,max(2,n//10)]:
        if Y>=n: continue
        counts=permutation_weight_counts(ps,Y)
        assert sum(counts.values())==factorial(len(ps))
        assert grouped_weight_sum(ps,Y)==1
        k=len(ps)
        for d,count in counts.items():
            pds=[p for p in ps if d%p==0]
            r=len(pds); s=k-r
            c=cY(d,pds,Y)
            formula=c*factorial(r-1)*factorial(s)
            assert count==formula, (n,Y,d,count,formula,c,r,s)

print('Exact permutation/Beta selector identity: PASS')
print('General T feasibility iff beta<9/16: PASS')
print('Symmetric T=3/4-beta gives interval (T,T+a] with uniform source margin 9/16-beta: PASS')
print('beta=9/16 is exact no-margin wall; 3-equal-prime divisor obstruction beyond wall: PASS')
print('Frozen-third multi-stage use of certified FS bounds is >N at beta>=9/16: PASS')
print('Route156 large-descent complement exponent 3beta-3/4 is saving through beta<9/16: PASS')
print('Beta-integral selector equals fixed-omega(d) separation exactly: PASS')
print('ALL G401 CHECKS PASSED')
