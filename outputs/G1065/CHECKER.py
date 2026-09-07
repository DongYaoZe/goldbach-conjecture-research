from fractions import Fraction
from itertools import product


def burgess_defect(theta: Fraction, r: int) -> Fraction:
    return ((Fraction(1, 4) - theta) * r + Fraction(1, 4)) / (r * r)


def check_burgess():
    thetas = [Fraction(1, 100), Fraction(1, 20), Fraction(1, 10),
              Fraction(1, 5), Fraction(6, 25), Fraction(249, 1000)]
    checks = 0
    for theta in thetas:
        assert 0 < theta < Fraction(1, 4)
        for r in range(2, 201):
            d = burgess_defect(theta, r)
            assert d > 0, (theta, r, d)
            checks += 1
    return checks


def check_zero_disk_exponents():
    amp_exp = Fraction(1, 100)
    order_two_power = 8
    m_exp = order_two_power * amp_exp
    assert m_exp == Fraction(2, 25)
    radius_decay = 1 - m_exp
    assert radius_decay == Fraction(23, 25)
    dh_decay = Fraction(3, 4)
    assert radius_decay > dh_decay
    return 3


def check_resonance_sign_model():
    # Abstract quadratic-character sign model on nonzero support.
    # If chi(M)=sigma*chi(-a)*chi(v)*chi(n) and chi(M)=chi(k)*chi(E),
    # then chi(k)chi(E)chi(v)chi(n)=sigma*chi(-a).
    checks = 0
    signs = (-1, 1)
    for sigma, chia, chiv, chin, chik in product(signs, repeat=5):
        chiM = sigma * chia * chiv * chin
        # Force multiplicativity by defining chiE from chiM=chik*chiE.
        chiE = chiM * chik
        lhs = chik * chiE * chiv * chin
        rhs = sigma * chia
        assert lhs == rhs
        checks += 1
    return checks


def main():
    b = check_burgess()
    z = check_zero_disk_exponents()
    r = check_resonance_sign_model()
    print("G1065 DIAGNOSTIC CHECK PASS")
    print("burgess_subquarter_defect_checks", b)
    print("zero_disk_exponent_checks", z)
    print("resonance_sign_model_checks", r)
    print("finite checks are diagnostic only")


if __name__ == "__main__":
    main()
