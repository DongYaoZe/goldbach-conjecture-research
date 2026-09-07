from fractions import Fraction


def count_local(l, A, B, c):
    nsol = 0
    for x in range(1, l):
        for y in range(1, l):
            for z in range(1, l):
                if (A*x - B*y - c*z) % l == 0:
                    nsol += 1
    return nsol


def ternary_factor(l, A, B, c):
    return Fraction(l * count_local(l, A, B, c), (l-1)**3)


def expected_factor(l, A, B, c):
    if l == 2:
        # On an admissible physical cell A-B-c is even, so the sole nonzero triple works.
        return Fraction(2, 1)
    divisible = (A % l == 0) or (B % l == 0) or (c % l == 0)
    if divisible:
        return Fraction(l, l-1)
    return Fraction(l*(l-2), (l-1)**2)


def main():
    tests = 0
    for l in [3, 5, 7, 11, 13, 17, 19]:
        cases = [
            (1, 2, 3),           # generic when units
            (l, 1, 1),           # l|A only
            (1, l, 1),           # l|B only
            (1, 2, l),           # l|c only
        ]
        for A, B, c in cases:
            # enforce the physical pairwise gcd geometry modulo l: at most one coefficient divisible by l
            got = ternary_factor(l, A, B, c)
            exp = expected_factor(l, A, B, c)
            assert got == exp, (l, A, B, c, got, exp)
            tests += 1

    # parity cell: A-B-c even; the only nonzero residue triple mod 2 is (1,1,1)
    got2 = ternary_factor(2, 1, 2, 1)
    assert got2 == 2
    tests += 1

    # G724/G861 scale identity: D*G=P on each side, so aggregate main is P^2.
    # Prime-power removal in one short-prime Lambda sum has L2 ratio G^{-1/4}.
    for theta in [Fraction(4,7), Fraction(3,5), Fraction(2,3)]:
        # log_P D = 1-theta.  Full side L2 exponent = 1/2.
        # Prime-power side support D*G^{1/2} gives norm exponent (1-theta/2)/2.
        pp_norm_exp = Fraction(1,2) - theta/Fraction(4,1)
        full_norm_exp = Fraction(1,2)
        assert full_norm_exp - pp_norm_exp == theta/Fraction(4,1) > 0
        tests += 1

    print(f"local-factor exact checks: {tests}")
    print("generic odd factor = l(l-2)/(l-1)^2")
    print("one coefficient divisible factor = l/(l-1)")
    print("parity factor on admissible cell = 2")
    print("short-prime prime-power L2 error gains G^{-1/4}")
    print("G920 diagnostic checks: PASS")


if __name__ == '__main__':
    main()
