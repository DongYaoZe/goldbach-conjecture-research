from fractions import Fraction


def main():
    eta = Fraction(1, 2)
    # Low-conductor coefficient mass contributes Y^(3/2),
    # and A016 recovery contributes Y^(3/4).
    assert Fraction(3, 2) * eta == Fraction(3, 4)
    assert Fraction(1) - Fraction(3, 4) > 0
    # Explicit example: eta=1/2 gives H^(-5/8).
    assert Fraction(1) - Fraction(3, 4) * eta == Fraction(5, 8)
    print("low residual-character conductor ledger checks passed")


if __name__ == '__main__':
    main()
