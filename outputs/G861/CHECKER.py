from fractions import Fraction as F

# Exact exponent diagnostics for the strict prime-residual Stage-B strip.
lo, hi = F(9,16), F(7,12)

def exponents(beta):
    H = beta - F(1,2)
    R = 2*beta - 1
    G = F(3,2) - 2*beta
    D = 3*beta - F(3,2)
    P = beta
    return H,R,G,D,P

for beta in [lo, F(17,30), F(4,7), hi]:
    H,R,G,D,P = exponents(beta)
    assert H > 0
    assert R > 0
    assert G > 0
    assert D > 0
    # R^2>D is exactly beta-1/2>0, giving residual-prime one-count per slope.
    assert 2*R - D == beta - F(1,2) > 0
    # Every slope/residual/giant/material scale is below hard n~P.
    assert P-D == G > 0
    assert P-R == 1-beta > 0
    assert P-G == D > 0
    assert P-H == F(1,2) > 0
    # n is above sqrt(N): at most one hard prime divisor of fixed N.
    assert P > F(1,2)

# Cross-slope local condition: if A,B<n and n prime then n cannot divide AB.
# This is algebraic rather than finite computation; the checker only records scale positivity.

print('G861 exponent diagnostics PASS')
print('strip =', lo, hi)
for beta in [lo, F(17,30), F(4,7), hi]:
    H,R,G,D,P = exponents(beta)
    print(beta, 'H', H, 'R', R, 'G', G, 'D', D, 'R2-D margin', 2*R-D)
