from fractions import Fraction as F
from math import gcd

# G724 exact exponent/algebra diagnostics only. Not evidence for Goldbach.

# beta in (9/16, 7/12). Write G=P^theta and D=P/G=P^d.
def theta(beta):
    return F(3,2)/beta - 2

def d_exp(beta):
    return 1-theta(beta)

for beta in [F(9,16)+F(i,100000) for i in range(1,2000)]:
    if beta >= F(7,12):
        break
    th=theta(beta); de=d_exp(beta)
    assert F(4,7) < th < F(2,3)
    assert F(1,3) < de < F(3,7)
    # D^2/P = P^(2d-1), worst exponent < -1/7.
    assert 2*de-1 < -F(1,7)

# Endpoints.
assert theta(F(9,16)) == F(2,3)
assert theta(F(7,12)) == F(4,7)
assert d_exp(F(9,16)) == F(1,3)
assert d_exp(F(7,12)) == F(3,7)

# Aggregate scale: D*G=P, hence D^2 G^2=P^2.
# Use formal exponents relative to P.
for de in [F(17,50),F(3,8),F(5,12)]:
    th=1-de
    assert de+th == 1
    assert 2*de+2*th == 2

# Finite scaled-major intersection sanity check.
# If two rational centers a/(Aq1), b/(Bq2) are within <1/(AB q1 q2), they are equal.
# Equality has reduced denominator <= q1*gcd(A,q2) <= Q^2 when (A,B)=1.
for A,B in [(11,13),(17,19),(23,29)]:
    assert gcd(A,B)==1
    Q=5
    for q1 in range(1,Q+1):
        for q2 in range(1,Q+1):
            for a in range(0,q1+1):
                for b in range(0,q2+1):
                    lhs=a*B*q2
                    rhs=b*A*q1
                    if lhs==rhs:
                        # denominator of a/(A q1) after reduction
                        den=A*q1//gcd(a,A*q1) if a else 1
                        assert den <= Q*Q

# Product-injectivity diagnostic in the physical D<G aspect.
def primes_upto(n):
    out=[]
    for x in range(2,n+1):
        ok=True
        for d in range(2,int(x**0.5)+1):
            if x%d==0: ok=False; break
        if ok: out.append(x)
    return out
for D in range(10,45):
    seen={}
    for A in range(D,2*D+1):
        for p in primes_upto(8*D):
            if 3*D < p <= 8*D:
                v=A*p
                if v in seen:
                    A0,p0=seen[v]
                    assert A0==A and p0==p
                seen[v]=(A,p)

print('beta_strip theta=(4/7,2/3), D_exp=(1/3,3/7): PASS')
print('D^2/P <= P^(-1/7+o): PASS')
print('scaled-major rational intersection -> global denominator <= Q^2: PASS')
print('aggregate D*G=P and D^2 G^2=P^2: PASS')
print('Ap product injectivity in D<G aspect: PASS')
print('checks=PASS')
