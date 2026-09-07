from __future__ import annotations

import cmath
import math
import random


def e_mod(c: int, a: int) -> complex:
    return cmath.exp(2j * math.pi * (a % c) / c)


def inv(a: int, m: int) -> int:
    return pow(a % m, -1, m)


def divisors(n: int):
    out = []
    for d in range(1, int(math.isqrt(n)) + 1):
        if n % d == 0:
            out.append(d)
            if d * d != n:
                out.append(n // d)
    return sorted(out)


def mobius(n: int) -> int:
    if n == 1:
        return 1
    sign = 1
    p = 2
    while p * p <= n:
        if n % p == 0:
            n //= p
            sign = -sign
            if n % p == 0:
                return 0
            while n % p == 0:
                n //= p
        p += 1
    if n > 1:
        sign = -sign
    return sign


def crt2(a1: int, m1: int, a2: int, m2: int) -> int:
    M = m1 * m2
    return (a1 * m2 * inv(m2, m1) + a2 * m1 * inv(m1, m2)) % M


random.seed(1015)
primitive_checks = 0
crt_checks = 0
bijection_checks = 0

pairs = [(5, 7), (5, 11), (7, 11), (7, 13), (11, 13)]
for c1, c2 in pairs:
    C = c1 * c2
    for _ in range(400):
        q1 = random.randrange(1, c1)
        while math.gcd(q1 * c2, c1) != 1:
            q1 = random.randrange(1, c1)
        q2 = random.randrange(1, c2)
        while math.gcd(q2 * c1, c2) != 1:
            q2 = random.randrange(1, c2)
        h1 = random.randrange(1, c1)
        h2 = random.randrange(1, c2)
        m = random.randint(-20, 20)
        nu = h1 * q1 * c2 - h2 * q2 * c1 + m * C
        assert math.gcd(nu, C) == 1
        primitive_checks += 1

        X1 = random.randrange(1, c1)
        X2 = random.randrange(1, c2)
        rho = crt2(X1 * inv(q1, c1) % c1, c1,
                   X2 * inv(q2, c2) % c2, c2)
        lhs = e_mod(c1, nu * X1 * inv(q1 * c2, c1)) * e_mod(c2, nu * X2 * inv(q2 * c1, c2))
        rhs = e_mod(C, nu * rho)
        assert abs(lhs - rhs) < 1e-10
        crt_checks += 1

        h1_back = nu * inv(q1 * c2, c1) % c1
        h2_back = (-nu) * inv(q2 * c1, c2) % c2
        assert h1_back == h1 % c1
        assert h2_back == h2 % c2
        num = nu - h1_back * q1 * c2 + h2_back * q2 * c1
        assert num % C == 0
        bijection_checks += 1

# Gaussian W(x)=exp(-pi x^2), self-Fourier under e(-xy) convention.
# Numerically check the primitive-frequency trace against divisor-shell Poisson.
poisson_checks = 0
max_err = 0.0
for C in [15, 21, 35, 55]:
    R = 2.3
    for rho in range(C):
        L = 80
        dual = 0j
        for nu in range(-L, L + 1):
            if math.gcd(nu, C) == 1:
                dual += R * math.exp(-math.pi * (R * nu / C) ** 2) * e_mod(C, nu * rho)
        geom = 0.0
        for d in divisors(C):
            mu = mobius(d)
            if mu == 0:
                continue
            M = C / d
            # C/d * sum_{r == rho mod M} W(r/R)
            # r = rho + k M; truncate safely for Gaussian.
            s = 0.0
            for k in range(-80, 81):
                r = rho + k * M
                s += math.exp(-math.pi * (r / R) ** 2)
            geom += mu * M * s
        err = abs(dual - geom)
        max_err = max(max_err, err)
        assert err < 1e-8
        poisson_checks += 1

print("ALL G1015 RELATIVE-TRACE CHECKS PASSED")
print("primitive_frequency_checks", primitive_checks)
print("crt_phase_checks", crt_checks)
print("primitive_bijection_checks", bijection_checks)
print("gaussian_poisson_shell_checks", poisson_checks)
print("max_gaussian_error", f"{max_err:.3e}")
