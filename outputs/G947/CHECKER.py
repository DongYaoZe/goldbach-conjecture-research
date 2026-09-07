from fractions import Fraction
from math import gcd
from itertools import combinations


def mobius(n: int) -> int:
    if n == 1:
        return 1
    x = n
    s = 0
    p = 2
    while p * p <= x:
        if x % p == 0:
            x //= p
            s += 1
            if x % p == 0:
                return 0
            while x % p == 0:
                x //= p
        p += 1
    if x > 1:
        s += 1
    return -1 if s % 2 else 1


def prime_divisors(n: int):
    out = []
    p = 2
    x = n
    while p * p <= x:
        if x % p == 0:
            out.append(p)
            while x % p == 0:
                x //= p
        p += 1
    if x > 1:
        out.append(x)
    return out


def assignment_sum(xs, logs, l0):
    k = len(xs)
    total = Fraction(0)
    for mask in range(1 << k):
        sign = -1 if mask.bit_count() % 2 else 1
        val = l0
        mon = Fraction(1)
        for j in range(k):
            if (mask >> j) & 1:
                val += logs[j]
                mon *= xs[j]
        total += sign * val * mon
    return total


def factorized_sum(xs, logs, l0):
    k = len(xs)
    prod = Fraction(1)
    for x in xs:
        prod *= 1 - x
    total = l0 * prod
    for j in range(k):
        other = Fraction(1)
        for r in range(k):
            if r != j:
                other *= 1 - xs[r]
        total -= logs[j] * xs[j] * other
    return total


def check_walsh_identity():
    for k in range(1, 7):
        xs = [Fraction(j + 2, j + 5) for j in range(k)]
        logs = [Fraction(2 * j + 3, j + 2) for j in range(k)]
        l0 = Fraction(17, 11)
        a = assignment_sum(xs, logs, l0)
        b = factorized_sum(xs, logs, l0)
        assert a == b, (k, a, b)

        ones = [Fraction(1) for _ in range(k)]
        z = assignment_sum(ones, logs, l0)
        if k == 1:
            assert z == -logs[0], (k, z, logs[0])
        else:
            assert z == 0, (k, z)
    print("PASS exact top-Walsh factorization and tau=0 vanishing order")


def check_transfer():
    cases = 0
    toggles = 0
    for c in range(2, 100):
        for a in range(1, min(c, 15)):
            if gcd(a, c) != 1:
                continue
            for E in range(1, c + 1):
                if mobius(E) == 0:
                    continue
                for k in range(1, min(c + 1, 40)):
                    if gcd(a, k) != 1:
                        continue
                    rem = c - k * E
                    if rem <= 0 or rem % a:
                        continue
                    n = rem // a
                    if mobius(n) == 0:
                        continue
                    d = gcd(E, c)
                    e = gcd(k, c // d)
                    q = d * e
                    if gcd(d, e) != 1 or mobius(d) == 0 or mobius(e) == 0:
                        continue
                    E1 = E // d
                    k2 = k // e
                    if n % q:
                        continue
                    n2 = n // q
                    c2 = c // q
                    assert k2 * E1 + a * n2 == c2
                    cases += 1
                    for p in prime_divisors(q):
                        if d % p == 0:
                            k_new = p * k
                            E_new = E // p
                            ratio = Fraction(k_new, E_new) / Fraction(k, E)
                            assert ratio == p * p
                        else:
                            assert e % p == 0
                            k_new = k // p
                            E_new = p * E
                            ratio = Fraction(k_new, E_new) / Fraction(k, E)
                            assert ratio == Fraction(1, p * p)

                        assert k_new * E_new + a * n == c
                        assert mobius(E_new) != 0
                        d_new = gcd(E_new, c)
                        e_new = gcd(k_new, c // d_new)
                        q_new = d_new * e_new
                        assert q_new == q
                        assert E_new // d_new == E1
                        assert k_new // e_new == k2
                        assert n // q_new == n2
                        assert c // q_new == c2
                        assert k_new * E_new == k * E
                        assert (d_new == d // p and e_new == e * p) or (d_new == d * p and e_new == e // p)
                        toggles += 1
    assert cases > 100 and toggles > 100
    print(f"PASS prime-transfer involution cases={cases} toggles={toggles}")


if __name__ == "__main__":
    check_walsh_identity()
    check_transfer()
    print("G947_CHECKER=PASS")
