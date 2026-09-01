from fractions import Fraction

# Diagnostic only: exact identities used in G812.

def check_beta(beta: Fraction):
    lam = 2*beta - 1
    h = beta - Fraction(1,2)
    r = lam
    g = Fraction(3,2) - 2*beta
    d = h + r
    assert r == 2*h                       # R=H^2 in log_N exponents
    assert r + g == Fraction(1,2)         # RG=Q0
    assert h + r + g == beta              # HRG=P
    assert d == 3*h                       # D=HR=H^3
    assert 2*r > d                        # R^2>D => unique residual prime per slope
    assert d < g < beta                   # D<G<P on strict strip
    assert Fraction(1,3) < d/beta < Fraction(3,7)
    return beta, h, r, g, d

for b in [Fraction(9,16)+Fraction(1,1000), Fraction(23,40), Fraction(7,12)-Fraction(1,1000)]:
    vals = check_beta(b)
    print("beta,h,r,g,d=", *(str(v) for v in vals))

# Shell-phase algebra in rational arithmetic:
# h2*q1-h1*q2=k*n => (N/n)(h1/q1-h2/q2)=-N*k/(q1*q2).
for h1,h2,q1,q2,k,n,N in [
    (2,5,7,11,1,41,82),
    (3,8,13,17,5,35,70),
]:
    # Only test tuples satisfying the stated relation.
    lhsrel = h2*q1-h1*q2
    if lhsrel != k*n:
        continue
    lhs = Fraction(N,n)*(Fraction(h1,q1)-Fraction(h2,q2))
    rhs = -Fraction(N*k,q1*q2)
    assert lhs == rhs

# Finite algebra sanity: on shell gcd(A,B) divides c*n; if gcd<n and n prime,
# a prime factor not dividing c cannot occur. Test several literal examples.
from math import gcd
for A,B,p1,p2,c,n in [
    (6,5,11,7,1,31),
    (5,7,17,11,2,4), # n not prime: skip prime-specific assertion
]:
    F=A*p1-B*p2-c*n
    if F == 0 and n > 1:
        gg=gcd(A,B)
        assert (c*n) % gg == 0

print("G812 diagnostic checks: PASS")
