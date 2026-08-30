from math import exp, log

# Source parameters used by Wu 2008 / Runbo Li 2026.
k1 = 1.0 / 11.49
k2 = 1.0 / 6.18
g = 0.5 - 3.0 * k1
theta = 19101.0 / 32000.0
s = 3.0 * theta


def wu_main_scale_semiprime_weight(u: float) -> int:
    """Exact Wu Lemma-2.2 main-scale P2 profile away from boundaries."""
    if u < k1:
        return 0
    if u < k2:
        return 1
    if u < g:
        return 2
    if u < 1.0 / 3.0:
        return 3
    return 4


u0 = k1 / 2.0
assert 0.0 < u0 < k1
assert wu_main_scale_semiprime_weight(u0) == 0
assert s < 2.0

print(f"kappa1 = {k1:.12f}")
print(f"kappa2 = {k2:.12f}")
print(f"g       = {g:.12f}")
print(f"blind atom u0=kappa1/2 = {u0:.12f}")
print(f"Wu main-scale RHS weight at u0 = {wu_main_scale_semiprime_weight(u0)}")
print("Route006 centered coefficient / log N -> -u0 (because S(N)/log N -> 0)")
print(f"Runbo theta_max = {theta:.12f}")
print(f"ordinary lower-sieve s=3*theta = {s:.12f} < 2, hence f(s)=0")

# A quantitative contamination check.  On extremal/primorial targets,
# S(N) ~ e^gamma log log N.  If a certificate-positive P2 atom has
# centered coefficient +S while a blind atom has coefficient S-u log N,
# the blind/positive event ratio needed just to cancel the positive target is
# S/(u log N-S).  This tends to zero.
gamma = 0.5772156649015329
for L in (1e3, 1e4, 1e5, 1e6):  # L = log N
    S = exp(gamma) * log(L)
    ratio = S / (u0 * L - S)
    assert ratio > 0
    print(f"logN={L:8.0f}  extremal S~{S:10.6f}  blind/positive ratio~{ratio:.6e}")

# Smooth-core parity children at alpha=N^(1/3):
# a=p1*p2 <= alpha, r=q>P(alpha) gives B_alpha(a)=0 and total mu=-1,
# hence centered coefficient is -S.  Replacing mu by |mu| erases this sign.
print("smooth-core child a=P2<=alpha, r=P1: B_alpha(a)=0, mu(ar)=-1, target=-S")
print("MZA switched observable uses |mu| W^+, so this parity sign is absent.")
print("PASS")
