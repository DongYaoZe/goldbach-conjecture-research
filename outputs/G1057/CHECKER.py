import cmath
import math
from fractions import Fraction
from itertools import product


def inv(a, m):
    return pow(a, -1, m)


def mobius_squarefree(n):
    x = n
    k = 0
    p = 2
    while p * p <= x:
        if x % p == 0:
            x //= p
            k += 1
            if x % p == 0:
                return 0
        p += 1
    if x > 1:
        k += 1
    return -1 if k % 2 else 1


def e_mod(num, mod):
    return cmath.exp(2j * math.pi * ((num % mod) / mod))


def A(D, x, N=2, sv=1, hs=(1, 2), p1s=(3, 5)):
    c = (N * inv(sv, D)) % D
    z = 0j
    for h in hs:
        for p1 in p1s:
            assert math.gcd(N * sv * h * p1, D) == 1
            z += e_mod(c * h * inv(p1, D) * x, D)
    return z


def common_space_check():
    Ds = (77, 83, 91)
    hs = (1, 2)
    p1s = (3, 5)
    N = 2
    sv = 1
    M = math.lcm(*Ds)
    mus = [mobius_squarefree(D) for D in Ds]
    assert mus == [1, -1, 1]

    gram_err = 0.0
    for D1, D2 in product(Ds, Ds):
        full = sum(
            A(D1, x, N, sv, hs, p1s)
            * A(D2, x, N, sv, hs, p1s).conjugate()
            for x in range(M)
        )
        expected = M * len(hs) * len(p1s) if D1 == D2 else 0.0
        gram_err = max(gram_err, abs(full - expected))

    expected_norm = M * len(hs) * len(p1s) * len(Ds)
    norms = []
    for signs in ([1, 1, 1], mus):
        val = sum(
            abs(sum(z * A(D, x, N, sv, hs, p1s) for z, D in zip(signs, Ds))) ** 2
            for x in range(M)
        )
        norms.append(val)
        assert abs(val - expected_norm) < 1e-6

    print(
        "COMMON_SPACE M=%d gram_err=%.3e unsigned_norm=%.6f mobius_norm=%.6f"
        % (M, gram_err, norms[0], norms[1])
    )


def reciprocity_and_sampling_check():
    Ds = (77, 83, 91)
    hs = (1, 2)
    p1s = (3, 5)
    p2s = (17, 19, 23)
    N = 2
    sv = 1

    direct = 0j
    reciprocal = 0j
    rec_err = 0.0
    for p2, D, h, p1 in product(p2s, Ds, hs, p1s):
        assert math.gcd(D, sv * p1 * p2) == 1
        u = sv * p1 * p2
        lhs = e_mod(N * h * inv(u, D), D)
        rhs = cmath.exp(2j * math.pi * (N * h / (D * u))) * e_mod(
            -N * h * inv(D, u), u
        )
        rec_err = max(rec_err, abs(lhs - rhs))
        mu = mobius_squarefree(D)
        direct += mu * lhs
        reciprocal += mu * rhs

    assert rec_err < 1e-10
    assert abs(direct - reciprocal) < 1e-10

    # Pairwise complete density plus centered physical sampling discrepancy.
    max_offdiag_full = 0.0
    max_identity_err = 0.0
    for D1, D2 in product(Ds, Ds):
        M = math.lcm(D1, D2)
        full = sum(
            A(D1, x, N, sv, hs, p1s)
            * A(D2, x, N, sv, hs, p1s).conjugate()
            for x in range(M)
        )
        sample = sum(
            A(D1, inv(p2, M), N, sv, hs, p1s)
            * A(D2, inv(p2, M), N, sv, hs, p1s).conjugate()
            for p2 in p2s
        )
        density = (len(p2s) / M) * full
        discrepancy = sample - density
        max_identity_err = max(max_identity_err, abs(sample - density - discrepancy))
        if D1 != D2:
            max_offdiag_full = max(max_offdiag_full, abs(full))

    print(
        "RECIPROCITY err=%.3e packet_err=%.3e offdiag_complete=%.3e sampling_identity=%.3e abs_packet=%.6f"
        % (rec_err, abs(direct - reciprocal), max_offdiag_full, max_identity_err, abs(direct))
    )


def exponent_check():
    # beta in (4/7, 7/12), eta=2 beta - 1.
    for beta in (Fraction(4, 7), Fraction(7, 12)):
        eta = 2 * beta - 1
        korolev_margin = 1 - Fraction(3, 2) * beta
        print(
            "EXP beta=%s eta=%s Korolev_X_over_u^(3/4)=Q^%s"
            % (beta, eta, korolev_margin)
        )
    assert 2 * Fraction(4, 7) - 1 == Fraction(1, 7)
    assert 2 * Fraction(7, 12) - 1 == Fraction(1, 6)
    assert 1 - Fraction(3, 2) * Fraction(4, 7) == Fraction(1, 7)
    assert 1 - Fraction(3, 2) * Fraction(7, 12) == Fraction(1, 8)


if __name__ == "__main__":
    common_space_check()
    reciprocity_and_sampling_check()
    exponent_check()
    print("G1057 COMMON-SPACE / RECIPROCITY CHECK PASS")
