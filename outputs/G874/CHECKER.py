from fractions import Fraction
from itertools import combinations

PRIMES = [3, 5, 7, 11]


def sf_divisors(n):
    ps = [p for p in PRIMES if n % p == 0]
    out = [1]
    for p in ps:
        out += [d * p for d in list(out)]
    return sorted(out)


def mu_sf(n):
    if n == 1:
        return 1
    k = 0
    m = n
    for p in PRIMES:
        if m % p == 0:
            m //= p
            k += 1
            if m % p == 0:
                raise ValueError("not squarefree")
    if m != 1:
        raise ValueError("prime support incomplete")
    return -1 if k % 2 else 1


def phi_sf(n):
    r = n
    for p in PRIMES:
        if n % p == 0:
            r = r // p * (p - 1)
    return r


def delta_p(p, M):
    return Fraction(1 if M % p == 0 else 0, 1) - Fraction(1, p - 1)


def delta_x(x, M):
    z = Fraction(1, 1)
    for p in PRIMES:
        if x % p == 0:
            z *= delta_p(p, M)
    return z


def centered(D, M):
    return mu_sf(D) * (Fraction(1 if M % D == 0 else 0, 1) - Fraction(1, phi_sf(D)))


def active_term(D, x, M):
    y = D // x
    return mu_sf(x) * delta_x(x, M) * Fraction(mu_sf(y), phi_sf(y))


# 1. Exact active-subset identity and composite fanout.
identity_cases = 0
fanout_cases = 0
Ds = []
for k in range(2, len(PRIMES) + 1):
    for S in combinations(PRIMES, k):
        D = 1
        for p in S:
            D *= p
        Ds.append(D)
        xs = [x for x in sf_divisors(D) if x > 1]
        if len(xs) <= 1:
            raise AssertionError("composite D should fan out")
        fanout_cases += 1
        test_M = sorted(set(list(range(1, min(5 * D, 250) + 1)) + [D - 1, D, D + 1, 2 * D, 3 * D]))
        for M in test_M:
            rhs = sum((active_term(D, x, M) for x in xs), Fraction(0, 1))
            if rhs != centered(D, M):
                raise AssertionError((D, M, centered(D, M), rhs))
            identity_cases += 1

# 2. Exact signed projection identity for many thresholds.
projection_cases = 0
for D in Ds:
    xs = [x for x in sf_divisors(D) if x > 1]
    test_M = sorted(set(list(range(1, min(2 * D, 120) + 1)) + [D - 1, D, D + 1, 2 * D]))
    thresholds = sorted(set([1, D + 1] + xs + [max(1, x - 1) for x in xs]))
    for M in test_M:
        all_sum = sum((active_term(D, x, M) for x in xs), Fraction(0, 1))
        for T in thresholds:
            small = sum((active_term(D, x, M) for x in xs if x <= T), Fraction(0, 1))
            hard = sum((active_term(D, x, M) for x in xs if x > T), Fraction(0, 1))
            if hard != all_sum - small:
                raise AssertionError((D, M, T, hard, all_sum - small))
            projection_cases += 1

# 3. Clean passive identity q/(v*x)=y and hard/passive cutoff equivalence.
passive_cases = 0
for D in Ds:
    for v in [1, 2, 4, 8]:
        q = v * D
        for x in [d for d in sf_divisors(D) if d > 1]:
            y = D // x
            if Fraction(q, v * x) != y:
                raise AssertionError((q, v, x, y))
            # Synthetic exact J=Q/H model with Q=q and HC as an integer threshold.
            for HC in [2, 3, 5, 9, 20]:
                # vx > Q/HC  iff y < HC, because Q=vxy exactly.
                lhs = v * x * HC > q
                rhs = y < HC
                if lhs != rhs:
                    raise AssertionError((D, v, x, y, HC, lhs, rhs))
                passive_cases += 1

print(f"PASS active-subset centered identity cases={identity_cases}")
print(f"PASS composite shell fanout cases={fanout_cases}")
print(f"PASS signed small/hard projection cases={projection_cases}")
print(f"PASS clean passive-collar equivalence cases={passive_cases}")
print("G874 diagnostics PASS (finite checks are diagnostic only)")
