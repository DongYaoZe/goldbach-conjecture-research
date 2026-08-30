from fractions import Fraction as F

# Exact rational checks for G346's post-zero-mode phase diagram.

def e1(alpha, beta):
    m, M = min(alpha, beta), max(alpha, beta)
    return F(7,10)*(alpha+beta) + F(1,4)*M + F(3,20)

def e2(alpha, beta):
    M = max(alpha, beta)
    return F(7,8)*(alpha+beta) + F(1,8)*M

# Route125 / Route135 first BC frontier.
assert e1(F(1,2), F(10,19)) == 1
assert e2(F(1,2), F(10,19)) < 1
assert e1(F(17,33), F(17,33)) == 1
assert e1(F(3,5), F(2,5)) == 1
assert e1(F(1,2), F(1,2)) == F(39,40)

# In central alpha+beta>=1, E1<1 is exactly
# 14*min(alpha,beta)+19*max(alpha,beta)<17, and implies E2<1.
den = 90
for ia in range(den//2, den+1):
    a = F(ia, den)
    for ib in range(den+1):
        b = F(ib, den)
        if a+b >= 1 and e1(a,b) < 1:
            assert e2(a,b) < 1

# Dominant BC term switches only deep in the exterior:
# E1=E2 iff 7*min+2*max=6.
assert e1(F(2,3),F(2,3)) == e2(F(2,3),F(2,3)) == F(5,4)
assert 7*F(2,3)+2*F(2,3) == 6
assert 7*F(4,7)+2*F(1,1) == 6

# At alpha=1/2 the first exterior deficit is (19 beta-10)/20.
beta = F(11,20)
assert e1(F(1,2),beta)-1 == (19*beta-10)/20

# Route115 ordinary Baker frontier.
S0 = F(17,33)
TOP = F(9,17)
DIAG = F(12,23)
T0 = 1 - F(11,12)*S0
assert T0 == F(19,36)
assert DIAG + F(11,12)*DIAG == 1
assert TOP + F(11,12)*TOP == F(69,68)
assert (TOP + F(11,12)*TOP)-1 == F(1,68)

# Route127 derivative: q and (d,q) are subpower, so fixed-power exponent
# of d/(d,q) equals exponent of d. Thus no new fixed-power collar beyond 1/2.
# This is a symbolic exponent statement: delta - 0 = delta.
delta = F(3,5)
qexp = F(0)
gexp = F(0)
assert delta-gexp == delta
assert qexp == 0

print('route125_first_frontier=', [(F(1,2),F(10,19)), (F(17,33),F(17,33)), (F(3,5),F(2,5))])
print('route125_square_root_E1=', e1(F(1,2),F(1,2)))
print('route125_E1_E2_switch=', [(F(2,3),F(2,3)), (F(4,7),F(1,1))])
print('ordinary_frontier=', [(S0,T0),(DIAG,DIAG)], 'top_deficit=',F(1,68))
print('derivative_fixed_power_qexp=',qexp,'gexp=',gexp)
print('checks=PASS')
