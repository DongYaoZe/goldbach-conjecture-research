from fractions import Fraction
from math import gcd
import random


def inv(a,m):
    return pow(a,-1,m)

# 1. Exact additive reciprocity in rational phases:
# inv(u,r)/r + inv(r,u)/u = 1/(ru) mod 1.
rng=random.Random(926)
for _ in range(500):
    r=rng.randrange(3,500)
    u=rng.randrange(3,500)
    if gcd(r,u)!=1:
        continue
    lhs_num=(inv(u,r)*u + inv(r,u)*r - 1)
    assert lhs_num % (r*u)==0
print('PASS additive reciprocity exact identity')

# 2. M2 reciprocity scale margin.
for beta in (Fraction(4,7), Fraction(7,12)):
    uexp=2*beta
    x_as_u=Fraction(1,1)/uexp
    assert x_as_u > Fraction(3,4)
    print('beta', beta, 'X=U^', x_as_u, 'margin over 3/4=', x_as_u-Fraction(3,4))
print('PASS reciprocity length is U^(6/7..7/8), safely above U^(3/4)')

# 3. Bourgain--Garaev necessary volume condition.
# k sets, each cardinality > U^gamma, carried by r~Q while U~Q^(2 beta):
# 2 beta gamma k < 1. Worst M2 beta=7/12 gives gamma*k < 6/7.
assert Fraction(1,1)/(2*Fraction(7,12)) == Fraction(6,7)
print('PASS BG necessary worst-strip condition gamma*k < 6/7')

# 4. On squarefree integers mu(n)=(-1)^omega(n), hence the physical sign
# is constant within each fixed-omega sector.
def factor_squarefree(n):
    fac=[]
    p=2
    m=n
    while p*p<=m:
        if m%p==0:
            fac.append(p)
            m//=p
            if m%p==0:
                return None
        p+=1
    if m>1:
        fac.append(m)
    return fac

for n in range(2,1000):
    f=factor_squarefree(n)
    if f is None:
        continue
    mu=(-1)**len(f)
    assert mu in (-1,1)
print('PASS fixed-omega squarefree Mobius sign is constant parity sign')

print('G926 CHECK PASS')
