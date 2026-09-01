from collections import defaultdict
from math import isclose

# G778 finite diagnostics only.  Nothing here proves an asymptotic theorem.

# 1. Same-arc grouping identity: sum_v |sum_{xi:u_xi=v} z_xi|^2
# equals the ordered collision sum over u_xi=u_eta.
tuples = [
    (11, 1+2j), (11, -2+1j), (13, 3-1j),
    (17, -1-2j), (13, 2+4j), (17, 5+0j),
]
R = defaultdict(complex)
for u, z in tuples:
    R[u] += z
lhs = sum(abs(z)**2 for z in R.values())
rhs = 0j
for u, z in tuples:
    for v, w in tuples:
        if u == v:
            rhs += z * w.conjugate()
assert isclose(lhs, rhs.real, rel_tol=0, abs_tol=1e-12)
assert isclose(rhs.imag, 0.0, rel_tol=0, abs_tol=1e-12)

# 2. Exact centered covariance expansion on hard-prime/value fibres.
M = {11: 0.5-0.25j, 13: -1.25+0.5j, 17: 1.0+0.75j}
centered = sum(abs(R[v]-M[v])**2 for v in R)
expanded = (
    sum(abs(R[v])**2 for v in R)
    - 2*sum((R[v]*M[v].conjugate()).real for v in R)
    + sum(abs(M[v])**2 for v in R)
)
assert isclose(centered, expanded, rel_tol=0, abs_tol=1e-12)

# 3. G707 fixed-slope parametrisation check: for gcd(A,B)=1,
# A(p1-p1')=B(p2-p2') implies p1-p1'=B*t and p2-p2'=A*t.
A, B = 5, 7
primes = [11, 13, 17, 19, 23, 29, 31, 37, 41, 43]
collisions = 0
for p1 in primes:
    for p1p in primes:
        for p2 in primes:
            for p2p in primes:
                if A*(p1-p1p) == B*(p2-p2p):
                    collisions += 1
                    assert (p1-p1p) % B == 0
                    t = (p1-p1p)//B
                    assert p2-p2p == A*t
assert collisions > 0

# 4. CIS conductor-switch endpoint diagnostic.  Their reduction condition
# has the shape N << Q^2 C^{-2}.  At N=Q^2, any C>1 worsens the RHS by C^2;
# hence no growing (even logarithmic) C can be charged at the exact endpoint.
for Q in [10, 100, 10_000, 1_000_000]:
    N = Q*Q
    for C in [2, 3, 10, 100]:
        assert N > (Q*Q)/(C*C)

print("G778 exact finite diagnostics: PASS")
print(f"same_arc_energy={lhs:.6f}; centered_covariance={centered:.6f}; fixed_slope_collisions={collisions}")
print("ALS endpoint check: N=Q^2 exceeds Q^2/C^2 for every tested C>1")
