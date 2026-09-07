from fractions import Fraction
from math import gcd
import random


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def mobius(n):
    x = n
    p = 2
    k = 0
    while p * p <= x:
        if x % p == 0:
            x //= p
            k += 1
            if x % p == 0:
                return 0
            while x % p == 0:
                x //= p
        p += 1
    if x > 1:
        k += 1
    return -1 if k % 2 else 1


def phi(n):
    return sum(1 for a in range(1, n + 1) if gcd(a, n) == 1)


def ramanujan(c, n):
    # Integer divisor formula.
    return sum(d * mobius(c // d) for d in divisors(gcd(c, abs(n))))


def ramanujan_alt(c, n):
    s = Fraction(0, 1)
    for d in divisors(c):
        if n % (c // d) == 0:
            s += Fraction(mobius(d), d)
    return c * s


def kernel_direct(c1, c2, q1, q2, X1, X2, W):
    return sum(
        w * ramanujan(c1, X1 - q1 * x) * ramanujan(c2, X2 - q2 * x)
        for x, w in W.items()
    )


def kernel_double_shell(c1, c2, q1, q2, X1, X2, W):
    C = c1 * c2
    out = Fraction(0, 1)
    for d1 in divisors(c1):
        for d2 in divisors(c2):
            coeff = Fraction(C * mobius(d1) * mobius(d2), d1 * d2)
            if coeff == 0:
                continue
            n1, n2 = c1 // d1, c2 // d2
            mass = sum(
                w for x, w in W.items()
                if (X1 - q1 * x) % n1 == 0 and (X2 - q2 * x) % n2 == 0
            )
            out += coeff * mass
    return out


# 1. Ramanujan divisor identity.
checks = 0
for c in range(1, 30):
    for n in range(-40, 41):
        assert Fraction(ramanujan(c, n), 1) == ramanujan_alt(c, n)
        checks += 1
print('ramanujan_divisor_identity=PASS', checks)

# 2. Exact all-sector double-shell transform on finite integer weights.
rng = random.Random(1083)
checks = 0
for _ in range(1200):
    c1, c2 = rng.randint(1, 14), rng.randint(1, 14)
    q1, q2 = rng.randint(1, 12), rng.randint(1, 12)
    X1, X2 = rng.randint(-25, 25), rng.randint(-25, 25)
    W = {x: rng.randint(-3, 3) for x in range(-4, 5)}
    lhs = Fraction(kernel_direct(c1, c2, q1, q2, X1, X2, W), 1)
    rhs = kernel_double_shell(c1, c2, q1, q2, X1, X2, W)
    assert lhs == rhs, (c1, c2, q1, q2, X1, X2, lhs, rhs)
    checks += 1
print('all_sector_double_shell=PASS', checks)

# 3. x=r0 term is Ramanujan in the defects; it is phi only on shell.
checks = 0
found_offshell_difference = False
for c in range(2, 20):
    for E in range(-12, 13):
        val = ramanujan(c, E)
        if E == 0:
            assert val == phi(c)
        elif val != phi(c):
            found_offshell_difference = True
        checks += 1
assert found_offshell_difference
print('identity_term_defect_guardrail=PASS', checks)

# 4. Favorable coprime circles: (d1,d2) -> d1*d2 is bijective and coefficient collapses.
checks = 0
for c1 in range(1, 18):
    for c2 in range(1, 18):
        if gcd(c1, c2) != 1:
            continue
        seen = set()
        for d1 in divisors(c1):
            for d2 in divisors(c2):
                d = d1 * d2
                assert d not in seen
                seen.add(d)
                assert Fraction(mobius(d1) * mobius(d2), d1 * d2) == Fraction(mobius(d), d)
                checks += 1
        assert seen == set(divisors(c1 * c2))
print('favorable_single_shell_collapse=PASS', checks)

# 5. Shared circle prime: four distinct pair states do not collapse to one Mobius shell.
for p in [2, 3, 5, 7, 11]:
    states = {
        (1, 1): Fraction(1, 1),
        (p, 1): Fraction(-1, p),
        (1, p): Fraction(-1, p),
        (p, p): Fraction(1, p * p),
    }
    products = [d1 * d2 for d1, d2 in states]
    assert products.count(p) == 2
    assert sum(v for (d1, d2), v in states.items() if d1 * d2 == p) == Fraction(-2, p)
    assert Fraction(mobius(p), p) == Fraction(-1, p)
print('shared_prime_two_dimensional_shell=PASS')

# 6. Product-low on-shell completion to the two-circle Euler density.
checks = 0
for c1 in range(1, 22):
    for c2 in range(1, 22):
        for Y in [2, 3, 5, 8, 13, 21]:
            low = Fraction(0, 1)
            full = Fraction(phi(c1), c1) * Fraction(phi(c2), c2)
            for d1 in divisors(c1):
                for d2 in divisors(c2):
                    if d1 * d2 < Y:
                        low += Fraction(mobius(d1) * mobius(d2), d1 * d2)
            # O(tau(c1) tau(c2)/Y) elementary tail bound.
            bound = Fraction(len(divisors(c1)) * len(divisors(c2)), Y)
            assert abs(low - full) <= bound
            checks += 1
print('product_low_identity_completion=PASS', checks)

# 7. Coherent centering algebra.
checks = 0
for _ in range(5000):
    b1, b2, l1, l2 = [Fraction(rng.randint(-20, 20), rng.randint(1, 9)) for _ in range(4)]
    lhs = (b1 - l1) * (b2 - l2)
    rhs = b1 * b2 - l1 * b2 - b1 * l2 + l1 * l2
    assert lhs == rhs
    checks += 1
print('coherent_centering=PASS', checks)

# 8. Distinct semiprime insertion preserves Mobius parity when coprime to squarefree q.
checks = 0
primes = [2, 3, 5, 7, 11, 13, 17, 19]
for p in primes:
    for t in primes:
        if p == t:
            continue
        b = p * t
        assert mobius(b) == 1
        for q in range(1, 150):
            if mobius(q) == 0 or gcd(q, b) != 1:
                continue
            assert mobius(q * b) == mobius(q)
            checks += 1
print('semiprime_insertion_parity=PASS', checks)

print('G1083_DIAGNOSTICS_PASS')
