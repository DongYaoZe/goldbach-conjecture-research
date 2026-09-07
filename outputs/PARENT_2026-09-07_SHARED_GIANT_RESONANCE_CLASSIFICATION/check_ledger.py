from fractions import Fraction as F
lo, hi = F(9,16), F(7,12)
assert 3 - 5*hi == F(1,12)
assert 3 - 5*lo == F(3,16)
# Omega(a)=Omega(b) implies equal parity, hence mu(a)mu(b)=1.
for u,v in [(0,0),(1,1),(2,2),(7,7)]:
    assert (-1)**(u+v) == 1
print('U65 shared-giant resonance checks passed')
