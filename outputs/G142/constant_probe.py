#!/usr/bin/env python3
"""G142 constant / relaxed-LP probe.

All formulas labelled RIGOROUS use only:
  * Wu 2008 Lemma 2.2 configuration thresholds,
  * Runbo Li 2026 Theorem 1.1 aggregate constant 1.9728,
  * the dimension-one linear-sieve functions F,f quoted in
    Matomaki--Zuniga Alterman, and classical BV level 1/2,
  * the already-audited normalization S(N)=2 C(N).

COUNTERFACTUAL treats Runbo's *maximum stated* Goldbach distribution level
19101/32000 as though it were a uniform moving-least-prime level.  The source
does not state that theorem; these numbers are only a stress test.

HEURISTIC uses the Hardy--Littlewood main-scale semiprime density and is never
used as a proof input.
"""
from __future__ import annotations
import math

EGAMMA = math.exp(0.577215664901532860606512090082402431)
K1 = 1.0 / 11.49
K2 = 1.0 / 6.18
G = 0.5 - 3.0 * K1
ETA = 1.0 / 3.0
RUNBO_D = 1.9728
RUNBO_CERT = 4.0 * RUNBO_D
THETA_RUNBO_MAX = 19101.0 / 32000.0

# Normalization throughout:
#   M0 = C(N) N / (log N)^2,  and  S(N)=2 C(N).
# For a fixed-power least-prime shell p=N^{u+o(1)}, classical BV + upper
# linear sieve gives the rigorous dominating shell density
#   dD / M0 <= U_BV(u) du,  U_BV(u)=8/[u(1-2u)].
# This is for the squarefree semiprime branch with the prime addend; harmless
# endpoints / p^2 / nonprimitive pieces are lower order in the applications.
def bv_count_cap(a: float, b: float) -> float:
    assert 0.0 < a < b < 0.5
    # integral_a^b 8/(u(1-2u)) du
    return 8.0 * math.log((b * (1.0 - 2.0 * a)) / (a * (1.0 - 2.0 * b)))


def bv_moment_cap(a: float, b: float) -> float:
    assert 0.0 <= a < b < 0.5
    # After multiplying count by log p ~ u log N and Lambda(n)<=log N,
    # normalized by C(N)N: integral_a^b 8/(1-2u) du.
    return 4.0 * math.log((1.0 - 2.0 * a) / (1.0 - 2.0 * b))


# If, counterfactually, one had a *uniform* distribution exponent theta for
# every moving least-prime shell, the same upper-sieve calculation gives
#   U_theta(u)=4/[u(theta-u)]
# for u<theta.  This is not licensed with THETA_RUNBO_MAX by Li's paper.
def theta_count_cap(a: float, b: float, theta: float) -> float:
    assert 0.0 < a < b < theta
    return (4.0 / theta) * math.log((b * (theta - a)) / (a * (theta - b)))


def theta_moment_cap(a: float, b: float, theta: float) -> float:
    assert 0.0 <= a < b < theta
    return 4.0 * math.log((theta - a) / (theta - b))


# Wu main-scale semiprime profile on u=log P^-(m)/log N.
BINS = [
    ("w=1", K1, K2, 1.0),
    ("w=2", K2, G, 2.0),
    ("w=3", G, ETA, 3.0),
]

print("=== G142 exact constants ===")
print(f"e^gamma = {EGAMMA:.15f}")
print(f"kappa1 = 1/11.49 = {K1:.15f}")
print(f"kappa2 = 1/6.18 = {K2:.15f}")
print(f"g = 1/2-3*kappa1 = {G:.15f}")
print(f"Runbo D_1,2 lower constant = {RUNBO_D:.7f}")
print(f"Runbo aggregate Wu-certificate lower constant = {RUNBO_CERT:.7f}")
print()

print("=== RIGOROUS: classical-BV shell capacities, normalized by M0 ===")
neg_cert_capacity = 0.0
for name, a, b, w in BINS:
    cnt = bv_count_cap(a, b)
    mom = bv_moment_cap(a, b)
    cert = w * cnt
    neg_cert_capacity += cert
    print(
        f"{name:>3s} [{a:.12f},{b:.12f}): "
        f"count_cap={cnt:.12f}, certificate_cap={cert:.12f}, "
        f"moment_cap/(C N)={mom:.12f}"
    )
print(f"negative-bin certificate capacity = {neg_cert_capacity:.12f} M0")
print(f"record guaranteed certificate       = {RUNBO_CERT:.12f} M0")
print()

# Whole rough cell: sieve N-prime-addend complements by primes < N^(1/3).
# BV: s=(1/2)/(1/3)=3/2, V=(3 e^-gamma+o(1))S/logN,
# F(3/2)=4e^gamma/3, hence count <=4 S N/log^2=8 M0.
ROUGH_COUNT_CAP_BV = 8.0
print("=== RIGOROUS: two explicit feasible points of the relaxed source-LP ===")
# Variables x_j are counts / M0 in Wu bins.  Source constraints retained here:
# x_j>=0, weighted certificate >=7.8912, total count >=1.9728,
# and the above classical upper capacities.  These are a relaxation of the
# arithmetic problem, so feasibility proves only that the cited inequalities
# do NOT logically force a stronger conclusion.
x3_only = RUNBO_CERT / 3.0
assert x3_only <= bv_count_cap(G, ETA) + 1e-12
assert x3_only >= RUNBO_D - 1e-12
print(
    "negative-only witness: x_(g,1/3)=7.8912/3="
    f"{x3_only:.12f}, x_rough=0; cap in that bin="
    f"{bv_count_cap(G, ETA):.12f}"
)
xrough_only = RUNBO_CERT / 4.0
assert xrough_only <= ROUGH_COUNT_CAP_BV + 1e-12
assert xrough_only >= RUNBO_D - 1e-12
print(
    "rough-only witness: x_rough=7.8912/4="
    f"{xrough_only:.12f}, all negative bins=0; rough cap={ROUGH_COUNT_CAP_BV:.12f}"
)
print(
    "Conclusion of relaxed LP: published aggregate certificate + classical "
    "upper caps force neither negative least-prime moment nor positive rough mass."
)
print()

print("=== RIGOROUS: least-prime moment upper envelope ===")
MOMENT_BV_0_TO_13 = bv_moment_cap(0.0, ETA)
print(
    "Integral int_0^(1/3) 8/(1-2u) du = 4 log 3 = "
    f"{MOMENT_BV_0_TO_13:.12f}"
)
print(
    "Thus the shellwise positive-sieve method only yields "
    "M_-(N) <= (4 log 3+o(1)) C(N) N, before any signed cross-sector gain."
)
print(
    "Combining Runbo's total lower count with S(N)=2C(N) gives only the "
    "formal lower envelope\n"
    "  T_sem >= 3.9456 C(N)^2 N/log N - (4 log 3+o(1)) C(N)N,\n"
    "which is far below the Route010 -e^gamma N/log N scale."
)
print()

print("=== COUNTERFACTUAL stress test: uniform theta=19101/32000 ===")
print(f"theta = {THETA_RUNBO_MAX:.12f}  [NOT a source-licensed moving-cutoff theorem]")
cf_neg_cert = 0.0
for name, a, b, w in BINS:
    cnt = theta_count_cap(a, b, THETA_RUNBO_MAX)
    mom = theta_moment_cap(a, b, THETA_RUNBO_MAX)
    cert = w * cnt
    cf_neg_cert += cert
    print(
        f"{name:>3s}: count_cap={cnt:.12f}, certificate_cap={cert:.12f}, "
        f"moment_cap/(C N)={mom:.12f}"
    )
print(f"negative-bin certificate capacity = {cf_neg_cert:.12f} M0")
print(
    "moment cap 0<u<1/3 = 4 log(theta/(theta-1/3)) = "
    f"{theta_moment_cap(0.0, ETA, THETA_RUNBO_MAX):.12f} C(N)N"
)
print(
    "Even a fictitious perfect uniform theta=1 positive upper sieve leaves "
    f"moment cap 4 log(3/2)={theta_moment_cap(0.0, ETA, 1.0):.12f} C(N)N."
)
print()

print("=== HEURISTIC ONLY: Hardy--Littlewood main-scale calibration ===")
# Kernel relative to M0: 2 du/[u(1-u)].
def hl_count(a: float, b: float) -> float:
    return 2.0 * math.log((b * (1.0 - a)) / (a * (1.0 - b)))

hl_rough = hl_count(ETA, 0.5)
hl_neg_moment = 2.0 * math.log(1.5)  # integral 2/(1-u), 0<u<1/3
print(f"rough P2 count (u in [1/3,1/2]) / M0 ~ 2 log 2 = {hl_rough:.12f}")
print(
    "negative least-prime Lambda-log moment / (C N) ~ 2 log(3/2) = "
    f"{hl_neg_moment:.12f}"
)
heur_neg_cert = 0.0
for name, a, b, w in BINS:
    heur_neg_cert += w * hl_count(a, b)
print(f"Wu certificate mass in negative bins / M0 ~ {heur_neg_cert:.12f}")
print(f"Wu rough certificate mass / M0 ~ {4.0*hl_rough:.12f}")
print("HEURISTIC values are calibration only and are not used in any rigorous conclusion.")

# Core sanity assertions.
assert abs(MOMENT_BV_0_TO_13 - 4.0 * math.log(3.0)) < 1e-12
assert neg_cert_capacity > RUNBO_CERT
assert cf_neg_cert > RUNBO_CERT
assert 4.0 * hl_rough < RUNBO_CERT  # illustrates why the heuristic is sharper than proof caps
