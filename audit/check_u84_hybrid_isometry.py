"""Small exact/numerical check for U84's CRT hybrid isometry.

The check uses arbitrary complex residual vectors, so it tests the actual
unitary/CRT assertion rather than a special choice of character coefficients.
"""
from __future__ import annotations

import cmath
import math
import random


def units(m: int):
    return [x for x in range(m) if math.gcd(x, m) == 1]


def check(c: int, q1: int, q2: int) -> float:
    assert math.gcd(c, q1 * q2) == 1
    M = c * q1 * q2
    uc, um = units(c), units(M)
    rng = random.Random(8401 + M)
    f = {x: complex(rng.random() - .5, rng.random() - .5) for x in uc}
    # Any reciprocal-phase product has modulus one.  Use a nontrivial one.
    def phase(x: int) -> complex:
        a = pow(x, -1, M)
        return cmath.exp(2j * math.pi * (17 * a % M) / M) * cmath.exp(
            -2j * math.pi * (29 * a % M) / M
        )

    lhs = sum(abs(phase(x) * f[x % c]) ** 2 for x in um) / len(um)
    rhs = sum(abs(f[x]) ** 2 for x in uc) / len(uc)
    return abs(lhs - rhs)


def main() -> None:
    errs = [check(c, q1, q2) for c, q1, q2 in [(15, 7, 11), (35, 13, 17), (77, 19, 23)]]
    assert max(errs) < 1e-12, errs
    print("U84_HYBRID_ISOMETRY_CHECK=PASS")
    print("max_abs_error=%.3e" % max(errs))


if __name__ == "__main__":
    main()
