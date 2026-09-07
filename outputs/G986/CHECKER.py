from math import log

# Diagnostic only: verify the exact logarithmic identity used in the ledger.
for beta in [4/7 + 1e-4, 0.575, 7/12 - 1e-4]:
    L = 1000.0
    logQ = L/2
    logP = beta*L/2
    lhs = L/(logP*logQ)
    rhs = 4/(beta*L)
    assert abs(lhs-rhs) < 1e-15

# Diagnostic only: partial lift series is bounded and increasing toward a finite limit.
s = sum(n**(-1.5) for n in range(1,100000))
assert 2.0 < s < 3.0
print('PASS log identity L/(logP logQ)=4/(beta L)')
print('PASS partial sum sum_{n<1e5} n^-3/2 =', s)
print('G986 diagnostics only; no finite computation proves the theorem')
