from fractions import Fraction as F

wall = F(8,15)
base = F(15,8)

def kappa_req(alpha):
    return base - 1/alpha

def alpha_from_kappa(kappa):
    return 1/(base-kappa)

# Wall identity.
assert kappa_req(wall) == 0
assert alpha_from_kappa(F(0)) == wall

# Fixed alpha/gain inversion.
for a in [F(9,16), F(7,13), F(11,20), F(3,5)]:
    k=kappa_req(a)
    assert alpha_from_kappa(k) == a
    assert (k > 0) == (a > wall)

# Irving balanced higher-moment exponents.
def A(k): return F(7,4) + F(1,4*k)
def B(k): return F(2,1) - F(1,4*k)
def E(k): return max(A(k),B(k))
vals={k:E(k) for k in range(1,101)}
assert A(2)==B(2)==F(15,8)
assert min(vals.values()) == F(15,8)
assert [k for k,v in vals.items() if v==F(15,8)] == [2]
assert E(1)==F(2,1)
assert E(3)==F(23,12)

# DRZ balanced G521 ledger: norms P, then factors P^(1/2+1/6+1/3-1/12).
drz = F(1,1)+F(1,2)+F(1,6)+F(1,3)-F(1,12)
assert drz == F(23,12)
assert drz-base == F(1,24)
# Equivalently DRZ saves 1/12 from trivial P^2, Irving saves 1/8.
assert F(2)-drz == F(1,12)
assert F(2)-base == F(1,8)
assert F(1,8)-F(1,12) == F(1,24)

# Pointwise fixed-modulus threshold: P moduli times P^(1-delta).
def aggregate_pointwise(delta): return F(2)-delta
assert aggregate_pointwise(F(1,8)) == base
for d in [F(1,64),F(1,32),F(1,12)]:
    assert aggregate_pointwise(d) > base

# First derivative of 15/8 - 1/alpha at alpha=8/15 is 1/alpha^2 = 225/64.
slope = 1/(wall*wall)
assert slope == F(225,64)

# Conditional example boundaries for true AGGREGATE gains (not claims about current sources).
assert alpha_from_kappa(F(1,64)) == F(64,119)
assert alpha_from_kappa(F(1,32)) == F(32,59)
assert alpha_from_kappa(F(1,12)) == F(24,43)

print('G521 checker: PASS')
print('wall alpha =', wall)
print('Irving balanced optimum =', base, 'at k=2')
print('DRZ attached exponent =', drz, '; deficit vs Irving =', drz-base)
print('pointwise fixed-modulus saving must exceed 1/8 to improve Irving aggregate')
print('required-gain slope at wall =', slope)
