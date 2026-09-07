from __future__ import annotations

import math
import random


def tau(n: int) -> int:
    n = abs(n)
    if n == 0:
        raise ValueError("tau(0)")
    ans = 1
    p = 2
    while p * p <= n:
        if n % p == 0:
            e = 0
            while n % p == 0:
                n //= p
                e += 1
            ans *= e + 1
        p += 1 if p == 2 else 2
    if n > 1:
        ans *= 2
    return ans


def mobius(n: int) -> int:
    if n == 1:
        return 1
    n0 = n
    count = 0
    p = 2
    while p * p <= n:
        if n % p == 0:
            n //= p
            count += 1
            if n % p == 0:
                return 0
            while n % p == 0:
                n //= p
        p += 1 if p == 2 else 2
    if n > 1:
        count += 1
    return -1 if count % 2 else 1


def is_squarefree(n: int) -> bool:
    return mobius(n) != 0


def distinct_semiprime(n: int) -> bool:
    ps = []
    x = n
    p = 2
    while p * p <= x:
        while x % p == 0:
            ps.append(p)
            x //= p
        p += 1 if p == 2 else 2
    if x > 1:
        ps.append(x)
    return len(ps) == 2 and ps[0] != ps[1]


def square_hit_checks(trials: int = 4000) -> int:
    ok = 0
    for _ in range(trials):
        J = random.randint(4, 60)
        r = random.randint(2, 90)
        b0 = random.randint(1, 300)
        hits = []
        for j in range(J):
            b = b0 + r * j
            y = math.isqrt(b)
            if y * y == b:
                hits.append((j, y))
        M = len(hits)
        pair_count = M * (M - 1) // 2
        divisor_budget = sum(tau(r * d) for d in range(1, J))
        assert pair_count <= divisor_budget
        # Stronger exact check: for each separation, every square-hit pair gives a divisor pair.
        by_d = {d: 0 for d in range(1, J)}
        for a in range(M):
            j1, y1 = hits[a]
            for b in range(a + 1, M):
                j2, y2 = hits[b]
                d = j2 - j1
                assert (y2 - y1) * (y2 + y1) == r * d
                by_d[d] += 1
        for d, cnt in by_d.items():
            assert cnt <= tau(r * d)
        ok += 1
    return ok


def cross_product_checks(trials: int = 12000) -> int:
    # Build small exact affine examples by choosing q1,q2,b1,b2 with common differences.
    primes = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43]
    semis = sorted({p * t for i, p in enumerate(primes) for t in primes[i + 1 :]})
    qvals = [n for n in range(5, 120) if is_squarefree(n)]
    ok = 0
    attempts = 0
    while ok < trials and attempts < trials * 200:
        attempts += 1
        d = random.randint(1, 12)
        q1 = random.choice(qvals)
        q2 = random.choice(qvals)
        if q2 == q1 or (q2 - q1) % d:
            continue
        a = (q2 - q1) // d
        if a == 0:
            continue
        b1 = random.choice(semis)
        b2 = random.choice(semis)
        if b2 == b1 or (b2 - b1) % d:
            continue
        r = (b2 - b1) // d
        if r == 0:
            continue
        if math.gcd(b1, b2) != 1:
            continue
        if math.gcd(b1, q1 * q2) != 1 or math.gcd(b2, q1 * q2) != 1:
            continue
        n0 = a * b1 - q1 * r
        x1 = q2 * b1
        x2 = q1 * b2
        assert x1 - x2 == n0 * d
        assert is_squarefree(b1) and is_squarefree(b2)
        assert mobius(b1) == 1 and mobius(b2) == 1
        assert mobius(x1) == mobius(q2)
        assert mobius(x2) == mobius(q1)
        assert mobius(x1) * mobius(x2) == mobius(q1) * mobius(q2)
        assert math.gcd(x1, x2) == math.gcd(q1, q2)
        ok += 1
    assert ok == trials, (ok, attempts)
    return ok


def centering_split_checks(trials: int = 10000) -> int:
    ok = 0
    for _ in range(trials):
        beta1_ne = random.randint(-5, 7)
        beta2_ne = random.randint(-5, 7)
        beta1_sq = random.randint(-3, 4)
        beta2_sq = random.randint(-3, 4)
        lam1 = random.randint(-4, 6)
        lam2 = random.randint(-4, 6)
        lhs = (beta1_ne + beta1_sq - lam1) * (beta2_ne + beta2_sq - lam2)
        g1 = beta1_ne - lam1
        g2 = beta2_ne - lam2
        rhs = g1 * g2 + beta1_sq * g2 + g1 * beta2_sq + beta1_sq * beta2_sq
        assert lhs == rhs
        ok += 1
    return ok


if __name__ == "__main__":
    random.seed(1020)
    s = square_hit_checks()
    c = cross_product_checks()
    z = centering_split_checks()
    print("square_hit_divisor_budget_checks", s)
    print("cross_product_mobius_normal_form_checks", c)
    print("centered_square_split_checks", z)
    print("G1020_DIAGNOSTICS_PASS")
