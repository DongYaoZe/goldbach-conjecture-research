from fractions import Fraction as F

# Endpoint and exact exponent checks for the G486 prime-specific Irving attack.
b0=F(9,16)
b1=F(4,7)

# Direct max-over-modulus prime theorems at the easiest endpoint rho=0, beta=9/16.
B1=F(2,5)+F(11,10)*b0
B2=b0+F(11,24)
FS1=F(3,10)+F(13,10)*b0
FS2=F(5,12)+F(13,12)*b0
I1=F(5,4)*b0+F(5,16)
I2=b0+F(9,20)
I3=F(7,6)*b0+F(13,36)
assert (B1,B2,FS1,FS2,I1,I2,I3)==(
    F(163,160),F(49,48),F(33,32),F(197,192),F(65,64),F(81,80),F(293,288)
)
assert all(x>1 for x in (B1,B2,FS1,FS2,I1,I2,I3))

# Fixed-cofactor Irving proof extension, after summing r~N^rho.
def J1(beta,rho): return F(7,6)*beta+F(1,3)+rho
def J2(beta,rho): return F(1,2)*beta+F(11,16)+F(9,8)*rho
def J3(beta,rho): return F(1,2)+rho

def E2_route213(beta,rho): return F(1,2)*beta+F(3,4)-F(1,4)*rho
def deficit(beta,rho): return (2*beta-1-rho)/4

def rho1(beta): return (4-7*beta)/6
def rho2(beta): return (5-8*beta)/18

assert J1(b0,F(0))==F(95,96)
assert J2(b0,F(0))==F(31,32)
assert rho1(b0)==F(1,96)
assert rho2(b0)==F(1,36)
assert J1(b0,rho1(b0))==1
assert J2(b0,rho1(b0))==F(251,256)
assert J3(b0,rho1(b0))==F(49,96)
assert rho1(b1)==0
assert J1(b1,0)==1
assert J2(b1,0)==F(109,112)
# Crossover rho1=rho2 is beta=7/13, below the Route213 strip; hence rho1 binds throughout.
assert rho1(F(7,13))==rho2(F(7,13))
assert F(7,13)<b0
# Vaughan-cutoff admissibility: rho1(beta) is strictly below (1-beta)/3 on the target strip.
assert rho1(b0) < (1-b0)/3
# FKM on a physical Type-III prime factor could only enter if beta>27/44, outside beta<7/12.
assert F(27,44) > F(7,12)

# Threshold comparison: the extra saving from the new J1 term beats Route213's local deficit
# iff rho < (4-7 beta)/6. Likewise J2 iff rho < (5-8 beta)/18.
def Delta1(beta,rho): return E2_route213(beta,rho)-J1(beta,rho)
def Delta2(beta,rho): return E2_route213(beta,rho)-J2(beta,rho)
for beta in (b0,F(113,200),F(17,30),F(399,700)):
    if beta>=b1: continue
    r=rho1(beta)/2
    assert Delta1(beta,r)>deficit(beta,r)
    assert J1(beta,r)<1 and J2(beta,r)<1 and J3(beta,r)<1
    # literal task threshold in p-units
    pexp=F(1,2)-r
    assert Delta1(beta,r)/pexp > deficit(beta,r)/pexp

# At the lower endpoint, effective J1 prime-specific saving is p^{-1/12}, versus threshold p^{-1/16}.
assert Delta1(b0,0)==F(1,24)
assert Delta1(b0,0)/F(1,2)==F(1,12)
assert deficit(b0,0)/F(1,2)==F(1,16)

print('direct-max endpoint exponents:', B1,B2,FS1,FS2,I1,I2,I3)
print('new endpoint beta=9/16,rho=0:', 'J1=',J1(b0,0),'J2=',J2(b0,0))
print('positive-power rho ceiling at beta->9/16:', rho1(b0))
print('secondary ceiling there:', rho2(b0))
print('FKM Type-III-prime necessary beta wall:', F(27,44), '> 7/12')
print('effective prime saving at lower corner:', Delta1(b0,0)/F(1,2), 'required:', deficit(b0,0)/F(1,2))
print('triangle: 9/16 < beta < 4/7, 0 <= rho < (4-7 beta)/6, with fixed margins')
print('ALL EXACT G486 ASSERTIONS PASS')
