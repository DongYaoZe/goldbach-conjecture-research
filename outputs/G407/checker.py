from fractions import Fraction as F

# Exact rational audit for G407 Route162 M1 interval geometry.
# No numerical floating point is used.

count = 0
for den in range(200, 601):
    for num in range(1, den):
        beta = F(num, den)
        if not (F(4, 7) < beta < F(7, 12)):
            continue

        a = 3 * beta - F(3, 2)
        m_minus = 2 - 3 * beta
        m_plus = 4 * beta - 2
        b = F(3, 2) - 2 * beta

        assert 0 < a < m_minus < m_plus < b < beta
        assert beta - F(1, 2) < a
        assert m_plus < 2 * a

        for tnum in range(1, den):
            tau = F(tnum, den)
            if not (m_minus <= tau <= m_plus):
                continue
            rho = beta - tau
            if not (m_minus <= rho <= m_plus):
                continue

            # Universal two-tiny-prime obstruction scale.
            sigma1 = a
            sigma2 = rho - a  # = b-tau
            assert sigma2 == b - tau
            assert 0 < sigma2 <= beta - F(1, 2) < a

            # Corollary 2.6 saving windows for one factor x of a two-factor split.
            def c26(x):
                return (a < x < m_minus) or (m_plus < x < b)

            # Lemma 2.7 saving windows, including the complementary small-factor form.
            big_lo = 2 * beta - F(3, 4)
            big_hi = 1 - beta
            small_lo = 2 * beta - 1
            small_hi = F(3, 4) - beta

            def l27(x):
                return (big_lo < x < big_hi) or (small_lo < x < small_hi)

            # All unordered nontrivial two-block partitions of p*t1*t2.
            pairs = [
                (tau, rho),
                (sigma1, beta - sigma1),
                (sigma2, beta - sigma2),
            ]
            for x, y in pairs:
                assert not c26(x) and not c26(y)
                assert not l27(x) and not l27(y)

            # Exact boundary/source identities.
            assert beta - sigma1 == b
            assert beta - sigma2 == tau + a
            assert tau + a >= F(1, 2)

            # First-crossing threshold widths.
            assert m_minus - a == F(7, 2) - 6 * beta
            assert small_hi - small_lo == F(7, 4) - 3 * beta
            assert a > m_minus - a

            # Direct first-branch Cayley term is supercritical in all M1.
            assert F(7, 16) + beta > 1
            # Fixed-q Corollary 2.5(a) is also supercritical.
            assert F(1, 2) + F(15, 16) * beta > 1

            count += 1

print(f"exact rational M1 cells checked: {count}")
print("ALL ASSERTIONS PASSED")
