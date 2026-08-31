from math import gcd


def mobius(n: int) -> int:
    if n <= 0:
        return 0
    x = n
    mu = 1
    p = 2
    while p * p <= x:
        if x % p == 0:
            x //= p
            mu = -mu
            if x % p == 0:
                return 0
            while x % p == 0:
                x //= p
        p += 1
    if x > 1:
        mu = -mu
    return mu


def check_identities(limit=35):
    checked = 0
    for a in range(1, 9):
        for k in range(1, 11):
            if gcd(a, k) != 1:
                continue
            for E in range(1, limit):
                if gcd(a, E) != 1:
                    continue
                for n in range(1, limit):
                    c2 = k * E + a * n
                    if gcd(a, c2) != 1 or gcd(k, c2) != 1:
                        continue
                    if gcd(E, c2) != 1 or gcd(n, c2) != 1:
                        continue
                    for r in range(-6, 7):
                        if r == 0:
                            continue
                        Ep = E + a * r
                        np = n - k * r
                        if Ep <= 0 or np <= 0:
                            continue
                        if k * Ep + a * np != c2:
                            raise AssertionError('affine target failed')
                        g = gcd(E, Ep)
                        h = gcd(n, np)
                        assert g == gcd(E, abs(r))
                        assert h == gcd(n, abs(r))
                        assert gcd(g, h) == 1
                        assert r % (g * h) == 0
                        s = r // (g * h)
                        X, Xp = E // g, Ep // g
                        Y, Yp = n // h, np // h
                        assert gcd(X, Xp) == 1
                        assert gcd(Y, Yp) == 1
                        assert X * Yp - Xp * Y == -c2 * s
                        assert Xp - X == a * h * s
                        assert Yp - Y == -k * g * s

                        # Reparametrize the k-line, then peel the exact n-side gcd h.
                        invE_a = pow(E, -1, a) if a > 1 else 0
                        kap = (c2 * invE_a) % a if a > 1 else 0
                        assert (k - kap) % a == 0
                        j = (k - kap) // a if a > 1 else k
                        qE = (c2 - kap * E) // a
                        qEp = (c2 - kap * Ep) // a
                        assert n == qE - E * j
                        assert np == qEp - Ep * j
                        if h == 1:
                            j0 = 0
                        else:
                            j0 = (qE * pow(E, -1, h)) % h
                        assert (j - j0) % h == 0
                        ell = (j - j0) // h
                        QE = (qE - E * j0) // h
                        QEp = (qEp - Ep * j0) // h
                        u = g * ell
                        assert Y == QE - X * u
                        assert Yp == QEp - Xp * u
                        assert Xp * QE - X * QEp == c2 * s

                        # When all four original Mobius signs are nonzero, the exact common
                        # same-side gcd signs square out without using cancellation.
                        if all(mobius(v) != 0 for v in (E, Ep, n, np)):
                            assert mobius(E) * mobius(Ep) == mobius(X) * mobius(Xp)
                            assert mobius(n) * mobius(np) == mobius(Y) * mobius(Yp)
                        checked += 1
    return checked


def incidence_diagnostic(T=1200, a=3, k=5):
    # E_t=1+3t and n_t=(5T+1)-5t satisfy (a,E_t)=(k,n_t)=1.
    E0 = 1
    n0 = 5 * T + 1
    c2 = k * E0 + a * n0
    rows = []
    total = 0
    large = {5: 0, 10: 0, 20: 0, 40: 0}
    small_s = {5: 0, 10: 0, 20: 0, 40: 0}
    for t in range(T):
        E = E0 + a * t
        n = n0 - k * t
        if gcd(E, c2) != 1 or gcd(n, c2) != 1:
            continue
        for r in range(-(t), T - t):
            if r == 0:
                continue
            Ep = E + a * r
            np = n - k * r
            if Ep <= 0 or np <= 0:
                continue
            if gcd(Ep, c2) != 1 or gcd(np, c2) != 1:
                continue
            g = gcd(E, Ep)
            h = gcd(n, np)
            assert gcd(g, h) == 1 and r % (g * h) == 0
            s = abs(r) // (g * h)
            total += 1
            for G in large:
                if g >= G or h >= G:
                    large[G] += 1
                if s <= T // G:
                    small_s[G] += 1
    for G in sorted(large):
        rows.append((G, large[G] / total, small_s[G] / total))
    return total, rows


if __name__ == '__main__':
    checked = check_identities()
    total, rows = incidence_diagnostic()
    print(f'identity/reparam cases: {checked}')
    print(f'incidence diagnostic tuples: {total}')
    for G, lg, ss in rows:
        print(f'G={G:2d}  large_same_side_gcd_fraction={lg:.6f}  small_primitive_s_fraction={ss:.6f}')
    print('G668 checker: PASS')
