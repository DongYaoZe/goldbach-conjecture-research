from fractions import Fraction as F

current = F(15, 8)
assert current == F(15, 8)

# A pointwise bound P^(1-delta) restored over P physical moduli is P^(2-delta).
assert F(2) - current == F(1, 8)

# To beat the first-moment P^(15/8) target via Cauchy over P moduli,
# sum_C |W_C|^2 must be below P^(11/4).
required_second_moment = 2 * current - 1
assert required_second_moment == F(11, 4)
assert F(3) - required_second_moment == F(1, 4)

# Compress n=lm and dualize the modulus-level l1 norm.  Reciprocity gives a
# balanced two-variable Kloosterman-fraction form with M=N=P and both l2
# coefficient norms P^(1/2).  Bettin--Chandee and Shen's combined DFI/BC
# lemma are therefore weaker than Irving's product-sensitive 15/8 bound.
bc_compressed = F(1) + max(2*F(7,20) + F(1,4), 2*F(3,8) + F(1,8))
assert bc_compressed == F(39,20)
shen_combined_compressed = F(1) + F(1) + F(1,24) - F(1,12)
assert shen_combined_compressed == F(47,24)
assert bc_compressed > current and shen_combined_compressed > current

# Baker Theorem 2: sum_{q~Q} max |S_q(a;x)|
#   << Q^(11/10) x^(4/5) + Q x^(11/12).
# Direct reciprocity has Q=x=P.
baker_direct = max(F(11,10) + F(4,5), F(1) + F(11,12))
assert baker_direct == F(23,12)
assert baker_direct - current == F(1,24)

# If first Cauchy over the physical C-family is taken, reciprocity produces
# modulus D=n1*n2~P^2 and prime variable C~P.  Baker then has Q=P^2,x=P.
baker_second_moment = max(2*F(11,10) + F(4,5), F(2) + F(11,12))
assert baker_second_moment == F(3)
baker_restored = F(1,2) + baker_second_moment/2
assert baker_restored == F(2)

# Shen Part I optimistic (but hypothesis-inapplicable) m=1 arithmetic exponent pair.
kappa, lam = F(1,6), F(2,3)
# q=D~P^2, interval I~P: q^kappa I^(lambda-kappa)
shen_c_sum = 2*kappa + (lam-kappa)
assert shen_c_sum == F(5,6)
shen_second_moment = F(2) + shen_c_sum  # P^2 off-diagonal pairs
assert shen_second_moment == F(17,6)
shen_restored = F(1,2) + shen_second_moment/2
assert shen_restored == F(23,12)

# Fixed-modulus complete-Kloosterman savings after trivial P-modulus restoration.
assert F(2) - F(1,32) == F(63,32)   # Blomer--Pascadi all-modulus critical saving
assert F(2) - F(1,12) == F(23,12)   # Pascadi best balanced-semiprime saving
assert F(63,32) > current
assert F(23,12) > current

# Generic multiplicative-character large sieve returns the trivial P^3 second moment.
character_second_moment = F(3)
assert F(1,2) + character_second_moment/2 == F(2)

# A hypothetical P^(15/8-kappa) theorem would move the alpha wall as in Route226.
def alpha_wall(k):
    return F(8,1) / (F(15,1) - 8*k)
assert alpha_wall(F(0)) == F(8,15)
assert alpha_wall(F(1,32)) == F(32,59)

print('G540 checker: PASS')
print('current=', current)
print('required_second_moment=', required_second_moment)
print('BC compressed-dual=', bc_compressed)
print('Shen combined compressed-dual=', shen_combined_compressed)
print('baker_direct=', baker_direct)
print('baker_second_moment=', baker_second_moment, 'restored=', baker_restored)
print('shen_optimistic=', shen_restored)
print('fixed BP restored=', F(63,32))
print('fixed Pascadi semiprime restored=', F(23,12))
