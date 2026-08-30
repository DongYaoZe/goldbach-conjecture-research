from fractions import Fraction
from math import gcd


def mobius(n: int) -> int:
    x = n
    p = 2
    sign = 1
    while p * p <= x:
        if x % p == 0:
            x //= p
            if x % p == 0:
                return 0
            sign = -sign
            while x % p == 0:
                x //= p
        p += 1
    if x > 1:
        sign = -sign
    return sign


def kappa(n: int) -> int:
    return sum(mobius(d) * mobius(n // d) for d in range(1, n + 1) if n % d == 0)


def divisors(n: int):
    return [d for d in range(1, n + 1) if n % d == 0]


# 1. Harmonic-to-ordinary conversion used in Route142.
# For arbitrary finite rational samples V_r and X,
# sum mu(qr)/r * ((r/X)V_r) = (1/X) sum mu(qr)V_r.
for q in [1, 2, 3, 5, 6, 10, 30]:
    if mobius(q) == 0:
        continue
    X = 17
    V = {r: Fraction((3 * r + 5) % 11 - 5, 7) for r in range(1, 41)}
    lhs = sum(Fraction(mobius(q * r), r) * Fraction(r, X) * V[r] for r in V)
    rhs = Fraction(1, X) * sum(mobius(q * r) * V[r] for r in V)
    assert lhs == rhs, (q, lhs, rhs)

# 2. Squarefree-multiplier/coprime identity.
for q in [1, 2, 3, 5, 6, 10, 30]:
    if mobius(q) == 0:
        continue
    for r in range(1, 100):
        assert mobius(q * r) == mobius(q) * mobius(r) * (1 if gcd(q, r) == 1 else 0)

# 3. kappa prime-square guardrail and exact convolution reconstruction.
assert kappa(2) == -2
assert kappa(4) == 1
assert kappa(8) == 0
assert kappa(2) * kappa(2) == 4 != kappa(4)
for n in range(1, 200):
    conv = sum(mobius(u) * mobius(v) for u in divisors(n) for v in [n // u])
    assert conv == kappa(n)

# 4. Hyperbola partition: exact two-half partition with half-weight on diagonal.
# This is a finite analogue of a smooth symmetric partition H(u,v)+H(v,u)=1.
for n in range(1, 120):
    total = Fraction(0)
    half1 = Fraction(0)
    half2 = Fraction(0)
    for u in divisors(n):
        v = n // u
        term = mobius(u) * mobius(v)
        total += term
        if u < v:
            h = Fraction(1)
        elif u > v:
            h = Fraction(0)
        else:
            h = Fraction(1, 2)
        half1 += h * term
        half2 += (1 - h) * term
    assert total == kappa(n)
    assert half1 + half2 == total

# 5. Exact principal tensor factorization for arbitrary finite coefficients.
for a in range(1, 25):
    beta = {m: Fraction(kappa(m) * ((m % 5) - 2), 3) for m in range(1, 31)}
    alpha = {f: Fraction(((2 * f + 1) % 7) - 3, 5) for f in range(1, 27)}
    direct = sum(beta[m] * alpha[f]
                 for m in beta for f in alpha if gcd(m * f, a) == 1)
    km = sum(beta[m] for m in beta if gcd(m, a) == 1)
    ff = sum(alpha[f] for f in alpha if gcd(f, a) == 1)
    assert direct == km * ff, a

# 6. A modulus anatomy depending only on a may be restricted without changing
# the factorization. Check arbitrary subsets of squarefree reduced moduli.
for N in [30, 42, 70, 210]:
    subset = [a for a in range(1, 40)
              if mobius(a) != 0 and gcd(a, N) == 1 and (a % 3 != 0 or a % 5 == 1)]
    for a in subset:
        beta = {m: Fraction(kappa(m), 1) for m in range(1, 20)}
        alpha = {f: Fraction((f % 4) - 1, 2) for f in range(1, 17)}
        direct = sum(beta[m] * alpha[f]
                     for m in beta for f in alpha if gcd(m * f, a) == 1)
        product = (sum(beta[m] for m in beta if gcd(m, a) == 1)
                   * sum(alpha[f] for f in alpha if gcd(f, a) == 1))
        assert direct == product

print("PASS: harmonic conversion, squarefree coprimality, kappa prime-square layers, hyperbola partition, and principal tensor factorization")
