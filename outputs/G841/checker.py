from __future__ import annotations

import cmath
import math
import random


def squarefree(n: int) -> bool:
    p = 2
    while p * p <= n:
        if n % (p * p) == 0:
            return False
        p += 1
    return True


def phi(n: int) -> int:
    out = n
    p = 2
    m = n
    while p * p <= m:
        if m % p == 0:
            out -= out // p
            while m % p == 0:
                m //= p
        p += 1
    if m > 1:
        out -= out // m
    return out


def mobius_table(nmax: int) -> list[int]:
    mu = [1] * (nmax + 1)
    is_prime = [True] * (nmax + 1)
    primes = []
    mu[0] = 0
    for n in range(2, nmax + 1):
        if is_prime[n]:
            primes.append(n)
            mu[n] = -1
        for p in primes:
            if n * p > nmax:
                break
            is_prime[n * p] = False
            if n % p == 0:
                mu[n * p] = 0
                break
            mu[n * p] = -mu[n]
    return mu


def primes_between(lo: int, hi: int) -> list[int]:
    sieve = [True] * (hi + 1)
    sieve[:2] = [False, False]
    for p in range(2, int(hi ** 0.5) + 1):
        if sieve[p]:
            for m in range(p * p, hi + 1, p):
                sieve[m] = False
    return [p for p in range(max(2, lo), hi + 1) if sieve[p]]


def primitive_residues(s: int) -> list[int]:
    if s == 1:
        return [0]
    return [h for h in range(s) if math.gcd(h, s) == 1]


def e_s(x: int, s: int) -> complex:
    if s == 1:
        return 1.0 + 0.0j
    return cmath.exp(2j * math.pi * (x % s) / s)


def check_fixed_s_channel(seed: int = 841, trials: int = 400) -> float:
    rng = random.Random(seed)
    sf = [s for s in range(1, 31) if squarefree(s)]
    worst_ratio = 0.0
    for _ in range(trials):
        s = rng.choice(sf)
        candidates = [a for a in range(1, 25) if math.gcd(a, s) == 1]
        a = rng.choice(candidates)
        q0 = rng.randrange(1, 40)
        J = rng.randrange(4, 35)
        x = [complex(rng.uniform(-2, 2), rng.uniform(-2, 2)) for _ in range(J)]
        hs = primitive_residues(s)
        lhs = 0.0
        for h in hs:
            F = 0j
            for j, z in enumerate(x):
                q = q0 + a * j
                if math.gcd(s, q) == 1:
                    F += z * e_s(-h * j, s)
            lhs += abs(F) ** 2
        M = sum(z for j, z in enumerate(x) if math.gcd(s, q0 + a * j) == 1)
        rhs = abs(M) ** 2 / phi(s)
        if lhs + 1e-9 < rhs:
            raise AssertionError((s, a, q0, J, lhs, rhs))
        if lhs > 0:
            worst_ratio = max(worst_ratio, rhs / lhs)

        # Check the exact reparametrization and Ramanujan-average identity.
        if s > 1:
            inva = pow(a, -1, s)
            Fvals = []
            Tvals = []
            for h in hs:
                F = sum(
                    z * e_s(-h * j, s)
                    for j, z in enumerate(x)
                    if math.gcd(s, q0 + a * j) == 1
                )
                t = (-h * inva) % s
                T = sum(
                    z * e_s(t * (q0 + a * j), s)
                    for j, z in enumerate(x)
                    if math.gcd(s, q0 + a * j) == 1
                )
                phase = e_s(h * inva * q0, s)
                if abs(F - phase * T) > 1e-8:
                    raise AssertionError("affine Fourier reparametrization failed")
                Fvals.append(F)
                Tvals.append(T)
            mu_s = (-1) ** sum(1 for p in range(2, s + 1) if s % p == 0 and all(p % d for d in range(2, int(p ** 0.5) + 1)))
            if abs(sum(Tvals) - mu_s * M) > 1e-8:
                raise AssertionError("Ramanujan primitive-frequency average failed")
    return worst_ratio


def check_prime_modulus_lower_bound(X: int = 6000, K: int = 12, s: int = 6) -> tuple[float, float, int]:
    # Hard dyadic window [X,2X); this only diagnoses the finite Cauchy lower bound.
    A = X // K
    nmax = 2 * X
    mu = mobius_table(nmax)
    ps = [p for p in primes_between(A, 2 * A) if math.gcd(p, s) == 1]
    hs = primitive_residues(s)
    if not ps or not hs:
        raise AssertionError("empty finite diagnostic family")

    # Raw fixed-s Fourier energy over the selected prime moduli.
    energy = 0.0
    for p in ps:
        for u in range(1, p):
            if math.gcd(u, p) != 1:
                continue
            js = range(max(0, (X - u + p - 1) // p), (2 * X - u + p - 1) // p)
            for h in hs:
                F = 0j
                for j in js:
                    n = u + p * j
                    if X <= n < 2 * X and math.gcd(n, s) == 1:
                        F += mu[n] * e_s(-h * j, s)
                energy += abs(F) ** 2

    M = sum(mu[n] for n in range(X, 2 * X) if math.gcd(n, s) == 1)

    # Prove the finite lower bound by choosing the strongest primitive twist t.
    T = {}
    for t in hs:
        T[t] = sum(mu[n] * e_s(t * n, s) for n in range(X, 2 * X) if math.gcd(n, s) == 1)
    tstar = max(hs, key=lambda t: abs(T[t]))
    # Exact Ramanujan average implies max_t |T_t| >= |M|/phi(s).
    if abs(T[tstar]) + 1e-8 < abs(M) / phi(s):
        raise AssertionError("twist-to-coprime-Mertens lower bound failed")

    selected_energy = 0.0
    cauchy_lower = 0.0
    for p in ps:
        h = (-tstar * p) % s
        if s > 1 and math.gcd(h, s) != 1:
            raise AssertionError("chosen h is not primitive")
        residue_sums = []
        for u in range(1, p):
            if math.gcd(u, p) != 1:
                continue
            S = 0j
            for n in range(X + ((u - X) % p), 2 * X, p):
                if math.gcd(n, s) == 1:
                    # This is the transformed q-variable twist.
                    S += mu[n] * e_s(tstar * n, s)
            residue_sums.append(S)
            selected_energy += abs(S) ** 2
        total = sum(residue_sums)
        cauchy_lower += abs(total) ** 2 / (p - 1)

    if selected_energy + 1e-8 < cauchy_lower:
        raise AssertionError("Cauchy prime-modulus lower bound failed")
    if energy + 1e-8 < selected_energy:
        raise AssertionError("full primitive Fourier energy should dominate selected twist")

    return energy, cauchy_lower, len(ps)


if __name__ == "__main__":
    ratio = check_fixed_s_channel()
    energy, lower, npr = check_prime_modulus_lower_bound()
    print("PASS - G841 finite diagnostics")
    print(f"fixed-s randomized channel cases: 400; max rhs/lhs={ratio:.12f}")
    print(f"prime-modulus diagnostic primes: {npr}")
    print(f"full fixed-s Fourier energy: {energy:.6f}")
    print(f"selected-twist Cauchy lower bound: {lower:.6f}")
    print("Finite checks are diagnostic only; no infinite Goldbach claim is made.")
