from math import gcd, lcm


def liouville(n: int) -> int:
    if n <= 0:
        raise ValueError("liouville expects n>=1")
    x = n
    omega = 0
    p = 2
    while p * p <= x:
        while x % p == 0:
            omega += 1
            x //= p
        p += 1 if p == 2 else 2
    if x > 1:
        omega += 1
    return -1 if omega % 2 else 1


def mobius(n: int) -> int:
    if n <= 0:
        raise ValueError("mobius expects n>=1")
    x = n
    k = 0
    p = 2
    while p * p <= x:
        if x % p == 0:
            x //= p
            k += 1
            if x % p == 0:
                return 0
        p += 1 if p == 2 else 2
    if x > 1:
        k += 1
    return -1 if k % 2 else 1


def divisors(n: int):
    return [d for d in range(1, n + 1) if n % d == 0]


def reflection(T: int, x: int) -> int:
    assert 0 < x < T
    return liouville(x) * liouville(T - x)


def G2(N: int) -> int:
    return sum(reflection(N, a) for a in range(1, N))


# 1. Master reflection lift R_{2c/q}(x)=R_{2c}(qx).
master_cases = 0
for c in range(2, 90):
    for q in divisors(c):
        T = 2 * c // q
        for x in range(1, T):
            assert reflection(T, x) == reflection(2 * c, q * x)
            master_cases += 1
print(f"PASS master reflection lift cases={master_cases}")


# 2. Root-lattice autocorrelation lift.
lattice_cases = 0
for c in range(5, 70):
    for q in divisors(c):
        T = 2 * c // q
        for P in range(1, 6):
            for x0 in range(1, T):
                for t in range(-3, 4):
                    x = x0 - 2 * P * t
                    if not (0 < x < T):
                        continue
                    for s in range(-2, 3):
                        if s == 0:
                            continue
                        y = x0 - 2 * P * (t + s)
                        if not (0 < y < T):
                            continue
                        lhs = reflection(T, x) * reflection(T, y)
                        rhs = reflection(2 * c, q * x) * reflection(2 * c, q * y)
                        assert lhs == rhs
                        lattice_cases += 1
print(f"PASS root-lattice autocorrelation lift cases={lattice_cases}")


# 3. Arbitrary-weight divisor-target compression.
compression_cases = 0
for c in range(2, 50):
    ds = divisors(c)
    weights = {q: ((3 * q + c) % 7) - 3 for q in ds}
    lhs = sum(weights[q] * G2(2 * c // q) for q in ds)
    rhs = 0
    for n in range(1, 2 * c):
        inner = sum(weights[q] for q in ds if n % q == 0)
        rhs += reflection(2 * c, n) * inner
    assert lhs == rhs
    compression_cases += 1
print(f"PASS arbitrary divisor-target compression cases={compression_cases}")


# 4. Artificial complete Mobius specialization -> coprimality projector.
mobius_cases = 0
for c in range(2, 70):
    lhs = sum(mobius(q) * G2(2 * c // q) for q in divisors(c))
    rhs = sum(
        reflection(2 * c, n)
        for n in range(1, 2 * c)
        if gcd(n, c) == 1
    )
    assert lhs == rhs
    mobius_cases += 1
print(f"PASS Mobius descendant sum -> gcd projector cases={mobius_cases}")


# 5. Exact divisor-lattice intersection count.
gram_cases = 0
for X in range(1, 150):
    for q1 in range(1, 15):
        for q2 in range(1, 15):
            exact = sum(1 for n in range(1, X + 1) if n % q1 == 0 and n % q2 == 0)
            formula = X // lcm(q1, q2)
            assert exact == formula
            gram_cases += 1
print(f"PASS divisor-lattice intersection count cases={gram_cases}")
