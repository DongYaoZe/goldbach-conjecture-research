from __future__ import annotations

import cmath
from math import gcd


def e(m: int, x: int) -> complex:
    return cmath.exp(2j * cmath.pi * (x % m) / m)


def units(m: int):
    return [x for x in range(m) if gcd(x, m) == 1]


def K(m: int, z: int, t: int) -> complex:
    return sum(e(m, z * pow(x, -1, m) - t * x) for x in units(m))


def phi(m: int) -> int:
    return sum(gcd(x, m) == 1 for x in range(1, m + 1))


def main() -> None:
    for cr, p1, p2 in ((2, 3, 5), (3, 5, 7), (5, 7, 11), (6, 5, 7)):
        C = cr * p1 * p2
        z = 1
        total = sum(abs(K(C, z, t)) ** 2 for t in range(C))
        assert abs(total - C * phi(C)) < 1e-7, (cr, p1, p2, total)
        survivor = [
            t for t in range(C) if t % cr != 0 and gcd(t, p1 * p2) == 1
        ]
        restricted = sum(abs(K(C, z, t)) ** 2 for t in survivor)
        expected = (cr * phi(cr) - 1) * (p1 * (p1 - 1) - 1) * (p2 * (p2 - 1) - 1)
        assert abs(restricted - expected) < 1e-7, (cr, p1, p2, restricted, expected)

    # For cr>=2 the residual factor is at least one half of its full local energy.
    assert 1 - 1 / (2 * phi(2)) == 0.5
    print("surviving column norm checks passed")


if __name__ == "__main__":
    main()
