from fractions import Fraction as F

# G936 exact exponent audit for the M2 strip.
betas = [F(4,7), F(7,12)]

def mqw_delta(beta):
    # M=N=P=d^beta in Milićević-Qin-Wu Theorem 1.1.
    ds = [beta/F(2)-F(1,6), F(21,50)*beta-F(1,5), F(3,8)*beta-F(11,64)]
    return min(ds), ds

print('G936 M2 exponent audit')
for beta in betas:
    delta, branches = mqw_delta(beta)
    restoration = F(1)-beta
    net = restoration-delta
    cond1 = F(12,5)*beta < F(3,2)  # M^(7/5)N = P^(12/5) < d^(3/2)
    cond2 = F(2)*beta <= F(5,4)    # MN=P^2 <= d^(5/4)
    print('beta=', beta, float(beta))
    print('  MQW branch savings=', branches, [float(x) for x in branches])
    print('  MQW delta=', delta, float(delta))
    print('  full-frequency block count exponent 1-beta=', restoration, float(restoration))
    print('  net positive-restoration exponent=', net, float(net))
    print('  MQW hypotheses balanced cond1,cond2=', cond1, cond2)

# G844 frozen Blomer-Pascadi full-frequency restoration deficit at P=d^beta.
for beta in betas:
    bp = F(11,18)-beta/F(3)
    print('BP frozen full-frequency deficit beta=', beta, '=>', bp, float(bp))

# M2 material H exponent.
for beta in betas:
    theta=F(2)*beta-F(1)
    print('H exponent beta=', beta, '=>', theta, float(theta))

# Sanity assertions.
d0,_=mqw_delta(F(4,7)); d1,_=mqw_delta(F(7,12))
assert d0 == F(1,25)
assert d1 == F(9,200)
assert F(1)-F(4,7)-d0 == F(68,175)
assert F(1)-F(7,12)-d1 == F(223,600)
assert F(11,18)-F(4,7)/3 == F(53,126)
assert F(11,18)-F(7,12)/3 == F(5,12)
assert 2*F(4,7)-1 == F(1,7)
assert 2*F(7,12)-1 == F(1,6)
print('ALL G936 EXACT EXPONENT CHECKS PASS')
