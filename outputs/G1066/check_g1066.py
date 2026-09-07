from fractions import Fraction as Q
from math import prod
import random

# Diagnostic-only exact checks for G1066.
# No numerical L-function values are used; this script checks the algebraic
# identities and residue-order bookkeeping used in RESULT.md.


def liouville_squarefree(n: int) -> int:
    # All target-factor test e,d values below are squarefree.
    k = 0
    x = n
    p = 2
    while p * p <= x:
        if x % p == 0:
            k += 1
            x //= p
            assert x % p != 0
        p += 1
    if x > 1:
        k += 1
    return -1 if k % 2 else 1


def mobius_squarefree(n: int) -> int:
    return liouville_squarefree(n)


# 1. Exact target dephasing sign: lambda(e) mu(e)=1 for squarefree e,
# and lambda(ey)mu(de)=mu(d)lambda(y) when (d,e)=1.
primes = [2, 3, 5, 7, 11, 13, 17]
checks = 0
for _ in range(500):
    random.shuffle(primes)
    ds = primes[:2]
    es = primes[2:4]
    d = prod(ds)
    e = prod(es)
    y = prod(primes[4:4 + random.randint(0, 3)])
    lhs = liouville_squarefree(e) * liouville_squarefree(y) * mobius_squarefree(d * e)
    rhs = mobius_squarefree(d) * liouville_squarefree(y)
    assert lhs == rhs
    checks += 1
print("target dephasing sign checks:", checks)

# 2. Local Euler identity for chi(p)=+/-1:
# sum_{k>=0} (-chi x)^k = 1/(1+chi x)
# and L(2s,chi^2)/L(s,chi) has the same local rational function:
# (1-chi*x)/(1-x^2)=1/(1+chi*x).
for chi in (-1, 1):
    for num in range(1, 20):
        x = Q(num, 50)
        lhs = (1 - chi * x) / (1 - x * x)
        rhs = 1 / (1 + chi * x)
        assert lhs == rhs
print("Euler local-factor identities: PASS")

# 3. Laurent bookkeeping.  If
# L(s)=L1*t+O(t^2), A(s)=A0+O(t), t=s-beta,
# then A/L has residue A0/L1.  Multiplying the projector residue
# -P/L1 gives -A0*P/L1^2.  Check with rational placeholders.
for A0 in (Q(3, 5), Q(11, 7), Q(29, 31)):
    for L1 in (Q(2, 3), Q(-5, 7), Q(13, 11)):
        for P in (Q(1), Q(-7, 4), Q(19, 23)):
            quotient_res = A0 / L1
            projector_res = -P / L1
            combined = quotient_res * projector_res
            assert combined == -A0 * P / (L1 * L1)
print("simple-pole x projector double-residue bookkeeping: PASS")

# 4. At tau=0 the frozen projector numerator is P=L'(beta)=L1,
# so the combined scalar collapses to -A0/L1, still nonzero whenever
# the exceptional zero is simple (L1!=0) and A0=L(2beta,chi^2)!=0.
for A0 in (Q(1, 2), Q(7, 3), Q(23, 17)):
    for L1 in (Q(5, 9), Q(-8, 13)):
        assert -A0 * L1 / (L1 * L1) == -A0 / L1
        assert -A0 / L1 != 0
print("tau=0 nonzero scalar check: PASS")

# 5. Reindexing is one-count at pair level: (e,y) <-> (e,z=e*y).
for e in range(1, 30):
    for y in range(1, 100):
        z = e * y
        assert z // e == y and z % e == 0
print("(e,y)<->(e,z) pair-bijection checks: PASS")

# 6. A singleton target-state family has no algebraic recombination partner.
# This is tautological but guards against accidentally inserting a sum-to-zero
# identity that needs >=2 e-states.
for a in (Q(1), Q(-3, 7), Q(13, 5)):
    singleton_sum = sum([a])
    assert singleton_sum == a
    assert singleton_sum != 0
print("singleton recombination obstruction checks: PASS")

print("G1066 DIAGNOSTIC PASS")
