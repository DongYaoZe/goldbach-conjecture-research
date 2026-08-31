from fractions import Fraction

# G588 finite/exact bookkeeping checker.  This checks arithmetic ledgers only,
# not any infinite analytic theorem.

# Transition identities on representative rational beta values.
for beta in [Fraction(91,160), Fraction(23,40), Fraction(139,240)]:
    assert Fraction(9,16) < beta < Fraction(7,12)
    lam = 2*beta - 1
    nu = Fraction(3,2) - 2*beta
    assert lam + nu == Fraction(1,2)
    # Lower transition rho=lambda+delta: binding Irving exponent = 1-delta/4.
    for delta in [Fraction(0), Fraction(1,1000), Fraction(1,200)]:
        rho = lam + delta
        E2 = beta/Fraction(2) + Fraction(3,4) - rho/Fraction(4)
        assert E2 == 1 - delta/Fraction(4)

# Explicit blind normalization ledger chosen in PROVISIONAL.md.
FS_IRVING_UNRESTRICTED = Fraction(3,2)   # completion half-log + residual tau first moment
FS_IRVING_JPRIME = Fraction(1,2)         # tau(r)=2^J fixed
VAUGHAN_L2 = Fraction(5,2)               # |B(n)|<=tau(n)log n; tau^2 second moment
DYAD = 8
FREQ = 8
ABEL = 32
GCD = 0
LIFT_MINUS_GIANT_PRIME = 0               # +1 and -1 cancel

C0 = FS_IRVING_UNRESTRICTED + VAUGHAN_L2 + DYAD + FREQ + ABEL + GCD + LIFT_MINUS_GIANT_PRIME
assert C0 == 52

def prescribed_exp(J):
    return FS_IRVING_JPRIME + VAUGHAN_L2 + DYAD + FREQ + ABEL + GCD + LIFT_MINUS_GIANT_PRIME - J

assert prescribed_exp(52) == -1   # only O(N/log N)
assert prescribed_exp(53) == -2   # O(N/log^2 N), hence little-oh relative to N/log N
assert all(prescribed_exp(J) < -1 for J in range(53,80))

# A fixed J=53 central residual prime-factor cut remains a legitimate fixed-positive-power
# construction throughout any compact strict beta interval: lambda/J>0.
for beta in [Fraction(91,160), Fraction(23,40), Fraction(139,240)]:
    lam = 2*beta-1
    assert lam/Fraction(53) > 0

# The chosen fixed additive-share cut [1/3,2/3] is a strict subset of the maintained
# polylog-macroscopic share condition.  Numerical examples emulate L^{-C} shares.
for L in [100, 1000, 10000]:
    x = Fraction(1, L)
    assert 0 < x < Fraction(1,3)
    assert 1-x > Fraction(2,3)

# Post-freeze hostile comparison arithmetic for G583's sharper concrete implementation.
# Exact ledger: FS half-log + residual tau moment + Vaughan L2 + 4 dyads + lift - giant density.
G583_C0 = Fraction(1,2) + 1 + Fraction(5,2) + 4 + 1 - 1
assert G583_C0 == 8

def g583_j_exp(J):
    return Fraction(1,2) + Fraction(5,2) + 4 + 1 - 1 - J

assert g583_j_exp(8) == -1
assert g583_j_exp(9) == -2
# Weighted Poisson tail: derivative decay 12, Abel derivative growth 3, discrete summation costs 1.
assert 12 - 3 - 1 == 8
assert 4 * (12 - 3 - 1) == 32

# G583's AB,MF >= N/L^8 convention does not cover a maintained convention with a larger
# endpoint exponent, e.g. share L^-12 (for large L this is < L^-8).
for L0 in [128, 256, 1024]:
    assert Fraction(1, L0**12) < Fraction(1, L0**8)

# Finite telescoping sanity check for the dyadic partition formula using a polynomial smoothstep.
# Floating arithmetic is diagnostic only; the algebraic telescoping identity is exact.
def smoothF(t):
    if t <= 0: return 0.0
    if t >= 1: return 1.0
    # integral of u^12(1-u)^12, evaluated numerically by a fine midpoint rule.
    n=20000
    s=0.0
    dt=t/n
    for i in range(n):
        u=(i+0.5)*dt
        s += (u**12)*((1-u)**12)
    num=s*dt
    # beta(13,13)=12!12!/25!
    import math
    den=math.factorial(12)*math.factorial(12)/math.factorial(25)
    return num/den

def chi(x): return 1.0-smoothF(x-1.0)
def ww(x): return chi(x)-chi(2*x)
for x in [0.73, 1.0, 3.7, 19.0, 101.0]:
    ss=sum(ww(x/(2.0**j)) for j in range(-20,21))
    assert abs(ss-1.0) < 2e-4

print('TRANSITION_RATIONAL_IDENTITIES=PASS')
print('BLIND_EXPLICIT_C0=', C0)
print('BLIND_PRESCRIBED_EXP_J53=', prescribed_exp(53))
print('G583_C0_CHECK=', G583_C0)
print('G583_J8_EXP=', g583_j_exp(8))
print('G583_J9_EXP=', g583_j_exp(9))
print('G583_FREQ_TAIL_EXP=-32')
print('CENTRAL_SHARE_SCOPE_DIAGNOSTIC=PASS')
print('ALL_ASSERTIONS_PASSED')
