from itertools import product
from math import gcd, prod


def prime_factors_squarefree(n):
    ps = []
    p = 2
    while p * p <= n:
        if n % p == 0:
            n //= p
            if n % p == 0:
                raise ValueError("input is not squarefree")
            ps.append(p)
        p += 1
    if n > 1:
        ps.append(n)
    return ps


def divisors_squarefree(n):
    ds = [1]
    for p in prime_factors_squarefree(n):
        ds += [d * p for d in list(ds)]
    return sorted(ds)


def assignment_rows(q):
    ps = prime_factors_squarefree(q)
    for bits in product((0, 1), repeat=len(ps)):
        e = 1
        for bit, p in zip(bits, ps):
            if bit:
                e *= p
        d = q // e
        mu_e = (-1) ** sum(bits)
        yield d, e, bits, mu_e


def top_walsh(q, f):
    return sum(mu_e * f(d, e, bits)
               for d, e, bits, mu_e in assignment_rows(q))


def top_difference(q, f):
    ps = prime_factors_squarefree(q)
    k = len(ps)
    total = 0
    for d, e, bits, _ in assignment_rows(q):
        total += (-1) ** (k - sum(bits)) * f(d, e, bits)
    return total


def check_walsh_constant():
    cases = [1, 2, 3, 6, 10, 30, 42, 210, 2310]
    for q in cases:
        got = top_walsh(q, lambda d, e, bits: 1)
        want = 1 if q == 1 else 0
        assert got == want, (q, got, want)
    print("PASS Walsh constant cancellation", len(cases))


def check_top_difference():
    # Start at omega(q)>=2 so the synthetic linear terms are genuinely below top degree.
    cases = [6, 30, 210]
    for q in cases:
        k = len(prime_factors_squarefree(q))
        def f(d, e, bits):
            return (7
                    + sum((i + 2) * b for i, b in enumerate(bits))
                    + 11 * prod(bits))
        w = top_walsh(q, f)
        delta = top_difference(q, f)
        assert w == ((-1) ** k) * delta, (q, w, delta)
        assert w == ((-1) ** k) * 11, (q, w)
    print("PASS top Walsh finite-difference identity", len(cases))


def check_lower_degree_annihilation():
    cases = [6, 30, 210]
    for q in cases:
        k = len(prime_factors_squarefree(q))
        for omitted in range(k):
            def monomial(d, e, bits, omitted=omitted):
                return prod(bits[j] for j in range(k) if j != omitted)
            assert top_walsh(q, monomial) == 0, (q, omitted)
    print("PASS lower-degree assignment annihilation", len(cases))


def check_gram_row_identity():
    cases = [6, 30, 210, 2310, 30030]
    for c in cases:
        ds = divisors_squarefree(c)
        target = sum(1 / d for d in ds)
        for q in ds:
            row = sum(gcd(q, r) ** 2 / (q * r) for r in ds)
            assert abs(row - target) < 1e-12, (c, q, row, target)
    print("PASS two-dimensional divisor Gram row", len(cases))


def check_common_P_invariance():
    for c in [30, 210, 2310]:
        ds = divisors_squarefree(c)
        target = sum(1 / d for d in ds)
        for P in [1, 6, 35, 77]:
            for q in ds:
                m = 2 * P * q
                row = 0.0
                for r in ds:
                    n = 2 * P * r
                    row += gcd(m, n) ** 2 / (m * n)
                assert abs(row - target) < 1e-12, (c, P, q, row, target)
    print("PASS common-P Gram invariance")


def check_finite_box_intersections():
    cases = [(1000, 6, 10), (1000, 6, 15), (2000, 14, 21), (5000, 30, 42)]
    for X, m1, m2 in cases:
        l = m1 * m2 // gcd(m1, m2)
        exact = (X // l) ** 2
        one = sum(1 for x in range(1, X + 1) if x % m1 == 0 and x % m2 == 0)
        direct = one * one
        assert exact == direct, (X, m1, m2, exact, direct)
        n1 = (X // m1) ** 2
        n2 = (X // m2) ** 2
        finite_rho = exact / ((n1 * n2) ** 0.5)
        model = gcd(m1, m2) ** 2 / (m1 * m2)
        assert abs(finite_rho - model) < 0.03, (X, m1, m2, finite_rho, model)
    print("PASS finite-box pair-lattice intersections", len(cases))


if __name__ == "__main__":
    check_walsh_constant()
    check_top_difference()
    check_lower_degree_annihilation()
    check_gram_row_identity()
    check_common_P_invariance()
    check_finite_box_intersections()
    print("G885_CHECKER=PASS")
