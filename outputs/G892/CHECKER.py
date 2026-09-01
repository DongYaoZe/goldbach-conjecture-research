from fractions import Fraction
import random

# G892 finite diagnostics only. These checks are not proofs of asymptotic claims.

def affine_checks():
    rng = random.Random(892)
    n = 0
    for _ in range(5000):
        a = rng.randint(2, 80)
        q0 = rng.randint(1, 200)
        c0 = rng.randint(1, 120)
        B0 = rng.randint(100, 500)
        N0 = a * B0 - q0 * c0
        k = rng.randint(0, 30)
        r = c0 + a * k
        j1 = rng.randint(-20, 20)
        j2 = rng.randint(-20, 20)
        q1 = q0 + a * j1
        q2 = q0 + a * j2
        b1 = B0 + q0 * k + c0 * j1 + a * j1 * k
        b2 = B0 + q0 * k + c0 * j2 + a * j2 * k
        D = j2 - j1
        assert a * b1 - q1 * r == N0
        assert a * b2 - q2 * r == N0
        assert q2 - q1 == a * D
        assert b2 - b1 == r * D
        assert q2 * b1 - q1 * b2 == N0 * D
        assert b1 == (N0 + q1 * r) // a
        assert b2 == (N0 + q2 * r) // a
        n += 1
    return n

def exponent_checks():
    # On strict M1, kappa <= 1/12. V/Y has exponent 1/2-kappa*eta.
    kappamax = Fraction(1, 12)
    etas = [Fraction(1, 10), Fraction(1, 4), Fraction(1, 2), Fraction(1, 1)]
    rows = []
    for eta in etas:
        exponent = Fraction(1, 2) - kappamax * eta
        assert exponent > 0
        rows.append((eta, exponent))
    return rows

def support_separation_checks():
    # Abstract compact-support criterion: if supp W is inside [-B,B], |r0|/R<=B0,
    # and V/Y > B+B0, then every nonzero geometric translate is outside support.
    rng = random.Random(893)
    n = 0
    for _ in range(10000):
        B = rng.uniform(1.0, 5.0)
        B0 = rng.uniform(1.0, 5.0)
        Y = rng.uniform(2.0, 100.0)
        V = Y * (B + B0 + rng.uniform(0.1, 20.0))
        d = rng.uniform(1.0, Y)
        rho_over_R = rng.uniform(-B0, B0)
        for k in (-3, -2, -1, 1, 2, 3):
            arg = rho_over_R - k * V / d
            assert abs(arg) > B
            n += 1
    return n

if __name__ == '__main__':
    print('affine_identity_checks', affine_checks())
    for eta, exponent in exponent_checks():
        print(f'eta={eta}: worst V/Y exponent={exponent}')
    print('support_separation_checks', support_separation_checks())
    print('G892_DIAGNOSTICS_PASS')
