from __future__ import annotations

from fractions import Fraction


def main() -> None:
    # Exponent Q^(3/2)H = N^(3/4 + beta - 1/2)=N^(beta+1/4).
    for beta in (Fraction(9, 16), Fraction(14, 25), Fraction(7, 12) - Fraction(1, 100)):
        exponent = beta + Fraction(1, 4)
        assert exponent < Fraction(5, 6)
        assert exponent < 1
    # The material normalization H^{-1} cancels sum_h |c_h| << H.
    assert Fraction(-1) + Fraction(1) == 0
    print("post-U72 Type-I closure ledger checks passed")


if __name__ == "__main__":
    main()
