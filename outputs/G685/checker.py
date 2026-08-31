from math import gcd


def squarefree(n: int) -> bool:
    p = 2
    x = n
    while p * p <= x:
        if x % p == 0:
            x //= p
            if x % p == 0:
                return False
            while x % p == 0:
                x //= p
        p += 1
    return True


def mu_sf(n: int) -> int:
    assert squarefree(n)
    x = n
    p = 2
    w = 0
    while p * p <= x:
        if x % p == 0:
            w += 1
            x //= p
            while x % p == 0:
                x //= p
        p += 1
    if x > 1:
        w += 1
    return -1 if w % 2 else 1


def liouville(n: int) -> int:
    assert n > 0
    x = n
    p = 2
    w = 0
    while p * p <= x:
        while x % p == 0:
            w += 1
            x //= p
        p += 1
    if x > 1:
        w += 1
    return -1 if w % 2 else 1


def pairwise_coprime(vals):
    for i in range(len(vals)):
        for j in range(i + 1, len(vals)):
            if gcd(vals[i], vals[j]) != 1:
                return False
    return True

cases = 0
prog_cases = 0
groups = {}
for a in range(1, 8):
    for k in range(1, 20):
        if gcd(a, k) != 1:
            continue
        for E in range(2, 45):
            if gcd(a, E) != 1:
                continue
            for n in range(2, 55):
                c2 = k * E + a * n
                if gcd(E, c2) != 1:
                    continue
                for r in range(1, 8):
                    Ep = E + a * r
                    np = n - k * r
                    if np <= 1:
                        continue
                    if gcd(Ep, c2) != 1 or gcd(a, Ep) != 1:
                        continue
                    if gcd(k, n) != 1 or gcd(k, np) != 1:
                        continue
                    if not all(squarefree(v) for v in (E, Ep, n, np)):
                        continue
                    # same-endpoint coprimality is forced by the exact selectors
                    if gcd(E, n) != 1 or gcd(Ep, np) != 1:
                        continue
                    g = gcd(E, Ep)
                    h = gcd(n, np)
                    if gcd(g, h) != 1 or r % (g * h) != 0:
                        raise AssertionError((a, k, E, n, r, 'gh'))
                    s = r // (g * h)
                    X, Xp = E // g, Ep // g
                    Y, Yp = n // h, np // h
                    if gcd(X, Xp) != 1 or gcd(Y, Yp) != 1:
                        raise AssertionError('same-side peel')
                    if X * Yp - Xp * Y != -c2 * s:
                        raise AssertionError('primitive determinant')
                    p = gcd(E, np)
                    q = gcd(Ep, n)
                    # reduced cross gcds
                    if p != gcd(X, Yp) or q != gcd(Xp, Y):
                        raise AssertionError('cross gcd reduction')
                    if not pairwise_coprime((g, h, p, q)):
                        raise AssertionError('ghpq coprimality')
                    A = E // (g * p)
                    B = Ep // (g * q)
                    C = n // (h * q)
                    D = np // (h * p)
                    if not pairwise_coprime((A, B, C, D)):
                        raise AssertionError('ABCD pairwise')
                    if p * p * A * D - q * q * B * C != -c2 * s:
                        raise AssertionError('C4 determinant')
                    sign_mu = mu_sf(E) * mu_sf(Ep) * mu_sf(n) * mu_sf(np)
                    Z = Ep * n // (g * h)
                    Zp = E * np // (g * h)
                    if Zp - Z != -c2 * s:
                        raise AssertionError('Z shift')
                    if sign_mu != liouville(Z) * liouville(Zp):
                        raise AssertionError('Liouville compression')
                    if Z != q * q * B * C or Zp != p * p * A * D:
                        raise AssertionError('cross square factors')
                    cases += 1
                    key = (a, c2, E, r, g, h)
                    groups.setdefault(key, []).append((k, Z))

# Check exact sparse-progression step whenever the finite sample contains two k's
for (a, c2, E, r, g, h), vals in groups.items():
    Ep = E + a * r
    vals = sorted(set(vals))
    for i in range(1, len(vals)):
        k0, z0 = vals[i - 1]
        k1, z1 = vals[i]
        dk = k1 - k0
        if dk % (a * h) != 0:
            continue
        dell = dk // (a * h)
        expected = -(E * Ep // g) * dell
        if z1 - z0 != expected:
            raise AssertionError(('progression step', (a,c2,E,r,g,h), vals[i-1], vals[i], expected))
        prog_cases += 1

print(f'G685 exact C4/Liouville cases: {cases}')
print(f'G685 sparse-progression step comparisons: {prog_cases}')
print('G685 blind structural checker: PASS')
