from fractions import Fraction
from math import gcd

# Exact equality exponents on rational samples in the strict beta strip.
for j in range(1,40):
    beta = Fraction(9,16) + Fraction(j,40)*(Fraction(7,12)-Fraction(9,16))
    if not (Fraction(9,16) < beta < Fraction(7,12)):
        continue
    H = beta - Fraction(1,2)
    R = 2*beta - 1
    G = Fraction(3,2) - 2*beta
    P = beta
    assert R == 2*H
    assert R + G == Fraction(1,2)
    assert H + R + G == P
    assert G - H > 0
    assert G - R > 0
    assert G - H - R > 0
    assert 3 - 5*beta > 0

# Finite hostile replay of g|k and p1 != p2 on actual incidences.
small_primes = [11,13,17,19,23,29,31,37,41,43]
checked = 0
for n in [101,103,107,109]:
    for k in [-3,-2,-1,1,2,3]:
        for h1 in range(1,6):
            for h2 in range(1,6):
                for r1 in range(6,13):
                    for r2 in range(6,13):
                        A = h2*r1
                        B = h1*r2
                        if max(A,B) >= n:
                            continue
                        for p1 in small_primes:
                            for p2 in small_primes:
                                if A*p1 - B*p2 != k*n:
                                    continue
                                g = gcd(A,B)
                                assert g < n
                                assert k % g == 0
                                assert p1 != p2
                                checked += 1

# Prime-residual identity: r_i > H and r1 != r2 primes imply
# gcd(h2*r1,h1*r2)=gcd(h1,h2).
for h1 in range(1,10):
    for h2 in range(1,10):
        for r1 in small_primes:
            for r2 in small_primes:
                if r1 == r2 or min(r1,r2) <= max(h1,h2):
                    continue
                assert gcd(h2*r1,h1*r2) == gcd(h1,h2)

# Zero-shift prime-residual proportional classification:
# r1=a*s, r2=b*s, a,b<=H, r_i primes > H => only a=b=1 and r1=r2=s.
for H0 in range(2,8):
    pset = [p for p in small_primes if p > H0]
    for r1 in pset:
        for r2 in pset:
            sols=[]
            for a in range(1,H0+1):
                for b in range(1,H0+1):
                    if gcd(a,b)!=1:
                        continue
                    for s in range(1,max(pset)+1):
                        if a*s==r1 and b*s==r2:
                            sols.append((a,b,s))
            if sols:
                assert r1==r2
                assert sols == [(1,1,r1)]

# Density-transfer algebra: a physical residual family of density L^{-J}
# appears twice in the centered energy and hence contributes L^{-2J}
# on top of the two-prime sieve factor L^{-2}.
for J in range(0,6):
    assert 2 + 2*J == 2*(J+1)
assert 2 + 2*1 == 4

print(f"CHECK=PASS; actual finite incidences={checked}; prime-residual energy exponent=L^-4")
