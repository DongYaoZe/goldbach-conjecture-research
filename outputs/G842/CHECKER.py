from __future__ import annotations

import cmath
import math
import random


def egcd(a: int, b: int):
    if b == 0:
        return (a, 1, 0)
    g, x1, y1 = egcd(b, a % b)
    return g, y1, x1 - (a // b) * y1


def inv(a: int, m: int) -> int:
    g, x, _ = egcd(a % m, m)
    if g != 1:
        raise ValueError((a, m))
    return x % m


def units(m: int):
    return [x for x in range(1, m) if math.gcd(x, m) == 1]


def crt_pair(r1: int, m1: int, r2: int, m2: int) -> int:
    assert math.gcd(m1, m2) == 1
    M = m1 * m2
    return (r1 * m2 * inv(m2, m1) + r2 * m1 * inv(m1, m2)) % M


def divisors(n: int):
    out = []
    for d in range(1, int(math.isqrt(n)) + 1):
        if n % d == 0:
            out.append(d)
            if d * d != n:
                out.append(n // d)
    return sorted(out)


def mobius(n: int) -> int:
    x = n
    p = 2
    cnt = 0
    while p * p <= x:
        if x % p == 0:
            x //= p
            cnt += 1
            if x % p == 0:
                return 0
            while x % p == 0:
                x //= p
        p += 1
    if x > 1:
        cnt += 1
    return -1 if cnt % 2 else 1


def efrac(num: int, den: int) -> complex:
    return cmath.exp(2j * math.pi * (num % den) / den)


def close(a: complex, b: complex, tol=2e-10):
    return abs(a - b) <= tol * (1 + abs(a) + abs(b))


rng = random.Random(842260901)
unit_resonance_checks = 0
kernel_crt_checks = 0
physical_rho_checks = 0
ramanujan_shell_checks = 0
mean_zero_checks = 0
tail_count_checks = 0

# Favorable-coprime cells: c1,c2 coprime; qi unit modulo its own/cross circle factors.
for _ in range(1500):
    c1 = rng.choice([5, 7, 8, 9, 11, 13, 16, 17, 19])
    c2_candidates = [c for c in [5, 7, 8, 9, 11, 13, 16, 17, 19] if math.gcd(c1, c) == 1]
    c2 = rng.choice(c2_candidates)
    q1 = rng.choice([q for q in range(2, 80) if math.gcd(q, c1 * c2) == 1])
    q2 = rng.choice([q for q in range(2, 80) if math.gcd(q, c1 * c2) == 1])
    h1 = rng.choice(units(c1))
    h2 = rng.choice(units(c2))
    m = rng.randint(-5, 5)
    nu = h1 * q1 * c2 - h2 * q2 * c1 + m * c1 * c2
    C = c1 * c2

    assert math.gcd(nu, c1) == 1
    assert math.gcd(nu, c2) == 1
    assert math.gcd(nu, C) == 1
    assert h1 % c1 == (nu * inv(q1 * c2, c1)) % c1
    assert h2 % c2 == (-nu * inv(q2 * c1, c2)) % c2
    unit_resonance_checks += 1

    X1 = rng.randint(-1000, 1000)
    X2 = rng.randint(-1000, 1000)
    rho = crt_pair((X1 * inv(q1, c1)) % c1, c1,
                   (X2 * inv(q2, c2)) % c2, c2)
    lhs = efrac(nu * X1 * inv(q1 * c2, c1), c1) * efrac(nu * X2 * inv(q2 * c1, c2), c2)
    rhs = efrac(nu * rho, C)
    assert close(lhs, rhs)
    kernel_crt_checks += 1

    r0 = rng.randint(-100, 100)
    rho_phys = crt_pair((q1 * r0 * inv(q1, c1)) % c1, c1,
                        (q2 * r0 * inv(q2, c2)) % c2, c2)
    assert rho_phys == r0 % C
    physical_rho_checks += 1

# Finite primitive-frequency/Ramanujan shell identity, the periodic analogue of the relative trace.
for C in range(2, 90):
    for rho in range(C):
        primitive = sum(efrac(nu * rho, C) for nu in units(C))
        geometric = 0j
        for d in divisors(C):
            mu = mobius(d)
            if mu == 0:
                continue
            inner = sum(efrac((d * t) * rho, C) for t in range(C // d))
            geometric += mu * inner
        assert close(primitive, geometric)
        # Equivalent closed divisor shell: sum_{e|(C,rho)} e mu(C/e).
        closed = sum(e * mobius(C // e) for e in divisors(math.gcd(C, rho)) if C % e == 0)
        assert abs(primitive.real - closed) < 2e-9
        assert abs(primitive.imag) < 2e-9
        ramanujan_shell_checks += 1
    assert abs(sum(sum(efrac(nu * rho, C) for nu in units(C)) for rho in range(C))) < 2e-8
    mean_zero_checks += 1

# Diagnostic support-count inequality for a compact physical-r weight |x| <= 1.
# Number of k with |rho-k*C/d| <= R is <= 3 + 2 R d/C.
for _ in range(3000):
    C = rng.randint(50, 5000)
    R = rng.randint(1, max(1, C // 3))
    rho = rng.randint(0, C - 1)
    for d in divisors(C):
        spacing = C / d
        # direct count over a safe finite k window
        lim = int(abs(rho) / spacing + R / spacing + 5)
        cnt = sum(1 for k in range(-lim, lim + 1) if abs(rho - k * spacing) <= R + 1e-12)
        assert cnt <= 3 + 2 * R * d / C + 1e-9
        tail_count_checks += 1

print("G842 EXACT/DIAGNOSTIC CHECKS PASS")
print("unit_resonance_checks", unit_resonance_checks)
print("kernel_crt_checks", kernel_crt_checks)
print("physical_rho_checks", physical_rho_checks)
print("ramanujan_shell_checks", ramanujan_shell_checks)
print("mean_zero_checks", mean_zero_checks)
print("tail_count_checks", tail_count_checks)
print("finite checks are diagnostic only")
