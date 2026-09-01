from __future__ import annotations

from itertools import product
from math import gcd, prod


def prime_factors(n: int) -> list[int]:
    out: list[int] = []
    p = 2
    while p * p <= n:
        if n % p == 0:
            out.append(p)
            while n % p == 0:
                n //= p
        p += 1
    if n > 1:
        out.append(n)
    return out


def is_squarefree(n: int) -> bool:
    return all(n % (p * p) for p in prime_factors(n))


def phi(n: int) -> int:
    ans = n
    for p in prime_factors(n):
        ans = ans // p * (p - 1)
    return ans


def squarefree_divisors(n: int) -> list[int]:
    ds = [1]
    for p in prime_factors(n):
        ds += [d * p for d in list(ds)]
    return sorted(ds)


def phi_star(d: int) -> int:
    """Number of primitive characters of squarefree conductor d."""
    if d == 1:
        return 1
    return prod(p - 2 for p in prime_factors(d))


def pair_product_conductor_counts(q1: int, q2: int) -> tuple[int, int, dict[int, int]]:
    """Enumerate abstract local character exponents in cyclic groups of order p-1.

    At p dividing both moduli, a detector pair contributes local exponents a,b and
    the product character exponent is a+b.  At p dividing only one modulus there
    is one local exponent.  The product conductor contains p iff that exponent is
    nonzero.  This is enough to count product conductors exactly.
    """
    assert is_squarefree(q1) and is_squarefree(q2)
    g = gcd(q1, q2)
    L = q1 * q2 // g
    local: list[tuple[int, list[int]]] = []
    for p in prime_factors(L):
        if q1 % p == 0 and q2 % p == 0:
            vals = [(a + b) % (p - 1) for a in range(p - 1) for b in range(p - 1)]
        else:
            vals = list(range(p - 1))
        local.append((p, vals))

    counts = {d: 0 for d in squarefree_divisors(L)}
    for state in product(*[vals for _, vals in local]):
        d = 1
        for (p, _), exponent in zip(local, state):
            if exponent != 0:
                d *= p
        counts[d] += 1
    return g, L, counts


def check_fresh_detector_ledger() -> None:
    cases = [(15, 21), (35, 55), (33, 65), (77, 91)]
    for q1, q2 in cases:
        g, L, counts = pair_product_conductor_counts(q1, q2)
        assert sum(counts.values()) == phi(q1) * phi(q2)
        for d, count in counts.items():
            assert count == phi(g) * phi_star(d), (q1, q2, d, count)

        principal_mass = counts[1] / (phi(q1) * phi(q2))
        assert principal_mass == 1 / phi(L)

        # Exact on-shell projector mass: every character factor is 1 on the
        # physical congruence support, so the projector equals its normalized count.
        for D in squarefree_divisors(L):
            low_count = sum(count for d, count in counts.items() if d <= D)
            low_mass = low_count / (phi(q1) * phi(q2))
            exact_formula = sum(phi_star(d) for d in squarefree_divisors(L) if d <= D) / phi(L)
            assert abs(low_mass - exact_formula) < 1e-15
            high_mass = 1.0 - low_mass
            assert abs((low_mass + high_mass) - 1.0) < 1e-15

            # Uniform crude collar bound used asymptotically: M(D) <= (D/L) tau(L)^2.
            tauL = len(squarefree_divisors(L))
            rhs = (D / L) * tauL * tauL
            assert low_mass <= rhs + 1e-15

        print(
            f"fresh q1={q1} q2={q2} g={g} L={L} "
            f"kernel={phi(g)} principal_mass={principal_mass:.12g} PASS"
        )


def enumerate_product_conductors(d1: int, d2: int) -> list[int]:
    """Enumerate true product conductors of abstract primitive local characters.

    At an exclusive prime the product is necessarily nonprincipal locally. At a
    shared prime p, both local exponents are nonzero; their sum may cancel.
    """
    assert is_squarefree(d1) and is_squarefree(d2)
    L = d1 * d2 // gcd(d1, d2)
    local_states: list[tuple[int, list[int]]] = []
    for p in prime_factors(L):
        in1 = d1 % p == 0
        in2 = d2 % p == 0
        if in1 and in2:
            vals = [(a + b) % (p - 1) for a in range(1, p - 1) for b in range(1, p - 1)]
        else:
            vals = list(range(1, p - 1))
        # p=2 has no primitive character of exact squarefree conductor containing 2.
        if not vals:
            return []
        local_states.append((p, vals))
    out: list[int] = []
    for state in product(*[vals for _, vals in local_states]):
        c = 1
        for (p, _), exponent in zip(local_states, state):
            if exponent != 0:
                c *= p
        out.append(c)
    return out


def check_inherited_conductor_floor() -> None:
    cases = [(15, 21), (35, 55), (35, 65), (55, 77), (77, 91)]
    checked = 0
    for d1, d2 in cases:
        if not (is_squarefree(d1) and is_squarefree(d2)):
            continue
        h = gcd(d1, d2)
        floor_num = d1 * d2
        floor_den = h * h
        for conductor in enumerate_product_conductors(d1, d2):
            assert conductor * floor_den >= floor_num, (d1, d2, conductor, floor_num / floor_den)
            checked += 1
        print(f"inherited d1={d1} d2={d2} h={h} floor={floor_num/floor_den:g} PASS")
    assert checked > 0
    print(f"inherited_product_conductor_states={checked}")


def check_burgess_endpoint() -> None:
    # Formal fixed-modulus exponent in N for A=N^(1/2-kappa), L=N^(1+o(1))/g.
    # Relative r=3 exponent: -(1/3)(1/2-kappa)+1/9 = -1/18+kappa/3.
    from fractions import Fraction

    kappa = Fraction(1, 12)
    r3 = -Fraction(1, 18) + kappa / 3
    r2 = -Fraction(1, 16) + kappa / 2
    assert r3 == -Fraction(1, 36)
    assert r2 == -Fraction(1, 48)
    print(f"burgess_formal_endpoint_r2={r2} r3={r3} PASS")


if __name__ == "__main__":
    check_fresh_detector_ledger()
    check_inherited_conductor_floor()
    check_burgess_endpoint()
    print("ALL_G737_DIAGNOSTICS_PASSED")
