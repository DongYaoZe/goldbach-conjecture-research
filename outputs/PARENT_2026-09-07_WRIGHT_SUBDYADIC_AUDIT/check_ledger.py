from fractions import Fraction

def f(beta):
    return max(Fraction(7,8)*beta, beta-Fraction(1,16), Fraction(1,2)*beta+Fraction(9,40), Fraction(1,4)*beta+Fraction(7,20))
lo,mid,hi=Fraction(9,16),Fraction(23,40),Fraction(7,12)
assert f(lo)==Fraction(1,2)*lo+Fraction(9,40)
assert f(mid)==Fraction(1,2)*mid+Fraction(9,40)==mid-Fraction(1,16)
assert f(hi)==hi-Fraction(1,16)
assert Fraction(1,2)+f(lo)==Fraction(161,160)
assert Fraction(1,2)+f(hi)==Fraction(49,48)
print('U56 subdyadic ledger checks passed')
