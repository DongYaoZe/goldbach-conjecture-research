from math import gcd


def mobius_squarefree(n: int):
    """Return mu(n) if n is squarefree, else None."""
    if n <= 0:
        return None
    x = n
    p = 2
    parity = 0
    while p * p <= x:
        if x % p == 0:
            x //= p
            parity ^= 1
            if x % p == 0:
                return None
            while x % p == 0:
                x //= p
        p += 1 if p == 2 else 2
    if x > 1:
        parity ^= 1
    return -1 if parity else 1


def liouville(n: int):
    if n <= 0:
        raise ValueError(n)
    x = n
    omega = 0
    p = 2
    while p * p <= x:
        while x % p == 0:
            x //= p
            omega += 1
        p += 1 if p == 2 else 2
    if x > 1:
        omega += 1
    return -1 if omega & 1 else 1


def divisors(n: int):
    out = []
    for d in range(1, int(n ** 0.5) + 1):
        if n % d == 0:
            out.append(d)
            if d * d != n:
                out.append(n // d)
    return out


cases = 0
cross_nontrivial = 0
compressed_nontrivial = 0
max_u = 1
max_v = 1

# Exact finite diagnostics on small affine fibres.  These checks do not prove
# the asymptotic estimates in RESULT.md; they only guard the algebra.
for a in range(1, 10):
    for c2 in range(5, 100):
        if gcd(a, c2) != 1:
            continue
        for k in range(1, 35):
            for E in range(1, 75):
                if gcd(a, E) != 1 or gcd(E, c2) != 1:
                    continue
                rem = c2 - k * E
                if rem <= 0 or rem % a:
                    continue
                n = rem // a
                if gcd(n, c2) != 1 or gcd(k, n) != 1:
                    continue
                muE = mobius_squarefree(E)
                mun = mobius_squarefree(n)
                if muE is None or mun is None:
                    continue

                for r in range(-12, 13):
                    if r == 0:
                        continue
                    Ep = E + a * r
                    np = n - k * r
                    if Ep <= 0 or np <= 0:
                        continue
                    if k * Ep + a * np != c2:
                        raise AssertionError("shifted endpoint equation failed")
                    if gcd(a, Ep) != 1 or gcd(Ep, c2) != 1 or gcd(np, c2) != 1:
                        continue
                    muEp = mobius_squarefree(Ep)
                    munp = mobius_squarefree(np)
                    if muEp is None or munp is None:
                        continue

                    # Basic determinant / same-side gcd identities.
                    assert E * np - Ep * n == -c2 * r
                    gE = gcd(E, Ep)
                    gn = gcd(n, np)
                    assert r % gE == 0
                    assert r % gn == 0

                    # New cross-gcd congruence structure.
                    u = gcd(E, np)
                    v = gcd(Ep, n)
                    max_u = max(max_u, u)
                    max_v = max(max_v, v)
                    if u > 1 or v > 1:
                        cross_nontrivial += 1

                    assert (c2 - a * k * r) % u == 0
                    assert (c2 + a * k * r) % v == 0
                    assert gcd(u, a * c2 * k) == 1
                    assert gcd(v, a * c2 * k) == 1

                    # Every divisor of a cross gcd determines simultaneous
                    # residue conditions in t/E and r because a*k is a unit.
                    for g in divisors(u):
                        assert gcd(g, a * k) == 1
                        assert (a * k * r - c2) % g == 0
                        assert E % g == 0
                    for g in divisors(v):
                        assert gcd(g, a * k) == 1
                        assert (a * k * r + c2) % g == 0
                        assert Ep % g == 0

                    # Stronger exact cross-Liouville compression.  Each physical
                    # endpoint is squarefree, hence mu=lambda there; complete
                    # multiplicativity of lambda absorbs common cross primes.
                    M = E * np
                    Mp = Ep * n
                    assert Mp - M == c2 * r
                    assert muE * muEp * mun * munp == liouville(M) * liouville(Mp)
                    assert liouville(M) * liouville(Mp) == liouville(M) * liouville(M + c2 * r)

                    # Exact cross-pair compression of the four Mobius signs.
                    assert E % u == 0 and np % u == 0
                    assert Ep % v == 0 and n % v == 0
                    X = (E // u) * (np // u)
                    Y = (Ep // v) * (n // v)
                    muX = mobius_squarefree(X)
                    muY = mobius_squarefree(Y)
                    assert muX is not None and muY is not None
                    assert muE * muEp * mun * munp == muX * muY
                    assert u * u * X - v * v * Y == -c2 * r
                    assert gcd(X, Y) <= gE * gn
                    assert (gE * gn) % gcd(X, Y) == 0

                    # In the unique-residue j picture, the X-step is the
                    # macroscopic progression step E*E'/u^2 (up to sign).
                    # Algebraically this follows by replacing k by k+a.
                    kp = k + a
                    rem2 = c2 - kp * E
                    rem2p = c2 - kp * Ep
                    if rem2 > 0 and rem2p > 0 and rem2 % a == 0 and rem2p % a == 0:
                        n2 = rem2 // a
                        n2p = rem2p // a
                        if gcd(E, n2p) == u and gcd(Ep, n2) == v:
                            X2 = (E // u) * (n2p // u)
                            Y2 = (Ep // v) * (n2 // v)
                            assert X2 - X == -(E * Ep) // (u * u)
                            assert Y2 - Y == -(E * Ep) // (v * v)
                            compressed_nontrivial += 1

                    cases += 1

assert cases > 1000
assert cross_nontrivial > 0
assert compressed_nontrivial > 0
print("G681 exact affine/cross-gcd checks: PASS")
print("populated squarefree endpoint cases:", cases)
print("nontrivial cross-gcd cases:", cross_nontrivial)
print("j-step compression checks:", compressed_nontrivial)
print("max sampled cross gcds u,v:", max_u, max_v)
