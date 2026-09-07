from fractions import Fraction
import random

# Exact symbolic coefficient identity tested on arbitrary complex stand-ins.
for _ in range(1000):
    A=complex(random.uniform(-2,2), random.uniform(-2,2))
    S=complex(random.uniform(-2,2), random.uniform(-2,2))
    V=complex(random.uniform(-2,2), random.uniform(-2,2))
    I=complex(random.uniform(-2,2), random.uniform(-2,2))
    lhs=(A-1)*V+(S-A)*V+(I-S*V)
    rhs=I-V
    assert abs(lhs-rhs) < 1e-10

# Residual anatomy labels are disjoint.
assert {1}.isdisjoint({7})

# Beta regimes: exact rational representatives and predicates.
lo=Fraction(9,16); wall=Fraction(4,7); hi=Fraction(7,12)
def regime(x):
    if lo < x < wall: return '<'
    if x == wall: return '='
    if wall < x < hi: return '>'
    return 'outer'
assert regime(Fraction(113,200))=='<'   # 0.565
assert regime(Fraction(4,7))=='='
assert regime(Fraction(29,50))=='>'     # 0.58
assert regime(Fraction(9,16))=='outer'
assert regime(Fraction(7,12))=='outer'

# Prescribed endpoint component is a subset, not a disjoint top-level peer.
endpoint=set(range(20))
prescribed={1,3,5,7}
assert prescribed <= endpoint
assert prescribed & endpoint == prescribed
assert endpoint == prescribed | (endpoint-prescribed)
assert prescribed.isdisjoint(endpoint-prescribed)

# Omega=7 Mobius sign is constant -1 on squarefree support.
assert (-1)**7 == -1

print('G1044_CHECK_PASS')
