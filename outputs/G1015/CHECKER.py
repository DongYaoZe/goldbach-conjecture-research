from __future__ import annotations

import cmath
import math


def prime_factors(n: int):
    out = []
    d = 2
    while d * d <= n:
        if n % d == 0:
            out.append(d)
            while n % d == 0:
                n //= d
        d += 1
    if n > 1:
        out.append(n)
    return out


def primitive_root(p: int) -> int:
    phi = p - 1
    fac = prime_factors(phi)
    for g in range(2, p):
        if all(pow(g, phi // r, p) != 1 for r in fac):
            return g
    raise RuntimeError("no primitive root")


def chars_mod_prime(p: int):
    g = primitive_root(p)
    logs = {}
    x = 1
    for j in range(p - 1):
        logs[x] = j
        x = (x * g) % p
    zeta = cmath.exp(2j * math.pi / (p - 1))

    def chi(k: int, x: int):
        if x % p == 0:
            return 0j
        return zeta ** (k * logs[x % p])

    return chi


def ep(p: int, a: int):
    return cmath.exp(2j * math.pi * (a % p) / p)


def close(a, b, eps=1e-9):
    return abs(a - b) <= eps


expansion_checks = 0
trace_checks = 0
energy_checks = 0
tensor_checks = 0

for p in [5, 7, 11, 13, 17, 19]:
    chi = chars_mod_prime(p)
    taus = []
    for k in range(p - 1):
        taus.append(sum(chi(k, y) * ep(p, y) for y in range(1, p)))
    assert close(taus[0], -1)
    for k in range(1, p - 1):
        assert close(abs(taus[k]), math.sqrt(p))

    for A in range(1, p):
        for x in range(1, p):
            f = ep(p, A * pow(x, -1, p))
            rhs = sum(taus[k] * chi(k, A).conjugate() * chi(k, x) for k in range(p - 1)) / (p - 1)
            assert close(f, rhs)
            high = sum(taus[k] * chi(k, A).conjugate() * chi(k, x) for k in range(1, p - 1)) / (p - 1)
            assert close(high, f + 1 / (p - 1))
            expansion_checks += 1

    for u in range(1, p):
        for v in range(1, p):
            rel = sum(chi(k, u) * chi(k, v).conjugate() for k in range(1, p - 1)) / (p - 2)
            target = 1 if u == v else -1 / (p - 2)
            assert close(rel, target)
            gram = p / (p - 1) ** 2 * sum(chi(k, u) * chi(k, v).conjugate() for k in range(1, p - 1))
            gram_target = p * (p - 2) / (p - 1) ** 2 if u == v else -p / (p - 1) ** 2
            assert close(gram, gram_target)
            trace_checks += 1

    # deterministic mean-zero coefficient vector on distinct units
    support = list(range(1, min(p, 6)))
    coeff = {u: complex(u, (-1) ** u) for u in support}
    avg = sum(coeff.values()) / len(coeff)
    coeff = {u: a - avg for u, a in coeff.items()}
    assert close(sum(coeff.values()), 0)
    lhs = 0j
    for u, au in coeff.items():
        for v, av in coeff.items():
            gram = p / (p - 1) ** 2 * sum(chi(k, u) * chi(k, v).conjugate() for k in range(1, p - 1))
            lhs += au * av.conjugate() * gram
    norm2 = sum(abs(a) ** 2 for a in coeff.values())
    rhs = p / (p - 1) * norm2
    assert close(lhs, rhs)
    energy_checks += 1

# Tensor factorization check for distinct prime moduli.
p1, p2 = 7, 11
chi1, chi2 = chars_mod_prime(p1), chars_mod_prime(p2)
for u1 in range(1, 4):
    for v1 in range(1, 4):
        for u2 in range(1, 4):
            for v2 in range(1, 4):
                r1 = sum(chi1(k, u1) * chi1(k, v1).conjugate() for k in range(1, p1 - 1)) / (p1 - 2)
                r2 = sum(chi2(k, u2) * chi2(k, v2).conjugate() for k in range(1, p2 - 1)) / (p2 - 2)
                lhs = 0j
                for k1 in range(1, p1 - 1):
                    for k2 in range(1, p2 - 1):
                        lhs += (chi1(k1, u1) * chi1(k1, v1).conjugate() *
                                chi2(k2, u2) * chi2(k2, v2).conjugate())
                lhs /= (p1 - 2) * (p2 - 2)
                assert close(lhs, r1 * r2)
                tensor_checks += 1

print("ALL G1015 EXACT DIAGNOSTIC CHECKS PASSED")
print("multiplicative_expansion_checks", expansion_checks)
print("primitive_relative_trace_checks", trace_checks)
print("mean_zero_energy_checks", energy_checks)
print("tensor_factorization_checks", tensor_checks)
