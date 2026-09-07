#!/usr/bin/env python3
"""Finite bookkeeping diagnostics for G985.  These checks are not proofs."""
import math

# M2 identities and the exact Route125 logarithmic conversion.
for beta in (4/7 + 1e-4, 0.575, 7/12 - 1e-4):
    assert 4/7 < beta < 7/12
    L = 10_000.0
    logQ = L / 2.0
    logP = beta * L / 2.0
    lhs = L / (logQ * logP)
    rhs = 4.0 / (beta * L)
    assert abs(lhs / rhs - 1.0) < 1e-12

# G926 fixed-omega count gives only one negative L after Route125.
# Relative to N/L, the audited upper-bound factor is L^C (log L)^(k-1).
for k in range(1, 7):
    for C in (0.0, 0.25, 0.75, 1.0, 2.0):
        L1, L2 = 1e6, 1e12
        r1 = (L1**C) * (math.log(L1) ** (k - 1))
        r2 = (L2**C) * (math.log(L2) ** (k - 1))
        if C == 0.0 and k == 1:
            assert abs(r1 - 1.0) < 1e-12 and abs(r2 - 1.0) < 1e-12
        else:
            assert r2 >= r1

# A negative log relative to N survives iff the fixed restoration exponent C<1,
# modulo fixed loglog powers.  A concrete asymptotic diagnostic checks this.
for C in (0.0, 0.25, 0.75):
    eps = (1.0 - C) / 2.0
    for k in (1, 2, 5):
        # L^(C-1)(log L)^(k-1) <= L^-eps for sufficiently huge L.
        # Work with logarithms to avoid overflow; choose an asymptotic-scale log L.
        logL = 1e6
        log_factor = (C - 1.0) * logL + (k - 1) * math.log(logL)
        log_target = -eps * logL
        assert log_factor < log_target

# G700 prescribed-factor full bound: N L^{-K+C*}(loglog)^O(1).
# If K-C*>1, the ratio to N/L decays after allowing any fixed loglog power.
for Cstar in (0.0, 2.5, 7.0):
    K = math.floor(Cstar + 2.0) + 1
    assert K - Cstar > 1.0
    logL = 1e5
    log_ratio = (1.0 - K + Cstar) * logL + 20.0 * math.log(logL)
    assert log_ratio < 0

print('G985 CHECK PASS')
print('route125: L/(logQ logP) = 4/(beta L)')
print('unrestricted fixed-omega: one residual conductor log only')
print('required o(N/L): not certified by G926 density log, even at C_rest=0')
print('prescribed factor windows: deleted for sufficiently large fixed K')
