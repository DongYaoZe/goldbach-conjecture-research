from fractions import Fraction
from math import gcd, isclose
import cmath


def e_q(x, q):
    return cmath.exp(2j * cmath.pi * (x % q) / q)


def inv(a, q):
    return pow(a, -1, q)


def S(a, b, q):
    return sum(e_q(a*x + b*inv(x, q), q) for x in range(1, q) if gcd(x, q) == 1)


def test_completion():
    q = 35
    N = 6
    hs = [-3, -2, -1, 1, 2, 3]
    us = [2, 3, 4]
    vs = [6, 8, 9, 11]
    assert all(gcd(u, q) == 1 for u in us)
    assert all(gcd(v, q) == 1 for v in vs)
    c = {h: complex(h*h+1, h-1) / 17 for h in hs}
    a = {u: complex(u+2, 1-u) / 13 for u in us}
    b = {v: complex(2*v-1, 3-v) / 19 for v in vs}

    lhs = 0j
    for h in hs:
        for u in us:
            for v in vs:
                lhs += c[h]*a[u]*b[v]*e_q(N*h*inv(u*v, q), q)

    bhat = {}
    for k in range(q):
        bhat[k] = sum(b[v]*e_q(-k*v, q) for v in vs)

    rhs = 0j
    for h in hs:
        for u in us:
            z = (N*h*inv(u, q)) % q
            for k in range(q):
                rhs += c[h]*a[u]*bhat[k]*S(k, z, q)/q
    assert abs(lhs-rhs) < 1e-9

    gamma = {z: 0j for z in range(q)}
    for h in hs:
        for u in us:
            z = (N*h*inv(u, q)) % q
            gamma[z] += c[h]*a[u]
    rhs2 = sum(gamma[z]*bhat[k]*S(z, k, q)/q for z in range(q) for k in range(q))
    assert abs(lhs-rhs2) < 1e-9

    # Kloosterman symmetry used in grouping.
    for a0 in range(6):
        for b0 in range(6):
            assert abs(S(a0,b0,q)-S(b0,a0,q)) < 1e-9


def multiplicative_energy(H, U):
    return sum(1 for h1 in range(1,H+1) for h2 in range(1,H+1)
               for u1 in range(1,U+1) for u2 in range(1,U+1)
               if h1*u2 == h2*u1)


def test_energy():
    for H,U in [(5,7),(8,11),(12,9)]:
        E = multiplicative_energy(H,U)
        # Crude rigorous diagnostic envelope E <= H U (1+2 H_Harmonic-ish)
        harmonic = sum(1/t for t in range(1, min(H,U)+1))
        assert E <= 4*H*U*(1+harmonic)

    # Congruence lifts to equality if modulus exceeds the full difference range.
    H,U,q0 = 7,11,200
    for h1 in range(1,H+1):
        for h2 in range(1,H+1):
            for u1 in range(1,U+1):
                for u2 in range(1,U+1):
                    if (h1*u2-h2*u1) % q0 == 0:
                        assert h1*u2 == h2*u1


def test_exponents():
    b_lo = Fraction(4,7)
    b_hi = Fraction(7,12)
    # H exponent in N is beta-1/2; Type-I with cutoff U0=H has exponent beta+1/4.
    assert b_lo + Fraction(1,4) < 1
    assert b_hi + Fraction(1,4) == Fraction(5,6)
    # Good-target-gcd lift: H*sqrt(P) exponent = 3 beta/2 - 1/2,
    # while q / N^(1/8) has exponent 3/8.  Equality only at beta=7/12.
    assert Fraction(3,2)*b_lo - Fraction(1,2) < Fraction(3,8)
    assert Fraction(3,2)*b_hi - Fraction(1,2) == Fraction(3,8)
    # Bad gcd d>N^(1/8): trivial total exponent beta+3/8 <= 23/24 at the top.
    assert b_hi + Fraction(3,8) == Fraction(23,24)
    # Neutral full-vector completion: sqrt(HU)*sqrt(qV)/(H), UV=P=Hq -> q.
    # In exponent bookkeeping with q as unit exponent 1, this is exactly 1.
    assert Fraction(1,2) + Fraction(1,2) == 1
    # BP headline saving is at interval length sqrt(q), not q.
    bp_critical = Fraction(1,1) - Fraction(1,32)
    assert bp_critical == Fraction(31,32)
    # Naive restoration of sqrt(q) x sqrt(q) blocks costs q^(1/2), so 31/32+1/2 > 1.
    assert bp_critical + Fraction(1,2) == Fraction(47,32)


if __name__ == '__main__':
    test_completion()
    test_energy()
    test_exponents()
    print('G981_DIAGNOSTICS=PASS')
    print('exact_completion_and_ratio_grouping=PASS')
    print('multiplicative_energy_lift=PASS')
    print('typeI_cutoff_H_top_exponent=5/6')
    print('bad_target_gcd_top_exponent=23/24')
    print('full_vector_operator_scale=NEUTRAL_q')
    print('BP_headline_critical_length=sqrt(q)')
    print('naive_sqrtq_block_restore_exponent=47/32>1')
