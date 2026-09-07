from fractions import Fraction
from math import gcd
import random


def mobius(n):
    if n == 1:
        return 1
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


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def invmod(a, m):
    return pow(a, -1, m)


def crt2(a, m, b, n):
    # m,n coprime
    return (a + ((b - a) * invmod(m, n) % n) * m) % (m * n)


def phi(n):
    return sum(1 for a in range(1, n + 1) if gcd(a, n) == 1)


def tau(n):
    n = abs(n)
    return sum(1 for d in range(1, n + 1) if n % d == 0)


def harmonic(n):
    return sum(Fraction(1, k) for k in range(1, n + 1))


def squarefree_product(primes):
    out = 1
    for p in primes:
        out *= p
    return out


random.seed(1084)

# 1. Favorable divisor-shell identity as two coarser modular delta detectors.
modular_checks = 0
coprime_pairs = [(5, 7), (5, 9), (7, 8), (8, 9), (11, 12)]
for c1, c2 in coprime_pairs:
    assert gcd(c1, c2) == 1
    C = c1 * c2
    for _ in range(120):
        q1 = random.randrange(1, c1)
        while gcd(q1, c1) != 1:
            q1 = random.randrange(1, c1)
        q2 = random.randrange(1, c2)
        while gcd(q2, c2) != 1:
            q2 = random.randrange(1, c2)
        X1 = random.randint(-50, 50)
        X2 = random.randint(-50, 50)
        rho1 = (X1 * invmod(q1, c1)) % c1
        rho2 = (X2 * invmod(q2, c2)) % c2
        rho = crt2(rho1, c1, rho2, c2)
        for d in divisors(C):
            d1 = gcd(d, c1)
            d2 = gcd(d, c2)
            assert d == d1 * d2
            m1, m2 = c1 // d1, c2 // d2
            assert C // d == m1 * m2
            # finite window with a nonconstant exact integer weight
            lhs = 0
            rhs = 0
            for r in range(-80, 81):
                w = r * r + 3 * r + 17
                if (r - rho) % (C // d) == 0:
                    lhs += mobius(d) * (C // d) * w
                E1 = X1 - q1 * r
                E2 = X2 - q2 * r
                if E1 % m1 == 0 and E2 % m2 == 0:
                    rhs += mobius(d1 * d2) * m1 * m2 * w
            assert lhs == rhs, (c1, c2, q1, q2, X1, X2, d, lhs, rhs)
            modular_checks += 1
print("PASS modular-shell/coarser-delta identity", modular_checks)

# 2. High-shell principal zero-frequency coefficient has no generic D^-1.
prime_pairs = [(5, 7, 3), (7, 11, 5), (11, 13, 7), (13, 17, 11)]
for p, q, D in prime_pairs:
    C = p * q
    coeff = sum(mobius(d) for d in divisors(C) if d > D)
    assert coeff == -1, (p, q, D, coeff)
print("PASS high-shell zero-frequency prime-pair obstruction", len(prime_pairs))

# 3. Extreme d=C shell is unrestricted (modulus 1).
extreme_checks = 0
for c1, c2 in coprime_pairs:
    C = c1 * c2
    for rho in range(0, C, max(1, C // 7)):
        lhs = sum((r * r + 1) for r in range(-25, 26) if (r - rho) % 1 == 0)
        rhs = sum((r * r + 1) for r in range(-25, 26))
        assert lhs == rhs
        extreme_checks += 1
print("PASS extreme d=C unrestricted shell", extreme_checks)

# 4. Physical-first dummy quotient identity has unique selected x=r0.
dummy_checks = 0
for _ in range(5000):
    q1 = random.randint(1, 100)
    q2 = random.randint(1, 100)
    r0 = random.randint(-50, 50)
    X1, X2 = q1 * r0, q2 * r0
    selected = [x for x in range(-80, 81) if X1 - q1 * x == 0 and X2 - q2 * x == 0]
    assert selected == [r0]
    dummy_checks += 1
print("PASS physical-first dummy quotient uniqueness", dummy_checks)

# 5. Exact weighted gcd bound used in the one-circle Q^-1 ledger.
gcd_checks = 0
max_ratio = 0.0
for Q in range(5, 45):
    H = harmonic(2 * Q)
    for _ in range(40):
        M = random.randint(1, 4000)
        S = sum(Fraction(gcd(c, M), c) for c in range(1, 2 * Q + 1))
        bound = tau(M) * H
        assert S <= bound
        ratio = float(S / bound)
        max_ratio = max(max_ratio, ratio)
        gcd_checks += 1
print("PASS weighted-gcd harmonic bound", gcd_checks, "max_ratio", f"{max_ratio:.6f}")

# 6. Identity-circle algebra: two normalized one-circle projectors multiply to one.
# Use arbitrary exact decompositions whose entries sum to one; product double sum must be one.
projector_checks = 0
for n in range(2, 20):
    a = [Fraction(k, n * (n + 1) // 2) for k in range(1, n + 1)]
    assert sum(a) == 1
    total = sum(x * y for x in a for y in a)
    assert total == 1
    projector_checks += 1
print("PASS identity-projector product algebra", projector_checks)

# 7. Parity-preserving crossed-product Möbius algebra on squarefree disjoint factors.
parity_checks = 0
primes = [2, 3, 5, 7, 11, 13, 17, 19, 23]
for _ in range(5000):
    random.shuffle(primes)
    q1 = squarefree_product(primes[0:2])
    q2 = squarefree_product(primes[2:4])
    b1 = squarefree_product(primes[4:6])
    b2 = squarefree_product(primes[6:8])
    # all factors are pairwise disjoint; b1,b2 each contain two distinct primes
    x1 = q2 * b1
    x2 = q1 * b2
    assert mobius(b1) == 1 and mobius(b2) == 1
    assert mobius(x1) * mobius(x2) == mobius(q1) * mobius(q2)
    parity_checks += 1
print("PASS parity-preserving crossed-product algebra", parity_checks)

print("G1084_DIAGNOSTICS_PASS")
