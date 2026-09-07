from collections import defaultdict
from math import gcd


def is_prime(n):
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    f = 3
    while f * f <= n:
        if n % f == 0:
            return False
        f += 2
    return True


def one_case(d, A, B):
    assert is_prime(d)
    primes = [p for p in range(A, B + 1) if is_prime(p)]
    assert primes and max(primes) < d
    assert all(gcd(p, d) == 1 for p in primes)

    products = [p * q for p in primes for q in primes]
    pmin, pmax = min(products), max(products)
    # One extra unit safely covers the full product-difference quotient range.
    K = (pmax - pmin) // d + 1
    assert 2 * K + 1 < min(primes)

    c = defaultdict(int)
    for p in primes:
        for q in primes:
            c[p * q] += 1

    E = {}
    for k in range(-K, K + 1):
        E[k] = sum(v * c.get(n + k * d, 0) for n, v in c.items())

    T = sum(c.values())
    F = [0] * d
    for n, v in c.items():
        F[n % d] += v

    # d is prime, so phi(d)=d-1 and all products are units.
    phi = d - 1
    V = sum((F[r] - T / phi) ** 2 for r in range(1, d))
    shifted = sum(E.values()) - T * T / phi
    assert abs(V - shifted) < 1e-8 * max(1.0, abs(V), abs(shifted))

    # Zero shift: ordered products have multiplicity 1 on squares, 2 otherwise.
    expected_E0 = sum(v * v for v in c.values())
    assert E[0] == expected_E0

    max_nonzero_k_per_triple = 0
    checked = 0
    for p1 in primes:
        for p2 in primes:
            for q1 in primes:
                # Direct finite verification.
                admissible = [
                    k for k in range(-K, K + 1)
                    if k != 0 and (p1 * p2 - k * d) % q1 == 0
                ]
                max_nonzero_k_per_triple = max(max_nonzero_k_per_triple, len(admissible))
                assert len(admissible) <= 1

                # Symbolic residue representative agrees with the direct search.
                invd = pow(d, -1, q1)
                residue = (p1 * p2 * invd) % q1
                direct_all = [
                    k for k in range(-K, K + 1)
                    if (k - residue) % q1 == 0
                ]
                assert len(direct_all) <= 1
                assert admissible == [k for k in direct_all if k != 0]
                checked += 1

    return {
        "d": d,
        "prime_count": len(primes),
        "K": K,
        "E0": E[0],
        "max_nonzero_k_per_triple": max_nonzero_k_per_triple,
        "triples_checked": checked,
    }


def exponent_checks():
    # beta in (4/7,7/12): theta=2 beta-1 lies in (1/7,1/6),
    # while H/P exponent beta-1 is negative.
    assert abs((2 * (4 / 7) - 1) - 1 / 7) < 1e-15
    assert abs((2 * (7 / 12) - 1) - 1 / 6) < 1e-15
    for beta in (0.572, 0.575, 0.58):
        assert beta < 1
        assert 2 * beta - 1 > 0
        assert beta - 1 < 0


if __name__ == "__main__":
    exponent_checks()
    rows = [
        one_case(1009, 60, 100),
        one_case(2003, 80, 130),
        one_case(5003, 130, 190),
    ]
    for row in rows:
        print(row)
    print("ALL_G932_DIAGNOSTICS_PASSED")
