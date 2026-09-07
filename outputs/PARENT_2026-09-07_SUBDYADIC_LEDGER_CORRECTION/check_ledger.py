from fractions import Fraction

def f(b):
    return b/Fraction(2)+Fraction(9,40) if b <= Fraction(23,40) else b-Fraction(1,16)
def ec(b): return 2*b-Fraction(1,2)+f(b)
lo,mid,hi=Fraction(9,16),Fraction(23,40),Fraction(7,12)
assert ec(lo)==Fraction(181,160)
assert ec(mid)==Fraction(93,80)
assert ec(hi)==Fraction(19,16)
rlo=(ec(lo)-1)/(2*lo-1)
rhi=(ec(hi)-1)/(2*hi-1)
assert rlo==Fraction(21,20)
assert rhi==Fraction(9,8)
print('U58 corrected subdyadic ledger checks passed')
