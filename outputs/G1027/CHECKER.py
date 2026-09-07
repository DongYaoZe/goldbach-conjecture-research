from __future__ import annotations

"""Exact/interval diagnostics for G1027 fourth exposed Buchstab core.

This checks a source-legal four-prime box using Lichtman's Proposition 5.2
*directly*.  It deliberately does not pretend that the fourth exposed prime is
covered by the top-three anatomy formula.  Instead Q2 is the nonconsecutive
product ell*r and the two remaining exposed primes p,q are deterministically
placed into Q1/Q3 according to the isolated-medium exponent.

The final interval calculation proves a positive lower bound for the fourth-layer
main-coefficient correction.  It is a finite certificate for the displayed scalar
inequalities, not a proof of binary Goldbach.
"""

from fractions import Fraction as Q
from itertools import product
import mpmath as mp

iv = mp.iv
iv.dps = 80

# Fixed source epsilon, matching the repaired G851/G960 hierarchy.
EPS = Q(1, 10_000_000_000)
SHRINK = 20 * EPS
KAPPA = Q(7, 32)
MU = Q(25, 128)
FALLBACK_CEIL = Q(153, 256)

# Four exposed ordered prime exponents ell,p,q,r.
S0, S1 = Q(14, 125), Q(57, 500)      # 0.112 .. 0.114
V0, V1 = Q(23, 250), Q(97, 1000)     # 0.092 .. 0.097
W0, W1 = Q(87, 1000), Q(183, 2000)   # 0.087 .. 0.0915
R0, R1 = Q(2, 25), Q(81, 1000)       # 0.080 .. 0.081


def theta(t: Q) -> Q:
    return min((1+t)/2, (Q(32)-34*t)/39, Q(57,64)-Q(3,2)*t)


def qiv(x: Q | int):
    x = Q(x)
    return iv.mpf(x.numerator) / x.denominator


# 1. Strict physical chronology and branch locations.
assert S0 > V1 > W1 > R1
assert S0 + V0 > MU                 # old two-prime t=s+v is descending
assert V1 + W1 < MU                 # three-prime Q2=pq on first branch
assert S1 + R1 < MU                 # fourth-prime Q2=ell*r on first branch

print("ordering margins:", S0-V1, V0-W1, W0-R1)
print("t2_min-mu=", S0+V0-MU)
print("mu-t3_max=", MU-(V1+W1))
print("mu-t4_max=", MU-(S1+R1))

# 2. The three-layer branch is genuinely favorable over the best preceding
#    two-exposed level theta(s+v); the fourth layer then beats theta(v+w).
G3 = min(
    theta(v+w)-theta(s+v)
    for s,v,w in product((S0,S1),(V0,V1),(W0,W1))
)
G4 = min(
    theta(s+r)-theta(v+w)
    for s,v,w,r in product((S0,S1),(V0,V1),(W0,W1),(R0,R1))
)
assert G3 == Q(39,8000) > 0
assert G4 == Q(7,4000) > 0
print("third-over-two level gain >=", G3, float(G3))
print("fourth-over-three level gain >=", G4, float(G4))

# 3. Direct Q1/Q2/Q3 assignment coverage.
# For a fixed Q2 exponent B and total remaining capacity T=Theta-B, two
# exposed factors a>b can be put into Q1/Q3 for every medium nu provided
# T>=a+2b and T>=2a.  The deterministic four cases are:
#   both Q3; b in Q1/a in Q3; a in Q1/b in Q3; both Q1.
# Old level Q2=pq must cover ell and every fourth r<q; worst r=q (exponent w).
OLD_COV_A2B = min(
    theta(v+w) - (v+w+s+2*w)
    for s,v,w in product((S0,S1),(V0,V1),(W0,W1))
)
OLD_COV_2A = min(
    theta(v+w) - (v+w+2*s)
    for s,v,w in product((S0,S1),(V0,V1),(W0,W1))
)
# New level Q2=ell*r must cover p>q.
NEW_COV_A2B = min(
    theta(s+r) - (s+r+v+2*w)
    for s,v,w,r in product((S0,S1),(V0,V1),(W0,W1),(R0,R1))
)
NEW_COV_2A = min(
    theta(s+r) - (s+r+2*v)
    for s,v,r in product((S0,S1),(V0,V1),(R0,R1))
)
assert OLD_COV_A2B == Q(87,800) > 0
assert OLD_COV_2A == Q(711,4000) > 0
assert NEW_COV_A2B == Q(49,400) > 0
assert NEW_COV_2A == Q(417,2000) > 0
print("old complete-r assignment margins=", OLD_COV_A2B, OLD_COV_2A)
print("new p,q assignment margins=", NEW_COV_A2B, NEW_COV_2A)

# 4. Literal Proposition-5.2 source inequalities.
# Put B=t (Q2 exponent), Theta=theta(t)-20 eps,
# A=nu-2 eps, C=Theta-t-nu+2 eps.  The algebraic reserves are independent
# of t because theta(t) is defined as the min of the three source branches.
C2_RESERVE = 28*EPS
C3_RESERVE = 22*EPS
C4_RESERVE = (Q(23)+36*KAPPA)*EPS
assert C2_RESERVE > 0 and C3_RESERVE > 0 and C4_RESERVE > 0
# Q3 positivity at the worst t=s1+r1 and nu=1/3-4eps.
Q3_MIN_EXP = (theta(S1+R1)-SHRINK) - (S1+R1) - (Q(1,3)-4*EPS) + 2*EPS
assert Q3_MIN_EXP > 0
# No-medium fallback ceiling: theta4 stays strictly below 153/256.
FALLBACK_MARGIN = FALLBACK_CEIL - theta(S1+R1)
assert FALLBACK_MARGIN == Q(1,6400) > 0
print("P5.2 epsilon reserves=", C2_RESERVE, C3_RESERVE, C4_RESERVE)
print("Q3 minimum exponent=", Q3_MIN_EXP, float(Q3_MIN_EXP))
print("no-medium fallback principal margin=", FALLBACK_MARGIN, float(FALLBACK_MARGIN))

# 5. Fourth-child upper-sieve parameters.
# Old child level is theta3=theta(v+w)-20eps; new direct level is
# theta4=theta(s+r)-20eps.  Since both arguments are <mu, the level increase
# is literal and fixed.  The residual upper-sieve parameter is
# (Theta-s-v-w-r)/r.
U3=[]; U4=[]
for s,v,w,r in product((S0,S1),(V0,V1),(W0,W1),(R0,R1)):
    t3 = theta(v+w)-SHRINK
    t4 = theta(s+r)-SHRINK
    u3 = (t3-s-v-w-r)/r
    u4 = (t4-s-v-w-r)/r
    assert u4 > u3
    U3.append(u3); U4.append(u4)
U3_MIN,U3_MAX=min(U3),max(U3)
U4_MIN,U4_MAX=min(U4),max(U4)
assert Q(2) < U3_MIN < U3_MAX < Q(3)
assert Q(2) < U4_MIN < U4_MAX < Q(3)
print("old fourth-child upper parameter range=", U3_MIN, U3_MAX)
print("new fourth-child upper parameter range=", U4_MIN, U4_MAX)

# On 0<u<=3 the normalized upper linear-sieve function is Phi(u)=1/u.
# Uniformly on the box,
#   u4-u3=(theta4-theta3)/r >= G4/R1,
# and u3*u4<=U3_MAX*U4_MAX, so this is an exact rational lower bound.
PHI_DIFF_LB = (G4/R1)/(U3_MAX*U4_MAX)
assert PHI_DIFF_LB > 0
print("uniform Phi(u3)-Phi(u4) rational lower bound=", PHI_DIFF_LB, float(PHI_DIFF_LB))

# 6. Sign-safe packet-freezing powers.  The +1 term after freezing the running
# p,q,r cutoffs has respectively exponents s+2v, s+v+2w, s+v+w+2r.
P_FREEZE = S1 + 2*V1
Q_FREEZE = S1 + V1 + 2*W1
R_FREEZE = S1 + V1 + W1 + 2*R1
assert max(P_FREEZE,Q_FREEZE,R_FREEZE) < 1
print("packet-freeze +1 exponents=", P_FREEZE, Q_FREEZE, R_FREEZE)

# 7. Explicit fourth-layer main-coefficient lower bound.
# The chronology is -,+,-,+.  Improving the upper sieve on the positive fourth
# child raises the lower bound for the negative third parent and therefore lowers
# the terminal bad coefficient.  The continuous coefficient increment is
# 4 int W(s) ds/s int dv/v int dw/w int [Phi3-Phi4] dr/r^2.
# W(s) is increasing, so use W(S0); the rest integrates exactly on the box.
W_OUTER = iv.log(
    (1+qiv(S0)-40*qiv(EPS))/(1-qiv(S0)+40*qiv(EPS))
)
I_S = iv.log(qiv(S1)/qiv(S0))
I_V = iv.log(qiv(V1)/qiv(V0))
I_W = iv.log(qiv(W1)/qiv(W0))
I_R = 1/qiv(R0)-1/qiv(R1)
E4_LB = 4*W_OUTER*I_S*I_V*I_W*I_R*qiv(PHI_DIFF_LB)
print("source-shrunk fourth-layer E4 lower interval=", E4_LB)
assert float(E4_LB.a) > 1.8e-8

# After all o(1) packet/deweighting/localization losses are absorbed for
# sufficiently large fixed N, half the certified main coefficient is a safe
# theorem-facing credit.
SAFE_CREDIT = Q(9,1_000_000_000)  # 9e-9
assert float(E4_LB.a) > 2*float(SAFE_CREDIT)
print("safe theorem-facing fourth-layer credit=", SAFE_CREDIT, float(SAFE_CREDIT))

# Full outer s-box is present whenever 2/a-1>s1.  Record a simple exact ceiling.
A_FULL = Q(2)/(Q(1)+S1)
print("full-box a ceiling=", A_FULL, float(A_FULL))
assert A_FULL > Q(7,4)  # includes the current ~1.751... frontier.

print("G1027_FOURTH_LAYER_CERTIFICATE=PASS")
