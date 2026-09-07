from fractions import Fraction as Q
import importlib.util
spec=importlib.util.spec_from_file_location('core',r'outputs/G1023/certificate.py')
c=importlib.util.module_from_spec(spec); spec.loader.exec_module(c)
S2=Q(51236913581355511,5000000000000000000000)
S3=Q(12389436781911,400000000000000000000)
S=S2+S3
PTS=[Q(8755273376504723,5000000000000000), Q(17510546753009447,10000000000000000)]
vals=[]
print('G1023 independent 1024-panel tight root gate')
print('S2_SAFE=',S2); print('S3_SAFE=',S3); print('S_TOTAL_SAFE=',S)
for a in PTS:
    K,X=c.base_excess(a,panels=1024); F=X-c.qiv(S); vals.append(F)
    print('a=',a)
    print('f lower=',c.fmt(c.lo(F),75)); print('f upper=',c.fmt(c.hi(F),75)); print('support=',c.support(a))
assert float(c.lo(vals[0]))>0
assert float(c.hi(vals[1]))<0
for a in PTS:
    assert all(z>0 for z in c.support(a))
print('G1023_TIGHT_ROOT_BRACKET=PASS')
print('ROOT:',PTS[0],'< a_safe_core <',PTS[1])
print('BEST_EXPLICIT_SAFE_POINT=',PTS[1])
