from fractions import Fraction

# Hostile-top scale, measured in powers of K:
# Q=K^6, P=K^4, T1=K^3, X=K^7, D=K^theta.
Q = Fraction(6)
P = Fraction(4)
T = Fraction(3)
X = Fraction(7)

samples = [Fraction(1,4), Fraction(1,2), Fraction(3,4), Fraction(9,10)]

print('G532 hostile-top exponent checker')
print('Q=K^6 P=K^4 T=K^3 X=K^7')
for th in samples:
    generic_ratio = 2*X - th - (Q+X)       # X^2/D divided by QX
    unary_T = P + th - Q                    # T natural variance, P trivial
    unary_P = T + th - Q                    # P natural variance, T trivial
    danger_level = (th-Fraction(1))/2        # minimum log_K U or V if UV>=sqrt(D/K)
    lv_P_ratio = (2*th-2*P) - 4*danger_level
    lv_T_ratio = (2*th-2*T) - 4*danger_level
    grh_ratio = th-Q                         # D X divided by Q X
    assert generic_ratio == 1-th
    assert lv_P_ratio == -6
    assert lv_T_ratio == -4
    assert unary_T == th-2
    assert unary_P == th-3
    assert grh_ratio == th-6
    print(f'theta={th}: wall=K^{generic_ratio}, '
          f'LV6/P=K^{lv_P_ratio}, LV6/T=K^{lv_T_ratio}, '
          f'unary(T)=K^{unary_T}, unary(P)=K^{unary_P}, GRH=K^{grh_ratio}')

# A real zero beta=1-delta gives U~P^{-delta}, V~T^{-delta};
# single-character normalized energy is K^(1-theta-14 delta).
for th in samples:
    threshold = (1-th)/14
    exponent = 1-th-14*threshold
    assert exponent == 0
    print(f'theta={th}: real-zero danger threshold delta=(1-theta)/14={threshold}')

print('ALL G532 EXPONENT CHECKS PASSED')
