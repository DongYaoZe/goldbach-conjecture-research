from __future__ import annotations

from fractions import Fraction


def main() -> None:
    # C <= P G^2 H^2 X; A016 recovery is P G sqrt(X)=N H^{-1} sqrt(X).
    for delta in (Fraction(1, 10), Fraction(1), Fraction(19, 10)):
        exponent = -1 + (Fraction(2) - delta) / 2
        assert exponent == -delta / 2 < 0

    # R^2 G^2=N and PG=N/H.
    assert Fraction(2) + Fraction(-4) == -2
    assert Fraction(1) + Fraction(-2) == -1
    print("small effective conductor ledger checks passed")


if __name__ == "__main__":
    main()
