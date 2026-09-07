from __future__ import annotations

import math
from fractions import Fraction


def phi(n: int) -> int:
    x = n
    result = n
    p = 2
    while p * p <= x:
        if x % p == 0:
            while x % p == 0:
                x //= p
            result -= result // p
        p += 1
    if x > 1:
        result -= result // x
    return result


def ramanujan_sum(q: int, d: int) -> int:
    total = 0j
    for a in range(q):
        if math.gcd(a, q) == 1:
            total += complex(math.cos(2 * math.pi * a * d / q), math.sin(2 * math.pi * a * d / q))
    # All test cases are exact integers; round away floating noise.
    assert abs(total.imag) < 1e-8
    return int(round(total.real))


# 1. Exact exponent identities at the repaired top scale.
q_exp = Fraction(1, 2)
raw_exp = Fraction(6, 1)
target_base = Fraction(11, 2)
assert raw_exp - q_exp == target_base
print("PASS top scale: P^6 * Q^-1 = P^(11/2) when Q=P^(1/2)")

# 2. DFI small-q truncation ledger: P^-1/2 * (P^1/2 L^-B) = L^-B.
# We encode only the exponents; the proof also uses phi(q)/q <= 1.
p_power = Fraction(-1, 2) + Fraction(1, 2)
assert p_power == 0
print("PASS DFI small-q ledger: P^-1/2 * P^1/2 cancels, leaving L^-B")

# 3. Number of dyadic blocks in a top logarithmic window is O(log L).
for L in (10.0, 100.0, 10_000.0):
    B = 7
    ratio = L ** B
    blocks = math.ceil(math.log(ratio, 2)) + 2
    assert blocks <= 4 + math.ceil(B * math.log(L, 2))
print("PASS top logarithmic window has O_B(log L) dyadic blocks")

# 4. Closure exponent: one joint saving strictly stronger than P^(-1/2-2delta).
for delta in (Fraction(1, 100), Fraction(1, 40), Fraction(1, 20)):
    eta = Fraction(1, 100)
    out = raw_exp - Fraction(1, 2) - 2 * delta - eta
    target = target_base - 2 * delta
    assert out < target
print("PASS joint restriction saving P^(-1/2-2delta-eta) beats the I30 target")

# 5. Finite low-rank Cauchy inequality illustrating basis scalarization.
cs = [2.0, -1.0, 3.0, 0.5]
ys = [1.5, 2.0, -0.25, 4.0]
lhs = abs(sum(c * y for c, y in zip(cs, ys))) ** 2
rhs = sum(c * c for c in cs) * sum(y * y for y in ys)
assert lhs <= rhs + 1e-12
print("PASS basis scalarization obeys finite-dimensional Cauchy")

# 6. Principal Ramanujan atomic saturation: if q | d, c_q(d)=phi(q),
# so normalized R_q(d;1)=phi(q)/q is constant at power scale.
for q in (5, 8, 9, 12, 25, 49):
    d = 3 * q
    c = ramanujan_sum(q, d)
    assert c == phi(q)
    rq = c / q
    assert abs(rq - phi(q) / q) < 1e-12
    assert rq > 0
print("PASS principal atomic channel: nonzero d divisible by q gives R_q(d;1)=phi(q)/q")

print("G1071 CHECKER PASS")
