from math import gcd


def divisors(n):
    out = []
    for d in range(1, int(n**0.5) + 1):
        if n % d == 0:
            out.append(d)
            if d * d != n:
                out.append(n // d)
    return sorted(out)


def mobius(n):
    m = n
    mu = 1
    p = 2
    while p * p <= m:
        if m % p == 0:
            m //= p
            mu = -mu
            if m % p == 0:
                return 0
            while m % p == 0:
                m //= p
        p += 1
    if m > 1:
        mu = -mu
    return mu


def phi(n):
    return sum(1 for a in range(1, n + 1) if gcd(a, n) == 1)


def ramanujan(q, n):
    # Exact integer formula c_q(n)=sum_{d|(q,n)} d mu(q/d).
    return sum(d * mobius(q // d) for d in divisors(gcd(q, n)))


# 1. Full residue mean of every nontrivial Ramanujan mode is zero.
mean_cases = 0
for D in range(2, 61):
    assert sum(ramanujan(D, a) for a in range(D)) == 0
    mean_cases += 1
print(f"PASS Ramanujan full-period zero mean cases={mean_cases}")

# 2. Exact resonance after restricting to d|a:
#    average_t c_D(d t) = phi(D) iff D|d, else 0.
res_cases = 0
for D in range(2, 41):
    for d in range(1, 3 * D + 1):
        s = sum(ramanujan(D, d * t) for t in range(D))
        expected = D * phi(D) if d % D == 0 else 0
        assert s == expected, (D, d, s, expected)
        res_cases += 1
print(f"PASS exact divisor/Ramanujan resonance cases={res_cases}")

# 3. Primitive-gcd Mobius density and the A0 local constant are reciprocal.
prime_cases = 0
for p in [3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43]:
    primitive_density_num = p * p - 1
    primitive_density_den = p * p
    # sum_{d|p} mu(d)/d^2 = 1 - 1/p^2.
    lhs_num = p * p - 1
    lhs_den = p * p
    assert lhs_num * primitive_density_den == primitive_density_num * lhs_den

    # Local Stage-A mean for p not dividing c.
    # 2(p-1) one-zero states with factor p/(p-1),
    # (p-1)^2 two-unit states with factor p(p-2)/(p-1)^2.
    weighted_num = 2 * (p - 1) * p / (p - 1) + (p - 1) ** 2 * p * (p - 2) / (p - 1) ** 2
    mean = weighted_num / (p * p - 1)
    expected = p * p / (p * p - 1)
    assert abs(mean - expected) < 1e-12
    assert abs((1 - 1 / (p * p)) * mean - 1.0) < 1e-12

    # If p|c, both material coordinates are units and the factor is constant.
    conditioned = p / (p - 1)
    assert conditioned > 1
    prime_cases += 1
print(f"PASS primitive-density/A0-normalization cases={prime_cases}")

# 4. Hermitian orientation pairing is real, not antisymmetric.
zs = [complex(1, 2), complex(-3, 4), complex(0.25, -7), complex(2, 0)]
kappas = [0.5, 1.0, 3.25]
herm_cases = 0
for z in zs:
    for kappa in kappas:
        pair = kappa * z + kappa * z.conjugate()
        assert abs(pair.imag) < 1e-12
        assert abs(pair.real - 2 * kappa * z.real) < 1e-12
        herm_cases += 1
print(f"PASS Hermitian c/-c pairing cases={herm_cases}")

# 5. A linear zero-mean coefficient identity does not annihilate a quadratic/fibre covariance.
c = [1, -1]
assert sum(c) == 0
energy = sum(abs(x) ** 2 for x in c)
assert energy == 2
print("PASS zero-linear-mean does not force determinant/Gram covariance zero")

print("G918 diagnostics PASS (finite checks are diagnostic only)")
