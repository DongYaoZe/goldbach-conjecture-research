#!/usr/bin/env python3
"""Exact rational checks for Parent Route022."""
from fractions import Fraction as F

TH=F(7,32)

def low(nu):
    # Q2,Q3 optimum from B and C, rho=1.
    return F(5,8)-TH/F(8)-F(7,8)*nu

def high(nu):
    # Q1,Q2 optimum from A and C, rho=1.
    return (F(2)-TH+F(3)*nu)/F(5)

def env(nu):
    return max(low(nu),F(1,2),high(nu))

lo=(F(153,256)-F(1,2))*F(8,7)
hi=(F(1,2)-F(57,160))*F(5,3)
assert lo==F(25,224)
assert hi==F(23,96)
assert low(lo)==F(1,2)
assert high(hi)==F(1,2)

print('bad-nu window:',lo,'to',hi,float(lo),float(hi))
for nu in [F(1,10),F(25,224),F(1,8),F(1,6),F(1,5),F(23,96),F(1,4),F(1,3)]:
    print('nu',nu,'low',low(nu),'high',high(nu),'env',env(nu))

# Explicit separately-estimated HB bad blocks.
witness={3:F(1,6),4:F(1,8)}
for k in range(5,16): witness[k]=F(1,5)
for k,nu in witness.items():
    assert lo <= nu <= hi
    assert env(nu)==F(1,2)
    print('HB k=',k,'bad witness nu=',nu)

# DoubleDivisor exponents for the explicit blocks: Q <= (N1*N2)^(2/3).
assert F(2,3)*(F(1,6)+F(1,6))==F(2,9)
assert F(2,3)*(F(1,8)+F(1,8))==F(1,6)
assert F(2,3)*(F(1,5)+F(1,5))==F(4,15)
print('DoubleDivisor ceilings: k=3 -> 2/9; k=4 -> 1/6; k>=5 j=5 -> 4/15')
print('PASS')
