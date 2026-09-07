from fractions import Fraction
from math import gcd, lcm


def factor(n):
    out = []
    p = 2
    while p * p <= n:
        if n % p == 0:
            c = 0
            while n % p == 0:
                n //= p
                c += 1
            out.append((p, c))
        p += 1
    if n > 1:
        out.append((n, 1))
    return out


def mu(n):
    s = 1
    for _, c in factor(n):
        if c > 1:
            return 0
        s = -s
    return s


def phi(n):
    z = n
    for p, _ in factor(n):
        z = z // p * (p - 1)
    return z


def omega(n):
    if mu(n) == 0:
        raise ValueError("omega check only used on squarefree n")
    return len(factor(n))


def phi_star_odd_squarefree(n):
    if n == 1:
        return 1
    z = 1
    for p, c in factor(n):
        assert p % 2 == 1 and c == 1
        z *= p - 2
    return z


def squarefree_divisors(n):
    ps = [p for p, c in factor(n) if c >= 1]
    ds = [1]
    for p in ps:
        ds += [d * p for d in list(ds)]
    return sorted(ds)


def pair_kernel(d, e):
    g = gcd(d, e)
    return Fraction(phi(g) - 1, phi(d) * phi(e))


def direct_uniform_qf(D, W, N=1):
    L = 1
    for d in D:
        L = lcm(L, d)
    assert gcd(N, L) == 1
    units = [x for x in range(1, L + 1) if gcd(x, L) == 1]
    total = Fraction(0)
    for x in units:
        s = Fraction(0)
        for d in D:
            delta = (1 if (N - x) % d == 0 else 0) - Fraction(1, phi(d))
            s += mu(d) * W[d] * delta
        total += s * s
    return total / len(units)


def pair_qf(D, W):
    total = Fraction(0)
    for d in D:
        for e in D:
            total += mu(d) * mu(e) * W[d] * W[e] * pair_kernel(d, e)
    return total


def primitive_qf(D, W):
    R = set()
    for d in D:
        R.update(squarefree_divisors(d))
    total = Fraction(0)
    for r in sorted(R):
        if r == 1:
            continue
        assert r % 2 == 1 and mu(r) != 0
        B = Fraction(0)
        for d in D:
            if d % r == 0:
                b = d // r
                if gcd(b, r) == 1 and mu(b) != 0:
                    B += Fraction(mu(b), phi(b)) * W[d]
        total += Fraction(phi_star_odd_squarefree(r), phi(r) ** 2) * B * B
    return total


def test_pair_covariance():
    cases = 0
    for d in [3, 5, 7, 15, 21, 35]:
        for e in [3, 5, 7, 15, 21, 35]:
            L = lcm(d, e)
            units = [x for x in range(1, L + 1) if gcd(x, L) == 1]
            direct = Fraction(0)
            for x in units:
                dd = (1 if (1 - x) % d == 0 else 0) - Fraction(1, phi(d))
                de = (1 if (1 - x) % e == 0 else 0) - Fraction(1, phi(e))
                direct += dd * de
            direct /= len(units)
            assert direct == pair_kernel(d, e)
            if gcd(d, e) == 1:
                assert direct == 0
            cases += 1
    print(f"PASS pair CRT covariance cases={cases}")


def test_primitive_diagonalization():
    families = [
        [3, 5, 7, 15, 21, 35, 105],
        [5, 7, 11, 35, 55, 77, 385],
        [3, 11, 13, 33, 39, 143, 429],
    ]
    cases = 0
    for idx, D in enumerate(families):
        W = {d: Fraction((d % 11) + idx + 1, 7) for d in D}
        q_pair = pair_qf(D, W)
        q_prim = primitive_qf(D, W)
        q_direct = direct_uniform_qf(D, W)
        assert q_pair == q_prim == q_direct
        # Gauge identity: signed weights W equal unsigned coefficients V_d=mu(d)W_d.
        V = {d: mu(d) * W[d] for d in D}
        unsigned = Fraction(0)
        for d in D:
            for e in D:
                unsigned += V[d] * V[e] * pair_kernel(d, e)
        assert unsigned == q_pair
        cases += 1
    print(f"PASS primitive-conductor diagonalization families={cases}")


def test_dyadic_primitive_floor():
    cases = 0
    for Q in [30, 60, 120, 240]:
        D = [d for d in range(Q, 2 * Q + 1) if d % 2 == 1 and mu(d) != 0]
        W = {d: Fraction((d % 13) + 1, 13) for d in D}
        q = primitive_qf(D, W)
        floor = Fraction(0)
        for d in D:
            # Since d is odd and d in [Q,2Q], any squarefree lift b>1 is >=3,
            # so db is outside the shell. Thus the primitive r=d coefficient is W_d.
            for e in D:
                if e % d == 0:
                    assert e == d
            floor += Fraction(phi_star_odd_squarefree(d), phi(d) ** 2) * W[d] * W[d]
        assert q >= floor
        cases += len(D)
    print(f"PASS dyadic b=1 primitive floor modulus-cases={cases}")


def test_shared_gcd_sign_and_omega():
    cases = 0
    for d in [15, 21, 33, 35, 55, 65, 77, 105, 165]:
        for e in [15, 21, 33, 35, 55, 65, 77, 105, 165]:
            if mu(d) == 0 or mu(e) == 0:
                continue
            g = gcd(d, e)
            a, b = d // g, e // g
            assert gcd(a, b) == gcd(a, g) == gcd(b, g) == 1
            lhs = mu(d) * mu(e)
            rhs = mu(a) * mu(b)
            assert lhs == rhs
            signed_kernel = Fraction(lhs * (phi(g) - 1), phi(d) * phi(e))
            rewritten = Fraction(mu(a) * mu(b) * (phi(g) - 1), phi(g) ** 2 * phi(a) * phi(b))
            assert signed_kernel == rewritten
            cases += 1
    for k in range(1, 6):
        vals = []
        for n in range(3, 500, 2):
            if mu(n) != 0 and omega(n) == k:
                vals.append(mu(n))
        if vals:
            assert len(set(vals)) == 1 and vals[0] == (-1) ** k
    print(f"PASS shared-gcd Mobius cancellation and fixed-Omega sign cases={cases}")


def test_phi_star_uniform_factor():
    # Finite check of d*phi*(d)/phi(d)^2 = product_{p|d}(1-1/(p-1)^2).
    cases = 0
    for d in range(3, 2000, 2):
        if mu(d) == 0:
            continue
        lhs = Fraction(d * phi_star_odd_squarefree(d), phi(d) ** 2)
        rhs = Fraction(1)
        for p, _ in factor(d):
            rhs *= Fraction((p - 1) ** 2 - 1, (p - 1) ** 2)
        assert lhs == rhs > 0
        cases += 1
    print(f"PASS primitive density factor identity cases={cases}")


if __name__ == "__main__":
    test_pair_covariance()
    test_primitive_diagonalization()
    test_dyadic_primitive_floor()
    test_shared_gcd_sign_and_omega()
    test_phi_star_uniform_factor()
    print("G930 EXACT DIAGNOSTICS PASS (finite checks are diagnostic only)")
