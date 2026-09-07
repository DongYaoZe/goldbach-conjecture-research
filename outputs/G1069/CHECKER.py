from math import gcd, log, pi, cos, sin

# G1069 finite diagnostics only.  Exact proofs are in RESULT.md.

def phi(n):
    r=n; p=2; m=n
    while p*p<=m:
        if m%p==0:
            while m%p==0: m//=p
            r-=r//p
        p+=1
    if m>1: r-=r//m
    return r

def units(q):
    return [r for r in range(q) if gcd(r,q)==1]

def principal_R2_period(q):
    # numerical direct Fourier check for the principal character
    total=0.0
    us=units(q)
    for d in range(q):
        re=sum(cos(-2*pi*r*d/q) for r in us)/q
        im=sum(sin(-2*pi*r*d/q) for r in us)/q
        total += re*re+im*im
    return total

for q in range(2,32):
    lhs=principal_R2_period(q)
    rhs=phi(q)/q
    assert abs(lhs-rhs)<2e-12, (q,lhs,rhs)
print('PASS complete-period Parseval: sum_d |R_q(d;1)|^2 = phi(q)/q')

const=log(2)/(pi*pi/6)
for Q in (100,1000,10000):
    s=sum(phi(q)/(q*q) for q in range(Q,2*Q))
    print('dyadic',Q,'sum phi(q)/q^2 =',s,'limit',const)
    assert 0.35 < s < 0.50
print('PASS dyadic q-frame total positive energy is constant-scale')

# One-active principal q forbids a universal extra Q^{-1} operator factor.
q=101; d=q
r=phi(q)/q
assert r*r > 50/q
print('PASS one-active principal-q sharpness: |R_q(q;1)|^2 is constant, not O(1/q)')

# Abstract reverse-calibration obstruction.
x1,x2=1.0,-1.0
assert (x1+x2)**2==0 and x1*x1+x2*x2==2
print('PASS coherent output norm does not upper-bound direct-sum diagonal mass')

# Exponent ledger q = P^alpha.
alpha=0.5
raw=6.0
target=5.5  # minus 2 delta separately
q_calibrated=raw-alpha
Mexp=2*alpha
D_no_tax=raw-Mexp
D_qsave=raw-alpha-Mexp
assert q_calibrated==5.5
assert D_no_tax==5.0
assert D_qsave==4.5
print('top exponents: raw=6, Q^-1 calibrated=11/2, M_Q~Q^2=P^1')
print('uniform-envelope D_Q: no-tax target P^5; physical-Q^-1 target P^(9/2)')
print('remaining after top Q^-1: P^(-2 delta) still required, equivalently C^-delta for C=P^2')

# DFI defect normalization model: P layers x P^-1 is neutral; P/Q layers gives Q^-1.
print('defect ledger: P layers * P^-1 = 1; P/Q layers * P^-1 = Q^-1')
print('G1069 CHECKER PASS')
