import cmath
import math
import random


def dft(x):
    n = len(x)
    return [sum(x[t] * cmath.exp(-2j * math.pi * k * t / n) for t in range(n)) for k in range(n)]


def idft(X):
    n = len(X)
    return [sum(X[k] * cmath.exp(2j * math.pi * k * t / n) for k in range(n)) / n for t in range(n)]


# 1. Discrete exact analogue of Fourier(product) = convolution/correlation.
random.seed(1013)
for n in (11, 17, 23):
    phi = [complex(random.uniform(-1, 1), random.uniform(-1, 1)) for _ in range(n)]
    psi = [complex(random.uniform(-1, 1), random.uniform(-1, 1)) for _ in range(n)]
    F = dft(phi)
    G = dft(psi)
    back = idft([F[k] * G[k].conjugate() for k in range(n)])
    corr = [sum(phi[(j + t) % n] * psi[t].conjugate() for t in range(n)) for j in range(n)]
    err = max(abs(back[j] - corr[j]) for j in range(n))
    assert err < 1e-10, (n, err)
    print(f"PASS cyclic convolution/correlation n={n} max_error={err:.3e}")


# 2. Explicit discrete-l2 Taylor exponent ledger.
# M=P^(epsilon/2), pointwise remainder P^(-epsilon J/2+o(1)),
# sqrt(H) costs P^(1/2+o(1)).
for epsilon, A in ((0.04, 3.0), (0.02, 8.0), (0.10, 2.5)):
    J = math.floor((2 * A + 1) / epsilon) + 3
    exponent = 0.5 - epsilon * J / 2
    assert exponent < -A
    dim_exponent = epsilon / 2
    assert dim_exponent < epsilon
    print(
        "PASS low-rank l2 ledger",
        f"epsilon={epsilon}",
        f"A={A}",
        f"J={J}",
        f"error_exponent={exponent:.4f}",
        f"dimension_exponent={dim_exponent:.4f}",
    )


# 3. Exact sparse-trim decomposition: survivor = full - exceptional.
for n in (31, 47):
    W = [complex(random.random(), random.random()) for _ in range(n)]
    F = [complex(random.random(), random.random()) for _ in range(n)]
    E = {j for j in range(n) if (j % 7 == 0 or j % 11 == 0)}
    survivor = sum(W[j] * F[j] for j in range(n) if j not in E)
    full = sum(W[j] * F[j] for j in range(n))
    exceptional = sum(W[j] * F[j] for j in E)
    err = abs(survivor - (full - exceptional))
    assert err < 1e-12, err
    print(f"PASS sparse-trim exact decomposition n={n} |E|={len(E)}")


# 4. Toy cusp-packet partition: summing restricted residue packets restores full unit root sum.
def ramanujan_prime(p, a):
    a %= p
    return p - 1 if a == 0 else -1

for p in (5, 7, 11):
    for A in range(1, p):
        for B in range(1, p):
            for h in range(p):
                full = sum(ramanujan_prime(p, (A * pow(y, -1, p) + B * y + h) % p) for y in range(1, p))
                # Partition units into individual cusp-like residue selectors and recombine.
                packet = sum(
                    sum(
                        ramanujan_prime(p, (A * pow(y, -1, p) + B * y + h) % p)
                        for y in range(1, p)
                        if y == a
                    )
                    for a in range(1, p)
                )
                assert full == packet
    print(f"PASS coherent restricted-root packet recombination p={p}")

print("G1013 diagnostics PASS")
