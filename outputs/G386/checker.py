from fractions import Fraction as F

# G386 exact exponent guardrails
b0 = F(10,19)
b1 = F(9,17)
b2 = F(15,28)

def s(b): return 3*b - F(3,2)
def t(b): return F(3,4) - b
def u2(b): return F(3,2) - 2*b

# omega thresholds: beta/s > 6 below 9/17; >5 below 15/28.
assert b0 < b1 < b2
assert b1 / s(b1) == 6
assert b2 / s(b2) == 5
for b in [F(101,191), F(527,1000), F(37,70)]:
    if b0 < b < b1:
        assert b/s(b) > 6
    if b1 < b < b2:
        assert b/s(b) > 5

# First-crossing symmetric window.
for b in [F(101,191), F(527,1000), F(149,280)]:
    assert b0 < b < b2
    ss, tt = s(b), t(b)
    assert tt > ss
    assert tt + ss < u2(b)
    assert b - (tt + ss) == tt
    assert b - tt == tt + ss
    # Each selected/complementary factor needs at least 3 primes since t>2s.
    assert tt > 2*ss

# t = 2s exactly at beta=15/28; before it each factor has >=3 prime factors.
assert t(b2) == 2*s(b2)

# G368/Wright fixed-factor first term after new stronger lower bound delta>=t:
# W >= 1/2 + 7 beta/8 + 5 t/8 = 31/32 + beta/4 > 1 in post-BC strip.
for b in [b0, F(527,1000), b2]:
    W = F(31,32) + b/F(4,1)
    assert W > 1

# Coefficient-blind two-factor Fourier scale: 3/4 + beta/2 > 1 for beta>1/2.
for b in [b0, F(527,1000), b2]:
    assert F(3,4) + b/2 > 1

print('PASS: G386 omega thresholds, first-crossing window, and theorem-scale barriers')
