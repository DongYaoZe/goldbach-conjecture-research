from __future__ import annotations

import math
from fractions import Fraction


def factor(n: int) -> dict[int, int]:
    n = abs(n)
    out: dict[int, int] = {}
    p = 2
    while p * p <= n:
        while n % p == 0:
            out[p] = out.get(p, 0) + 1
            n //= p
        p += 1 if p == 2 else 2
    if n > 1:
        out[n] = out.get(n, 0) + 1
    return out


def squarefree(n: int) -> bool:
    return all(v == 1 for v in factor(n).values())


def rad(n: int) -> int:
    r = 1
    for p in factor(n):
        r *= p
    return r


def h_excess(q: int, delta: int) -> int:
    """Excess q-primary power after removing one copy of each common prime."""
    fq = factor(q)
    fd = factor(delta)
    h = 1
    for p in fq:
        v = fd.get(p, 0)
        if v >= 2:
            h *= p ** (v - 1)
    return h


def c_p(p: int, n: int) -> int:
    return p - 1 if n % p == 0 else -1


def primes_upto(z: int) -> list[int]:
    ps = []
    for n in range(2, z + 1):
        if len(factor(n)) == 1 and next(iter(factor(n).values())) == 1:
            ps.append(n)
    return ps


# 1. Explicit valuation counterexample to the unsafe D/g wording.
q1, q2 = 3, 21
# q1,q2 squarefree; choose a0=1 so Delta=q2-q1.
a0 = 1
delta = q2 - q1
N0 = 2  # coprime to q1*q2
D = N0 * delta
g = math.gcd(q1, q2)
assert squarefree(q1) and squarefree(q2)
assert math.gcd(D, rad(q1 * q2)) == g
assert math.gcd(D // g, q1 * q2) > 1  # unsafe claim fails
h = h_excess(q1, delta)
assert h == 3
assert math.gcd(D // (g * h), q1 * q2) == 1
print("PASS explicit D/g valuation counterexample and repaired cofactor")

# 2. Exhaustive small affine-gcd verification of the repaired cofactor.
checks = 0
for q1 in range(2, 150):
    if not squarefree(q1):
        continue
    for a0 in range(1, 30):
        if math.gcd(a0, q1) != 1:
            continue
        for delta in range(1, 85):
            q2 = q1 + a0 * delta
            if not squarefree(q2):
                continue
            g = math.gcd(q1, q2)
            assert g == math.gcd(q1, delta)
            for N0 in (1, 5, 11, 17):
                if math.gcd(N0, q1 * q2) != 1:
                    continue
                D = N0 * delta
                assert math.gcd(D, rad(q1 * q2)) == g
                h = h_excess(q1, delta)
                assert (D % (g * h)) == 0
                Dstar = D // (g * h)
                assert math.gcd(Dstar, q1 * q2) == 1
                checks += 1
print(f"PASS repaired determinant cofactor: {checks} affine cases")

# 3. Finite diagnostic for the uniform theta-moment/tail mechanism.
theta = Fraction(1, 2)
X = 1200
max_mean = 0.0
max_tail_scaled = 0.0
q_count = 0
for q in range(2, 260):
    if not squarefree(q):
        continue
    q_count += 1
    vals = [h_excess(q, n) ** float(theta) for n in range(1, X + 1)]
    mean = sum(vals) / X
    max_mean = max(max_mean, mean)
    # Scale observed tails by H^theta; theorem predicts a uniform O(1) quantity.
    for H in (2, 4, 8, 16, 32, 64):
        cnt = sum(h_excess(q, n) > H for n in range(1, X + 1))
        max_tail_scaled = max(max_tail_scaled, (cnt / X) * (H ** float(theta)))
print(
    "DIAGNOSTIC theta=1/2 moment/tail over",
    q_count,
    "squarefree q; max mean=",
    f"{max_mean:.6f}",
    "max tail*H^theta=",
    f"{max_tail_scaled:.6f}",
)

# 4. Exact truncated Ramanujan expansion of the local-support product.
ram_checks = 0
for q1, q2, D in [
    (5, 7, 6),
    (6, 35, 15),
    (10, 21, 33),
    (15, 14, 22),
]:
    for z in (5, 7, 11):
        ps = [p for p in primes_upto(z) if (q1 * q2) % p != 0]
        prod = Fraction(1, 1)
        for p in ps:
            prod *= Fraction(1, 1) + Fraction(c_p(p, D), (p - 1) ** 2)

        # Expand the finite Euler product over squarefree r supported on ps.
        total = Fraction(0, 1)
        for mask in range(1 << len(ps)):
            phi = 1
            cr = 1
            for i, p in enumerate(ps):
                if (mask >> i) & 1:
                    phi *= p - 1
                    cr *= c_p(p, D)
            total += Fraction(cr, phi * phi)
        assert prod == total
        ram_checks += 1
print(f"PASS truncated local-product Ramanujan expansion: {ram_checks} cases")
