from fractions import Fraction
from math import gcd, sqrt

# G614 exact/diagnostic checker. Finite checks verify algebra/exponent ledgers only.

# 1. CRT phase identity: e_{rs}(A/x)=e_r(A*s^{-1}/x)e_s(A*r^{-1}/x).
crt_cases = 0
for r in range(2, 45):
    for s in range(2, 45):
        if gcd(r, s) != 1:
            continue
        d = r*s
        sr = pow(s, -1, r)
        rs = pow(r, -1, s)
        for x in range(1, min(d, 80)):
            if gcd(x, d) != 1:
                continue
            xd = pow(x, -1, d)
            xr = pow(x, -1, r)
            xs = pow(x, -1, s)
            for A in range(1, min(d, 30)):
                # Compare exponents modulo 1 after multiplying by d.
                lhs = (A*xd) % d
                rhs = (A*sr*xr*s + A*rs*xs*r) % d
                assert lhs == rhs, (r,s,x,A,lhs,rhs)
                crt_cases += 1

# 2. M2 scale identities in Q-exponents.
# P = Q^beta, H = Q^(2 beta - 1). Required direct relative saving = H.
for beta in [Fraction(4,7), Fraction(23,40), Fraction(7,12)]:
    required = 2*beta - 1
    assert required > 0
    # Bourgain--Garaev arbitrary-modulus double-prime theorem, optimized at k1=k2=1,
    # saves Q^{-(beta-1/2)} = H^{-1/2}.
    bg_save = beta - Fraction(1,2)
    assert bg_save == required/2

# 3. Exhaustive BG moment-role check k1,k2 <= 12 on a rational grid.
def bg_bracket_exp(beta, k):
    # max exponent of N^{k-1}/Q^{1/2} and Q^{1/2}/N^k, N=Q^beta.
    return max(beta*(k-1)-Fraction(1,2), Fraction(1,2)-beta*k)

def bg_relative_exp(beta, k1, k2):
    return (bg_bracket_exp(beta,k1)+bg_bracket_exp(beta,k2))/Fraction(2*k1*k2,1)

for den in range(20,121):
    for num in range(1,den):
        beta=Fraction(num,den)
        if not (Fraction(4,7) < beta < Fraction(7,12)):
            continue
        vals={(k1,k2): bg_relative_exp(beta,k1,k2) for k1 in range(1,13) for k2 in range(1,13)}
        best=min(vals.values())
        assert best == Fraction(1,2)-beta
        assert vals[(1,1)] == best

# 4. Single-prime theorem saving needed after restoring d,h and the second prime.
# If |sum_p| <= P^(1-delta), then Q-exponent saving is beta*delta.
# Need beta*delta > 2 beta - 1, i.e. delta > 2 - 1/beta.
assert 2 - 1/Fraction(4,7) == Fraction(1,4)
assert 2 - 1/Fraction(7,12) == Fraction(2,7)

# 5. Korolev--Changa 2020 first branch.
# alpha0=(29-5 sqrt(33))/8. For P=Q^beta, relative q-saving is
# alpha0*(beta-1/2) (up to arbitrary q^delta), hence H^{-alpha0/2}.
alpha0=(29-5*sqrt(33))/8
assert 0.03464 < alpha0 < 0.03466
ratio=alpha0/2
assert 0.01732 < ratio < 0.01734

# 6. Baker 2012 Theorem 1 on squarefree q: max allowed theorem delta=1/24 in M2.
# relative q-saving exponent = beta*(1/24)^4/2000, tiny versus 2 beta-1.
for beta in [Fraction(4,7), Fraction(7,12)]:
    baker=float(beta)/(2000*24**4)
    req=float(2*beta-1)
    assert baker < 1e-8
    assert baker < req/1e6

# 7. Prime-factor conditional target. If d=rs, s=Q^sigma, r=Q^(1-sigma),
# and a CRT-stable theorem on r saves r^{-Delta}, then Q-saving is
# (1-sigma)Delta; it must beat 2 beta-1.
for beta in [Fraction(4,7), Fraction(7,12)]:
    for sigma in [Fraction(0,1), Fraction(1,20), Fraction(1,10), Fraction(1,5)]:
        if sigma >= 1-beta:
            continue
        required=float(2*beta-1)
        threshold=required/float(1-sigma)
        assert threshold > 0

print(f"CRT phase identity cases: {crt_cases}")
print("M2 scale: P=Q^beta, H=Q^(2beta-1), required direct relative saving = H")
print("Bourgain-Garaev arbitrary-modulus double-prime optimum: k1=k2=1, saving H^(1/2), residual H^(1/2)")
print("Single-prime required relative P-exponent delta: 1/4 at beta=4/7, 2/7 at beta=7/12")
print(f"Korolev-Changa 2020 alpha0=(29-5sqrt(33))/8={alpha0:.12f}; saving H^(alpha0/2), alpha0/2={ratio:.12f}")
print("Baker 2012 squarefree Theorem 1 saving is <1e-8 in Q-exponent throughout M2")
print("Conditional large-prime-factor theorem must satisfy (1-sigma)Delta > 2beta-1 and be stable under the complementary CRT reciprocal weight")
print("G614 CHECK PASS")
