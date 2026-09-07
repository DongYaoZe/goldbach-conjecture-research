from __future__ import annotations

"""Exact/interval certificate for G962's third-Buchstab core.

The script verifies exact rational source-fit margins for the box B and then
uses outward interval arithmetic only for the elementary logarithms in the
explicit positive lower bound for E_3.

Run with the existing Anaconda Python:
    "D:\\Program Files\\anaconda\\python.exe" outputs/G962/verify_core.py
"""

from fractions import Fraction as Q
from itertools import product
import mpmath as mp

iv = mp.iv
iv.dps = 70

# Rational box
S0, S1 = Q(223, 2000), Q(9, 80)              # 0.1115 .. 0.1125
V0, V1 = Q(997, 10000), Q(1001, 10000)       # 0.0997 .. 0.1001
W0, W1 = Q(947, 10000), Q(951, 10000)        # 0.0947 .. 0.0951
MU = Q(25, 128)
# Literal Lichtman source inequalities carry fixed epsilon losses.  Following
# frozen G960, pay them once and for all with theta_*(t)=theta(t)-20 eps.
EPS = Q(1, 10_000_000_000)  # 1e-10
SHRINK = 20 * EPS


def theta(t: Q) -> Q:
    return min((1+t)/2, (Q(32)-34*t)/39, Q(57,64)-Q(3,2)*t)


def qiv(x: Q | int):
    x = Q(x)
    return iv.mpf(x.numerator) / x.denominator


# Basic ordering / branch margins.
assert S0 > Q(1,9)
assert S0 > V1 > W1
assert V0 > W1
assert V1 + W1 < MU
assert S0 + V0 > MU

print("s0-1/9 =", S0-Q(1,9))
print("s0-v1 =", S0-V1)
print("v0-w1 =", V0-W1)
print("mu-(v1+w1) =", MU-(V1+W1))
print("(s0+v0)-mu =", (S0+V0)-MU)

# Two-prime optimized subset envelope: Q2 can contain none, s, v, or s+v.
# Verify theta(s+v) is uniquely maximal over all box corners.
two_gap = None
for s,v in product((S0,S1),(V0,V1)):
    vals = {
        "0": theta(Q(0)),
        "s": theta(s),
        "v": theta(v),
        "s+v": theta(s+v),
    }
    assert vals["s+v"] == max(vals.values())
    gap = vals["s+v"] - max(vals[k] for k in ("0","s","v"))
    two_gap = gap if two_gap is None else min(two_gap,gap)
print("two-prime winner gap >=", two_gap)
assert two_gap == Q(619,40000)

# Three-prime raw assignment envelope. There are 3^3=27 raw Q1/Q2/Q3
# assignments; grouping by the subset sent to Q2 gives the eight subset sums.
three_gap = None
for s,v,w in product((S0,S1),(V0,V1),(W0,W1)):
    vals = {
        "0": theta(Q(0)),
        "s": theta(s),
        "v": theta(v),
        "w": theta(w),
        "s+v": theta(s+v),
        "s+w": theta(s+w),
        "v+w": theta(v+w),
        "s+v+w": theta(s+v+w),
    }
    assert vals["v+w"] == max(vals.values())
    gap = vals["v+w"] - max(val for key,val in vals.items() if key != "v+w")
    three_gap = gap if three_gap is None else min(three_gap,gap)
print("three-prime winning raw-subset gap >=", three_gap)
assert three_gap == Q(127,8000)

# Lichtman's source formula has two additional greedy w-terms and two gated
# nonconsecutive-pair terms. Verify the complete eight-term source formula, not
# merely the raw Q2-subset envelope. Here kappa=7/32 and alpha=1.
def psi(x: Q, y: Q) -> Q:
    return x if x >= y else Q(0)


def source_w(t1: Q, t2: Q, t3: Q) -> Q:
    a = (Q(66) - 34*t3) / 107
    b = Q(153,256) - Q(3,8)*t3
    c = Q(1) - 2*t2
    return psi(min(a,b,c), (Q(1)+t1)/2)


source_gap = None
for s,v,w in product((S0,S1),(V0,V1),(W0,W1)):
    terms = {
        "theta(s)": theta(s),
        "theta(v)": theta(v),
        "theta(s+v)": theta(s+v),
        "theta(s+v+w)": theta(s+v+w),
        "w(s,v,w)": source_w(s,v,w),
        "w(s,w,v)": source_w(s,w,v),
        "psi(theta(s+w),s+2v+w)": psi(theta(s+w), s+2*v+w),
        "psi(theta(v+w),2s+v+w)": psi(theta(v+w), 2*s+v+w),
    }
    winner = "psi(theta(v+w),2s+v+w)"
    assert terms[winner] == theta(v+w)
    assert terms[winner] == max(terms.values())
    gap = terms[winner] - max(val for key,val in terms.items() if key != winner)
    source_gap = gap if source_gap is None else min(source_gap,gap)
print("complete Lichtman source-formula winner gap >=", source_gap)
assert source_gap == Q(127,8000)

# Explicit source-coverage margins, after paying the fixed 20 eps shrink.
# Old level: Q2 = ell*p, third q goes to Q1 or Q3. To cover every 0<w<v,
# it suffices theta_*(s+v) > s+3v (worst q=v).
old_all_q_margin_principal = min(
    theta(s+v) - (s+3*v)
    for s,v in product((S0,S1),(V0,V1))
)
old_all_q_margin = old_all_q_margin_principal - SHRINK
print("old principal all-q margin =", old_all_q_margin_principal)
print("old shrunk level covers all q<v margin >=", old_all_q_margin)
assert old_all_q_margin_principal == Q(6357,40000)
assert old_all_q_margin > 0

# New level: Q2 = p*q, ell goes to Q1 or Q3. This is Lichtman case (iii):
# theta_*(v+w) >= 2s+v+w. Check fixed interior margin.
new_gate_margin_principal = min(
    theta(v+w) - (2*s+v+w)
    for s,v,w in product((S0,S1),(V0,V1),(W0,W1))
)
new_gate_margin = new_gate_margin_principal - SHRINK
print("new principal Q2=pq gate margin =", new_gate_margin_principal)
print("new shrunk Q2=pq gate margin >=", new_gate_margin)
assert new_gate_margin_principal == Q(887,5000)
assert new_gate_margin > 0

# No-medium reserve from 2/3 at the largest new level.
new_theta_max = max(theta(v+w) for v,w in product((V0,V1),(W0,W1)))
no_medium_gap = Q(2,3) - new_theta_max
print("2/3-new_theta_max =", no_medium_gap)
assert no_medium_gap == Q(259,3750)

# The frozen G960 retained two-prime core has v<=mu-s.  Our v-box starts
# strictly above that wall, so the physical gain regions are disjoint.
G960_V_DISJOINT = V0 + S0 - MU
print("G962 v-box gap above G960 retained core >=", G960_V_DISJOINT)
assert G960_V_DISJOINT == Q(1271,80000) > 0

# On our branch, moving from the old one-prime level theta_*(s) to the direct
# two-exposed level theta_*(s+v) is itself nonnegative.  Check the upper-sieve
# parameters lie in (3,4), where Phi is analytically decreasing (proved in RESULT).
sec0=[]; sec1=[]
for s,v in product((S0,S1),(V0,V1)):
    sec0.append((theta(s)-SHRINK-s-v)/v)
    sec1.append((theta(s+v)-SHRINK-s-v)/v)
SEC0_MIN,SEC0_MAX=min(sec0),max(sec0)
SEC1_MIN,SEC1_MAX=min(sec1),max(sec1)
print("second-layer old upper parameter range =", SEC0_MIN, SEC0_MAX)
print("second-layer new upper parameter range =", SEC1_MIN, SEC1_MAX)
assert Q(3) < SEC0_MIN < SEC0_MAX < SEC1_MIN < SEC1_MAX < Q(4)

# Lower-sieve parameters on the third layer after the literal source shrink.
u0_vals=[]
u1_vals=[]
level_gain=[]
for s,v,w in product((S0,S1),(V0,V1),(W0,W1)):
    T2=theta(s+v)-SHRINK
    T3=theta(v+w)-SHRINK
    u0=(T2-s-v-w)/w
    u1=(T3-s-v-w)/w
    u0_vals.append(u0);u1_vals.append(u1);level_gain.append(T3-T2)

U0_MIN,U0_MAX=min(u0_vals),max(u0_vals)
U1_MIN,U1_MAX=min(u1_vals),max(u1_vals)
GAIN_MIN=min(level_gain)
print("Theta3_*-Theta2_* >=", GAIN_MIN)
print("shrunk u0 range =", U0_MIN, U0_MAX)
print("shrunk u1 range =", U1_MIN, U1_MAX)
print("shrunk u1_min-u0_max =", U1_MIN-U0_MAX)
assert GAIN_MIN == Q(187,8000)
assert Q(2) < U0_MIN < U0_MAX < U1_MIN < U1_MAX < Q(4)

# h(u)=f(u)/(2e^gamma)=log(u-1)/u on 2<u<=4.
def h_iv(u):
    return iv.log(u-1)/u

# Monotonicity on [2,4] is proved analytically in RESULT; interval arithmetic only
# certifies the explicit numerical lower bound.
dh = h_iv(qiv(U1_MIN)) - h_iv(qiv(U0_MAX))
# The first-layer source level is also shrunk by 20 eps, so the outer L
# endpoint is theta_*(s)=(1+s)/2-20 eps and the corresponding weight is
# log((1+s-40 eps)/(1-s+40 eps)).
W_outer = iv.log((1+qiv(S0)-40*qiv(EPS))/(1-qiv(S0)+40*qiv(EPS)))
I_s = iv.log(qiv(S1)/qiv(S0))
I_v = iv.log(qiv(V1)/qiv(V0))
I_w = 1/qiv(W0) - 1/qiv(W1)
E3_lb = 4 * W_outer * dh * I_s * I_v * I_w

print("h(u1_min)-h(u0_max) =", dh)
print("source-shrunk outer weight at s0 =", W_outer)
print("source-shrunk E3 rigorous lower-bound interval =", E3_lb)
assert float(dh.a) > 0
assert float(E3_lb.a) > 3.09e-8

# Packet-freezing error exponents.  The second moving p cutoff costs a +1
# term of exponent s+2v; the new third moving q cutoff costs s+v+2w.
P_FREEZE_EXP = S1 + 2*V1
Q_FREEZE_EXP = S1 + V1 + 2*W1
print("second-cutoff freeze +1 exponent <=", P_FREEZE_EXP)
print("third-cutoff freeze +1 exponent <=", Q_FREEZE_EXP)
assert P_FREEZE_EXP == Q(3127,10000) < 1
assert Q_FREEZE_EXP == Q(1007,2500) < 1

# The shrunk outer endpoint is slightly below (1+s1)/2.  The simpler
# conservative condition 1/a >= (1+s1)/2, i.e. a<=160/89, still suffices.
A_FULL = Q(160,89)
print("conservative full-box a ceiling =", A_FULL, float(A_FULL))

assert float(E3_lb.a) > 3.09e-8
print("PASS: G962 source-shrunk third-layer core is legal and E3 > 3.09e-8")
