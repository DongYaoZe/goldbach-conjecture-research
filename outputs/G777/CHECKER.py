#!/usr/bin/env python3
"""Finite diagnostics for G777.  Algebraic proofs are in RESULT.md."""
from __future__ import annotations
import cmath
import math


def add(A, B):
    return [[A[i][j] + B[i][j] for j in range(len(A[0]))] for i in range(len(A))]


def sub(A, B):
    return [[A[i][j] - B[i][j] for j in range(len(A[0]))] for i in range(len(A))]


def scale(z, A):
    return [[z * A[i][j] for j in range(len(A[0]))] for i in range(len(A))]


def matmul(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]


def adj(A):
    return [[A[j][i].conjugate() for j in range(len(A))] for i in range(len(A[0]))]


def outer(u, v):
    return [[u[i] * v[j].conjugate() for j in range(len(v))] for i in range(len(u))]


def frob(A):
    return math.sqrt(sum(abs(x) ** 2 for row in A for x in row))


def vnorm(u):
    return math.sqrt(sum(abs(x) ** 2 for x in u))


def close(A, B, tol=1e-9):
    return frob(sub(A, B)) <= tol * max(1.0, frob(A), frob(B))


def zero(n, m):
    return [[0j for _ in range(m)] for _ in range(n)]


def is_prime(n):
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    d = 3
    while d * d <= n:
        if n % d == 0:
            return False
        d += 2
    return True


# 1. Rank-one PSD resonant obstruction in dimension two.
P = 101
primes = [p for p in range(P, 2 * P + 1) if is_prime(p)]
c = 3
alpha0 = 0.17320508075688773
Ks = []
for p in primes:
    theta = 2 * math.pi * c * p * alpha0
    u = [1 / math.sqrt(2), cmath.exp(1j * theta) / math.sqrt(2)]
    K = outer(u, u)
    # rank-one projector diagnostic: K^2=K, trace=1, Frobenius norm=1.
    assert close(matmul(K, K), K)
    assert abs((K[0][0] + K[1][1]).real - 1.0) < 1e-12
    assert abs(frob(K) - 1.0) < 1e-12
    Ks.append(K)

T = zero(2, 2)
prime_mass = 0.0
for p, K in zip(primes, Ks):
    w = math.log(p)
    phase = cmath.exp(-2j * math.pi * c * p * alpha0)
    T = add(T, scale(w * phase, K))
    prime_mass += w
# Lower-left entry is exactly half the full positive prime mass.
assert abs(T[1][0] - 0.5 * prime_mass) < 1e-8 * max(1.0, prime_mass)
print("rank-one PSD resonant obstruction: PASS")


# 2. Exact operator-valued Abel identity.
zs = [1 + 2j, -0.7 + 0.1j, 0.3 - 1.1j, 2.2 + 0.4j]
Kseq = [
    [[1 + 0j, 0.2j], [-0.2j, 0.7 + 0j]],
    [[0.8 + 0j, 0.1 + 0.3j], [0.1 - 0.3j, 0.9 + 0j]],
    [[1.1 + 0j, -0.25j], [0.25j, 0.6 + 0j]],
    [[0.65 + 0j, 0.15 - 0.1j], [0.15 + 0.1j, 1.2 + 0j]],
]
lhs = zero(2, 2)
for z, K in zip(zs, Kseq):
    lhs = add(lhs, scale(z, K))
partials = []
s = 0j
for z in zs:
    s += z
    partials.append(s)
rhs = scale(partials[-1], Kseq[-1])
for j in range(len(zs) - 1):
    rhs = add(rhs, scale(partials[j], sub(Kseq[j], Kseq[j + 1])))
assert close(lhs, rhs, 1e-11)
print("operator Abel identity: PASS")


# 3. Exact frame factorization T = A D A* and the Frobenius-safe norm bound.
# Columns of A are sqrt(weight) * U_j.
U = [
    [1 + 0j, 0.2 + 0.1j, -0.1j],
    [0.1j, 0.8 + 0j, 0.25 - 0.05j],
]
weights = [1.3, 0.9, 1.7]
phases = [cmath.exp(0.31j), cmath.exp(-0.73j), cmath.exp(1.11j)]
A = [[math.sqrt(weights[j]) * U[i][j] for j in range(3)] for i in range(2)]
D = [[phases[i] if i == j else 0j for j in range(3)] for i in range(3)]
T1 = matmul(matmul(A, D), adj(A))
T2 = zero(2, 2)
for j in range(3):
    uj = [U[i][j] for i in range(2)]
    T2 = add(T2, scale(weights[j] * phases[j], outer(uj, uj)))
assert close(T1, T2, 1e-11)
# Frobenius submultiplicativity is enough for the diagnostic inequality.
assert frob(T1) <= frob(A) ** 2 + 1e-10
print("frame factorization/bound: PASS")


# 4. Gram variation inequality in Frobenius norm (strong enough diagnostically here).
u = [0.7 + 0.2j, -0.4j]
v = [0.6 - 0.1j, 0.15 + 0.3j]
Ku = outer(u, u)
Kv = outer(v, v)
lhs_var = frob(sub(Kv, Ku))
rhs_var = (vnorm(u) + vnorm(v)) * vnorm([v[i] - u[i] for i in range(2)])
assert lhs_var <= rhs_var + 1e-12
print("Gram BV inequality: PASS")
print("checks=PASS")
