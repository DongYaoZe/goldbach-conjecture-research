from fractions import Fraction

# G48 factor-geometry arithmetic only; no numerical theorem verification.

print('Maynard III Theorem 1.2')
print('delta range: 0 < delta < 1/1000')
print('eta = 1/2 - delta, hence structured top-level strip: 0.499 < eta < 0.5')

for ds in ['1/10000','1/2000','9/10000']:
    delta = float(Fraction(ds))
    beta_lo = 40*delta
    beta_hi = 1/20 - 7*delta
    beta = (beta_lo+beta_hi)/2
    gamma_lo = 1/10 + 12*delta - beta
    gamma_hi = 1/10 - 4*delta - 3*beta/5
    gamma = (gamma_lo+gamma_hi)/2
    alpha = 1/2 + delta - beta - gamma
    print(f'delta={delta:.6f}: beta in ({beta_lo:.6f},{beta_hi:.6f}), '
          f'gamma in ({gamma_lo:.6f},{gamma_hi:.6f}), sample caps '
          f'(Q1,Q2,Q3)=({alpha:.6f},{beta:.6f},{gamma:.6f}), total={alpha+beta+gamma:.6f}')
    balanced = (0.5+delta)/2
    print(f'  balanced semiprime factor exponent={balanced:.6f}; '
          f'Q1 cap < {0.4-11*delta:.6f}, Q2 cap < {beta_hi:.6f}, '
          f'Q3 absolute cap < {0.1-4*delta:.6f}: only one balanced prime can fit Q1.')

print('\nLichtman 2023 large-residue formal threshold')
theta = Fraction(7,32)
level = (5-theta)/8
eta = 1-level
print('level=(5-7/32)/8 =', level, '=', float(level))
print('formal eta >', eta, '=', float(eta), '(NOT applicable to raw G48: TWF mismatch)')

print('\nRunbo Li 2026 bilinear product-weight geometry')
# Solve 2a+b=1, 7a+12b=4.
# b=1-2a -> 7a+12-24a=4 -> a=8/17, b=1/17.
a=Fraction(8,17); b=Fraction(1,17)
print('extreme intersection exponents:', a, b, 'total=',a+b,float(a+b))
print('formal eta >',1-(a+b),'=',float(1-(a+b)), '(NOT diagonal-uniform: fixed residue)')
print('balanced condition 19*vartheta/2 < 4 => vartheta < 8/19 =',float(Fraction(8,19)))
print('therefore every balanced beyond-square-root semiprime vartheta>1/2 fails this condition.')

# Feasibility for a few total exponents of Li bilinear geometry.
for vt in [0.505,0.52,float(Fraction(9,17))-1e-4,float(Fraction(9,17))+1e-4]:
    lo=(12*vt-4)/5
    hi=1-vt
    print(f'vartheta={vt:.6f}: required Q1 exponent interval ({lo:.6f},{hi:.6f}), feasible={lo<hi}')
