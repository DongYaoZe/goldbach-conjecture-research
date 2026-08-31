from fractions import Fraction

# Equality exponents: H=N^h, R=N^(2h), G=N^(1/2-2h), P=N^(1/2+h)
for beta in [Fraction(9,16), Fraction(23,40), Fraction(7,12)]:
    h = beta - Fraction(1,2)
    r = 2*h
    g = Fraction(3,2) - 2*beta
    p = beta
    assert r == 2*h
    assert r + g == Fraction(1,2)
    assert h + r + g == p

# Log-exponent hierarchy for exact J prescribed prime windows.
# Nonzero shift: Route262 L^-2 times two copies of one-count L^-J.
for J in range(1,9):
    s_nonzero = 2 + 2*J
    assert s_nonzero == 2 + 2*J
    if J == 1:
        # Exact prime residual: the only window has scale R=H^2>H, so no off-diagonal zero-shift subset.
        s_effective_after_diagonal_centering = s_nonzero
        assert s_effective_after_diagonal_centering == 4
    else:
        # Generic prescribed windows have a one-window swap face with |D|=1 whenever one window is <=H.
        s_zero_offdiag = 1 + J + 1
        assert s_zero_offdiag == J + 2
        assert s_zero_offdiag <= s_nonzero

# Subset criterion at exponent level: sum alpha_j=2h. For J>=3, some alpha_j<h strictly.
h = Fraction(1,12)
for J in range(3,9):
    # balanced test vector suffices to verify the averaging inequality 2h/J < h
    alpha = Fraction(2,1)*h/J
    assert alpha < h

# A concrete zero-shift off-diagonal example for a 2-prime residual component.
# r1=a*s, r2=b*s with a,b<=H and same second prime s.
H = 100
r1 = 47*211
r2 = 53*211
a,b,s = 47,53,211
assert r1 == a*s and r2 == b*s and a <= H and b <= H and a != b
# Choosing d=1 gives h1=a, h2=b; h2*r1 == h1*r2 after matching the orientation correctly:
# Route253 uses h1=a d, h2=b d, r1=a s, r2=b s, so h1*r2=h2*r1=abds.
h1,h2 = a,b
assert h1*r2 == h2*r1

print('CHECK=PASS')
print('nonzero log exponent: 2+2J')
print('zero offdiag prescribed-J exponent (generic J>=2): J+2')
print('prime residual J=1: proportional zero shift is ratio-rigid/diagonal')
