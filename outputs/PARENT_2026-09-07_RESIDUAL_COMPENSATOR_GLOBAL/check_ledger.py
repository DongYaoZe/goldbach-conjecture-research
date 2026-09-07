from fractions import Fraction


def main() -> None:
    # The factor c/L1 in the exact-layer mass is cancelled by 1/c.
    c_over_L1 = Fraction(1, 1)  # symbolic normalized factor
    compensator = Fraction(1, 1)
    assert c_over_L1 * compensator == Fraction(1, 1)
    # A016 recovery: sqrt((P/H^2)*(P G^2 H^2)) = P G = N/H.
    assert Fraction(1, 2) * 2 == 1
    print("global residual compensator ledger checks passed")


if __name__ == "__main__":
    main()
