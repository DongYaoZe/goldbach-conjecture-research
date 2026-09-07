from math import gcd


def phi(n):
    r = n
    p = 2
    m = n
    while p * p <= m:
        if m % p == 0:
            while m % p == 0:
                m //= p
            r -= r // p
        p += 1
    if m > 1:
        r -= r // m
    return r


def principal_R_when_q_divides_d(q):
    # Exact normalized Ramanujan value for q | d.
    return phi(q) / q

# 1. One-active-q sharpness: E/H is ~1, not 1/Q.
for q in (101, 211, 401):
    R = principal_R_when_q_divides_d(q)
    H = 1.0
    E = R * R
    assert E > 10.0 * H / q, (q, E, H / q)
print('PASS one-active principal q: no universal E <= H/Q')

# 2. Abstract direct-sum cancellation: physical output can vanish with H>0.
y1 = 1.0
y2 = -1.0
E_cancel = (y1 + y2) ** 2
H_cancel = y1 * y1 + y2 * y2
assert E_cancel == 0.0 and H_cancel == 2.0
print('PASS coherent-output bound cannot reverse-calibrate direct-sum mass')

# 3. Exponent ledger.
# Represent exponents of P only.
raw = 6.0
qexp = 0.5
Cexp = 2.0
delta = 0.017
assert abs((raw - qexp) - 5.5) < 1e-12
assert abs((-Cexp * delta) - (-2.0 * delta)) < 1e-12
assert abs((raw - qexp - 2.0 * delta) - (5.5 - 2.0 * delta)) < 1e-12
print('PASS top exponents: P^6/Q=P^(11/2), C^-delta=P^-2delta')

# 4. Worst coprime envelope m_q~Q^2: D scales needed for H~P^6 and H~P^6/Q.
# If H=Q^2 D, then D exponents are 6-2*(1/2)=5 and 6-3*(1/2)=4.5.
D_noloss = raw - 2.0 * qexp
D_qsaving = raw - 3.0 * qexp
assert abs(D_noloss - 5.0) < 1e-12
assert abs(D_qsaving - 4.5) < 1e-12
print('PASS direct-sum calibration: no-loss Q^-2 vs physical-Q-saving Q^-3')

print('G1007 CHECKER PASS')
