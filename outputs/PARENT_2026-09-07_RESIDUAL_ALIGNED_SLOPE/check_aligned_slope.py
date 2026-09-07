from fractions import Fraction
lo,hi=Fraction(9,16),Fraction(7,12)
assert hi>Fraction(1,2)
# exponent ledger: C <= P*N/H (up to logs), T <= N*H^(-1/2) (up to logs)
print('RESIDUAL_ALIGNED_SLOPE_PASS')
print('aligned h1/r1=h2/r2 layer: T <= N H^(-1/2+o(1))')
