from fractions import Fraction as Q


def exponents(alpha: Q, gamma: Q):
    """Route088 custom Poisson/BC exponents and direct BC-c1 exponent."""
    s = alpha + gamma
    m = max(alpha, gamma)
    e1 = Q(7, 10) * s + Q(1, 4) * m + Q(3, 20)
    e2 = Q(7, 8) * s + Q(1, 8) * m
    e_det = Q(17, 20) * s + Q(1, 4) * m
    e_dfi = Q(7, 8) * s + Q(11, 48) * m
    return e1, e2, e_det, e_dfi


def fixed_g_powers():
    # prefactor gD/A, three L2 norms, then the two BC terms
    term1 = Q(1) - Q(3, 2) - Q(21, 20) - Q(1, 4)
    term2 = Q(1) - Q(3, 2) - Q(9, 8) - Q(1, 4)
    return term1, term2


def main():
    g1, g2 = fixed_g_powers()
    assert g1 == -Q(9, 5)
    assert g2 == -Q(15, 8)
    print(f"fixed-g decay: BC1 g^{g1}; BC2 g^{g2}")

    checks = [
        (Q(1, 2), Q(1, 2)),
        (Q(3, 5), Q(2, 5)),
        (Q(2, 5), Q(3, 5)),
        (Q(17, 33), Q(17, 33)),
        (Q(20, 39), Q(20, 39)),
    ]
    for a, c in checks:
        print(a, c, exponents(a, c))

    custom = []
    determinant = []
    for k in range(201):
        a = Q(k, 200)
        c = Q(1) - a
        e1, e2, ed, edfi = exponents(a, c)
        if max(e1, e2) < 1:
            custom.append(a)
        if ed < 1:
            determinant.append(a)

    print("root-grid custom alpha range:", min(custom), max(custom))
    print("root-grid c1 alpha range:", min(determinant), max(determinant))

    # Exact endpoint and symmetric-threshold assertions.
    assert exponents(Q(1, 2), Q(1, 2)) == (Q(39, 40), Q(15, 16), Q(39, 40), Q(95, 96))
    assert exponents(Q(3, 5), Q(2, 5))[:3] == (Q(1), Q(19, 20), Q(1))
    assert exponents(Q(2, 5), Q(3, 5))[:3] == (Q(1), Q(19, 20), Q(1))
    assert exponents(Q(17, 33), Q(17, 33))[0] == 1
    assert exponents(Q(20, 39), Q(20, 39))[2] == 1
    assert exponents(Q(6, 11), Q(5, 11))[3] == 1
    assert exponents(Q(48, 95), Q(48, 95))[3] == 1


if __name__ == "__main__":
    main()
