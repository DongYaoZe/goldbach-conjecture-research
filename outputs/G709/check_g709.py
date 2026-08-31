from fractions import Fraction
from math import gcd


def legendre(a, p):
    a %= p
    if a == 0:
        return 0
    z = pow(a, (p - 1) // 2, p)
    return -1 if z == p - 1 else z


def check_scale_ledger():
    beta = Fraction(5, 1)
    rho = Fraction(5, 2)
    gamma = Fraction(15, 4)
    a = Fraction(1, 2000)
    kappa = gamma - 200 * a
    assert kappa == Fraction(73, 20)
    assert kappa - rho == Fraction(23, 20)
    # With R=(log N)^(1/beta), R^(-kappa) log Q_N has main exponent
    # (rho-kappa)/beta = -23/100 in log N.
    assert (rho - kappa) / beta == Fraction(-23, 100)
    # Physical target has log C = log N - O((loglog N)^4), whereas
    # Guo's shift cap has log H_R=(log N)^(rho/beta)=(log N)^1/2.
    assert rho / beta == Fraction(1, 2)


def check_quadratic_mask_twist():
    # On a target-sharing row a=a_h v, a dangerous prime p obeys
    # p \nmid a_h v c.  The quadratic nonprincipal mask coefficient at p is
    # -psi(c(a_h v)^(-1))/(p-1) * psi(n).  For quadratic psi this equals
    # fixed(h) * psi(v) * psi(n), so both moving labels v and n are twisted.
    tested = 0
    for p in (3, 5, 7, 11, 13, 17, 19):
        for a_h in range(1, p):
            for c in range(1, p):
                if gcd(a_h * c, p) != 1:
                    continue
                for v in range(1, p):
                    if gcd(v, p) != 1:
                        continue
                    r = (c * pow((a_h * v) % p, -1, p)) % p
                    fixed = legendre(c * a_h, p)
                    assert legendre(r, p) == fixed * legendre(v, p)
                    for n in range(p):
                        lhs = legendre(r, p) * legendre(n, p)
                        rhs = fixed * legendre(v, p) * legendre(n, p)
                        assert lhs == rhs
                        tested += 1
    assert tested > 10000
    return tested


def check_mask_character_expansion_quadratic_projection():
    # The coefficient of the quadratic character in the excluded-residue
    # indicator 1_{n=r} over F_p^* is psi(r)/(p-1); hence the mask
    # 1_{n != r} has -psi(r)/(p-1).  Verify by exact integer sums.
    tested = 0
    for p in (3, 5, 7, 11, 13):
        for r in range(1, p):
            s = 0
            for n in range(1, p):
                indicator = 0 if n == r else 1
                s += indicator * legendre(n, p)
            # Fourier coefficient sum_n mask(n) psi(n) normalized by p-1.
            # Since sum psi=0, this is -psi(r)/(p-1).
            assert s == -legendre(r, p)
            tested += 1
    return tested


def check_pole_label_table():
    # Unique near-one exceptional label '*'.  xi is projector label;
    # eta is the outer n/v label after a real quadratic mask twist.
    # long-v pole counts: projector contributes iff xi=*, n and v each
    # contribute iff eta=*.  Short-v has no v pole because the v-transform
    # is a finite Dirichlet polynomial.
    states = {
        (True, True): (3, 2),   # matched: long triple, short double
        (True, False): (1, 1),  # projector-only
        (False, True): (2, 1),  # auxiliary outer: n+v long, n only short
        (False, False): (0, 0),
    }
    for (xi_star, eta_star), (long_count, short_count) in states.items():
        assert long_count == int(xi_star) + 2 * int(eta_star)
        assert short_count == int(xi_star) + int(eta_star)
    return states


def main():
    check_scale_ledger()
    mask_cases = check_quadratic_mask_twist()
    projection_cases = check_mask_character_expansion_quadratic_projection()
    states = check_pole_label_table()
    print('G709 CHECK PASS')
    print('scale: kappa=73/20, (rho-kappa)/beta=-23/100, shift exponent=1/2')
    print(f'quadratic mask moving-label checks: {mask_cases}')
    print(f'quadratic excluded-residue projection checks: {projection_cases}')
    print('pole table long/short:', states)


if __name__ == '__main__':
    main()
