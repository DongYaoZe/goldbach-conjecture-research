from fractions import Fraction


def main():
    eta = Fraction(6, 5)
    assert Fraction(1) - Fraction(3, 4) * eta == Fraction(1, 10)
    # U76 with X=H^(3/2) gives H^(-1/4).
    assert Fraction(1) - Fraction(3, 2) / 2 == Fraction(1, 4)
    assert eta < Fraction(4, 3)
    assert eta < Fraction(3, 2)
    print("higher residual-character threshold ledger checks passed")


if __name__ == '__main__':
    main()
