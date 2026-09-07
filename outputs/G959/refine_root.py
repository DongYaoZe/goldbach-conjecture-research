from fractions import Fraction
import importlib.util
spec=importlib.util.spec_from_file_location('g959cert', r'outputs/G959/interval_certificate.py')
m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
S=Fraction(97914805870159,10**19)
pts=[Fraction(17510547286309,10**13), Fraction(17510547286310,10**13)]
print('S_TIGHT_SAFE',S,float(S))
vals=[]
for a in pts:
    K,X,E=m.old_route417(a,panels=384)
    f=X-m.qiv(S); vals.append(f)
    print('a',a,float(a))
    print('f lower',m.fmt(m.lower(f),55))
    print('f upper',m.fmt(m.upper(f),55))
    print('support',m.support_checks(a))
print('improvement',m.A_TARGET-pts[1],float(m.A_TARGET-pts[1]))
assert m.strictly_positive(vals[0])
assert m.strictly_negative(vals[1])
for a in pts:
    chk=m.support_checks(a); assert chk['U_below_29_50']>0 and chk['b_above_sstar']>0
print('G959_TIGHT_ROOT_BRACKET=PASS')
