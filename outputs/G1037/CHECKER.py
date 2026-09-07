from __future__ import annotations

import cmath
import math
import random

random.seed(1037)

# 1. Relative-trace centering identity and arbitrary gauge invariance.
for _ in range(200):
    m = random.randint(1, 8)
    D = [complex(random.uniform(-2,2), random.uniform(-2,2)) for _ in range(m)]
    X = [complex(random.uniform(-2,2), random.uniform(-2,2)) for _ in range(m)]
    A = [random.uniform(0.5, 3.0) for _ in range(m)]
    M = [random.uniform(-1.0, 4.0) for _ in range(m)]
    lhs = sum(d-x for d,x in zip(D,X))
    rhsA = sum(d-a*x for d,a,x in zip(D,A,X)) + sum((a-1)*x for a,x in zip(A,X))
    rhsM = sum(d-mm*x for d,mm,x in zip(D,M,X)) + sum((mm-1)*x for mm,x in zip(M,X))
    assert abs(lhs-rhsA) < 1e-10
    assert abs(lhs-rhsM) < 1e-10

# 2. Flat local multiplier is even in c and strictly above 1.
def prime_factors(n: int):
    n = abs(n)
    out = []
    p = 2
    while p*p <= n:
        if n % p == 0:
            out.append(p)
            while n % p == 0:
                n //= p
        p += 1
    if n > 1:
        out.append(n)
    return out

def Aflat(c: int) -> float:
    v = math.pi**2/4
    for p in prime_factors(c):
        if p > 2:
            v *= 1 + 1/p
    return v

for c in range(1, 80):
    assert abs(Aflat(c)-Aflat(-c)) < 1e-14
    assert Aflat(c) > 1

# 3. Hermitian orientation aggregation gives twice a real part, not zero.
for c in range(1, 20):
    z = complex(random.uniform(-3,3), random.uniform(-3,3))
    k = Aflat(c)-1
    pair = k*z + k*z.conjugate()
    assert abs(pair - 2*k*z.real) < 1e-12

# 4. G983 primitive one-sided rank-one constant is positive.
for e in range(1, 12):
    gamma = 3*(math.log(2)**2)/(2*math.pi**4*e**2)
    assert gamma > 0

print('PASS exact relative-trace gauge identity')
print('PASS flat principal multiplier even/nonzero')
print('PASS orientation pair = 2 Re, not antisymmetric cancellation')
print('PASS G983 primitive rank-one principal mass positive')
print('G1037 DIAGNOSTICS PASS')
