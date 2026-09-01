from fractions import Fraction
import mpmath as mp

iv = mp.iv
iv.dps = 80
TARGET = iv.mpf(1233) / 625

def qiv(q):
    q = Fraction(q)
    return iv.mpf(q.numerator) / q.denominator

def diff(q):
    a = qiv(q)
    return 8*(2-a-iv.log(a-1))-TARGET

def show(name,q):
    d=diff(q)
    print(name, float(q), d)
    return d

lo=Fraction(37611548471,20_000_000_000) # 1.88057742355
hi=Fraction(47014435589,25_000_000_000) # 1.88057742356
literal6=Fraction(1880577,1_000_000)
safe6=Fraction(940289,500_000) # 1.880578

Dlo=show('lower',lo)
Dhi=show('upper',hi)
D6=show('literal_1.880577',literal6)
Dsafe=show('safe_1.880578',safe6)

assert float(Dlo.a)>0
assert float(Dhi.b)<0
assert float(D6.a)>0
assert float(Dsafe.b)<0
print('MONOTONICITY: K_BV_prime(a)=-8*(1+1/(a-1))<0 for 1<a<2')
print('ROOT_BRACKET_PASS: 1.88057742355 < a_BV < 1.88057742356')
print('ROUNDING_WARNING_PASS: a=1.880577 lies BELOW root; a=1.880578 lies ABOVE root')
