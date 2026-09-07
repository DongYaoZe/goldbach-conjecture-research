from collections import defaultdict
from itertools import combinations
from math import gcd


def divisors(n):
    n = abs(n)
    if n == 0:
        return None
    out = []
    d = 1
    while d * d <= n:
        if n % d == 0:
            out.append(d)
            if d * d != n:
                out.append(n // d)
        d += 1
    return out


# 1. Equal-slope CRT slope: U = M1+M2 modulo C on coprime pairs.
crt_cases = 0
for m1 in range(5, 70):
    for m2 in range(5, 70):
        if gcd(m1, m2) != 1:
            continue
        c = m1 * m2
        u = (m1 + m2) % c
        assert u % m1 == m2 % m1
        assert u % m2 == m1 % m2
        crt_cases += 1
assert crt_cases > 1000
print("PASS equal-slope CRT slope cases=", crt_cases)


# 2. Canonical map fibers are <=2 and exactly 2 on clean coprime image.
fib = defaultdict(list)
for m1 in range(5, 55):
    for m2 in range(5, 55):
        if gcd(m1, m2) != 1:
            continue
        key = (m1 * m2, 4 * (m1 + m2) ** 2)
        fib[key].append((m1, m2))
max_fiber = max(map(len, fib.values()))
assert max_fiber == 2
for key, vals in fib.items():
    # Every clean coprime image has both orders and no others.
    assert len(vals) == 2
    assert vals[0] == (vals[1][1], vals[1][0])
print("PASS canonical (C,D) ordered fiber max=", max_fiber)


# 3. Fixed-D congruence is exactly equivalent to the two divisibilities.
div_cases = 0
for m1 in range(7, 45):
    for m2 in range(7, 45):
        if gcd(m1, m2) != 1:
            continue
        c = m1 * m2
        # Mix canonical and noncanonical lifts of the same residue class.
        base = 4 * (m1 + m2) ** 2
        for t in (-3, -1, 0, 2, 5):
            D = base + t * c
            cong = (D - base) % c == 0
            divs = ((4 * m2 * m2 - D) % m1 == 0 and
                    (4 * m1 * m1 - D) % m2 == 0)
            assert cong == divs
            div_cases += 1
assert div_cases > 1000
print("PASS fixed-D congruence/divisibility equivalence cases=", div_cases)


# 4. Exact six ordered 2-prime/2-prime decompositions of four-prime L.
primes = [5, 7, 11, 13]
L = 1
for p in primes:
    L *= p
ordered = []
for idxs in combinations(range(4), 2):
    c1 = primes[idxs[0]] * primes[idxs[1]]
    c2 = L // c1
    ordered.append((c1, c2))
assert len(ordered) == 6
assert len(set(ordered)) == 6
print("PASS four-prime ordered semiprime decompositions=", len(ordered))


# 5. Finite arbitrary-lift fixed-D fibers satisfy the divisor envelope.
# Choose several D values, including canonical and shifted representatives.
P = 31
I = range(P, 2 * P + 1)
seed_pairs = [(32, 33), (35, 37), (41, 43)]
Ds = []
for a, b in seed_pairs:
    if gcd(a, b) == 1:
        c = a * b
        base = 4 * (a + b) ** 2
        Ds.extend([base, base + c, base - 2 * c])
Ds.extend([0, 4 * 37 * 37])

for D in Ds:
    actual = []
    envelope = 0
    zero_rows = 0
    for m2 in I:
        n = 4 * m2 * m2 - D
        if n == 0:
            zero_rows += 1
            envelope += len(I)
        else:
            ds = divisors(n)
            envelope += sum(1 for d in ds if P <= d <= 2 * P)
        for m1 in I:
            if gcd(m1, m2) != 1:
                continue
            if (D - 4 * (m1 + m2) ** 2) % (m1 * m2) == 0:
                actual.append((m1, m2))
    assert len(actual) <= envelope
    assert zero_rows <= 1
print("PASS finite arbitrary fixed-D fibers obey divisor envelope; tested D count=", len(Ds))


# 6. Top exponent ledger: equal-slope support exponent 1 cannot meet 1+2 eta.
for eta in (0.001, 0.01, 0.05, 0.1):
    assert 1.0 < 1.0 + 2.0 * eta
print("PASS G951 threshold exponent strictly exceeds equal-slope exponent for eta>0")

print("G1074 CHECKER PASS")
