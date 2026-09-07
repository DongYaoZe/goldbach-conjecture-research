import cmath
import math


def primes_upto(n):
    sieve = bytearray(b"\x01") * (n + 1)
    if n >= 0:
        sieve[0] = 0
    if n >= 1:
        sieve[1] = 0
    for p in range(2, int(n ** 0.5) + 1):
        if sieve[p]:
            count = (n - p * p) // p + 1
            sieve[p * p:n + 1:p] = b"\x00" * count
    return [i for i in range(2, n + 1) if sieve[i]]


def distinct_prime_factors(n):
    out = []
    p = 2
    while p * p <= n:
        if n % p == 0:
            out.append(p)
            while n % p == 0:
                n //= p
        p += 1
    if n > 1:
        out.append(n)
    return out


def primitive_root_prime(p):
    fac = distinct_prime_factors(p - 1)
    for g in range(2, p):
        if all(pow(g, (p - 1) // ell, p) != 1 for ell in fac):
            return g
    raise RuntimeError("primitive root not found")


def diagnostic(d, beta=0.575):
    P = max(10, int(d ** beta))
    assert 2 * P < d
    ps = [p for p in primes_upto(2 * P) if p >= P]
    M = len(ps)
    assert M > 0

    # Direct residue-product count and centered variance.
    F = [0] * d
    for p1 in ps:
        for p2 in ps:
            F[(p1 * p2) % d] += 1
    mean = (M * M) / (d - 1)
    V_res = sum((F[r] - mean) ** 2 for r in range(1, d))

    # All multiplicative characters through a primitive-root coordinate.
    g = primitive_root_prime(d)
    D = d - 1
    logmap = {}
    x = 1
    for e in range(D):
        logmap[x] = e
        x = (x * g) % d
    exps = [logmap[p] for p in ps]

    mags = []
    for j in range(1, D):
        z = sum(cmath.exp(2j * math.pi * j * e / D) for e in exps)
        mags.append(abs(z))
    V_char = sum(a ** 4 for a in mags) / D

    # Numerical agreement of the two exact formulas.
    rel = abs(V_res - V_char) / max(1.0, abs(V_res))
    assert rel < 1e-9, (d, V_res, V_char, rel)

    counts = [sum(a >= c * math.sqrt(M) for a in mags) for c in (1, 2, 3)]
    return {
        "d": d,
        "P": P,
        "M": M,
        "H_proxy": P * P / d,
        "V_over_M2": V_char / (M * M),
        "spec_ge_1sqrtM": counts[0],
        "spec_ge_2sqrtM": counts[1],
        "spec_ge_3sqrtM": counts[2],
        "max_over_sqrtM": max(mags) / math.sqrt(M),
        "residue_character_relerr": rel,
    }


def main():
    expected = {
        1009: (53, 12, 1.885),
        2003: (79, 16, 1.903),
        4001: (117, 21, 1.851),
    }
    for d in (1009, 2003, 4001):
        row = diagnostic(d)
        P0, M0, ratio0 = expected[d]
        assert row["P"] == P0
        assert row["M"] == M0
        assert abs(row["V_over_M2"] - ratio0) < 0.002
        print(row)
    print("G935 CHECKER: PASS")


if __name__ == "__main__":
    main()
