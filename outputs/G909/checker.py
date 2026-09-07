from fractions import Fraction as F

beta = F(4, 7)
P = beta
H = beta - F(1, 2)
R = 2 * beta - 1
G = F(3, 2) - 2 * beta
Q0 = F(1, 2)
assert H == F(1, 14)
assert R == F(1, 7)
assert G == F(5, 14)
assert R + G == Q0
assert H + R + G == P
assert F(3, 2) * P + R == 1

term1_N = P + R + G / 2
term2_N = P / 2 + F(5, 4) * R + F(3, 2) * G
assert term1_N == F(25, 28)
assert term2_N == 1
term1_S = F(1, 2)
term2_S = -F(1, 4)

def branches(u, v):
    return {
        'W2_TypeI': u - 4,
        'W3_TypeI': v - 3,
        'W4_short_Lambda': -1 - u / 4,
        'W4_short_beta': -2 - v / 4,
    }

u = F(12, 5)
v = F(4, 5)
b = branches(u, v)
assert b['W2_TypeI'] == F(-8, 5)
assert b['W4_short_Lambda'] == F(-8, 5)
assert b['W3_TypeI'] == F(-11, 5)
assert b['W4_short_beta'] == F(-11, 5)
assert max(b.values()) == F(-8, 5)

us = vs = F(8, 5)
assert max(branches(us, vs).values()) == F(-7, 5)

final_exp = F(-8, 5)
margin_beyond_N_over_L = -1 - final_exp
assert margin_beyond_N_over_L == F(3, 5)

worst_w4 = -7 + 3 + F(7, 2) + F(1, 2) - 1 - u / 4
assert worst_w4 == F(-8, 5)
opposite_w4 = -7 + 3 + F(3, 2) + F(1, 2) - v / 4
assert opposite_w4 == F(-11, 5)
w2_i = -7 + 3 + 1 - 1 + u
w3_i = -7 + 3 + 1 + v
assert w2_i == F(-8, 5)
assert w3_i == F(-11, 5)

for eps in [F(1, 100), F(1, 20), F(1, 10), F(1, 5)]:
    assert eps < F(1, 4)
    assert -F(1, 4) + eps < 0

print('G909_DIAGNOSTICS_PASS')
print('endpoint_scales: H=1/14 R=1/7 G=5/14 P=4/7')
print('TypeII powers:', f'term1=N^{term1_N} S^{term1_S}', f'term2=N^{term2_N} S^{term2_S}')
print('asymmetric optimum: u=12/5 v=4/5 max_log_exp=-8/5')
print('margin beyond N/L: 3/5 log power')
