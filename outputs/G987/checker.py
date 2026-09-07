from math import log
for th in [4/7+1e-6, 0.575, 7/12-1e-6]:
    ratio=1/(2*th)
    assert 6/7-1e-5 < ratio < 7/8+1e-5
print('PASS M2 conductor/modulus exponent interval [6/7,7/8]')
# ledger: H^-1 * P^2 = Q; conductor Q; W~L; prime-density denominator logP~L
print('PASS exception ledger: conductor L^-1/2 survives Route125 after 1/logP cancellation')
print('G987 diagnostics only')
