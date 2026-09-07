import cmath
import math
from fractions import Fraction
from itertools import product


def primitive_root(q):
    phi = q - 1
    factors = []
    n = phi
    p = 2
    while p * p <= n:
        if n % p == 0:
            factors.append(p)
            while n % p == 0:
                n //= p
        p += 1
    if n > 1:
        factors.append(n)
    for g in range(2, q):
        if all(pow(g, phi // f, q) != 1 for f in factors):
            return g
    raise RuntimeError("no primitive root")


def character_table(q):
    g = primitive_root(q)
    dlog = {}
    x = 1
    for k in range(q - 1):
        dlog[x] = k
        x = (x * g) % q

    chars = []
    for j in range(q - 1):
        def chi(x, j=j):
            x %= q
            if x == 0:
                return 0j
            return cmath.exp(2j * math.pi * j * dlog[x] / (q - 1))
        chars.append(chi)
    return chars


def test_centered_character_expansion():
    maxerr = 0.0
    for q in (11, 13, 17, 19):
        chars = character_table(q)
        taus = [sum(chi(y) * cmath.exp(2j * math.pi * y / q) for y in range(1, q)) for chi in chars]
        energy = sum(abs(tau) ** 2 for tau in taus)
        assert abs(energy - (q - 1) ** 2) < 1e-8
        assert abs(taus[0] + 1) < 1e-10
        for a in range(1, min(q, 6)):
            for x in range(1, q):
                lhs = cmath.exp(2j * math.pi * ((a * pow(x, -1, q)) % q) / q) + 1 / (q - 1)
                rhs = 0j
                for j in range(1, q - 1):
                    rhs += taus[j] * chars[j](a).conjugate() * chars[j](x)
                rhs /= (q - 1)
                maxerr = max(maxerr, abs(lhs - rhs))
                assert abs(lhs - rhs) < 1e-9
    print("PASS centered multiplicative-character expansion maxerr=", maxerr)


def test_product_plancherel():
    q = 1009
    chars = character_table(q)
    rs = [30, 42, 66, 70]
    ps = [101, 103, 107]
    pairs = [(r, p) for r in rs for p in ps]
    products = [r * p for r, p in pairs]
    assert max(products) < q * 8  # not needed for this toy orthogonality check
    # Choose a much larger prime modulus so products are distinct modulo q2.
    q2 = 5003
    chars2 = character_table(q2)
    assert len(set(x % q2 for x in products)) == len(products)
    coeff = {(r, p): complex((i % 3) - 1, ((2 * i) % 5) - 2) for i, (r, p) in enumerate(pairs)}
    lhs = 0.0
    for chi in chars2:
        C = sum(coeff[(r, p)] * chi((r * p) % q2) for r, p in pairs)
        lhs += abs(C) ** 2
    rhs = (q2 - 1) * sum(abs(v) ** 2 for v in coeff.values())
    rel = abs(lhs - rhs) / max(1.0, rhs)
    assert rel < 1e-9
    print("PASS multiplicative Plancherel on injective product set relerr=", rel)


def test_dft_zero_mode():
    M = 5
    d = 3
    vals = {}
    for k in product(range(M), repeat=d):
        s = sum((j + 1) * k[j] for j in range(d))
        vals[k] = complex((s % 7) - 3, ((2 * s + 1) % 5) - 2)
    def ft(xi):
        z = 0j
        for k, v in vals.items():
            phase = -2j * math.pi * sum(k[j] * xi[j] for j in range(d)) / M
            z += v * cmath.exp(phase)
        return z
    zero = ft((0,) * d)
    direct = sum(vals.values())
    assert abs(zero - direct) < 1e-10
    lhs = sum(abs(ft(xi)) ** 2 for xi in product(range(M), repeat=d))
    rhs = (M ** d) * sum(abs(v) ** 2 for v in vals.values())
    assert abs(lhs - rhs) / rhs < 1e-10
    print("PASS DFT zero-mode identity and Parseval")


def test_entropy_ledger():
    base = Fraction(22, 5)
    vals = []
    for d in range(7):
        exponent = base - Fraction(d, 2)
        vals.append((d, exponent))
    assert vals[-1][1] == Fraction(7, 5)
    needed_d = Fraction(54, 5)
    assert needed_d > 6
    extra_after_full = Fraction(7, 5) + 1
    assert extra_after_full == Fraction(12, 5)
    print("PASS ideal d-dimensional root-entropy ledger")
    print("d_to_exponent=", [(d, str(e)) for d, e in vals])
    print("full_6d_exponent=7/5; extra_logs_needed_beyond_full_root_entropy=12/5+delta")


if __name__ == "__main__":
    test_centered_character_expansion()
    test_product_plancherel()
    test_dft_zero_mode()
    test_entropy_ledger()
    print("ALL_G979_DIAGNOSTIC_CHECKS_PASSED")
