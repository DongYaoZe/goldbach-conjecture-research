from collections import Counter
from itertools import combinations
from math import prod, log

# G231 independent exact checker.
# It does not import the parent Route105 checker. Logarithms are represented
# formally as integer combinations of symbols log(p), avoiding roundoff in
# all algebraic identities.


def factor(n):
    out = []
    p = 2
    while p * p <= n:
        if n % p == 0:
            e = 0
            while n % p == 0:
                n //= p
                e += 1
            out.append((p, e))
        p = 3 if p == 2 else p + 2
    if n > 1:
        out.append((n, 1))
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
    return 0 if any(e > 1 for _, e in fs) else (-1 if len(fs) % 2 else 1)


def rad(n):
    return prod(p for p, _ in factor(n)) if n > 1 else 1


def smallrad(R, n):
    return prod((p for p, _ in factor(n) if p <= R), start=1)


def M(R, n):
    return sum(mu(d) for d in divisors(n) if d <= R)


def B(R, s):
    return sum(mu(d) for d in divisors(s) if d <= R)


def shu(R, n):
    s = 1
    h = 1
    u = 1
    for p, e in factor(n):
        if p <= R:
            s *= p
            h *= p ** (e - 1)
        else:
            u *= p**e
    return s, h, u


def clean(v):
    return Counter({p: c for p, c in v.items() if c})


def add_scaled(dst, src, a=1):
    for p, c in src.items():
        dst[p] += a * c
        if dst[p] == 0:
            del dst[p]


def logvec(n):
    return Counter({p: e for p, e in factor(n)})


def lambdavec(n):
    if n <= 1:
        return Counter()
    fs = factor(n)
    return Counter({fs[0][0]: 1}) if len(fs) == 1 else Counter()


def Q_direct(R, n):
    out = Counter()
    for c in divisors(n):
        if c > R:
            add_scaled(out, logvec(n // c), mu(c))
    return clean(out)


def Q_Mconv(R, n):
    out = Counter()
    for m in divisors(n):
        if m > 1:
            add_scaled(out, lambdavec(n // m), -M(R, m))
    return clean(out)


def Q_route105_split(R, n):
    rough = Counter()
    bdry = Counter()
    for m in divisors(n):
        if m <= 1:
            continue
        s = smallrad(R, m)
        if s == 1:
            add_scaled(rough, lambdavec(n // m), -1)
        elif s > R:
            add_scaled(bdry, lambdavec(n // m), -B(R, s))
        else:
            # Complete small-radical case must vanish.
            assert M(R, m) == 0
    total = rough.copy()
    add_scaled(total, bdry)
    return clean(total), clean(rough), clean(bdry)


def Q_route106_two_toggle(R, n):
    ps = [p for p, _ in factor(rad(n))]
    if len(ps) < 2:
        return None
    p, q = ps[0], ps[1]
    D = rad(n)
    out = Counter()
    for m in divisors(D // p):
        if m <= R < p * m:
            add_scaled(out, logvec(n // (p * m)), -mu(m))
    for a in divisors(D // (p * q)):
        if a <= R < q * a:
            out[p] -= mu(a)
            if out[p] == 0:
                del out[p]
    return clean(out)


def prime_support(n):
    return {p for p, _ in factor(n)}


def check_exact_identities():
    MAX = 900
    Rs = [1, 1.5, 2, 2.5, 3, 4.5, 5, 7, 10.25, 17, 31]
    pairs = 0
    for R in Rs:
        for n in range(1, MAX + 1):
            pairs += 1
            s = smallrad(R, n)
            assert M(R, n) == B(R, s), (R, n, s, M(R, n), B(R, s))

            # Full support trichotomy.
            if s == 1:
                assert M(R, n) == 1
            elif s <= R:
                assert M(R, n) == 0
            elif M(R, n) != 0:
                assert s > R
            rhs = (1 if s == 1 else 0) + (B(R, s) if s > R else 0)
            assert M(R, n) == rhs

            # Canonical unique m=s*h*u factorization and repeated-prime bookkeeping.
            ss, h, u = shu(R, n)
            assert ss == s and ss * h * u == n
            assert all(e == 1 for _, e in factor(ss))
            assert all(p <= R for p, _ in factor(ss))
            assert prime_support(h) <= prime_support(ss)
            assert all(p > R for p, _ in factor(u))
            assert M(R, ss * h * u) == B(R, ss)

            # Repetition-safe radical identity and corrected Route102 recursion.
            assert M(R, n) == M(R, rad(n))
            D = rad(n)
            for p, _ in factor(D):
                lhs = M(R, n)
                rhs_rec = M(R, D // p) - M(R / p, D // p)
                assert lhs == rhs_rec, (R, n, p, lhs, rhs_rec)

            # Route102 and Route105 Q decompositions.
            q0 = Q_direct(R, n)
            q1 = Q_Mconv(R, n)
            q2, qrough, qbdry = Q_route105_split(R, n)
            assert q0 == q1 == q2, (R, n, q0, q1, q2)

            # Route106 is a different but compatible decomposition of the same Q_R.
            q106 = Q_route106_two_toggle(R, n)
            if q106 is not None:
                assert q106 == q0, (R, n, q0, q106)

            # R-rough collar checks the Route105/106 compatibility explicitly.
            if n > 1 and s == 1:
                expected = lambdavec(n)
                add_scaled(expected, logvec(n), -1)
                assert q0 == clean(expected)

    return pairs


def squarefree_smooth_numbers(R):
    ps = [p for p in range(2, int(R) + 1) if factor(p) == [(p, 1)]]
    vals = [1]
    for p in ps:
        vals += [v * p for v in list(vals)]
    return sorted(vals)


def check_rankin_finite_diagnostic():
    # Finite diagnostics only. The proof of the Rankin inequality is analytic/algebraic
    # and will be written in RESULT.md. Here we verify exact finite instances over the
    # complete squarefree R-smooth set for small R.
    checks = 0
    for R in [3, 5, 7, 11, 13]:
        vals = squarefree_smooth_numbers(R)
        delta = 1.0 / (2.0 * log(2.0 * R))
        euler = prod(1.0 + 2.0 * p ** (-1.0 + delta)
                     for p in range(2, int(R) + 1) if factor(p) == [(p, 1)])
        for S in [1.5, R, R**1.5, R**2]:
            lhs = sum(abs(B(R, s)) / s for s in vals if s > S)
            rhs = S ** (-delta) * euler
            assert lhs <= rhs + 1e-12, (R, S, lhs, rhs)
            checks += 1
    return checks


if __name__ == '__main__':
    exact = check_exact_identities()
    rankin = check_rankin_finite_diagnostic()
    print(f'G231 independent exact identities: PASS ({exact} (R,n) pairs)')
    print('M=B(s_R), support trichotomy, m=s*h*u, radicalized recursion,')
    print('Route102/105 Q split, and Route106 two-toggle compatibility all pass.')
    print(f'Finite complete-smooth-set Rankin diagnostics: PASS ({rankin} cases)')
