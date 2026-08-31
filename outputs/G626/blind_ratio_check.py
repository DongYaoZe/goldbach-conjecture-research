from __future__ import annotations

from itertools import product
from math import gcd


def residuals(windows):
    out = []
    for tup in product(*windows):
        r = 1
        for q in tup:
            r *= q
        out.append((r, tup))
    return out


def classify_pair(t1, t2):
    r1 = 1
    r2 = 1
    for q in t1:
        r1 *= q
    for q in t2:
        r2 *= q
    s = gcd(r1, r2)
    a, b = r1 // s, r2 // s
    assert gcd(a, b) == 1
    mismatches = tuple(i for i, (x, y) in enumerate(zip(t1, t2)) if x != y)
    return r1, r2, s, a, b, mismatches


def zero_shift_solutions(windows, H):
    rs = residuals(windows)
    sols = []
    for (r1, t1), (r2, t2) in product(rs, repeat=2):
        for h1 in range(H, 2 * H + 1):
            for h2 in range(H, 2 * H + 1):
                if h2 * r1 != h1 * r2:
                    continue
                _, _, s, a, b, mismatches = classify_pair(t1, t2)
                assert h1 % a == 0
                assert h2 % b == 0
                d1, d2 = h1 // a, h2 // b
                assert d1 == d2
                sols.append((t1, t2, h1, h2, s, a, b, mismatches, d1))
    return sols


def test_general_parameterization():
    windows = [(5, 7), (127, 131)]
    H = 40
    sols = zero_shift_solutions(windows, H)
    assert sols
    for rec in sols:
        t1, t2, h1, h2, s, a, b, mismatches, d = rec
        assert h1 == a * d and h2 == b * d
        assert max(a, b) <= 2 * H
    # At least one nonliteral small-window swap survives.
    swaps0 = [x for x in sols if x[7] == (0,)]
    assert swaps0, 'expected one-window swap in the small window'
    # A pure large-window swap cannot survive because reduced quotients exceed h-range.
    swaps1 = [x for x in sols if x[7] == (1,)]
    assert not swaps1, 'large-window swap should be excluded by quotient scale'
    return len(sols), len(swaps0)


def test_prime_residual_j1_collapse():
    # R-scale prime residuals are much larger than H ~ sqrt(R), so off-diagonal ratios cannot fit h~H.
    windows = [(101, 103, 107)]
    H = 10
    sols = zero_shift_solutions(windows, H)
    assert sols
    for rec in sols:
        t1, t2, *_ = rec
        assert t1 == t2, rec
    return len(sols)


def test_subset_formula_disjoint_windows():
    windows = [(5, 7), (11, 13), (17, 19)]
    for (r1, t1), (r2, t2) in product(residuals(windows), repeat=2):
        _, _, s, a, b, mismatches = classify_pair(t1, t2)
        aa = bb = 1
        ss = 1
        for i, (x, y) in enumerate(zip(t1, t2)):
            if x == y:
                ss *= x
            else:
                aa *= x
                bb *= y
        assert (s, a, b) == (ss, aa, bb)
        assert len(mismatches) == sum(x != y for x, y in zip(t1, t2))
    return len(residuals(windows)) ** 2


def main():
    nsol, nswap = test_general_parameterization()
    j1 = test_prime_residual_j1_collapse()
    pairs = test_subset_formula_disjoint_windows()
    print('G626 blind ratio checker: PASS')
    print('general zero-shift solutions:', nsol)
    print('small-window one-swap solutions:', nswap)
    print('J=1 diagonal-only solutions:', j1)
    print('subset-pair identities checked:', pairs)


if __name__ == '__main__':
    main()
