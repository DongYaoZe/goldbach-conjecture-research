from __future__ import annotations

from fractions import Fraction
from math import gcd, isclose, sqrt
from itertools import combinations


def prime_factors_squarefree(n: int):
    ps = []
    p = 2
    m = n
    while p * p <= m:
        if m % p == 0:
            ps.append(p)
            m //= p
            assert m % p != 0, ("not squarefree", n)
        p += 1
    if m > 1:
        ps.append(m)
    return ps


def mu_sf(n: int) -> int:
    return -1 if len(prime_factors_squarefree(n)) % 2 else 1


def phi(n: int) -> int:
    out = n
    for p in prime_factors_squarefree(n):
        out = out // p * (p - 1)
    return out


def divisors_sf(n: int):
    ps = prime_factors_squarefree(n)
    out = [1]
    for p in ps:
        out += [d * p for d in list(out)]
    return sorted(out)


def delta_x(x: int, M: int) -> Fraction:
    z = Fraction(1, 1)
    for p in prime_factors_squarefree(x):
        z *= Fraction(1 if M % p == 0 else 0, 1) - Fraction(1, p - 1)
    return z


def active_identity(D: int, M: int) -> Fraction:
    lhs = mu_sf(D) * (Fraction(1 if M % D == 0 else 0, 1) - Fraction(1, phi(D)))
    rhs = Fraction(0, 1)
    for x in divisors_sf(D):
        if x == 1:
            continue
        y = D // x
        rhs += mu_sf(x) * delta_x(x, M) * Fraction(mu_sf(y), phi(y))
    assert lhs == rhs, (D, M, lhs, rhs)
    return lhs


def invmod(a: int, m: int) -> int:
    return pow(a, -1, m)


def ramanujan_sf(s: int, k: int) -> int:
    g = gcd(s, k)
    w = s // g
    return mu_sf(w) * phi(g)


def pairwise_coprime(vals):
    for a, b in combinations(vals, 2):
        if gcd(a, b) != 1:
            return False
    return True


def test_bridge():
    # Pairwise-squarefree sample states.  The chosen factors imitate exact
    # descendant/lift states but the identities checked are purely algebraic.
    samples = [
        (1, 1, 1, 3, 5, 7, 11, 13),
        (3, 5, 7, 11, 13, 17, 19, 23),
        (5, 7, 11, 13, 17, 19, 23, 29),
    ]
    cases = 0
    for A, t, c, v, g, w, x, y in samples:
        vals = [z for z in (A, t, c, v, g, w, x, y) if z > 1]
        assert pairwise_coprime(vals)
        D = x * y
        s = g * w
        ell = 31
        while gcd(ell, w * D) != 1:
            ell += 2
        k = g * ell
        Gamma = A * v * g
        j = Gamma * ell
        q = Gamma * t * c * w * D

        # Common physical Fourier localizer before/after the change of variables.
        assert Fraction(k, t * c * D * s) == Fraction(j, q)

        # Exact collar identity.
        assert Fraction(q, Gamma * x) == t * c * w * y

        # Ramanujan mask collapse.
        assert ramanujan_sf(s, k) == mu_sf(w) * phi(g)
        assert Fraction(ramanujan_sf(s, k), phi(s)) == Fraction(mu_sf(w), phi(w))

        # Coefficient/sign bridge before centering and after D=xy splitting.
        pre = Fraction(mu_sf(A) * mu_sf(t) * mu_sf(v) * mu_sf(D) * mu_sf(w),
                       t * c * s * phi(v) * phi(w))
        post_sign = mu_sf(A) * mu_sf(t) * mu_sf(v) * mu_sf(w) * mu_sf(x) * mu_sf(y)
        assert mu_sf(D) == mu_sf(x) * mu_sf(y)
        assert pre.numerator != 0 and post_sign in (-1, 1)

        # Poisson congruence: D | N_A - v k u.
        u = 37
        while gcd(u * v, D) != 1:
            u += 2
        NA = 41
        while gcd(NA, D) != 1:
            NA += 2
        kres = (NA * invmod(u * v, D)) % D
        kk = kres + D * 2
        assert (NA - v * kk * u) % D == 0

        # Active-subset identity on the exact shell D.
        for M in range(1, 3 * D + 1):
            active_identity(D, M)
            cases += 1
    return cases


def test_shell_active_fanout():
    # A single coherent shell D fans out over every nonempty active x | D.
    Ds = [15, 21, 35, 105]
    count = 0
    for D in Ds:
        xs = [x for x in divisors_sf(D) if x > 1]
        assert D in xs  # y=1 full-active face is only one of many components.
        if len(prime_factors_squarefree(D)) >= 2:
            assert len(xs) >= 3
        for x in xs:
            y = D // x
            assert x * y == D
            count += 1
    return count


def test_power_window():
    alpha = (29.0 - 5.0 * sqrt(33.0)) / 8.0
    kappa = alpha / 20.0
    eta = kappa / 4.0
    min_extension = 10.0
    min_gap_D0 = 10.0
    # Closed grid including both formal endpoints; the maintained strip is open.
    for i in range(501):
        beta = 4.0 / 7.0 + (7.0 / 12.0 - 4.0 / 7.0) * i / 500.0
        h_exp = 2.0 * beta - 1.0
        j_exp = 2.0 - 2.0 * beta
        d0_exp = 3.0 * beta / 4.0
        good_upper = (j_exp - eta) / (1.0 - kappa)
        extension = good_upper - j_exp
        min_extension = min(min_extension, extension)
        min_gap_D0 = min(min_gap_D0, good_upper - d0_exp)
        assert extension > 0.0
        assert good_upper > d0_exp
        # At D=Q^good_upper, H/(v D^kappa)=Q^-eta when vD=Q.
        net_exp = h_exp - (1.0 - good_upper) - kappa * good_upper
        assert isclose(net_exp, -eta, rel_tol=0.0, abs_tol=2e-14), (beta, net_exp, eta)
    # Exact lower bound for the extension at beta=7/12.
    expected_min = kappa * (7.0 / 12.0) / (1.0 - kappa)
    assert abs(min_extension - expected_min) < 1e-12
    return alpha, kappa, eta, min_extension, min_gap_D0


if __name__ == "__main__":
    bridge_cases = test_bridge()
    fanout = test_shell_active_fanout()
    alpha, kappa, eta, min_ext, min_gap = test_power_window()
    print(f"PASS exact bridge/active identities cases={bridge_cases}")
    print(f"PASS shell-to-active fanout pairs={fanout}")
    print(f"PASS alpha_K={alpha:.12f} kappa={kappa:.12f} eta=kappa/4={eta:.12f}")
    print(f"PASS clean KC-survival window min exponent extension beyond J={min_ext:.12f}")
    print(f"PASS clean KC-survival window min exponent gap above P^(3/4)={min_gap:.12f}")
    print("G826 diagnostics PASS (finite checks are diagnostic only)")
