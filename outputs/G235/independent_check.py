from collections import defaultdict
from fractions import Fraction

MAXN = 90


def sieve(n):
    spf = list(range(n + 1))
    mu = [0] * (n + 1)
    mu[1] = 1
    primes = []
    for i in range(2, n + 1):
        if spf[i] == i:
            primes.append(i)
            mu[i] = -1
        for p in primes:
            if i * p > n:
                break
            spf[i * p] = p
            if i % p == 0:
                mu[i * p] = 0
                break
            mu[i * p] = -mu[i]
    return spf, mu


SPF, MU = sieve(MAXN)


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


FACT = [None] + [factor(n) for n in range(1, MAXN + 1)]


def divisors_from_factor(fs):
    ds = [1]
    for p, e in fs:
        old = list(ds)
        power = 1
        ext = []
        for _ in range(e):
            power *= p
            ext.extend(d * power for d in old)
        ds.extend(ext)
    return sorted(ds)


DIVS = [None] + [divisors_from_factor(FACT[n]) for n in range(1, MAXN + 1)]


def log_vec(n):
    return {p: e for p, e in FACT[n]}


def lambda_vec(n):
    fs = FACT[n]
    if len(fs) == 1:
        return {fs[0][0]: 1}
    return {}


LOG = [None] + [log_vec(n) for n in range(1, MAXN + 1)]
LAM = [None] + [lambda_vec(n) for n in range(1, MAXN + 1)]


def clean(d):
    return {k: v for k, v in d.items() if v}


def add_lin(dst, src, scalar=1):
    for p, a in src.items():
        dst[p] += scalar * a
    return clean(dst)


def lin_equal(a, b):
    return clean(dict(a)) == clean(dict(b))


def add_quad(dst, u, v, scalar=1):
    for p, a in u.items():
        for q, b in v.items():
            key = (p, q) if p <= q else (q, p)
            dst[key] += scalar * a * b
    return clean(dst)


def quad_equal(a, b):
    return clean(dict(a)) == clean(dict(b))


def M_value(n, R):
    return sum(MU[d] for d in DIVS[n] if d <= R)


def A_value(n, R):
    # A_R = mu_{<=R} * log.
    out = defaultdict(int)
    for d in DIVS[n]:
        if d <= R:
            add_lin(out, LOG[n // d], MU[d])
    return clean(out)


def A_via_MLambda(n, R):
    # M_R * Lambda, where M_R = mu_{<=R} * 1.
    out = defaultdict(int)
    for m in DIVS[n]:
        add_lin(out, LAM[n // m], M_value(m, R))
    return clean(out)


def Q_direct(n, R):
    # Q_R = mu_{>R} * log.
    out = defaultdict(int)
    for d in DIVS[n]:
        if d > R:
            add_lin(out, LOG[n // d], MU[d])
    return clean(out)


def Q_from_Lambda_minus_A(n, R):
    out = defaultdict(int)
    add_lin(out, LAM[n], 1)
    add_lin(out, A_value(n, R), -1)
    return clean(out)


def conv_quad(N, f, g):
    out = defaultdict(int)
    for x in range(1, N):
        add_quad(out, f(x), g(N - x), 1)
    return clean(out)


def conv_lin_mu(N, f, predicate=lambda y: True):
    out = defaultdict(int)
    for x in range(1, N):
        y = N - x
        if predicate(y):
            add_lin(out, f(x), MU[y])
    return clean(out)


def direct_low_c_ordinary(N, R):
    # sum_{c<=R} mu(c) sum_{d>=1, cd<N} log d Lambda(N-cd)
    out = defaultdict(int)
    for c in range(1, N):
        if c > R or MU[c] == 0:
            continue
        for d in range(1, (N - 1) // c + 1):
            x = N - c * d
            add_quad(out, LAM[x], LOG[d], MU[c])
    return clean(out)


def direct_low_c_center_atom(N, R):
    # coefficient of the symbolic singular-series atom S in Route100 low-c.
    out = defaultdict(int)
    for c in range(1, N):
        if c <= R and MU[c]:
            add_lin(out, LAM[N - c], MU[c])
    return clean(out)


def direct_low_low_ordinary(N, R):
    out = defaultdict(int)
    for a in range(1, N):
        if a > R or MU[a] == 0:
            continue
        for b in range(1, (N - 1) // a + 1):
            rem = N - a * b
            for c in DIVS[rem]:
                if c <= R and MU[c]:
                    d = rem // c
                    add_quad(out, LOG[b], LOG[d], MU[a] * MU[c])
    return clean(out)


def direct_low_low_center_atom(N, R):
    # coefficient of S from d=1 in the low-low packet.
    out = defaultdict(int)
    for a in range(1, N):
        if a > R or MU[a] == 0:
            continue
        for b in range(1, (N - 1) // a + 1):
            c = N - a * b
            if 1 <= c <= R and MU[c]:
                add_lin(out, LOG[b], MU[a] * MU[c])
    return clean(out)


def direct_low_a_mobius(N, R):
    # Route100 low-a Mobius progression packet.
    out = defaultdict(int)
    for a in range(1, N):
        if a > R or MU[a] == 0:
            continue
        for b in range(1, (N - 1) // a + 1):
            y = N - a * b
            add_lin(out, LOG[b], MU[a] * MU[y])
    return clean(out)


def direct_high_high(N, R):
    # Return ordinary log-log coefficient and coefficient of symbolic S
    # from the Route086 d=1 centered atom.
    ordinary = defaultdict(int)
    centered = defaultdict(int)
    for a in range(1, N):
        if a <= R or MU[a] == 0:
            continue
        for b in range(1, (N - 1) // a + 1):
            rem = N - a * b
            for c in DIVS[rem]:
                if c <= R or MU[c] == 0:
                    continue
                d = rem // c
                coeff = MU[a] * MU[c]
                add_quad(ordinary, LOG[b], LOG[d], coeff)
                if d == 1:
                    add_lin(centered, LOG[b], coeff)
    return clean(ordinary), clean(centered)


def dyadic_log_minus_lambda(t):
    # Partition k>=2 into dyadic half-open boxes [2^j,2^(j+1)).
    boxes = defaultdict(lambda: defaultdict(int))
    for k in DIVS[t]:
        if k < 2:
            continue
        j = k.bit_length() - 1
        add_lin(boxes[j], LAM[t // k], 1)
    total = defaultdict(int)
    for j in sorted(boxes):
        add_lin(total, boxes[j], 1)
    rhs = defaultdict(int)
    add_lin(rhs, LOG[t], 1)
    add_lin(rhs, LAM[t], -1)
    return clean(total), clean(rhs)


def main():
    cutoffs = [
        Fraction(1, 1), Fraction(3, 2), Fraction(2, 1), Fraction(5, 2),
        Fraction(3, 1), Fraction(9, 2), Fraction(6, 1), Fraction(15, 2),
        Fraction(10, 1),
    ]
    cases = 0

    for N in range(6, MAXN + 1, 2):
        for R in cutoffs:
            if R >= N:
                continue

            A = lambda n: A_value(n, R)
            Q = lambda n: Q_direct(n, R)

            # Coefficient identities and strict <=R/>R endpoints.
            for n in range(1, N):
                assert lin_equal(A(n), A_via_MLambda(n, R)), ("A=M*Lambda", N, R, n)
                assert lin_equal(Q(n), Q_from_Lambda_minus_A(n, R)), ("Q=Lambda-A", N, R, n)

            # Ordinary completion identity with all signs.
            lhs_h0 = conv_quad(N, Q, Q)
            rhs_h0 = defaultdict(int)
            for x in range(1, N):
                y = N - x
                add_quad(rhs_h0, LAM[x], LAM[y], 1)
                add_quad(rhs_h0, LAM[x], A(y), -1)
                add_quad(rhs_h0, A(x), LAM[y], -1)
                add_quad(rhs_h0, A(x), A(y), 1)
            assert quad_equal(lhs_h0, rhs_h0), ("H0 expansion", N, R)

            # Route100 packet identifications, before any analytic estimate.
            lambda_oplus_A = conv_quad(N, lambda n: LAM[n], A)
            assert quad_equal(lambda_oplus_A, direct_low_c_ordinary(N, R)), ("low-c ordinary", N, R)

            A_oplus_A = conv_quad(N, A, A)
            assert quad_equal(A_oplus_A, direct_low_low_ordinary(N, R)), ("low-low ordinary", N, R)

            A_oplus_mu = conv_lin_mu(N, A)
            assert lin_equal(A_oplus_mu, direct_low_a_mobius(N, R)), ("low-a Mobius", N, R)

            # Centered completion with the literal y>R restriction.
            E_trunc = conv_lin_mu(N, Q, predicate=lambda y, RR=R: y > RR)
            collar = conv_lin_mu(N, Q, predicate=lambda y, RR=R: y <= RR)
            full_Q_mu = conv_lin_mu(N, Q)
            recombined = defaultdict(int)
            add_lin(recombined, E_trunc, 1)
            add_lin(recombined, collar, 1)
            assert lin_equal(recombined, full_Q_mu), ("literal y endpoint", N, R)

            C_mu_minus_A_mu = defaultdict(int)
            add_lin(C_mu_minus_A_mu, conv_lin_mu(N, lambda n: LAM[n]), 1)
            add_lin(C_mu_minus_A_mu, A_oplus_mu, -1)
            assert lin_equal(full_Q_mu, C_mu_minus_A_mu), ("centered sign", N, R)

            # Direct strict-high-high Route086 sum: ordinary and centered atom.
            direct_ord, direct_cent = direct_high_high(N, R)
            assert quad_equal(direct_ord, lhs_h0), ("direct H0", N, R)
            assert lin_equal(direct_cent, E_trunc), ("direct centered atom", N, R)

            # The centered d=1 atoms in the Route100 low packets are exactly
            # the stated separate faces. Their smallness is analytic, not checked here.
            _ = direct_low_c_center_atom(N, R)
            _ = direct_low_low_center_atom(N, R)

            cases += 1

    # Exact dyadic no-escape identity for the missing k=1 face.
    for t in range(1, MAXN + 1):
        lhs, rhs = dyadic_log_minus_lambda(t)
        assert lin_equal(lhs, rhs), ("dyadic missing face", t, lhs, rhs)

    print(f"G235 independent exact-formal checker: PASS ({cases} even-N/cutoff cases; t<= {MAXN})")


if __name__ == "__main__":
    main()
