from fractions import Fraction as F

# Blind G504 exact exponent ledger.
# beta in (9/16,4/7), rho in (0,(4-7 beta)/8), strict margins in theorem use.

def exponents(beta, rho):
    g = F(1,2)-rho
    u = (F(1,1)+rho-beta)/3  # optimal Vaughan exponent: R G^(2/3) P^(-1/3)
    e1 = F(5,2)*rho + beta + g - u/2  # restored R * TypeII-1
    e2 = 2*rho + beta/2 + F(11,8)*g  # restored R * TypeII-2
    ei = rho + F(3,2)*beta + u       # restored R * Type-I Q^(3/2)U
    e0 = rho + g                     # restored R * x term = 1/2
    epp = rho + beta + g/2           # crude prime-power: R * P * G^(1/2)
    return g,u,e1,e2,ei,e0,epp

# symbolic identities by coefficient comparison (encoded as exact spot checks + formulas)
for beta in [F(9,16)+F(j,10000) for j in range(1,89)]:
    if beta >= F(4,7):
        break
    h = (4-7*beta)/8
    # sample three strict rho cells
    for rho in [h/4,h/2,3*h/4]:
        g,u,e1,e2,ei,e0,epp = exponents(beta,rho)
        assert e1 == ei
        assert e1 == F(1,3)+F(7,6)*beta+F(4,3)*rho
        assert e2 == F(11,16)+beta/2+F(5,8)*rho
        assert e0 == F(1,2)
        assert epp == F(1,4)+beta+rho/2
        assert e1 < 1
        assert e2 < e1  # gap = (32 beta + 34 rho - 17)/48 >0 in beta>9/16
        assert epp < 1
        # Vaughan cutoff legality.
        assert u > 0
        assert u < g/3
        # Route205 complement permits rho <= lambda=2 beta - 1.
        assert rho < 2*beta-1
        # giant p is genuinely bigger than r and than square-root of residual scales needed here.
        assert g > rho

# Boundary identities.
b=F(9,16); r=F(0)
g,u,e1,e2,ei,e0,epp=exponents(b,r)
assert e1 == F(95,96)
assert e2 == F(31,32)
assert epp == F(13,16)

b=F(4,7); r=F(0)
g,u,e1,e2,ei,e0,epp=exponents(b,r)
assert e1 == 1
assert e2 < 1

# Parent height is more restrictive than Vaughan-cap threshold throughout beta>9/16.
# h=(4-7b)/8 < (b-1/2)/2 iff b>6/11, automatically true here.
assert F(9,16) > F(6,11)

# The second term can never bind in the blind target strip because
# e_main-e2=(32 beta+34 rho-17)/48 >0; already positive at beta=9/16,rho=0.
assert (32*F(9,16)-17) == 1

# Direct Irving Thm 1.1 without joint-Fourier does not open the 9/16 wall at rho=0.
def direct(beta,rho):
    g=F(1,2)-rho
    return [rho+F(5,4)*beta+F(5,8)*g,
            rho+beta+F(9,10)*g,
            rho+F(7,6)*beta+F(13,18)*g]
assert min(direct(F(9,16),F(0))) > 1

# Parent claimed line equivalence.
# e_main<1 iff 7 beta + 8 rho <4.
for beta,rho in [(F(113,200),F(1,1000)),(F(9,16)+F(1,1000),F(1,2000))]:
    _,_,e1,_,_,_,_=exponents(beta,rho)
    assert (e1 < 1) == (7*beta+8*rho < 4)

print('PASS: blind G504 U1 joint-Fourier exponent ledger')
print('lower-edge rho=0 main exponent:', F(95,96))
print('top beta=4/7 rho=0 main exponent:', F(1,1))
print('parent window: 9/16 < beta < 4/7, rho < (4-7 beta)/8')
