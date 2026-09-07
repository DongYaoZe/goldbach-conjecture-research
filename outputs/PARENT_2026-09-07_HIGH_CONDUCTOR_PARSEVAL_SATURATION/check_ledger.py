from fractions import Fraction


def main():
    # c > H^(3/2), Y=H^(6/5): low L2 mass <= H^(2*6/5-2*3/2).
    exponent = 2 * Fraction(6, 5) - 2 * Fraction(3, 2)
    assert exponent == Fraction(-3, 5)
    assert Fraction(1) + exponent > 0
    print("high-conductor Parseval saturation ledger checks passed")


if __name__ == '__main__':
    main()
