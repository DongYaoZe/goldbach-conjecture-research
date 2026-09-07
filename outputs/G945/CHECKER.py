from math import gcd
from random import Random


def mobius(n: int) -> int:
    if n == 1:
        return 1
    x = n
    sign = 1
    p = 2
    while p * p <= x:
        if x % p == 0:
            x //= p
            sign = -sign
            if x % p == 0:
                return 0
            while x % p == 0:
                x //= p
        p += 1
    if x > 1:
        sign = -sign
    return sign


def legendre(a: int, p: int) -> int:
    a %= p
    if a == 0:
        return 0
    x = pow(a, (p - 1) // 2, p)
    return -1 if x == p - 1 else x


def chi4(n: int) -> int:
    n %= 4
    if n % 2 == 0:
        return 0
    return 1 if n == 1 else -1


def chi8(n: int, kind: int = 1) -> int:
    n %= 8
    if n % 2 == 0:
        return 0
    # kind=1: (2/n), values + on 1,7 and - on 3,5.
    v = 1 if n in (1, 7) else -1
    if kind == 1:
        return v
    # kind=-1: (-2/n)=(-1/n)(2/n).
    return v * (1 if n in (1, 5) else -1)


def test_master_lift() -> int:
    rng = Random(94501)
    cases = 0
    for _ in range(20000):
        B = rng.randint(1, 200)
        h = rng.randint(1, 80)
        C0 = rng.randint(1, 400)
        C = h * C0
        t = gcd(B, C // h)
        g = h * t
        a = B // t
        c = C // g
        v = rng.randint(1, 60)
        n = rng.randint(1, 60)
        M = c - a * v * n
        assert g * M == C - B * h * v * n
        cases += 1
    return cases


def test_sign_chronology() -> int:
    rng = Random(94502)
    cases = 0
    for _ in range(100000):
        B = rng.randint(1, 300)
        h = rng.randint(1, 100)
        C = h * rng.randint(1, 500)
        v = rng.randint(1, 100)
        g = gcd(B * h, C)
        if g % h:
            continue
        t = g // h
        if mobius(h * v) == 0 or mobius(g) == 0:
            continue
        lhs = mobius(h * v) * mobius(g)
        rhs = mobius(v) * mobius(t)
        assert lhs == rhs
        cases += 1
    return cases


def test_odd_reflection_eigenmap() -> int:
    rng = Random(94503)
    cases = 0
    for q in (3, 5, 7, 11, 13, 17, 19):
        for _ in range(2500):
            a = rng.randrange(1, q)
            c = q * rng.randint(1, 50)
            eps = legendre(-a, q)
            for w in (rng.randint(1, 500), rng.randint(1, 500)):
                assert legendre(c - a * w, q) == eps * legendre(w, q)
                cases += 1
    return cases


def test_2adic_reflection_eigenmap() -> int:
    cases = 0
    for a in range(1, 32, 2):
        for c in range(2, 66, 2):
            eps = chi4(-a) * ((-1) ** (c // 2))
            for w in range(1, 64):
                assert chi4(c - a * w) == eps * chi4(w)
                cases += 1
    for kind in (1, -1):
        for a in range(1, 32, 2):
            for c in range(4, 68, 4):
                eps = chi8(-a, kind) * ((-1) ** (c // 4))
                for w in range(1, 64):
                    assert chi8(c - a * w, kind) == eps * chi8(w, kind)
                    cases += 1
    return cases


def test_projector_character_cancellation() -> int:
    rng = Random(94504)
    cases = 0
    # Odd q_* model; d is a coprime dangerous quadratic mask prime.
    for q, d in ((5, 3), (7, 5), (11, 3), (13, 7), (17, 5)):
        for _ in range(5000):
            a = rng.randrange(1, q)
            c = q * rng.randint(1, 50)
            w = rng.randint(1, 1000)
            M = c - a * w
            chiM = legendre(M, q)
            chiw = legendre(w, q)
            psiw = legendre(w, d)
            eta_w = chiw * psiw
            eps = legendre(-a, q)
            lhs = chiM * eta_w
            rhs = eps * (1 if gcd(w, q) == 1 else 0) * psiw
            assert lhs == rhs
            cases += 1
    return cases


def test_grouping_identity() -> int:
    rng = Random(94505)
    cases = 0
    for _ in range(1000):
        h = rng.randint(1, 15)
        vmax = rng.randint(4, 14)
        nmax = rng.randint(4, 14)
        # Arbitrary deterministic physical weight, including zeros.
        def W(v, n):
            return ((7 * v + 11 * n + 3 * h) % 13) - 6

        direct = 0
        grouped = {}
        for v in range(1, vmax + 1):
            for n in range(1, nmax + 1):
                coeff = mobius(v) * mobius(n) * W(v, n)
                z = h * v * n
                direct += coeff * (3 * z + 1)
                grouped[z] = grouped.get(z, 0) + coeff
        regrouped = sum(Az * (3 * z + 1) for z, Az in grouped.items())
        assert direct == regrouped
        cases += 1
    return cases


if __name__ == '__main__':
    counts = {
        'master_lift': test_master_lift(),
        'sign_chronology': test_sign_chronology(),
        'odd_reflection': test_odd_reflection_eigenmap(),
        'two_adic_reflection': test_2adic_reflection_eigenmap(),
        'projector_character_cancellation': test_projector_character_cancellation(),
        'grouping': test_grouping_identity(),
    }
    for k, v in counts.items():
        print(f'PASS {k}: {v} cases')
    print('ALL_G945_DIAGNOSTICS_PASSED')
