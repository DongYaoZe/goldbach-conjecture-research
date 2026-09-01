from __future__ import annotations

import cmath
import random

random.seed(863)

# Diagnostic 1: discrete Abel identity for arbitrary complex moving kernels.
J = 31
a = [complex(random.uniform(-1, 1), random.uniform(-1, 1)) for _ in range(J)]
k = [complex(random.uniform(-1, 1), random.uniform(-1, 1)) for _ in range(J)]
A = []
s = 0j
for z in a:
    s += z
    A.append(s)
lhs = sum(a[j] * k[j] for j in range(J))
rhs = A[-1] * k[-1] + sum(A[j] * (k[j] - k[j + 1]) for j in range(J - 1))
assert abs(lhs - rhs) < 1e-12

# Diagnostic 2: exact product injectivity Ap on a toy D<G prime aspect.
As = list(range(10, 20))
ps = [101, 103, 107, 109, 113]
seen = {}
for A0 in As:
    for p in ps:
        z = A0 * p
        if z in seen and seen[z] != (A0, p):
            raise AssertionError((z, seen[z], (A0, p)))
        seen[z] = (A0, p)

# Diagnostic 3: exponent margin in the Vaughan prefix deduction.
# Y=L^(2(B+8)); multiplying the q^{-1/2} branches by L^4 leaves L^(-B-4).
for B in [1, 5, 10, 50]:
    exponent = 4 - (B + 8)
    assert exponent <= -B - 2

print("PASS discrete Abel identity")
print("PASS toy Ap injectivity")
print("PASS Vaughan polylog exponent ledger")
print("G863 diagnostics PASS (finite checks are diagnostic only)")
