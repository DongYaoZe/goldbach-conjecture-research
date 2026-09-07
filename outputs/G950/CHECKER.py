import cmath
import math
import random


def dft(x):
    n = len(x)
    return [
        sum(x[t] * cmath.exp(-2j * math.pi * k * t / n) for t in range(n))
        for k in range(n)
    ]


def idft(X):
    n = len(X)
    return [
        sum(X[k] * cmath.exp(2j * math.pi * k * t / n) for k in range(n)) / n
        for t in range(n)
    ]


def legendre(a, p):
    a %= p
    if a == 0:
        return 0
    return 1 if pow(a, (p - 1) // 2, p) == 1 else -1


# 1. Discrete analogue of the exact double-Fourier/correlation identity.
random.seed(950)
n = 17
phi = [complex(random.random(), random.random()) for _ in range(n)]
psi = [complex(random.random(), random.random()) for _ in range(n)]
F = dft(phi)
G = dft(psi)
omega = [F[k] * G[k].conjugate() for k in range(n)]
back = idft(omega)
corr = [
    sum(phi[(j + t) % n] * psi[t].conjugate() for t in range(n))
    for j in range(n)
]
err = max(abs(back[j] - corr[j]) for j in range(n))
assert err < 1e-10, err
print("PASS double-Fourier/correlation identity max_error=", err)


# 2. G888 prime complete-discriminant correlation identity.
for p in (5, 7, 11):
    max_err = 0
    for x in range(p):
        for y in range(p):
            lhs = sum(legendre((x - d) * (y - d), p) for d in range(p))
            rhs = p - 1 if x == y else -1
            max_err = max(max_err, abs(lhs - rhs))
    assert max_err == 0
    print(f"PASS prime discriminant correlation p={p} max_error={max_err}")


# 3. Top-scale exponent ledger for an R=P^epsilon moving h-space.
# Relative factor = C R /(D_eff H), with
# C=P^2, H=P, D_eff=P^(1+2delta+eta).
for delta, eta, epsilon in ((0.20, 0.08, 0.03), (0.24, 0.04, 0.01)):
    exponent = 2 + epsilon - (1 + 2 * delta + eta) - 1
    assert exponent < -2 * delta
    print(
        "PASS exponent ledger",
        "delta=", delta,
        "eta=", eta,
        "epsilon=", epsilon,
        "relative_exponent=", exponent,
        "target=", -2 * delta,
    )

print("G950 diagnostics PASS")
