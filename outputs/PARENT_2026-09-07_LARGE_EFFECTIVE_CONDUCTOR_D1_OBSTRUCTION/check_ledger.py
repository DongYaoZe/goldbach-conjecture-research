from fractions import Fraction


def main() -> None:
    # R=H^2 and G=Q/R, hence R^2 G^2=Q^2=N.
    assert Fraction(2) + Fraction(2) * Fraction(-1) == 0
    # A016 target PN H^{-2 theta}; d=1 envelope is PN H^2.
    # The exponent gap is 2+2 theta > 0 for every theta>0.
    theta = Fraction(1, 10)
    assert Fraction(2) + 2 * theta > 0
    print("large-conductor d=1 obstruction ledger checks passed")


if __name__ == "__main__":
    main()
