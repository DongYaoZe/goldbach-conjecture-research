from math import gcd, pi
from fractions import Fraction


def mobius(n: int) -> int:
    x = n
    p = 2
    mu = 1
    while p * p <= x:
        if x % p == 0:
            x //= p
            mu = -mu
            if x % p == 0:
                return 0
            while x % p == 0:
                x //= p
        p += 1
    if x > 1:
        mu = -mu
    return mu


def divisors(n: int):
    return [d for d in range(1, n + 1) if n % d == 0]


# 1. Exact affine-line shell identity Ap1-Bp2=C.
checks = 0
for A in range(1, 10):
    for B in range(1, 10):
        for u in range(-5, 6):
            for v in range(-5, 6):
                C = A * u - B * v
                for t in range(-4, 5):
                    p1 = u + B * t
                    p2 = v + A * t
                    assert A * p1 - B * p2 == C
                    checks += 1
print(f"PASS affine-line shell identity: {checks} exact cases")

# 2. Exact normalized U1 shell identity.  If P=HRG and
#    h_i=e a_i, then a2*r1*p1-a1*r2*p2=c*n scales to
#    x2*s1*u-x1*s2*v=c*z.
norm_checks = 0
for H in (5, 7, 11):
    for R in (H * H,):
        for G in (13, 17):
            P = H * R * G
            for a1 in (H, 2 * H):
                for a2 in (H, 3 * H):
                    for r1 in (R, 2 * R):
                        for r2 in (R, 3 * R):
                            for p1 in (G, 2 * G):
                                # Define the normalized shell value c*z from the left.
                                lhs = Fraction(a2, H) * Fraction(r1, R) * Fraction(p1, G)
                                # Pick p2 and compare the exact scaled determinant.
                                for p2 in (G, 2 * G):
                                    lhs2 = lhs - Fraction(a1, H) * Fraction(r2, R) * Fraction(p2, G)
                                    exact = Fraction(a2 * r1 * p1 - a1 * r2 * p2, P)
                                    assert lhs2 == exact
                                    norm_checks += 1
print(f"PASS normalized shell scaling: {norm_checks} exact cases")

# 3. Primitive-material gcd projector 1_(a1,a2)=1 = sum_{d|a1,a2} mu(d).
gcd_checks = 0
for a1 in range(1, 61):
    for a2 in range(1, 61):
        projector = sum(mobius(d) for d in divisors(gcd(a1, a2)))
        assert projector == (1 if gcd(a1, a2) == 1 else 0)
        gcd_checks += 1
print(f"PASS primitive gcd Mobius projector: {gcd_checks} exact cases")

# 4. The positive restoration mass of the gcd projector is summable when
#    |c_h| is pointwise bounded: sum floor(H/d)^2 / H^2 <= sum 1/d^2.
for H in (50, 200, 1000, 5000):
    mass = sum((H // d) ** 2 for d in range(1, H + 1)) / (H * H)
    assert mass < 1.7  # comfortably above pi^2/6 ~ 1.644934
print("PASS gcd-projector normalized positive mass < 1.7 on tested ranges")

# 5. Residual equality r1=r2 is one-dimensional inside a two-residual box:
#    R diagonal states versus R^2 ambient states, hence exact fraction 1/R
#    in the toy counting envelope.  This is only a dimension diagnostic.
for R in (10, 100, 1000):
    assert Fraction(R, R * R) == Fraction(1, R)
print("PASS residual-diagonal toy dimension ratio = 1/R")

print("ALL G819 EXACT/STRUCTURAL DIAGNOSTICS PASS")
