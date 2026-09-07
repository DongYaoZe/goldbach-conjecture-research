from fractions import Fraction

lo = Fraction(4, 7)
hi = Fraction(7, 12)

# M2: P=d^beta, hence d=P^(1/beta).
assert Fraction(1, lo) == Fraction(7, 4)
assert Fraction(1, hi) == Fraction(12, 7)
assert Fraction(1, lo) < Fraction(309, 100)
assert Fraction(1, hi) < Fraction(309, 100)

# Tao Lemma 5.1 exceptional threshold |s_P(chi)| >= P^-0.008.
tao_eps = Fraction(1, 125)       # 0.008
square_eps = 2 * tao_eps         # 0.016
unexceptional_excess = 1 - square_eps
assert unexceptional_excess == Fraction(123, 125)  # 0.984

# After Tao exceptional L2 control, the fourth-moment contribution can still be
# M^4/d. Relative to the target P^2 L^-B, the fixed-power excess is P^(2-1/beta).
def exceptional_excess(beta):
    return 2 - Fraction(1, beta)

assert exceptional_excess(lo) == Fraction(1, 4)
assert exceptional_excess(hi) == Fraction(2, 7)
assert exceptional_excess(lo) > 0
assert exceptional_excess(hi) > 0

# Tao's exceptional-cardinality bound at the printed threshold is P^0.016.
assert square_eps == Fraction(2, 125)

# M2 hard material exponent H=d^(2 beta -1).
def eta(beta):
    return 2 * beta - 1

assert eta(lo) == Fraction(1, 7)
assert eta(hi) == Fraction(1, 6)

# MQW local bottleneck from G936: delta = 21 beta/50 - 1/5.
def mqw_delta(beta):
    return Fraction(21, 50) * beta - Fraction(1, 5)

assert mqw_delta(lo) == Fraction(1, 25)
assert mqw_delta(hi) == Fraction(9, 200)

# Positive restoration of d/P full Fourier blocks still has fixed-power loss.
def mqw_restoration_gap(beta):
    return 1 - beta - mqw_delta(beta)

assert mqw_restoration_gap(lo) == Fraction(68, 175)
assert mqw_restoration_gap(hi) == Fraction(223, 600)

# DKMS whole-character-family Theorem 2.7, in the A~q and N=P regime,
# has the square-root first-moment scale P^(1/2) as its leading term; this is
# not an upper fourth moment. Record only the scale comparison algebraically.
assert Fraction(1, 2) < lo

print('M2 beta strip:', lo, hi)
print('d as a P-power:', Fraction(1, lo), 'down to', Fraction(1, hi), '< 3.09')
print('Tao unexceptional fourth-moment excess exponent:', unexceptional_excess)
print('Tao exceptional fourth-moment excess endpoints:', exceptional_excess(lo), exceptional_excess(hi))
print('M2 H exponents:', eta(lo), eta(hi))
print('MQW local savings:', mqw_delta(lo), mqw_delta(hi))
print('MQW post-full-vector positive restoration gaps:', mqw_restoration_gap(lo), mqw_restoration_gap(hi))
print('G996 exponent ledger: PASS')
