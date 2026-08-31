from __future__ import annotations

from math import gcd
from fractions import Fraction


def inv(a: int, q: int) -> int:
    return pow(a, -1, q)


def lcm(a: int, b: int) -> int:
    return a // gcd(a, b) * b


def v_p(n: int, p: int) -> int:
    e = 0
    while n % p == 0 and n:
        n //= p
        e += 1
    return e

# 1. Exact finite-phase lcm reciprocity identity at the modular level:
# e_{n1}(-A Cbar)e_{n2}(A Cbar)=e_L(A(a-b) Cbar).
crt_checks = 0
for n1 in range(2, 45):
    for n2 in range(2, 45):
        g = gcd(n1, n2)
        a, b = n1 // g, n2 // g
        if gcd(a, b) != 1:
            raise AssertionError((n1, n2, g, a, b))
        L = lcm(n1, n2)
        assert L == g * a * b
        for C in range(2, 35):
            if gcd(C, n1 * n2) != 1:
                continue
            for A in (1, 2, 5, 11):
                lhs_num = ((-A * inv(C, n1)) * (L // n1)
                           + (A * inv(C, n2)) * (L // n2)) % L
                rhs_num = (A * (a - b) * inv(C, L)) % L
                assert lhs_num == rhs_num, (n1, n2, C, A, lhs_num, rhs_num)
                crt_checks += 1

# 2. Valuation-level numerator-gcd inequality
# (A(a-b),gab) <= (A,ab) (A(a-b),g) when (a,b)=1.
gcd_checks = 0
for A in range(1, 80):
    for g in range(1, 35):
        for a in range(1, 30):
            for b in range(1, 30):
                if a == b or gcd(a, b) != 1:
                    continue
                D = gcd(A * (a - b), g * a * b)
                rhs = gcd(A, a * b) * gcd(A * (a - b), g)
                assert D <= rhs, (A, g, a, b, D, rhs)
                assert gcd(a - b, a * b) == 1
                gcd_checks += 1

# 3. Off-diagonal congruence count has no +X floor loss.
# For an interval I of X consecutive integers, q|a-b, a!=b gives O(X^2/q),
# and vanishes once q exceeds the diameter.
congruence_checks = 0
for X in range(2, 35):
    I = list(range(X, 2 * X))
    for q in range(1, 3 * X + 3):
        count = sum(1 for a in I for b in I if a != b and (a - b) % q == 0)
        if q > X - 1:
            assert count == 0, (X, q, count)
        # Uniform explicit constant adequate for the asymptotic O(X^2/q).
        assert count <= 2 * X * X / q + 2, (X, q, count)
        congruence_checks += 1

# 4. Exponent ledger: G=P^(1/6+eps) gives 11/4 - 3eps/2.
for num in range(1, 13):
    eps = Fraction(num, 200)
    theta = Fraction(1, 6) + eps
    exponent = Fraction(3, 1) - Fraction(3, 2) * theta
    target = Fraction(11, 4) - Fraction(3, 2) * eps
    assert exponent == target
    assert exponent < Fraction(11, 4)

# 5. Lcm conductor scale symbolic identity n1*n2/g.
scale_checks = 0
for n1 in range(20, 80):
    for n2 in range(20, 80):
        g = gcd(n1, n2)
        assert lcm(n1, n2) == n1 * n2 // g
        scale_checks += 1

print('lcm reciprocity checks:', crt_checks)
print('numerator gcd inequality checks:', gcd_checks)
print('off-diagonal congruence checks:', congruence_checks)
print('lcm scale checks:', scale_checks)
print('threshold identity: 3-(3/2)(1/6+eps)=11/4-(3/2)eps')
print('all checks: OK')
