from __future__ import annotations

import math
from functools import lru_cache


@lru_cache(maxsize=None)
def factor(n: int) -> tuple[int, ...]:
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
    return tuple(out)


def squarefree(n: int) -> bool:
    for p in factor(n):
        if n % (p * p) == 0:
            return False
    # factor() discarded multiplicities, so inspect directly
    d = 2
    m = n
    while d * d <= m:
        if m % (d * d) == 0:
            return False
        d += 1
    return True


def mu(n: int) -> int:
    if n == 1:
        return 1
    ps = factor(n)
    for p in ps:
        if n % (p * p) == 0:
            return 0
    return -1 if len(ps) % 2 else 1


def phi(n: int) -> int:
    z = n
    for p in factor(n):
        z = z // p * (p - 1)
    return z


def divisors(n: int) -> list[int]:
    ds = [1]
    for p in factor(n):
        ds += [d * p for d in list(ds)]
    return sorted(ds)


def tau(n: int) -> int:
    # checker inputs for this function are squarefree
    return len(divisors(n))


def delta_p(p: int, M: int) -> float:
    return (1.0 if M % p == 0 else 0.0) - 1.0 / (p - 1)


def delta_a(a: int, M: int) -> float:
    z = 1.0
    for p in factor(a):
        z *= delta_p(p, M)
    return z


# 1. Exact active-subset identity.
active_cases = 0
for q in range(3, 180):
    if mu(q) == 0:
        continue
    for M in range(1, 220):
        lhs = mu(q) * ((1.0 if M % q == 0 else 0.0) - 1.0 / phi(q))
        rhs = 0.0
        for a in divisors(q):
            if a == 1:
                continue
            b = q // a
            rhs += mu(a) * delta_a(a, M) * mu(b) / phi(b)
        if abs(lhs - rhs) > 1e-10:
            raise AssertionError(("active identity", q, M, lhs, rhs))
        active_cases += 1


# 2. Exact zero mean and L1 norm over reduced j mod a.
mean_zero_cases = 0
for a in range(3, 140):
    if mu(a) == 0:
        continue
    for N in range(1, 25):
        for u in range(1, 25):
            if math.gcd(N * u, a) != 1:
                continue
            vals = [delta_a(a, N - r * u) for r in range(a) if math.gcd(r, a) == 1]
            if abs(sum(vals)) > 1e-10:
                raise AssertionError(("mean zero", a, N, u, sum(vals)))
            l1 = sum(abs(v) for v in vals)
            bound = 2 ** len(factor(a))
            if l1 > bound + 1e-10:
                raise AssertionError(("l1", a, N, u, l1, bound))
            mean_zero_cases += 1


# 3. Endpoint discrepancy with complementary coprimality mask.
# D(z) <= tau(b) * sum_{r units mod a} |Delta_a|.
discrepancy_cases = 0
for a in range(3, 52):
    if mu(a) == 0:
        continue
    for b in range(1, 36):
        if mu(b) == 0 or math.gcd(a, b) != 1:
            continue
        for N in (1, 5):
            for u in (1, 7):
                if math.gcd(N * u, a * b) != 1:
                    continue
                l1 = sum(
                    abs(delta_a(a, N - r * u))
                    for r in range(a)
                    if math.gcd(r, a) == 1
                )
                bound = tau(b) * l1 + 1e-10
                total = 0.0
                for z in range(1, 2 * a * max(b, 1) + 5):
                    j = z
                    if math.gcd(j, a * b) == 1:
                        total += delta_a(a, N - j * u)
                    if abs(total) > bound + 1e-9:
                        raise AssertionError(("discrepancy", a, b, N, u, z, total, bound))
                discrepancy_cases += 1


# 4. Log-derivative / Ramare-style exact identity.
ramare_cases = 0
for q in range(2, 300):
    if mu(q) == 0:
        continue
    lhs = mu(q) * math.log(q)
    rhs = -sum(mu(q // p) * math.log(p) for p in factor(q))
    if abs(lhs - rhs) > 1e-10:
        raise AssertionError(("ramare", q, lhs, rhs))
    ramare_cases += 1


# 5. Complement parity identity on squarefree M.
complement_cases = 0
for M in range(6, 250):
    if mu(M) == 0:
        continue
    for q in divisors(M):
        m = M // q
        if mu(m) != mu(M) * mu(q):
            raise AssertionError(("complement", M, q, m, mu(M), mu(q), mu(m)))
        complement_cases += 1

# 6. Primitive-conductor character-count decomposition for odd squarefree q.
def phi_star_squarefree(n: int) -> int:
    z = 1
    for p in factor(n):
        z *= p - 2
    return z

character_count_cases = 0
for q in range(3, 500, 2):
    if mu(q) == 0:
        continue
    total = sum(phi_star_squarefree(a) for a in divisors(q) if a > 1)
    if total != phi(q) - 1:
        raise AssertionError(("primitive character count", q, total, phi(q) - 1))
    character_count_cases += 1

print("G739 EXACT DIAGNOSTICS PASS")
print("active_subset_identity_cases", active_cases)
print("reduced_j_mean_zero_cases", mean_zero_cases)
print("coprimality_discrepancy_cases", discrepancy_cases)
print("ramare_identity_cases", ramare_cases)
print("complement_parity_cases", complement_cases)
print("primitive_character_count_cases", character_count_cases)
print("finite checks are diagnostic only")
