from collections import Counter
from math import gcd, log, pi, cos, sin

# Independent G233 finite audit.  Logarithms in Q_R are represented exactly
# as integer coefficients in the formal basis {log p}; floating logs are used
# only after the exact identities have already been checked.

MAXN = 650
PAIRN = 240
REAL_RS = [1.0, 1.5, 2.0, 2.5, 3.7, 5.0, 5.5, 7.25, 10.0, 10.5, 17.0, 29.5, 50.25]


def factor(n):
    if n < 1:
        raise ValueError(n)
    out = []
    d = 2
    m = n
    while d * d <= m:
        if m % d == 0:
            e = 0
            while m % d == 0:
                m //= d
                e += 1
            out.append((d, e))
        d = 3 if d == 2 else d + 2
    if m > 1:
        out.append((m, 1))
    return out


def divisors(n):
    ds = [1]
    for p, e in factor(n):
        ds = [d * p**j for d in ds for j in range(e + 1)]
    return sorted(ds)


def mu(n):
    if n == 1:
        return 1
    fs = factor(n)
    if any(e > 1 for _, e in fs):
        return 0
    return -1 if len(fs) % 2 else 1


def logvec(n):
    return Counter({p: e for p, e in factor(n)})


def lamvec(n):
    if n <= 1:
        return Counter()
    fs = factor(n)
    return Counter({fs[0][0]: 1}) if len(fs) == 1 else Counter()


def clean(v):
    return Counter({k: c for k, c in v.items() if c})


def add_scaled(dst, src, c=1):
    for k, v in src.items():
        dst[k] += c * v
        if dst[k] == 0:
            del dst[k]


def scaled(src, c):
    return clean(Counter({k: c * v for k, v in src.items()}))


def vec_value(v):
    return sum(c * log(p) for p, c in v.items())


def small_radical(n, R):
    s = 1
    for p, _ in factor(n):
        if p <= R:
            s *= p
    return s


def rough(n, R):
    if n == 1:
        return True
    return all(p > R for p, _ in factor(n))


def M(R, n):
    return sum(mu(d) for d in divisors(n) if d <= R)


def Q_direct(R, n):
    z = Counter()
    for d in divisors(n):
        if d > R:
            add_scaled(z, logvec(n // d), mu(d))
    return clean(z)


def Q_boundary(R, n):
    z = Counter()
    for m in divisors(n):
        if m > 1:
            add_scaled(z, lamvec(n // m), -M(R, m))
    return clean(z)


def Q_nonboundary_prediction(R, n):
    fs = factor(n)
    small = [(p, e) for p, e in fs if p <= R]
    large = [(p, e) for p, e in fs if p > R]
    s = 1
    for p, _ in small:
        s *= p
    if s > R:
        return None
    if not small:
        z = lamvec(n)
        add_scaled(z, logvec(n), -1)
        return clean(z)
    if len(small) == 1:
        if not large:
            return Counter()
        return Counter({small[0][0]: -1})
    return Counter()


def a_rough(R, n):
    return mu(n) if rough(n, R) else 0


def nu(R, n):
    return mu(n) if small_radical(n, R) <= R else 0


def selector_rhs(R, n):
    return sum(mu(s) * a_rough(R, n // s) for s in divisors(n) if s <= R)


def selector_nonzero_terms(R, n):
    return [(s, mu(s) * a_rough(R, n // s)) for s in divisors(n)
            if s <= R and mu(s) * a_rough(R, n // s) != 0]


def centered_predicate(R, y, S):
    # Only called on y>R and s_R(y)<=R, with S>0.
    q = vec_value(Q_direct(R, y))
    qg = q + S * mu(y)
    fs = factor(y)
    small = [(p, e) for p, e in fs if p <= R]
    if mu(y) <= 0:
        pred_positive = False
    elif not small:
        # Squarefree mu=+1 and y>R forces >=2 rough primes.
        pred_positive = S > log(y)
    elif len(small) == 1:
        ell = small[0][0]
        pred_positive = S > log(ell)
    else:
        pred_positive = True
    return qg, pred_positive


def exact_coefficient_checks():
    coeff = 0
    selector = 0
    real_endpoint = 0
    for R in REAL_RS:
        for n in range(1, MAXN + 1):
            qd = Q_direct(R, n)
            qb = Q_boundary(R, n)
            assert qd == qb, ("Q-boundary", R, n, qd, qb)
            if n <= R:
                assert not qd, ("n<=R", R, n, qd)
                real_endpoint += 1

            s = small_radical(n, R)
            if s <= R:
                pred = Q_nonboundary_prediction(R, n)
                assert pred is not None and qd == pred, ("trichotomy", R, n, s, qd, pred, factor(n))
                assert vec_value(qd) <= 1e-12, ("nonpositive", R, n, qd)
            coeff += 1

            lhs = nu(R, n)
            rhs = selector_rhs(R, n)
            assert lhs == rhs, ("selector", R, n, lhs, rhs, s, factor(n))
            nz = selector_nonzero_terms(R, n)
            if mu(n) != 0 and s <= R:
                assert nz == [(s, mu(n))], ("selector-unique", R, n, s, nz)
            else:
                # Repeated prime powers or boundary small radical: no nonzero term at all.
                assert nz == [], ("selector-zero-terms", R, n, s, nz, factor(n))
            selector += 1
    return coeff, selector, real_endpoint


def ordinary_negative_support_checks():
    checks = 0
    neg = 0
    for R in REAL_RS:
        q = [0.0] * (PAIRN + 1)
        sr = [1] * (PAIRN + 1)
        for n in range(1, PAIRN + 1):
            q[n] = vec_value(Q_direct(R, n))
            sr[n] = small_radical(n, R)
        for N in range(4, PAIRN + 1):
            for x in range(1, N):
                y = N - x
                if q[x] * q[y] < -1e-11:
                    neg += 1
                    assert sr[x] > R or sr[y] > R, ("negative-without-boundary", R, N, x, y, q[x], q[y], sr[x], sr[y])
                checks += 1
    return checks, neg


def centered_nonboundary_checks():
    checks = 0
    positives = 0
    for R in REAL_RS:
        for y in range(2, MAXN + 1):
            if not (y > R and small_radical(y, R) <= R):
                continue
            for S in [0.25, 0.75, 1.5, 3.0, 7.0]:
                qg, pred = centered_predicate(R, y, S)
                actual = qg > 1e-11
                assert actual == pred, ("centered-class", R, y, S, qg, pred, mu(y), factor(y))
                positives += int(actual)
                checks += 1
    # Explicit multi-small-prime complete-radical exception: not reducible to one tiny prime.
    R = 10.0
    y = 2 * 3 * 11 * 13
    assert y > R and small_radical(y, R) == 6 <= R and mu(y) == 1
    assert not Q_direct(R, y)
    assert vec_value(Q_direct(R, y)) + 1.0 * mu(y) > 0
    # Repeated-power attacks.
    assert Q_direct(10.0, 2**5 * 11) == Counter({2: -1})
    assert not Q_direct(10.0, 2**5 * 3**2 * 11)
    assert Q_direct(10.0, 11**3) == Counter({11: -2})
    return checks, positives


def fourier_factorization_checks():
    # Direct finite Fourier equality induced by nu=b*a, at several real phases.
    checks = 0
    for R in [2.5, 5.5, 10.5, 17.0]:
        for X in [30, 75, 160]:
            for theta in [0.0, 0.071, 0.213, 0.499]:
                lhs = 0j
                rhs = 0j
                for n in range(1, X + 1):
                    z = 2 * pi * theta * n
                    lhs += nu(R, n) * complex(cos(z), sin(z))
                for s in range(1, int(R) + 1):
                    ms = mu(s)
                    if not ms:
                        continue
                    for u in range(1, X // s + 1):
                        z = 2 * pi * theta * s * u
                        rhs += ms * a_rough(R, u) * complex(cos(z), sin(z))
                assert abs(lhs - rhs) < 1e-9, ("fourier-factorization", R, X, theta, lhs, rhs)
                checks += 1
    return checks


def reciprocal_and_macroscopic_uniformity_diagnostic():
    # Reciprocal aggregation is logarithmic, not cardinality-sized.
    rows = []
    for R in [10, 30, 100, 300, 1000]:
        mass = sum(abs(mu(s)) / s for s in range(1, R + 1))
        assert mass <= 1.0 + log(R) + 1e-12
        rows.append((R, mass, 1.0 + log(R)))

    # Work with logarithms only: log R=(log L)^3 and
    # min_{s<=R} log(X/s)/L >= c-(log L)^3/L when log X>=cL.
    ratios = []
    for L in [1e5, 1e6, 1e8, 1e12]:
        ell = log(L)  # asymptotically loglog N when L=log N
        loss = ell**3 / L
        c = 0.5
        ratio = c - loss
        assert ratio > 0.45
        ratios.append((L, loss, ratio))
    return rows, ratios


def main():
    c1, c2, ce = exact_coefficient_checks()
    pc, neg = ordinary_negative_support_checks()
    cc, cp = centered_nonboundary_checks()
    fc = fourier_factorization_checks()
    rows, ratios = reciprocal_and_macroscopic_uniformity_diagnostic()
    print(f'G233 exact coefficient audit: PASS ({c1} Q checks; {c2} selector checks; {ce} real-cutoff n<=R endpoints).')
    print(f'Ordinary negative-support implication: PASS ({pc} additive pairs; {neg} negative pairs inspected).')
    print(f'Centered nonboundary classification: PASS ({cc} cases; {cp} positive synthetic-S cases).')
    print(f'Finite Fourier factorization nu=b*a: PASS ({fc} phase/range cases).')
    print('Reciprocal-mass rows (R, sum|mu|/s, 1+log R):')
    for row in rows:
        print(' ', row)
    print('Macroscopic uniformity rows (L, ell^3/L, lower log(X/s)/L for c=1/2):')
    for row in ratios:
        print(' ', row)
    print('Explicit multi-small centered exception: R=10, y=2*3*11*13, s_R=6, mu=+1, Q_R=0, Q_R^G=S>0.')
    print('Repeated-power attacks passed: 2^5*11, 2^5*3^2*11, 11^3.')


if __name__ == '__main__':
    main()
