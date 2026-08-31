from __future__ import annotations

from fractions import Fraction
from math import gcd, isqrt, tau, pi, cos, sin


def e2pi(x: float) -> complex:
    return complex(cos(2*pi*x), sin(2*pi*x))


def kloosterman(m: int, n: int, c: int) -> complex:
    s = 0j
    for x in range(1, c):
        if gcd(x, c) == 1:
            xb = pow(x, -1, c)
            s += e2pi(((m*x + n*xb) % c) / c)
    return s


def check_selector() -> int:
    count = 0
    for b in range(2, 70):
        for a in range(2, 70):
            if gcd(a, b) != 1 or a == b:
                continue
            d = a - b
            c = a*b
            r = a + b
            assert c == b*(b+d)
            assert r == 2*b + d
            assert r*r - d*d == 4*c
            assert (r-d) % 2 == 0 and (r+d) % 2 == 0
            bb = (r-d)//2
            aa = (r+d)//2
            assert (aa, bb) == (a, b)
            assert gcd(d, c) == 1
            # Converse selector reconstruction from (d,c) and the positive root.
            disc = d*d + 4*c
            rr = isqrt(disc)
            assert rr*rr == disc
            assert (rr-d) % 2 == 0
            assert (rr+d) % 2 == 0
            assert (rr-d)//2 == b
            assert (rr+d)//2 == a
            count += 1
    return count


def check_selector_converse() -> int:
    count = 0
    for d in range(-30, 31):
        if d == 0:
            continue
        for c in range(2, 1600):
            if gcd(d, c) != 1:
                continue
            disc = d*d + 4*c
            r = isqrt(disc)
            if r*r != disc or r <= abs(d):
                continue
            if (r-d) % 2 or (r+d) % 2:
                continue
            b = (r-d)//2
            a = (r+d)//2
            assert a > 0 and b > 0
            assert a-b == d and a*b == c
            assert gcd(a,b) == 1
            count += 1
    return count


def check_crt() -> tuple[int, float]:
    count = 0
    err = 0.0
    for b in range(2, 19):
        for a in range(2, 19):
            if a == b or gcd(a,b) != 1:
                continue
            d = a-b
            c = a*b
            for A in range(1, 8):
                for k in range(-4, 5):
                    lhs = kloosterman((A * pow(d, -1, b)) % b, k, b)
                    lhs *= kloosterman((A * pow(d, -1, a)) % a, k, a)
                    rhs = kloosterman(A*d, k, c)
                    ee = abs(lhs-rhs)
                    err = max(err, ee)
                    assert ee < 2e-10, (a,b,d,A,k,lhs,rhs,ee)
                    count += 1
    return count, err


def check_exponents() -> None:
    raw_energy = Fraction(6,1)
    target0 = Fraction(11,2)
    deficit = raw_energy-target0
    assert deficit == Fraction(1,2)
    diagonal = Fraction(5,1)
    # diagonal < 11/2 - 2delta iff delta < 1/4
    assert target0-diagonal == Fraction(1,2)
    assert (target0 - 2*Fraction(1,5)) > diagonal
    assert (target0 - 2*Fraction(1,4)) == diagonal

    # Fixed CRT modulus c~P^2.  For a selector-sparse d-row family
    # (P^o(1) rows) and a full k interval of length P, an operator bound
    # ||alpha||||beta|| c^(1-eta) has P-exponent 5/2-2 eta.
    # It beats the direct sparse-row Weil exponent P^2 only if eta>=1/4.
    assert Fraction(5,2) - 2*Fraction(1,4) == 2
    # Pascadi's strongest illustrative balanced-composite saving c^(-1/12)
    # therefore gives P^(7/3), still worse than P^2 Weil.
    assert Fraction(5,2) - 2*Fraction(1,12) == Fraction(7,3)
    assert Fraction(7,3) > 2
    # Generic Theorem 1.1 exponent c^(-1/700) is weaker still.
    assert Fraction(5,2) - 2*Fraction(1,700) > Fraction(7,3)
    # ABL's explicit delta-progression q^(3/2) cost at q=P^(1/2).
    assert Fraction(3,2)*Fraction(1,2) == Fraction(3,4)


if __name__ == '__main__':
    n1 = check_selector()
    n2 = check_selector_converse()
    n3, err = check_crt()
    check_exponents()
    print('G649 SELECTOR CHECKS PASS')
    print(f'forward split-selector tuples={n1}')
    print(f'converse split-selector tuples={n2}')
    print(f'CRT Kloosterman tuples={n3}, max_error={err:.3e}')
    print('selector: c=b(b+d), r=2b+d, r^2-d^2=4c')
    print('primitive condition: gcd(b,b+d)=1 iff gcd(d,c)=1 on selector support')
    print('energy: raw P^6, target P^(11/2-2delta), same-b diagonal P^5; diagonal harmless iff delta<1/4')
