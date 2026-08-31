import math


def sieve(n: int) -> list[int]:
    s = bytearray(b"\x01") * (n + 1)
    s[:2] = b"\x00\x00"
    for i in range(2, int(n**0.5) + 1):
        if s[i]:
            s[i*i:n+1:i] = b"\x00" * (((n - i*i)//i) + 1)
    return [i for i in range(2, n + 1) if s[i]]


TRIAL = sieve(100_000)


def isprime(n: int) -> bool:
    if n < 2:
        return False
    for p in TRIAL:
        if p*p > n:
            return True
        if n % p == 0:
            return n == p
    # Deterministic Miller-Rabin for 64-bit values if trial range is exhausted.
    d = n - 1
    s = 0
    while d % 2 == 0:
        s += 1
        d //= 2
    for a in (2, 325, 9375, 28178, 450775, 9780504, 1795265022):
        if a % n == 0:
            continue
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x*x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def dyadic_below(x: int) -> int:
    return 1 << (x.bit_length() - 1)


EXAMPLES = [
    # eta-scale label, N, ell, p, q
    (0.45, 100_000_000, 4127, 107, 131),
    (0.40, 100_000_000, 1637, 167, 227),
    (0.38, 10_000_000_000, 6521, 821, 1091),
    (0.25, 10_000_000_000, 331, 3659, 4219),
    (1/3, 1_000_000_000_000, 10301, 653, 70019),
]

for eta, N, ell, p, q in EXAMPLES:
    m = ell*p*q
    n = N - m
    H = dyadic_below(ell)
    divisors = sorted([1, p, q, p*q, ell, ell*p, ell*q, m])
    shell = [d for d in divisors if H <= d < 2*H]
    dcomp = p*q
    assert isprime(ell) and isprime(p) and isprime(q) and isprime(n)
    assert shell == [ell]
    assert math.gcd(N, m) == 1
    assert dcomp > math.sqrt(N)  # stronger than d > sqrt(N)/log^L N in these examples
    A = -math.log(dcomp)
    physical = math.log(n) * A
    print({
        "eta_label": eta,
        "N": N,
        "H_dyadic": H,
        "log_H/log_N": math.log(H)/math.log(N),
        "ell": ell,
        "p": p,
        "q": q,
        "m": m,
        "reflected_prime": n,
        "shell_divisors": shell,
        "A_H(m)": A,
        "physical_summand": physical,
    })

print("PASS: all finite examples have one dyadic shell divisor and a strictly negative prime-reflected summand")
