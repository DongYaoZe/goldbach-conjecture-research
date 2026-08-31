from fractions import Fraction as F

# M2 strip, measured in the squarefree reduced modulus d ~ N^(1/2):
b0 = F(4,7)
b1 = F(7,12)

# Formal Blomer-Pascadi P x d/P saving: delta_BP=(1-beta)/16.
assert (1-b0)/16 == F(3,112)
assert (1-b1)/16 == F(5,192)

# Prime-support dimension versus desired dual length H*=d/P.
# P=d^beta, so (P)/(d/P)=d^(2beta-1), before the prime-density log.
assert 2*b0-1 == F(1,7)
assert 2*b1-1 == F(1,6)
assert 2*b0-1 > 0

# Partitioning inverse-prime residues into P-long intervals costs sqrt(d/P).
# The BP saving is much smaller; net exponent loss is 7(1-beta)/16.
for b in (b0, F(23,40), b1):
    bp = (1-b)/16
    block_cost = (1-b)/2
    assert block_cost - bp == F(7,16)*(1-b)
    assert block_cost > bp > 0

# If both a full h-spectrum and the inverse-prime ambient range are chopped
# into P x d/P boxes, the Cauchy block restoration cost is d^(1/2):
for b in (b0, b1):
    h_blocks = b            # d/(d/P)=P=d^beta
    inv_blocks = 1-b        # d/P=d^(1-beta)
    assert (h_blocks + inv_blocks)/2 == F(1,2)

# Verify the formal squarefree BP F-exponents for M=d^beta, N=d^(1-beta), MN=d.
# Dominant first F0 exponent before the outer 1/4 is -(1-beta)/4.
for b in (b0, F(23,40), b1):
    f_squarefull = -(1-b)
    f0_first = -(1-b)/4
    f0_second = -F(1,4) + b/F(8,1)  # -(2-beta)/8
    assert f0_first > f_squarefull
    assert f0_first > f0_second
    assert f0_first/4 == -(1-b)/16

# Witness of the rank obstruction: support dimension exponent beta exceeds
# desired dual dimension exponent 1-beta throughout the strip.
assert b0 > 1-b0
assert b1 > 1-b1

print('G600 EXACT EXPONENT CHECKS PASS')
print('beta strip:', b0, b1)
print('BP saving endpoints:', F(3,112), F(5,192))
print('prime-support / dual fixed-power exponent:', F(1,7), 'to', F(1,6), '(before /log P)')
print('inverse-block net loss endpoints:', F(7,16)*(1-b0), F(7,16)*(1-b1))
