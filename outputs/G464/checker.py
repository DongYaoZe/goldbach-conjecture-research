from fractions import Fraction as F

# Geometry and required H-gain
def theta_req(b):
    return (16*b-9)/(12*(2*b-1))
def theta_fkm(b):
    return (2-3*b)/(12*(2*b-1))

assert theta_req(F(9,16)) == 0
assert theta_req(F(7,12)) == F(1,6)
assert theta_req(F(15,26)) == F(1,8)
assert theta_req(F(4,7)) == F(1,12)
assert theta_req(F(11,19)) == F(5,36)
assert theta_fkm(F(11,19)) == F(5,36)

# Irving exponents
def EI1(b): return F(5,8)+F(2,3)*b
def EI2(b): return F(1,2)+F(7,8)*b
assert EI1(F(9,16)) == 1
assert EI1(F(7,12)) == F(73,72)
assert EI2(F(4,7)) == 1
assert EI2(F(7,12)) < EI1(F(7,12))

# Top conversion N^{-1/72}=H^{-1/6}, H=N^(1/12)
assert F(1,12)*F(1,6) == F(1,72)

# Parseval/product-residue normalization:
# U <= Q/sqrt(H) * sqrt(E), ideal E=Q*P, H=P/Q -> Q^2.
# Track formal exponents in N: Q=N^1/2, P=N^beta, H=N^(beta-1/2).
b=F(7,12)
e = F(1,2) - (b-F(1,2))/2 + (F(1,2)+b)/2
assert e == 1

# Crude multiplicity energy gives exponent 3/4 + beta/2 > 1 on strip.
assert F(3,4)+F(9,16)/2 > 1
assert F(3,4)+F(7,12)/2 > 1

# Formal FKM/required crossing is beta=11/19.
# Difference numerator proportional to 11-19 beta.
for x in [F(9,16)+F(1,1000), F(11,19)-F(1,1000)]:
    assert theta_fkm(x) > theta_req(x)
for x in [F(11,19)+F(1,1000), F(7,12)-F(1,1000)]:
    assert theta_fkm(x) < theta_req(x)

print('G464 checker: PASS')
print('theta_req(7/12) =', theta_req(F(7,12)))
print('Irving top exponent =', EI1(F(7,12)))
print('ideal h-Parseval energy exponent = 1 (critical)')
print('formal separate FKM/Irving crossing beta = 11/19 (not a theorem)')
