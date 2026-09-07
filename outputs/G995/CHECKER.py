from __future__ import annotations

import cmath
import math
from fractions import Fraction


def primitive_root(p: int) -> int:
    phi = p - 1
    fac = []
    n = phi
    q = 2
    while q * q <= n:
        if n % q == 0:
            fac.append(q)
            while n % q == 0:
                n //= q
        q += 1
    if n > 1:
        fac.append(n)
    for g in range(2, p):
        if all(pow(g, phi // r, p) != 1 for r in fac):
            return g
    raise RuntimeError("no primitive root")


def close(a: complex, b: complex, tol: float = 2e-9) -> bool:
    return abs(a - b) <= tol * (1 + abs(a) + abs(b))


# A small prime-modulus diagnostic. The proof in RESULT is finite-group algebra;
# this computation is only a consistency check.
d = 101
q = d - 1
g = primitive_root(d)
logs = [None] * d
x = 1
for j in range(q):
    logs[x] = j
    x = (x * g) % d


def chi(k: int, x: int) -> complex:
    if x % d == 0:
        return 0j
    return cmath.exp(2j * math.pi * k * logs[x % d] / q)


def e(t: int) -> complex:
    return cmath.exp(2j * math.pi * (t % d) / d)


def inv(x: int) -> int:
    return pow(x, -1, d)


hs = [1, 2]
a = {1: 1.0 + 0.0j, 2: 0.7 - 0.2j}
p1s = [3, 5]
b1 = {3: 1.0 + 0.1j, 5: 0.8 - 0.15j}
p2s = [7, 11, 13]
C = 17
n2 = len(p2s)

# G933 additive polynomial.
A = {}
for xx in range(d):
    z = 0j
    for h in hs:
        for p in p1s:
            z += a[h] * b1[p] * e(C * h * inv(p) * xx)
    A[xx] = z

E = sum(abs(a[h] * b1[p]) ** 2 for h in hs for p in p1s)
full_parseval = sum(abs(A[xx]) ** 2 for xx in range(d))
assert close(full_parseval, d * E), (full_parseval, d * E)

M = sum(abs(A[inv(p)]) ** 2 for p in p2s)
D_add = M - n2 * E
U = sum(abs(A[xx]) ** 2 for xx in range(1, d))
D_mult = M - (n2 / q) * U
assert close(D_add - D_mult, n2 * (U / q - E))

# Multiplicative Fourier expansion of A on G=(Z/dZ)^x.
gamma = []
H = []
P1minus = []
B = []
for k in range(q):
    gam = sum(e(y) * chi(k, y).conjugate() for y in range(1, d))
    hk = sum(a[h] * chi(k, h) for h in hs)
    pk = sum(b1[p] * chi(k, p).conjugate() for p in p1s)
    bk = gam * chi(k, C) * hk * pk
    gamma.append(gam)
    H.append(hk)
    P1minus.append(pk)
    B.append(bk)

max_A_err = 0.0
for xx in range(1, d):
    rhs = sum(B[k] * chi(k, xx) for k in range(q)) / q
    max_A_err = max(max_A_err, abs(rhs - A[xx]))
assert max_A_err < 2e-9, max_A_err

# Centered inverse-prime sampling spectrum. For rho != 1 the constant mode vanishes,
# and nuhat(rho)=sum_p rho(p) in these conventions.
P2spec = [sum(chi(k, p) for p in p2s) for k in range(q)]
assert close(P2spec[0], n2)

K = []
for r in range(q):
    K.append(sum(B[k] * B[(k + r) % q].conjugate() for k in range(q)))

D_matrix = sum(P2spec[r] * K[r] for r in range(1, q)) / (q * q)
assert close(D_matrix, D_mult), (D_matrix, D_mult)

# Exact autocorrelation/centered-fourth identity.
mean_unit_energy = U / q
W4 = sum((abs(A[xx]) ** 2 - mean_unit_energy) ** 2 for xx in range(1, d))
K2 = sum(abs(K[r]) ** 2 for r in range(1, q))
assert close(K2, (q ** 3) * W4), (K2, q ** 3 * W4)

P2energy_nontriv = sum(abs(P2spec[r]) ** 2 for r in range(1, q))
assert close(P2energy_nontriv, q * n2 - n2 * n2)
assert abs(D_mult) ** 2 <= (n2 - n2 * n2 / q) * W4 + 1e-8

# Power/log ledger for the ordinary diagonal-strength positive-moment route.
# eta=2 beta-1, dH=P^2. Both fourth-moment Holder and diagonal mixed sixth
# give d^(2 beta) / L, i.e. P^2/L, not P^2/L^2.
for beta in (Fraction(4, 7), Fraction(7, 12)):
    eta = 2 * beta - 1
    fourth_power = Fraction(1, 2) + eta / 2 + beta
    sixth_power = (1 + eta + 2 * beta) / 2
    assert fourth_power == 2 * beta
    assert sixth_power == 2 * beta

print("G995_CHARACTER_MATRIX_DIAGNOSTICS_PASS")
print("prime_modulus", d, "primitive_root", g)
print("max_character_reconstruction_error", f"{max_A_err:.3e}")
print("D_add", f"{D_add.real:.12g}")
print("D_mult", f"{D_mult.real:.12g}")
print("unit_centering_correction", f"{(D_add-D_mult).real:.12g}")
print("matrix_identity_error", f"{abs(D_matrix-D_mult):.3e}")
print("K_energy_identity_error", f"{abs(K2-q**3*W4):.3e}")
print("prime_sample_spectrum_energy", f"{P2energy_nontriv:.12g}")
print("positive_diagonal_4th_and_6th_routes_log_power", "-1")
print("full_G933_second_density_target_log_power", "-2")
print("finite checks are diagnostic only")
