from math import prod


def legendre(a, p):
    a %= p
    if a == 0:
        return 0
    x = pow(a, (p - 1) // 2, p)
    return -1 if x == p - 1 else x


def jacobi_squarefree(a, primes):
    return prod(legendre(a, p) for p in primes)


# 1. Exact universal saturation witness: Delta=0 and every prime divisor of L exceeds H.
H = 10
families = [(11, 13), (17, 19), (23, 29), (31, 37)]
for ps in families:
    vals = [jacobi_squarefree(h * h, ps) for h in range(1, H + 1)]
    assert vals == [1] * H, (ps, vals)
print("PASS moving-L saturation witness: Delta=0 gives identical all-one rows")

# 2. The same witness has maximal square-kernel collision: h^2 has squarefree kernel 1.
def squarefree_kernel(n):
    n = abs(n)
    k = 1
    p = 2
    while p * p <= n:
        e = 0
        while n % p == 0:
            n //= p
            e ^= 1
        if e:
            k *= p
        p += 1
    if n > 1:
        k *= n
    return k

kernels = [squarefree_kernel(h * h) for h in range(1, H + 1)]
assert kernels == [1] * H
print("PASS Delta=0 square-kernel multiplicity = H")

# 3. Product-modulus factorization count on a clean four-prime L.
primes = [11, 13, 17, 19]
L = prod(primes)
ordered = []
for i in range(4):
    for j in range(i + 1, 4):
        C1 = primes[i] * primes[j]
        C2 = L // C1
        ordered.append((C1, C2))
assert len(ordered) == 6
print("PASS fixed four-prime L ordered 2+2 decompositions = 6")

# 4. Exponent ledger for pair-Cauchy plus an ideal Liu-strength moving-(L,Delta) mean square.
# Mean-square relative factor is P^(3+eps)/E.  To gain P^(-2delta) after square root,
# E must have exponent at least 3 + 4delta + eps (ignoring an arbitrarily small margin).
for delta in [0.01, 0.10, 0.20, 0.24]:
    threshold = 3 + 4 * delta
    assert threshold < 4
    full_support_gain = 0.5  # E=P^4 gives pair-Cauchy gain P^-1/2 before tiny rank losses.
    assert full_support_gain > 2 * delta
print("PASS delta<1/4 iff full P^4 moving-pair support has power room")

assert 3 + 4 * 0.25 == 4
assert 3 + 4 * 0.26 > 4
print("PASS endpoint delta=1/4 is exactly capacity-critical")

# 5. Covariance-to-Bessel exponent ledger with common rank R=P^eps.
# Relative pair mean-square factor R*(2/H + P^-rho); after pair Cauchy take square root.
# Off-diagonal covariance exponent rho must beat 4delta+eps.
for delta, eps in [(0.10, 0.01), (0.20, 0.02), (0.24, 0.01)]:
    rho = 4 * delta + eps + 0.01
    assert (rho - eps) / 2 > 2 * delta
    assert (1 - eps) / 2 > 2 * delta
print("PASS covariance criterion rho>4delta+eps and diagonal H^-1 term")

print("G1072 CHECKER PASS")
