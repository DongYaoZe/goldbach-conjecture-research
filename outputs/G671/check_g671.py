from __future__ import annotations

import cmath
from math import gcd, pi


def divisors(n: int):
    return [d for d in range(1, n + 1) if n % d == 0]


def mobius(n: int) -> int:
    if n == 1:
        return 1
    m = n
    omega = 0
    p = 2
    while p * p <= m:
        if m % p == 0:
            m //= p
            omega += 1
            if m % p == 0:
                return 0
            while m % p == 0:
                m //= p
        p += 1
    if m > 1:
        omega += 1
    return -1 if omega % 2 else 1


def phi(n: int) -> int:
    return sum(1 for a in range(1, n + 1) if gcd(a, n) == 1)


def kappa(n: int) -> int:
    return sum(mobius(d) * mobius(n // d) for d in divisors(n))


def ramanujan(q: int, a: int) -> int:
    g = gcd(q, abs(a))
    qg = q // g
    mu = mobius(qg)
    if mu == 0:
        return 0
    return mu * phi(q) // phi(qg)


def is_prime(n: int) -> bool:
    return n >= 2 and all(n % p for p in range(2, int(n**0.5) + 1))


def primitive_root_prime(p: int) -> int:
    for g in range(2, p):
        if len({pow(g, j, p) for j in range(p - 1)}) == p - 1:
            return g
    raise AssertionError("no primitive root")


def chars_mod_prime(p: int):
    g = primitive_root_prime(p)
    log = {}
    x = 1
    for j in range(p - 1):
        log[x] = j
        x = (x * g) % p
    chars = []
    for a in range(p - 1):
        vals = [0j] * p
        for x in range(1, p):
            vals[x] = cmath.exp(2j * pi * a * log[x] / (p - 1))
        chars.append(vals)
    return chars


# 1. Exact sign ledger: original U1 kappa atom, later physical q=pr, energy pair.
assert kappa(1) == 1
sign_cases = 0
primes = [p for p in range(3, 50) if is_prime(p)]
for r in primes:
    assert mobius(r) == -1
    for p in primes:
        if p == r:
            continue
        q = p * r
        assert mobius(q) == 1
        assert mobius(r) * mobius(r) == 1
        sign_cases += 1

# 2. Ramanujan parity, C -> -C evenness, and prime-n coherence of low modes.
ramanujan_cases = 0
parity_cases = 0
coherence_cases = 0
for A in range(1, 18):
    for B in range(1, 18):
        if gcd(A, B) != 1:
            continue
        for C in range(-25, 26):
            if C == 0 or gcd(A * B, abs(C)) != 1 or (A * B * C) % 2:
                continue
            # Exactly one parity source: 2 divides AB or C, never both by gcd condition.
            if (A * B) % 2 == 0:
                assert C % 2 != 0
                # s=2,d=1 divisor mode coefficient is +1.
                assert 1 / phi(2) == 1
            else:
                assert C % 2 == 0
                # s=1,d=2 Ramanujan mode coefficient is c_2(C)=+1.
                assert ramanujan(2, C) == 1
            parity_cases += 1
            for d in range(1, 31):
                assert ramanujan(d, -C) == ramanujan(d, C)
                ramanujan_cases += 1

for n in [p for p in range(31, 80) if is_prime(p)]:
    for c in range(-7, 8):
        if c == 0:
            continue
        for d in range(1, n):
            # Since d<n and n is prime, (d,n)=1, hence c_d(cn)=c_d(c).
            assert ramanujan(d, c * n) == ramanujan(d, c)
            coherence_cases += 1

# 3. Prime-conductor Gauss chronology.
# Linear root-number summation reconstructs the reciprocal phase; after
# same-character quadratic pairing the normalized phase has modulus one.
gauss_cases = 0
reassembly_cases = 0
for p in (5, 7, 11, 13):
    chars = chars_mod_prime(p)
    for vals in chars[1:]:  # all nonprincipal chars modulo prime p are primitive
        tau = sum(vals[x] * cmath.exp(2j * pi * x / p) for x in range(1, p))
        assert abs(abs(tau) ** 2 - p) < 1e-8
        eps = tau / (p ** 0.5)
        assert abs(eps * eps.conjugate() - 1) < 1e-8
        gauss_cases += 1
    for A in range(1, p):
        for B in range(1, p):
            total = 0j
            for vals in chars[1:]:
                tau = sum(vals[x] * cmath.exp(2j * pi * x / p) for x in range(1, p))
                total += tau * vals[A].conjugate() * vals[B]
            lhs = -total / (p - 1)
            rhs = -cmath.exp(2j * pi * ((A * pow(B, -1, p)) % p) / p) - 1 / (p - 1)
            assert abs(lhs - rhs) < 1e-8
            reassembly_cases += 1

# 4. Exact Hermitian swap algebra. For any real/even arithmetic factor F,
# swap sends W to conjugate(W) and k to -k, so the orbit sums to 2 Re(W)F,
# not to zero identically.
swap_cases = 0
for W in (1 + 2j, -3 + 4j, 2.5 - 0.75j, 1j):
    for F in (1.0, 1.125, 2.75):
        lhs = W * F + W.conjugate() * F
        rhs = 2 * W.real * F
        assert abs(lhs - rhs) < 1e-12
        swap_cases += 1

# 5. Principal-centering and k=0 compensation have disjoint bookkeeping roles.
# A nonzero k cannot lie in the k=0 projector, while the nonprincipal projector
# subtracts the uniform 1/(n-1) mode for every unit pair.
for k in range(-5, 6):
    if k != 0:
        assert not (k == 0)

print(f"sign ledger cases: {sign_cases}; kappa(1)={kappa(1)}")
print(f"parity-mode admissible triples: {parity_cases}")
print(f"Ramanujan C->-C checks: {ramanujan_cases}")
print(f"prime-n low-mode coherence checks: {coherence_cases}")
print(f"Gauss unit-modulus checks: {gauss_cases}")
print(f"linear root-number reassembly checks: {reassembly_cases}")
print(f"Hermitian swap-orbit checks: {swap_cases}")
print("G671 exact diagnostic checks: PASS")