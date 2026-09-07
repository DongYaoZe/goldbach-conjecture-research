from fractions import Fraction

b0 = Fraction(4,7)
b1 = Fraction(7,12)

def neutral(beta):
    return Fraction(3,4) + beta/Fraction(2,1)

def kc_global(beta):
    return Fraction(1,2) + Fraction(15,16)*beta

def ratio_exp(beta):
    # N-exponent of (H P^(15/16))/(P H^(1/2))
    return (7*beta-4)/16

assert neutral(b0) == Fraction(29,28)
assert neutral(b1) == Fraction(25,24)
assert kc_global(b0) == Fraction(29,28)
assert kc_global(b1) == Fraction(67,64)
assert ratio_exp(b0) == 0
assert ratio_exp(b1) == Fraction(1,192)

# Korolev-Changa theorem last branch applies because P=q^(2 beta) and 2 beta > 12/13.
assert 2*b0 > Fraction(12,13)
assert 2*b1 < Fraction(3,2)

# Required fixed-q full-vector saving exponent in q coordinates versus KC pointwise saving.
def req_q(beta):
    return (2*beta-1)/2

def kc_q(beta):
    return beta/8

assert req_q(b0) == kc_q(b0) == Fraction(1,14)
assert req_q(b1) == Fraction(1,12)
assert kc_q(b1) == Fraction(7,96)
assert kc_q(b1) < req_q(b1)

# General interpolation p in [2,infty]: ratio exponent to neutral is
# ((p-2)/(16p))*(7 beta-4), nonnegative for beta>=4/7.
for p in range(2,33):
    for beta in (b0, Fraction(23,40), b1):
        d = Fraction(p-2,16*p)*(7*beta-4)
        assert d >= 0

# Pascadi Theorem 7.8(ii) unavoidable short-variable term:
# c^((1-delta)/4) / H^(1/2), with delta<=1/24, H<=c^(1/6).
# Best possible exponent is 5/32 > 0.
pascadi_floor = (1-Fraction(1,24))/4 - Fraction(1,12)
assert pascadi_floor == Fraction(5,32)
assert pascadi_floor > 0

# Physical near-prime factorization: residual r=H^2, so Cor. 7.6 first term r/sqrt(H)=H^(3/2).
assert Fraction(2,1) - Fraction(1,2) == Fraction(3,2)

print('beta_interval=(4/7,7/12)')
print('neutral_endpoints=', neutral(b0), neutral(b1))
print('KC_global_endpoints=', kc_global(b0), kc_global(b1))
print('KC_vs_neutral_ratio_N_exponent_endpoints=', ratio_exp(b0), ratio_exp(b1))
print('required_q_saving_endpoints=', req_q(b0), req_q(b1))
print('KC_q_saving_endpoints=', kc_q(b0), kc_q(b1))
print('Pascadi_7_8_short_variable_best_exponent=', pascadi_floor)
print('certified_post_4_7_interval=EMPTY')
