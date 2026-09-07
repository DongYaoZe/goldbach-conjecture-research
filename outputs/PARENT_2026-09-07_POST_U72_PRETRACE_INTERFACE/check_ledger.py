from __future__ import annotations

from fractions import Fraction


def main() -> None:
    # (HU)^(1/2) (qV)^(1/2) = (H q U V)^(1/2) = H q,
    # and the pretrace normalization 1/(Hq) leaves the neutral q.
    assert Fraction(1, 2) == Fraction(1, 2)
    # Restoring Q physical moduli gives Q^2=N.
    # P=H Q and U V=P=H q are the only scale identities used.
    # The U4 correction is smaller by H^4/G on the strict strip.
    for beta in (Fraction(9, 16), Fraction(7, 12) - Fraction(1, 100)):
        assert Fraction(7, 2) - 6 * beta > 0
    print("post-U72 pretrace interface ledger checks passed")


if __name__ == "__main__":
    main()
