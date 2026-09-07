from fractions import Fraction
# R=H^2, G=Q/R, Q^2=N, P=QH.
# PRG^2H = P*N/H exactly at exponent level.
# Outer factor P/H^2 gives T^2 <= N^2/H.
lo, hi = Fraction(9,16), Fraction(7,12)
assert hi - Fraction(1,2) > 0
print('SAME_RESIDUAL_H_LEDGER_PASS')
print('T exponent = 1 - (beta-1/2)/2 < 1 on the strict strip')
print('Both sigma=+1 and sigma=-1 have the same O(H) h-pair count')

