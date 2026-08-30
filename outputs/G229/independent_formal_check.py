from fractions import Fraction
from collections import defaultdict

MAX_Y = 650
R_VALUES = [Fraction(n, 2) for n in range(2, 81)]  # 1, 1.5, ..., 40


def sieve_spf(n):
    spf = list(range(n + 1))
    for i in range(2, int(n ** 0.5) + 1):
        if spf[i] == i:
            for j in range(i * i, n + 1, i):
                if spf[j] == j:
                    spf[j] = i
    return spf


SPF = sieve_spf(2500)


def factor(n):
    out = []
    while n > 1:
        p = SPF[n]
        e = 0
        while n % p == 0:
            n //= p
            e += 1
        out.append((p, e))
    return out


def primes_of(n):
    return [p for p, _ in factor(n)]


def rad(n):
    r = 1
    for p, _ in factor(n):
        r *= p
    return r


def squarefree_divisors_from_primes(ps):
    ds = [1]
    for p in ps:
        ds += [d * p for d in list(ds)]
    return ds


def sf_divisors(n):
    return squarefree_divisors_from_primes(primes_of(n))


def mu_sf(d):
    if d == 1:
        return 1
    return -1 if len(primes_of(d)) % 2 else 1


def mobius(n):
    if n == 1:
        return 1
    fs = factor(n)
    if any(e > 1 for _, e in fs):
        return 0
    return -1 if len(fs) % 2 else 1


def is_prime_power(n):
    if n <= 1:
        return None
    fs = factor(n)
    if len(fs) != 1:
        return None
    return fs[0][0]


def zero_vec():
    return defaultdict(Fraction)


def logvec(n):
    v = zero_vec()
    for p, e in factor(n):
        v[p] += Fraction(e)
    return v


def vec_add(dst, src, scale=Fraction(1)):
    scale = Fraction(scale)
    for p, a in src.items():
        dst[p] += scale * a
        if dst[p] == 0:
            del dst[p]


def vec_scaled(src, scale):
    out = zero_vec()
    vec_add(out, src, scale)
    return out


def vec_eq(a, b):
    return dict(a) == dict(b)


def q_direct(y, R):
    D = rad(y)
    out = zero_vec()
    for c in sf_divisors(D):
        if Fraction(c) > R:
            vec_add(out, logvec(y // c), mu_sf(c))
    return out


def q_one_toggle(y, R, p):
    D = rad(y)
    assert D % p == 0
    out = zero_vec()
    for m in sf_divisors(D // p):
        if Fraction(m) <= R < Fraction(p * m):
            vec_add(out, logvec(y // (p * m)), -mu_sf(m))
    tail = sum(mu_sf(m) for m in sf_divisors(D // p) if Fraction(m) > R)
    if tail:
        out[p] += Fraction(tail)
        if out[p] == 0:
            del out[p]
    return out


def q_two_toggle(y, R, p, q):
    D = rad(y)
    assert p != q and D % p == 0 and D % q == 0
    out = zero_vec()
    for m in sf_divisors(D // p):
        if Fraction(m) <= R < Fraction(p * m):
            vec_add(out, logvec(y // (p * m)), -mu_sf(m))
    residual = sum(
        mu_sf(n)
        for n in sf_divisors(D // (p * q))
        if Fraction(n) <= R < Fraction(q * n)
    )
    if residual:
        out[p] -= Fraction(residual)
        if out[p] == 0:
            del out[p]
    return out


def kappa_R(c, R):
    return sum(1 for p in primes_of(c) if Fraction(c // p) <= R)


def q_symmetric(y, R):
    D = rad(y)
    ps = primes_of(D)
    k = len(ps)
    assert k >= 2
    out = zero_vec()
    for c in sf_divisors(D):
        if Fraction(c) <= R:
            continue
        kap = kappa_R(c, R)
        if kap == 0:
            continue
        coeff = Fraction(mu_sf(c) * kap, k)
        vec_add(out, logvec(y // c), coeff)
        vec_add(out, logvec(D // c), coeff * Fraction(1, k - 1))
    return out


def crossing_sets(y, R, p, q):
    D = rad(y)
    first = []
    second = []
    for m in sf_divisors(D // p):
        if Fraction(m) <= R < Fraction(p * m):
            first.append(p * m)
    for n in sf_divisors(D // (p * q)):
        if Fraction(n) <= R < Fraction(q * n):
            second.append(q * n)
    return first, second


def expected_prime_power(y, R):
    fs = factor(y)
    if len(fs) != 1:
        return None
    p, e = fs[0]
    if Fraction(p) <= R:
        return zero_vec()
    return vec_scaled(logvec(p), -(e - 1))


def expected_lambda(n):
    p = is_prime_power(n)
    if p is None:
        return zero_vec()
    return logvec(p)


def centered_stop(y, R):
    assert y > 1 and mobius(y) != 0 and Fraction(y) > R
    ps = primes_of(y)
    prod = 1
    j = None
    for idx, p in enumerate(ps, 1):
        prev = prod
        prod *= p
        if Fraction(prod) > R:
            j = idx
            cstar = prod
            pj = p
            assert Fraction(prev) <= R < Fraction(cstar)
            break
    assert j is not None
    h = y // cstar
    return j, cstar, pj, h


def check_all():
    pair_checks = 0
    sym_checks = 0
    trichotomy_checks = 0
    collar_checks = 0
    centered_checks = 0
    kappa_checks = 0

    # omega=0 endpoint
    for R in R_VALUES:
        assert vec_eq(q_direct(1, R), zero_vec())

    for y in range(2, MAX_Y + 1):
        D = rad(y)
        ps = primes_of(D)
        k = len(ps)
        for R in R_VALUES:
            direct = q_direct(y, R)

            # omega=1 / repeated-prime exception
            if k == 1:
                assert vec_eq(direct, expected_prime_power(y, R)), ("primepower", y, R, direct)
            else:
                # Every fixed ordered pair is legal and gives the same pointwise coefficient.
                for p in ps:
                    one = q_one_toggle(y, R, p)
                    assert vec_eq(direct, one), ("one", y, R, p, direct, one)
                for p in ps:
                    for q in ps:
                        if p == q:
                            continue
                        two = q_two_toggle(y, R, p, q)
                        assert vec_eq(direct, two), ("two", y, R, p, q, direct, two)
                        pair_checks += 1

                # canonical least/second-least and largest/second-largest
                assert vec_eq(direct, q_two_toggle(y, R, ps[0], ps[1]))
                assert vec_eq(direct, q_two_toggle(y, R, ps[-1], ps[-2]))

                sym = q_symmetric(y, R)
                assert vec_eq(direct, sym), ("sym", y, R, direct, sym)
                sym_checks += 1

                # least-prime trichotomy
                p1, p2 = ps[0], ps[1]
                if Fraction(p1) > R:
                    expected = vec_scaled(logvec(y), -1)
                    assert vec_eq(direct, expected), ("rough", y, R, direct, expected)
                elif Fraction(p2) > R:
                    expected = vec_scaled(logvec(p1), -1)
                    assert vec_eq(direct, expected), ("one-small", y, R, direct, expected)
                else:
                    first, second = crossing_sets(y, R, p1, p2)
                    for c in first + second:
                        assert Fraction(c) <= R * R, ("small-collar", y, R, c)
                trichotomy_checks += 1

            # crossing multiplicity, uniqueness, and largest-prime claim
            for c in sf_divisors(D):
                if Fraction(c) <= R:
                    continue
                kap = kappa_R(c, R)
                if kap == 0:
                    continue
                if kap >= 2:
                    assert Fraction(c) <= R * R, ("kappa>=2", y, R, c, kap)
                if Fraction(c) > R * R:
                    crossing = [p for p in primes_of(c) if Fraction(c // p) <= R]
                    assert len(crossing) == 1, ("unique", y, R, c, crossing)
                    assert crossing[0] == max(primes_of(c)), ("largest", y, R, c, crossing)
                kappa_checks += 1

            # giant-prime / low-radical collar for every eligible prime factor
            for p, e in factor(y):
                if Fraction(p) <= R:
                    continue
                s = y // (p ** e)
                if Fraction(rad(s)) <= R:
                    if s == 1:
                        expected = vec_scaled(logvec(p), -(e - 1))
                    else:
                        expected = vec_scaled(expected_lambda(s), -1)
                    assert vec_eq(direct, expected), ("collar", y, R, p, e, s, direct, expected)
                    collar_checks += 1

            # centered squarefree Buchstab stop
            if mobius(y) != 0 and Fraction(y) > R:
                j, cstar, pj, h = centered_stop(y, R)
                assert Fraction(cstar // pj) <= R < Fraction(cstar)
                assert mobius(y) == ((-1) ** j) * mobius(h)
                if h > 1:
                    assert min(primes_of(h)) > pj
                centered_checks += 1

    # Explicit fixed-boundary witness showing residual mu(h) cannot be a function of c_* alone.
    R = Fraction(10)
    j1, c1, p1, h1 = centered_stop(154, R)   # 2*7 | 11
    j2, c2, p2, h2 = centered_stop(2002, R)  # 2*7 | 11*13
    assert (j1, c1, p1) == (j2, c2, p2) == (2, 14, 7)
    assert mobius(h1) == -1 and mobius(h2) == 1
    assert mobius(154) != mobius(2002)

    print("G229 independent formal checker: PASS")
    print(f"ordered pair checks: {pair_checks}")
    print(f"symmetric formula checks: {sym_checks}")
    print(f"least-prime trichotomy checks: {trichotomy_checks}")
    print(f"giant-prime/low-radical collar checks: {collar_checks}")
    print(f"crossing multiplicity incidences: {kappa_checks}")
    print(f"centered stopping checks: {centered_checks}")
    print("residual parity witness: R=10, c*=14, h=11 versus h=143")


if __name__ == "__main__":
    check_all()
