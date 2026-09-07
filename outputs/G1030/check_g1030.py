from decimal import Decimal, getcontext
from fractions import Fraction

getcontext().prec = 70

# Fixed exponents.
a_ref = Fraction(4377637, 2500000)   # 1.7510548, Route426/G960 promotion point
a_tgt = Fraction(17509, 10000)       # 1.7509
eta_ref = a_ref - 1
eta_tgt = a_tgt - 1
L_ref = 1 / a_ref
L_tgt = 1 / a_tgt

assert eta_ref == Fraction(1877637, 2500000)
assert eta_tgt == Fraction(7509, 10000)
assert eta_ref - eta_tgt == Fraction(387, 2500000)
assert L_ref == Fraction(2500000, 4377637)
assert L_tgt == Fraction(10000, 17509)
assert L_ref < L_tgt

# G960 source-shrunk core is saturated before the new collar.
s960_max = Fraction(147, 1280)
L960_max_unshrunk = (1 + s960_max) / 2
assert L960_max_unshrunk == Fraction(1427, 2560)
assert L960_max_unshrunk < L_ref < L_tgt

# G898 and G960 first-Buchstab supports are disjoint.
s898_min = Fraction(393, 2000)
assert s960_max < s898_min

# Independent reconstruction of G963's missing complete-old-family repair for G898.
s898_max = Fraction(79, 400)
theta_s_at_max = Fraction(57, 64) - Fraction(3, 2) * s898_max
old_family_margin = theta_s_at_max - 3 * s898_max
assert old_family_margin == Fraction(3, 1600)
assert old_family_margin > 0
assert 3 * s898_max == Fraction(237, 400) < 1

# Frozen certified intervals used in the coefficient ledger.
K_lo = Decimal('0.0014225160327861355')
K_hi = Decimal('0.0014225160329366398')
E898_lo = Decimal('8.040743954197207e-7')
E898_hi = Decimal('8.040743954197209e-7')
E960_lo = Decimal('1.0247342540627665e-5')
E960_hi = Decimal('1.0247486709284282e-5')

# Conservative interval for the remaining deficit after both validated disjoint gains.
D_lo = K_lo - E898_hi - E960_hi
D_hi = K_hi - E898_lo - E960_lo
assert D_lo > 0
assert D_lo < D_hi

# Collar increment already certified in frozen G965. G960 is saturated before the collar,
# so it cancels exactly when comparing a_ref and a_tgt.
Icoll_lo = Decimal('0.0014133755361576153')
Icoll_hi = Decimal('0.0014133755364602073')
assert Icoll_lo > D_hi

# Existing coefficient surplus at a_ref after G898 + G960.
Mref_lo = Icoll_lo - D_hi
Mref_hi = Icoll_hi - D_lo
assert Mref_lo > 0

# Required fraction of the current collar upper coefficient that a collar-only correction must remove.
frac_delete_lo = D_lo / Icoll_hi
frac_delete_hi = D_hi / Icoll_lo
assert Decimal('0.998') < frac_delete_lo < frac_delete_hi < 1

# Equivalent local constants from G965's certified outer integrals.
J_full = Decimal('0.28648279187629883027')
J_collar = Decimal('0.0002061313703290176632')
delta_uniform = D_hi / J_full
delta_collar = D_hi / J_collar

print('PASS exact eta collar:', eta_tgt, '< eta <=', eta_ref)
print('PASS exact L collar:', L_ref, '< L <=', L_tgt)
print('PASS eta width:', eta_ref - eta_tgt, float(eta_ref - eta_tgt))
print('PASS L width:', L_tgt - L_ref, float(L_tgt - L_ref))
print('PASS G960 saturation ceiling:', L960_max_unshrunk, float(L960_max_unshrunk))
print('PASS disjoint first-prime supports:', s960_max, '<', s898_min)
print('PASS G898 complete-old-family margin:', old_family_margin, float(old_family_margin))
print('REMAINING_DEFICIT_LO', D_lo)
print('REMAINING_DEFICIT_HI', D_hi)
print('CLEAN_GLOBAL_SAVING_TARGET_GT', Decimal('0.001411464616000593'))
print('COLLAR_INCREMENT_LO', Icoll_lo)
print('COLLAR_INCREMENT_HI', Icoll_hi)
print('A_REF_SURPLUS_LO', Mref_lo)
print('A_REF_SURPLUS_HI', Mref_hi)
print('COLLAR_DELETE_FRACTION_LO', frac_delete_lo)
print('COLLAR_DELETE_FRACTION_HI', frac_delete_hi)
print('UNIFORM_LOCAL_DELTA_SUFFICIENT_GT', delta_uniform)
print('COLLAR_LOCAL_DELTA_SUFFICIENT_GT', delta_collar)
print('ALL_G1030_CHECKS_PASSED')
