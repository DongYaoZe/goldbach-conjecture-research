from fractions import Fraction

lo=Fraction(4,7)
hi=Fraction(7,12)
eps=Fraction(1,4)

def length_margin(beta):
    # X=Q/s, u=s Q^(2 beta); X/u^(1/2+eps)
    return Fraction(1,1) - 2*beta*(Fraction(1,2)+eps)

def h_exp(beta):
    return 2*beta-1

assert length_margin(lo)==Fraction(1,7)
assert length_margin(hi)==Fraction(1,8)
assert min(length_margin(lo), length_margin(hi))==Fraction(1,8)
assert h_exp(lo)==Fraction(1,7)
assert h_exp(hi)==Fraction(1,6)
# u/X has Q exponent 2 beta - 1, hence X<u by a fixed power.
assert 2*lo-1==Fraction(1,7)
# Archimedean reciprocity phase scale: N H/(Q * Q H)=N/Q^2=1 when Q=N^(1/2).
print('Korolev eps=1/4 length margin Q^', length_margin(hi), 'at hostile beta=7/12')
print('M2 H exponent range Q^[', h_exp(lo), ',', h_exp(hi), ']')
print('Direct scalar restoration ratio to critical Q^2 after physical L is H*loglog(Q)/L^2, hence polynomially divergent.')
print('G988 CHECK PASS')
