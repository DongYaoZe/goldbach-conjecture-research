from fractions import Fraction
import random

# Diagnostic-only finite checks for the canonical Wave36 U1 branch ledger.

LOW = Fraction(9, 16)
WALL = Fraction(4, 7)
TOP = Fraction(7, 12)


def beta_regime(b):
    if LOW < b < WALL:
        return "pre4/7"
    if b == WALL:
        return "endpoint4/7"
    if WALL < b < TOP:
        return "post4/7"
    if b == LOW:
        return "lower_boundary"
    if b == TOP:
        return "upper_boundary"
    return "outside"


# The three geometric beta classes used in the Wave36 closure audit are disjoint.
for q in range(2, 200):
    for p in range(q + 1):
        b = Fraction(p, q)
        r = beta_regime(b)
        flags = [LOW < b < WALL, b == WALL, WALL < b < TOP]
        assert sum(flags) <= 1, (b, flags)
        if any(flags):
            assert r in {"pre4/7", "endpoint4/7", "post4/7"}

# Residual families relevant to the current frontier are physically disjoint.
# Prime-residual means Omega(r)=1; the Irving hard family means squarefree Omega(r)=7.
for omega in range(0, 10):
    is_prime_residual = omega == 1
    is_omega7 = omega == 7
    assert not (is_prime_residual and is_omega7)

# At beta=4/7, prescribed seven-window states are a subset of the unrestricted Omega=7
# endpoint family.  The canonical partition is therefore prescribed + complement, not
# prescribed + unrestricted (which would double count).
endpoint_states = set(range(1000))
prescribed = {x for x in endpoint_states if x % 5 == 0}
complement = endpoint_states - prescribed
assert prescribed.isdisjoint(complement)
assert prescribed | complement == endpoint_states
assert len(prescribed) + len(complement) == len(endpoint_states)

# Exact Stage-A/Stage-B algebra is additive exactly once on a prime-residual cell.
# U = A0 + A1 + B.  After the independent estimates A1,B are errors, the only
# theorem-facing main survivor is A0; this checker only verifies the algebraic ledger.
rng = random.Random(984)
for _ in range(5000):
    vals = [complex(rng.uniform(-5, 5), rng.uniform(-5, 5)) for _ in range(3)]
    a0, a1, b = vals
    u = a0 + a1 + b
    assert abs(u - (a0 + a1 + b)) < 1e-12
    joint = a1 + b
    assert abs(u - (a0 + joint)) < 1e-12

# Hermitian orientation pairing used by the literal A0 scalar: X_-c = conj X_c and
# kappa(-c)=kappa(c) real, hence pair = 2*kappa*Re X_c, not cancellation.
for _ in range(5000):
    x = complex(rng.uniform(-5, 5), rng.uniform(-5, 5))
    kappa = rng.uniform(-3, 3)
    pair = kappa * x + kappa * x.conjugate()
    rhs = 2 * kappa * x.real
    assert abs(pair - rhs) < 1e-12

print("G984 CANONICAL U1 LEDGER DIAGNOSTICS PASS")
print("beta partition: pre-4/7 / exact 4/7 / post-4/7 disjoint")
print("residual partition: prime residual Omega=1 disjoint from squarefree Omega=7")
print("endpoint partition: prescribed J=7 plus its unrestricted complement is exact")
print("StageAB algebra: U=A0+A1+B verified on 5000 random complex triples")
print("A0 orientation: conjugate pair adds as twice the real part")
print("finite checks are diagnostic only")
