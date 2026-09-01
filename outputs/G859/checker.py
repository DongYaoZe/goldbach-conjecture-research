from fractions import Fraction as F

beta=F(4,7)
lam=2*beta-1
nu=F(3,2)-2*beta
assert lam==F(1,7)
assert nu==F(5,14)
assert lam+nu==F(1,2)
assert F(3,2)*beta+lam==1
print('PASS endpoint scales: lambda=1/7, nu=5/14, P^(3/2)R=N')

# Unequal Vaughan cutoffs U=L^u, V=L^v.
def e_i2(u): return u-4             # W2 Type I
def e_i3(v): return v-3             # W3 Type I
def e_ii_lambda(u): return -1-u/F(4) # W4, short Lambda factor
def e_ii_beta(v): return -2-v/F(4)   # W4, short beta factor (safe upper ledger)

u=F(12,5)
v=F(4,5)
assert e_i2(u)==F(-8,5)
assert e_ii_lambda(u)==F(-8,5)
assert e_i3(v)==F(-11,5)
assert e_ii_beta(v)==F(-11,5)
worst=max(e_i2(u),e_i3(v),e_ii_lambda(u),e_ii_beta(v))
assert worst==F(-8,5)
print('PASS asymmetric optimum U=L^(12/5), V=L^(4/5), worst exponent -8/5')

# Exact balance equations.
assert F(5,4)*u==3       # u-4 = -1-u/4
assert F(5,4)*v==1       # v-3 = -2-v/4
print('PASS exact two-parameter balance equations')

# Margin beyond N/L.
assert -1-worst==F(3,5)>0
print('PASS strict L^(-3/5) margin beyond N/L')

# Source ledger for worst W4 short-Lambda orientation.
pieces={
    'residual':F(-7),
    'restoration':F(3),
    'source_divisor_completion':F(7,2),
    'hard_lambda_cauchy':F(1,2),
    'giant_projector':F(-1),
    'edge':-u/F(4),
}
assert sum(pieces.values(),F(0))==F(-8,5)
print('PASS worst W4 fixed-log ledger sum')

# W2 Type-I ledger: -7 +3 +1(hard completion) -1(projector) +u.
assert F(-7)+3+1-1+u==F(-8,5)
# W3 Type-I ledger: -7 +3 +1 +v.
assert F(-7)+3+1+v==F(-11,5)
print('PASS Type-I W2/W3 ledgers')

# Symmetric comparison: u=v=8/5 yields G817 exponent -7/5.
s=F(8,5)
sym=max(s-4,s-3,-1-s/F(4),-2-s/F(4))
assert sym==F(-7,5)
assert worst < sym
print('PASS asymmetric ledger strictly improves symmetric -7/5 comparison')

# Old candidate U=V=L^(14/5) fails corrected Type-I W3 target.
old=F(14,5)
assert old-3==F(-1,5)>-1
print('PASS old symmetric 14/5 cutoff is not endpoint-admissible after hard-Lambda correction')

print('ALL_G859_LEDGER_CHECKS_PASSED')
