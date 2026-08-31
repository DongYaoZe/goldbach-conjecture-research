from math import gcd
from fractions import Fraction


def vp(n, p):
    e = 0
    while n % p == 0 and n:
        n //= p
        e += 1
    return e


def bezout(a, b):
    """Return g,x,y with x*a+y*b=g>0."""
    def eg(x, y):
        if y == 0:
            return x, 1, 0
        g, u, v = eg(y, x % y)
        return g, v, u - (x // y) * v
    g, x, y = eg(abs(a), abs(b))
    if a < 0:
        x = -x
    if b < 0:
        y = -y
    return g, x, y


def solve_linear(a, b, m):
    """Solve a*x=b mod m; return one solution and the period."""
    g = gcd(a, m)
    assert b % g == 0
    aa, bb, mm = a // g, b // g, m // g
    return (bb * pow(aa, -1, mm)) % mm, mm


def rep_for_class(cls, g, modulus):
    if g == 1:
        return 1
    for j in range(10000):
        u = cls + j * g
        if gcd(u, modulus) == 1:
            return u
    raise RuntimeError("no representative found")


def check_local_exponents():
    cells = 0
    for e in range(0, 13):
        for a in range(0, 13):
            for f in range(0, 13):
                m = a + f
                residual = max(e - m, 0)
                # Minimal normalization: absorb the c p-part exactly when p divides v.
                absorbed = f if residual > 0 else 0
                Sexp = a + absorbed
                Lexp = Sexp + residual
                expected = e if m < e else a
                assert Lexp == expected
                if residual > 0:
                    gexp = min(Sexp, residual)
                    wexp = residual - gexp
                    assert Sexp == m
                    assert gexp == min(m, e - m)
                    assert wexp == max(e - 2 * m, 0)
                cells += 1
    return cells


def check_packet(S, v, c0, m, k):
    """
    Verify the exact overlap cusp-packet parametrization.
    L=S*v, g=(S,v), w=v/g, (c0,v)=1.
    The packet over cusp numerators u mod g must partition the full
    ordinary Kloosterman unit variable Y mod S*c0, and the generalized
    exponent with Fourier index w*k equals e_{S*c0}(m*Y^{-1}+kY).
    """
    assert gcd(c0, v) == 1
    g = gcd(S, v)
    w = v // g
    L = S * v
    M = S * c0
    classes = [u for u in range(1, g + 1) if gcd(u, g) == 1] if g > 1 else [1]
    seen = []
    matrices = 0

    for cls in classes:
        u = rep_for_class(cls, g, M)
        gg, d0, y0 = bezout(u, S)
        assert gg == 1
        b0 = -y0
        assert u * d0 - S * b0 == 1

        for Y in range(1, M + 1):
            if gcd(Y, M) != 1:
                continue
            if g > 1 and (Y - c0 * pow(u, -1, g)) % g:
                continue

            # Y = c0*d0 - v*tau (mod S*c0).
            tau0, period = solve_linear(v, c0 * d0 - Y, M)
            found = False
            for j in range(40):
                tau = tau0 + j * period
                C = L * tau
                D = c0 - u * v * tau
                if gcd(C, D) == 1:
                    found = True
                    break
            assert found

            gg, A, y2 = bezout(D, C)
            assert gg == 1
            B = -y2
            assert A * D - B * C == 1

            X = A * u + B * S
            Ycalc = C * b0 + D * d0
            assert (Ycalc - Y) % M == 0
            assert C * u + D * S == S * c0
            assert C % L == 0
            assert D % v == c0 % v
            assert (X * Ycalc - 1) % M == 0

            ordinary = Fraction(m * pow(Y, -1, M) + k * Y, M)
            generalized = Fraction(m * X, M) + Fraction(k * Ycalc, M)
            assert (generalized - ordinary).denominator == 1
            seen.append(Y % M)
            matrices += 1

    units = [Y % M for Y in range(1, M + 1) if gcd(Y, M) == 1]
    assert sorted(seen) == sorted(units)
    return {
        "S": S, "v": v, "c0": c0, "g": g, "w": w,
        "L": L, "M": M, "cusps": len(classes),
        "units": len(units), "matrices": matrices,
    }


def check_energy_ledger():
    # Same-b diagonal P^5 remains below P^(11/2-2delta) for every delta<1/4.
    for dnum in range(1, 250):
        delta = Fraction(dnum, 1000)
        if delta >= Fraction(1, 4):
            continue
        target = Fraction(11, 2) - 2 * delta
        assert Fraction(5, 1) < target
        assert Fraction(6, 1) - target == Fraction(1, 2) + 2 * delta
    return 249


if __name__ == "__main__":
    cells = check_local_exponents()
    cases = [
        (4, 8, 3), (8, 4, 3), (6, 12, 5), (12, 18, 5),
        (9, 27, 4), (16, 8, 3), (10, 15, 7), (12, 8, 5),
        (25, 125, 3), (18, 24, 5),
    ]
    rows = [check_packet(*z, m=7, k=11) for z in cases]
    ledger = check_energy_ledger()
    print(f"p-adic exponent cells: {cells}")
    for row in rows:
        print(row)
    print(f"energy-ledger delta cells: {ledger}")
    print("G680 LOCAL CONDUCTOR / CUSP-PACKET CHECK PASS")
