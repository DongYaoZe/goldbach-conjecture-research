from __future__ import annotations

import math
import random


def prime_divisors(n: int) -> list[int]:
    n = abs(n)
    out: list[int] = []
    p = 2
    while p * p <= n:
        if n % p == 0:
            out.append(p)
            while n % p == 0:
                n //= p
        p += 1 if p == 2 else 2
    if n > 1:
        out.append(n)
    return out


def prime_assignments(p: int) -> list[tuple[int, int]]:
    # Positive coprime pairs with de=p.
    out = []
    for d in range(1, p + 1):
        if p % d:
            continue
        e = p // d
        if math.gcd(d, e) == 1:
            out.append((d, e))
    return out


def check_assignment_multiplicity() -> int:
    primes = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]
    for p in primes:
        got = prime_assignments(p)
        assert got == [(1, p), (p, 1)]
    return len(primes)


def check_reciprocal_tail(trials: int = 5000) -> int:
    rng = random.Random(1060)
    checked = 0
    for _ in range(trials):
        # Build polynomial-size synthetic row targets with repeated prime powers allowed.
        c = 1
        base_primes = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31]
        rng.shuffle(base_primes)
        for p in base_primes[: rng.randint(1, 7)]:
            c *= p ** rng.randint(1, 3)
        ps = prime_divisors(c)
        for P in [2, 3, 5, 7, 10, 15, 25, 50, 100]:
            tail = [p for p in ps if p >= P]
            exact_mass = 2.0 * sum(1.0 / p for p in tail)
            if tail:
                rhs = 2.0 * math.log(c) / (P * math.log(P))
                assert exact_mass <= rhs + 1e-12, (c, P, tail, exact_mass, rhs)
                assert len(tail) <= math.log(c) / math.log(P) + 1e-12
            else:
                assert exact_mass == 0.0
            checked += 1
    return checked


def check_log_budget() -> int:
    # Verify the exponent arithmetic used in the tail theorem on sample budgets.
    checked = 0
    for A in range(1, 31):
        for Cphys in range(0, 31):
            B = A + Cphys + 4
            exponent = Cphys + 1 - B
            assert exponent <= -A - 3
            checked += 1
    return checked


def main() -> None:
    n1 = check_assignment_multiplicity()
    n2 = check_reciprocal_tail()
    n3 = check_log_budget()
    print(f"PASS prime q assignment multiplicity primes={n1}")
    print(f"PASS reciprocal large-prime tail checks={n2}")
    print(f"PASS fixed-log exponent budget checks={n3}")
    print("G1060_CHECKER=PASS")


if __name__ == "__main__":
    main()
