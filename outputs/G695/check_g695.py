from fractions import Fraction as F

b0=F(4,7); b1=F(7,12); alpha=F(3,5)
assert alpha>b1
assert alpha-b1==F(1,60)
# M2 exponents in Q-units
# H=Q^(2b-1), P=Q^b, U=P^2=Q^(2b)=QH
assert 2*b0-1==F(1,7)
assert 2*b1-1==F(1,6)
# Iwaniec semiprime sequence length U must be below R^2 for R=Q^alpha.
assert 2*alpha-2*b1==F(1,30)
# Concrete two-prescribed-factor cell: p=Q^(3/5), q=Q^(1/10), w=Q^(3/10).
gamma=F(1,10); omega=F(3,10)
assert alpha+gamma+omega==1
# Power ledger after Cauchy: Q^-1/2 * sqrt((Q^2 H)(Q^2 U)) = Q^2 H.
# In exponent form, U exponent is 2b and H exponent 2b-1.
for b in (b0,b1,F(23,40)):
    H=2*b-1; U=2*b
    lhs=-F(1,2)+(2+H+2+U)/2
    rhs=2+H
    assert lhs==rhs
# Log ledger for J prescribed conductor prime factors:
# H moment L^-J; semiprime moment L^-(J+2)
# => cubic clean L^-(J+1), Route125 physical +L => L^-J.
for J in range(1,10):
    clean=(J+(J+2))/2
    assert clean==J+1
    physical=clean-1
    assert physical==J
print('G695 EXACT LEDGER CHECKS PASS')
print('beta strip:', b0, b1)
print('designated conductor-prime exponent alpha =', alpha)
print('worst alpha-beta margin =', alpha-b1)
print('worst R^2/U exponent margin =', 2*alpha-2*b1)
print('concrete J=2 cell exponents:', alpha, gamma, omega)
print('J=1 physical log exponent: 1 (boundary)')
print('J=2 physical log exponent: 2 (one spare log)')
