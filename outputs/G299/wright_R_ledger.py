from fractions import Fraction as F

# Each exponent is encoded as coefficients of
# 1, alpha, gamma, delta, rho.
base = {
    "E1": [F(1,4), F(7,8), F(3,4), F(-15,8), F(0)],
    "E2": [F(1,4), F(9,8), F(1,2), F(-15,8), F(0)],
    "E3": [F(1,4), F(4,5), F(17,20), F(-19,10), F(0)],
    "E4": [F(1,4), F(1,1), F(11,20), F(-9,5), F(0)],
    "E5": [F(1,4), F(11,8), F(1,4), F(-15,8), F(0)],
}

# If s | d is inserted as Wright's fixed denominator R_th=s while
# keeping the denominator quotient m unchanged, theta changes K -> Ks.
# These are the added rho exponents after ALL R-dependent factors,
# including Wright's R^(1/4), the conductor factor, and the bracket.
gcd_insert = {
    "E1": F(1,2),
    "E2": F(5,8),
    "E3": F(7,20),
    "E4": F(1,2),
    "E5": F(1,2),
}

# If instead m=s*r is a genuinely fixed divisor cell, R_th=s and the
# denominator quotient length shortens by s. The coefficient L2 norm also
# gains s^(-1/2). These are the resulting rho coefficients relative to the
# unrestricted Route124 block.
quotient_factor = {
    "E1": F(-3,8),
    "E2": F(-1,2),
    "E3": F(-1,2),
    "E4": F(-13,20),
    "E5": F(-7,8),
}

# To cover a positive proportion of denominators using fixed s in [P,2P],
# at least ~P distinct s values are needed, because each s divides at most
# M/P numbers m in a length-M interval. Separate Wright applications then
# add +rho to every exponent under an L1 family sum.
family_restored = {k: F(1,1) + v for k, v in quotient_factor.items()}

print("BASE E_i = const + a*alpha + g*gamma + d*delta")
for k,v in base.items():
    print(k, v)

print("\nAdded rho if s|d is inserted into Wright denominator (theta K -> Ks):")
for k,v in gcd_insert.items():
    print(k, v)
assert all(v > 0 for v in gcd_insert.values())

print("\nAdded rho for one fixed quotient-divisor cell m=s*r:")
for k,v in quotient_factor.items():
    print(k, v)
assert all(v < 0 for v in quotient_factor.values())

print("\nAdded rho after the >=P family count needed for positive-density coverage:")
for k,v in family_restored.items():
    print(k, v)
assert all(v > 0 for v in family_restored.values())

# At delta=rho=0, E5<1 is 11 alpha + 2 gamma < 6.
# This is the Route124 boundary and remains present because d=1 forces s=1.
print("\nRoute124 d=1, rho=0 binding E5 inequality: 11*alpha + 2*gamma < 6")

# If s=d, set rho=delta. Check that every d coefficient remains negative
# (larger d layers are easier than d=1) but is less negative than at R=1,
# i.e. the partially-fixed choice worsens the same d-layer termwise.
print("\nIf s=d, net delta coefficients:")
for k,v in base.items():
    net = v[3] + gcd_insert[k]
    print(k, net, "(R=1 delta coeff", v[3], ")")
    assert net < 0
    assert net > v[3]

# Finite exact phase audit on small squarefree-support solutions ab+y=N.
from math import gcd

def mobius_nonzero(n):
    p = 2
    while p*p <= n:
        if n % (p*p) == 0:
            return False
        p += 1
    return True

def divisors(n):
    return [d for d in range(1, n+1) if n % d == 0]

checked = 0
for X in range(20, 201, 2):
    for a in range(2, X):
        if not mobius_nonzero(a):
            continue
        for b in range(2, X//a + 1):
            y = X - a*b
            if y <= 0 or not mobius_nonzero(y):
                continue
            d = gcd(a, y)
            m, n, K = a//d, y//d, X//d
            assert gcd(m, n) == 1
            assert gcd(m, K) == 1  # K=mb+n, hence primitive target quotient.
            if m == 1:
                continue
            inv_m = pow(n, -1, m)
            for s in divisors(d):
                assert gcd(n, s*m) == 1
                inv_sm = pow(n, -1, s*m)
                for h in (1, 2, 3):
                    orig = F(-K*h*inv_m, m)
                    lift = F(-(K*s)*h*inv_sm, s*m)
                    diff = lift - orig
                    assert diff.denominator == 1
                    checked += 1

print(f"\nFinite exact phase lifts checked: {checked}")
print("All exact rational and modular checks passed.")
