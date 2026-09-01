from math import gcd
from fractions import Fraction
import cmath
import random


def mobius(n):
    x = n
    mu = 1
    p = 2
    while p * p <= x:
        if x % p == 0:
            x //= p
            mu = -mu
            if x % p == 0:
                return 0
            while x % p == 0:
                x //= p
        p += 1
    if x > 1:
        mu = -mu
    return mu


def phi(n):
    x = n
    ans = n
    p = 2
    while p * p <= x:
        if x % p == 0:
            ans = ans // p * (p - 1)
            while x % p == 0:
                x //= p
        p += 1
    if x > 1:
        ans = ans // x * (x - 1)
    return ans


def squarefree(n):
    return mobius(n) != 0


def ramanujan(r, n):
    g = gcd(r, abs(n))
    q = r // g
    m = mobius(q)
    return 0 if m == 0 else m * phi(r) // phi(q)


# 1. Exact prime-local identity.
for p in [2, 3, 5, 7, 11, 13, 17, 19]:
    for D in range(-25, 26):
        if D == 0:
            continue
        sigma = Fraction(1, 1) + Fraction(ramanujan(p, D), (p - 1) ** 2)
        expected = (
            Fraction(p, p - 1)
            if D % p == 0
            else Fraction((p - 1) ** 2 - 1, (p - 1) ** 2)
        )
        assert sigma == expected
print("PASS local-factor/Ramanujan identity")


# 2. Truncated all-mode Gram identity, deliberately including r|(N0) modes.
random.seed(757)
maxerr = 0.0
cases = 0
for q0, a0, N0 in [(5, 6, 6), (7, 10, 15), (11, 12, 35), (13, 14, 10)]:
    js = [
        j
        for j in range(-2, 7)
        if q0 + a0 * j > 0 and gcd(q0 + a0 * j, N0) == 1
    ]
    for _ in range(15):
        A = {
            j: complex(random.randint(-2, 2), random.randint(-2, 2))
            for j in js
        }
        direct = 0j
        for j1 in js:
            q1 = q0 + a0 * j1
            for j2 in js:
                q2 = q0 + a0 * j2
                D = N0 * (j2 - j1)
                ker = 0.0
                for r in range(2, 70):
                    if squarefree(r) and gcd(r, q1 * q2) == 1:
                        ker += ramanujan(r, D) / (phi(r) ** 2)
                direct += A[j1] * A[j2].conjugate() * ker

        psd = 0.0
        for r in range(2, 70):
            if not squarefree(r):
                continue
            r0 = gcd(r, N0)
            r1 = r // r0
            hs = [0] if r1 == 1 else [h for h in range(1, r1 + 1) if gcd(h, r1) == 1]
            for h in hs:
                s = 0j
                for j in js:
                    qj = q0 + a0 * j
                    if gcd(r1, qj) == 1:
                        if r1 == 1:
                            s += A[j]
                        else:
                            s += A[j] * cmath.exp(-2j * cmath.pi * h * j / r1)
                psd += abs(s) ** 2 / (phi(r0) * phi(r1) ** 2)

        maxerr = max(maxerr, abs(direct - psd))
        cases += 1
        assert abs(direct - psd) < 1e-8
        assert psd >= -1e-9
print("PASS all-mode truncated Gram identity", cases, "maxerr", maxerr)


# 3. Exact pre-determinant Ramanujan factorization.
for r in range(2, 40):
    if not squarefree(r):
        continue
    hs = [h for h in range(1, r + 1) if gcd(h, r) == 1]
    for q1, q2, b1, b2 in [(5, 7, 11, 13), (6, 5, 17, 19), (7, 9, 8, 10)]:
        D = q2 * b1 - q1 * b2
        rhs = sum(
            cmath.exp(2j * cmath.pi * h * q2 * b1 / r)
            * cmath.exp(-2j * cmath.pi * h * q1 * b2 / r)
            for h in hs
        )
        assert abs(rhs - ramanujan(r, D)) < 1e-8
print("PASS pre-determinant factorization")


# 4. Bookkeeping witness.
# If M_full = C_L + T_L and R_L = physical - C_L, then
# physical = C_L + R_L.  Adding T_L again gives physical + T_L.
q1, q2 = 5, 7
D = 30
L = 5
Rmax = 300
small = Fraction(0, 1)
tail = Fraction(0, 1)
for r in range(2, Rmax + 1):
    if squarefree(r) and gcd(r, q1 * q2) == 1:
        term = Fraction(ramanujan(r, D), phi(r) ** 2)
        if r <= L:
            small += term
        else:
            tail += term

physical = Fraction(17, 23)  # arbitrary exact stand-in for beta^circ_1 conjugate(beta^circ_2)
R_L = physical - small
assert small + R_L == physical
assert small + tail + R_L == physical + tail
assert tail != 0
print("BOOKKEEPING witness: truncated tail=", float(tail), "nonzero=", tail != 0)
print("physical=", float(physical))
print("small+R_L=", float(small + R_L))
print("small+tail+R_L=", float(small + tail + R_L))
print("PASS: separate tail double-counts when R_L := physical - C_L")
