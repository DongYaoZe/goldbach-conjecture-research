from __future__ import annotations
from fractions import Fraction as Q
import importlib.util
spec=importlib.util.spec_from_file_location('g959',r'outputs/G959/interval_certificate.py')
m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
S2=Q('0.0000102473425406276')
S3=Q('0.00018')
S=S2+S3
PTS=[Q(175103496,100000000),Q(175103497,100000000),Q(350207,200000)]
print('S2',S2,float(S2));print('S3',S3,float(S3));print('TOTAL',S,float(S))
vals=[]
for a in PTS:
    K,exc,E=m.old_route417(a,panels=128)
    f=exc-m.qiv(S); vals.append(f)
    print('a',a,float(a),'f_lower',m.fmt(m.lower(f),45),'f_upper',m.fmt(m.upper(f),45),'support',m.support_checks(a))
    chk=m.support_checks(a); assert chk['U_below_29_50']>0 and chk['b_above_sstar']>0
assert m.strictly_positive(vals[0])
assert m.strictly_negative(vals[1])
assert m.strictly_negative(vals[2])
print('G1026_ROOT_BRACKET=PASS')
print('ROOT: 1.75103496 < a_safe < 1.75103497')
print('EXPLICIT_PROMOTION_POINT=1.75103497')
