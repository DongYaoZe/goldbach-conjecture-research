"""Diagnostic checks for G830 corridor algebra. Not a proof."""
import math


def eta(ell, d):
    return min(1.0 / ell, ell / d)


def corridor(ell, d):
    return max(ell * ell, d)

for ell in (10.0, 20.0, 40.0):
    for power in (1, 2, 3, 4):
        d = ell ** power
        e = eta(ell, d)
        logv = corridor(ell, d)
        ratio = e * logv / ell
        assert ratio >= 1.0 - 1e-12
        print(f"ell={ell:4.0f} d=ell^{power} eta={e:.6g} corridor={logv:.6g} gain/ell={ratio:.6g}")

# Synchronized exceptional depth versus the largest allowed global conductor scale:
# delta <= L^{-73/100}, D <= const*L^{1/2}; hence delta*D <= const*L^{-23/100} -> 0.
for logL in (20.0, 40.0, 80.0):
    log_delta_D = -(23.0 / 100.0) * logL
    assert log_delta_D < 0
    print(f"logL={logL:4.0f} log(delta*D upper power)={log_delta_D:.6g}")

# In the feasible maximum physical range log V = O(ell^4), the corridor forces d = O(ell^4).
for ell in (10.0, 20.0, 40.0):
    max_logv = ell ** 4
    assert corridor(ell, ell ** 4) == max_logv
    assert corridor(ell, 2 * ell ** 4) > max_logv
    print(f"ell={ell:4.0f} max-frontier d~ell^4 verified")

print("G830 diagnostic algebra: PASS")
