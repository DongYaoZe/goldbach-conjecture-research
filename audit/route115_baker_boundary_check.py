from fractions import Fraction

a=Fraction(17,33); b=Fraction(9,17); r=Fraction(12,23)
assert a < r < b
# exact Baker polygon tests
for T,S in [(a,a),(Fraction(13,25),Fraction(103,200)),(r-Fraction(1,10000),r-Fraction(1,10000))]:
    assert T>=S
    assert Fraction(11,10)*T+Fraction(4,5)*S < 1
    assert T+Fraction(11,12)*S < 1
# second Baker term dominates in corridor since S/T > 6/7
assert a/b > Fraction(6,7)
# absolute reciprocal lcm mass crude numerical consistency
from math import gcd, log
for R in [10,30,100,300]:
    s=sum(gcd(m,n)/(m*n) for m in range(1,R+1) for n in range(1,R+1))
    assert s < 20*(1+log(R))**3
print('route115 exponent/lcm-mass checks: PASS')
