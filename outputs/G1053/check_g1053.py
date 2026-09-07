import math

# Diagnostics only: asymptotic bookkeeping for G1053.
# L here denotes log N; Q=N^(1/2); U=P^2=N^beta.

betas = [4/7 + 1e-6, 0.575, 7/12 - 1e-6]
for beta in betas:
    assert beta > 4/7 and beta < 7/12
    # If V=exp(c L/log L), then log(U/V^2)=beta*L-2cL/logL > 0 eventually.
    for c in [0.01, 0.1, 1.0, 5.0]:
        L = 1e30
        log_ratio = beta*L - 2*c*L/math.log(L)
        assert log_ratio > 0

# Dyadic shell restoration: if V_j=2^j and j0~log Y,
# sum_{j>=j0} j^(-(1+kappa)) <= const * j0^(-kappa).
for kappa in [0.25, 0.5, 1.0, 2.0, 4.0]:
    j0 = 5000
    j1 = 200000
    s = sum(j**(-(1+kappa)) for j in range(j0, j1+1))
    envelope = (j0-1)**(-kappa)/kappa
    assert s <= envelope * 1.01

# No analytic gain (kappa=0) restores harmonically, so there is no fixed negative log.
j0, j1 = 5000, 200000
s0 = sum(1/j for j in range(j0, j1+1))
assert s0 > 1.0

# Generic long-coefficient prime-modulus true-order bound cannot hold:
# desired multiplier V^2/log(V)^kappa is much smaller than U=N^beta
# at the guaranteed subpower V=exp(cL/logL).
L = 10**6
beta = 0.575
c = 0.2
kappa = 1.0
logV = c*L/math.log(L)
logU = beta*L
logM = 2*logV - kappa*math.log(logV)
assert logU - logM > 1000

print('G1053_DIAGNOSTICS=PASS')
print('dense_length_gap_log=', logU-logM)
print('harmonic_no_gain_sum=', s0)
