from math import gcd
from fractions import Fraction


def is_prime(n):
    if n < 2:
        return False
    d = 2
    while d*d <= n:
        if n % d == 0:
            return False
        d += 1
    return True

# Exact exponent ledger on representative rational beta values.
for beta in [Fraction(9,16), Fraction(23,40), Fraction(7,12)]:
    h = beta - Fraction(1,2)
    r = 2*beta - 1
    g = Fraction(3,2) - 2*beta
    assert r == 2*h
    assert r + g == Fraction(1,2)
    assert h + r + g == beta
    assert g - h > 0
    assert g - (h+r) > 0
    assert r-h == h > 0

# Exhaustive toy zero-shift classification under prime residual and p > h*r.
zero_checks = 0
for H in range(2,8):
    residuals = [r for r in range(H*H, 2*H*H+5) if is_prime(r)]
    giants = [p for p in range(3*H*H*H+1, 3*H*H*H+80) if is_prime(p)]
    for r1 in residuals:
        for r2 in residuals:
            for p1 in giants[:4]:
                for p2 in giants[:4]:
                    for h1 in range(1,H+1):
                        for h2 in range(1,H+1):
                            if h2*r1*p1 == h1*r2*p2:
                                assert r1 == r2 and p1 == p2 and h1 == h2
                            zero_checks += 1

# Nonzero-shift prime residual: if |k| < min(r1,r2), then r1=r2 is impossible;
# for distinct prime residuals > H, gcd(h2*r1,h1*r2)=gcd(h1,h2).
nonzero_checks = 0
for H in range(2,10):
    residuals = [r for r in range(H*H, 2*H*H+20) if is_prime(r)]
    for r1 in residuals:
        for r2 in residuals:
            if r1 == r2:
                continue
            for h1 in range(1,H+1):
                for h2 in range(1,H+1):
                    assert gcd(h2*r1, h1*r2) == gcd(h1,h2)
                    nonzero_checks += 1

# Log-ledger algebra: raw L^-4 energy with restoration L^B gives
# linear L^(-2+B/2); strict o(N/L) requires B<2.
for num in range(-4, 9):
    B = Fraction(num,4)
    linear_exp = -2 + B/2
    assert (linear_exp < -1) == (B < 2)

print('ALL G604 EXACT CHECKS PASSED')
print('zero_shift_tuples_checked', zero_checks)
print('nonzero_gcd_checks', nonzero_checks)
print('raw_energy_log_exponent = -4; physical linear exponent = -2 + B_rest/2')
print('physical little-o threshold: B_rest < 2')
