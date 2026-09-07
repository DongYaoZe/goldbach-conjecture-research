import cmath
import math
import random


def egcd_units(modulus):
    return [a for a in range(1, modulus) if math.gcd(a, modulus) == 1]


def crt2(a1, m1, a2, m2):
    assert math.gcd(m1, m2) == 1
    M = m1 * m2
    return (a1 * m2 * pow(m2, -1, m1) + a2 * m1 * pow(m1, -1, m2)) % M


def e_mod(a, m):
    return cmath.exp(2j * math.pi * (a % m) / m)


def divisors(n):
    out = []
    for d in range(1, int(math.isqrt(n)) + 1):
        if n % d == 0:
            out.append(d)
            if d * d != n:
                out.append(n // d)
    return sorted(out)


def mobius(n):
    mu = 1
    p = 2
    x = n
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


def gaussian(x):
    return math.exp(-math.pi * x * x)


rng = random.Random(955)
primitive_checks = 0
phase_checks = 0

for _ in range(10000):
    c1 = rng.randint(2, 70)
    choices = [c for c in range(2, 70) if math.gcd(c, c1) == 1]
    c2 = rng.choice(choices)
    q1 = rng.choice(egcd_units(c1))
    q2 = rng.choice(egcd_units(c2))
    h1 = rng.choice(egcd_units(c1))
    h2 = rng.choice(egcd_units(c2))
    m = rng.randint(-5, 5)
    C = c1 * c2

    nu = h1 * q1 * c2 - h2 * q2 * c1 + m * C
    assert math.gcd(nu, C) == 1
    assert h1 % c1 == (nu * pow((q1 * c2) % c1, -1, c1)) % c1
    assert h2 % c2 == (-nu * pow((q2 * c1) % c2, -1, c2)) % c2
    primitive_checks += 1

    X1 = rng.randint(-200, 200)
    X2 = rng.randint(-200, 200)
    r1 = (X1 * pow(q1, -1, c1)) % c1
    r2 = (X2 * pow(q2, -1, c2)) % c2
    rho = crt2(r1, c1, r2, c2)
    lhs = e_mod(nu * X1 * pow((q1 * c2) % c1, -1, c1), c1)
    lhs *= e_mod(nu * X2 * pow((q2 * c1) % c2, -1, c2), c2)
    rhs = e_mod(nu * rho, C)
    assert abs(lhs - rhs) < 1e-9
    phase_checks += 1

# Numerical Gaussian check of the exact primitive-Poisson/divisor-shell identity.
# With W(x)=exp(-pi x^2), \hat W=W for the e(-xy) convention.
poisson_checks = 0
max_err = 0.0
for c1, c2, R in [(5, 7, 3.25), (7, 8, 4.5), (9, 10, 5.0), (11, 12, 6.25)]:
    assert math.gcd(c1, c2) == 1
    C = c1 * c2
    for rho in range(min(C, 19)):
        L = 80
        left = 0j
        for nu in range(-L * C, L * C + 1):
            if math.gcd(nu, C) == 1:
                left += R * gaussian(R * nu / C) * e_mod(nu * rho, C)

        right = 0.0
        for d in divisors(C):
            mu = mobius(d)
            if mu == 0:
                continue
            M = C // d
            # Sum r == rho (mod M); Gaussian tails at this cutoff are negligible.
            for k in range(-300, 301):
                r = rho + k * M
                right += mu * M * gaussian(r / R)

        err = abs(left - right)
        max_err = max(max_err, err)
        assert err < 2e-9, (c1, c2, R, rho, left, right, err)
        poisson_checks += 1

print("ALL G955 DIAGNOSTIC CHECKS PASSED")
print("primitive_bijection_checks", primitive_checks)
print("crt_phase_checks", phase_checks)
print("gaussian_primitive_poisson_checks", poisson_checks)
print("max_gaussian_identity_error", f"{max_err:.3e}")
