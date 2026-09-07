from fractions import Fraction
from math import gcd

lo, hi = Fraction(9,16), Fraction(7,12)
assert 2*hi - 1 == Fraction(1,6)
assert 2*lo - 1 == Fraction(1,8)
assert Fraction(3,2) - 2*hi == Fraction(1,3)
assert Fraction(3,2) - 2*lo == Fraction(3,8)

def ramanujan_squarefree(t, a):
    # direct definition for t=1,2 (the top-layer cases)
    return sum(1 if gcd(y,t)==1 else 0 for y in range(1,t+1) if True) if False else sum(__import__('cmath').exp(2j*__import__('math').pi*a*y/t) for y in range(1,t+1) if gcd(y,t)==1)
for h in range(-20,21):
    assert abs(ramanujan_squarefree(1,2*h)-1) < 1e-9
    assert abs(ramanujan_squarefree(2,2*h)-1) < 1e-9
print('GIANT_SPLIT_EXPONENTS_PASS')
print('GIANT_SPLIT_TOP_RAMANUJAN_PASS')
