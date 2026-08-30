from math import gcd, prod


def factor(n):
    f = {}
    x = n
    p = 2
    while p * p <= x:
        while x % p == 0:
            f[p] = f.get(p, 0) + 1
            x //= p
        p += 1
    if x > 1:
        f[x] = f.get(x, 0) + 1
    return f


def mu(n):
    f = factor(n)
    if any(e > 1 for e in f.values()):
        return 0
    return -1 if len(f) % 2 else 1


def divisors(n):
    ds = [1]
    for p, e in factor(n).items():
        ds = [d * (p ** j) for d in ds for j in range(e + 1)]
    return sorted(ds)


def pplus(n):
    return max(factor(n), default=1)


def radical(n):
    return prod(factor(n).keys()) if n > 1 else 1


def c_R(q, R):
    if pplus(q) > R:
        return 0
    return sum(mu(s) for s in divisors(q) if s <= R)


def support_checks():
    for R in (3, 5, 7, 10, 13):
        for q in range(2, 400):
            c = c_R(q, R)
            if q <= R:
                assert c == 0, ("low-q", R, q, c)
            if c != 0:
                assert pplus(q) <= R, ("smooth-support", R, q, c)
                assert radical(q) > R, ("rad-support", R, q, c, radical(q))


def actual_modulus_checks():
    # Check the exact gcd split and residue-class description of
    # d*k + q*m = N for many small fixed targets.
    for N in range(8, 100, 2):
        for q in range(2, N):
            for d in range(1, N):
                g = gcd(d, q)
                a = d // g
                b = q // g
                sols = []
                for m in range(1, N // q + 1):
                    rem = N - q * m
                    if rem > 0 and rem % d == 0:
                        k = rem // d
                        if k >= 1:
                            sols.append((m, k))
                if sols:
                    assert N % g == 0, ("g-divides-N", N, q, d, g, sols)
                    assert gcd(a, b) == 1
                    invb = pow(b, -1, a) if a > 1 else 0
                    r = ((N // g) * invb) % a if a > 1 else 0
                    for m, k in sols:
                        if a > 1:
                            assert m % a == r, ("residue", N, q, d, g, a, b, r, m, k)
                        assert a * k + b * m == N // g
                else:
                    # If g does not divide N, no solution is possible.
                    if N % g != 0:
                        continue


def gcd_partition_checks():
    # Each d belongs to exactly one g=(d,q); parameterization d=g*a has
    # gcd(a,q/g)=1, so no overlap/double counting occurs.
    for q in range(2, 150):
        seen = set()
        for d in range(1, 300):
            g = gcd(d, q)
            a = d // g
            assert q % g == 0
            assert gcd(a, q // g) == 1
            key = (g, a)
            assert key not in seen
            seen.add(key)
            assert g * a == d


def live_squarefree_example_checks():
    # Finite examples of the structural live band: q squarefree, q>R,
    # P+(q)<=R, rad(q)>R, and c_R(q) != 0.
    examples = []
    for R in (5, 7, 11, 13, 17, 19):
        for q in range(R + 1, 3 * R + 1):
            if mu(q) != 0 and c_R(q, R) != 0:
                examples.append((R, q, c_R(q, R)))
                break
    assert len(examples) == 6, examples
    print("live squarefree examples:", examples)


if __name__ == "__main__":
    support_checks()
    actual_modulus_checks()
    gcd_partition_checks()
    live_squarefree_example_checks()
    print("PASS: q-support, actual-modulus congruence, and gcd partition checks")
