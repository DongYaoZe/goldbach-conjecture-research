from fractions import Fraction as F

def tl(b): return 7*b-F(7,2)
def tu(b): return 2-3*b
def b1(b): return 5*b-F(9,4)
def b2(b): return 12*b-6
def B(b): return max(F(1,4),b1(b),b2(b))
def f1(b): return F(5,2)*b-F(7,8)
def f2(b): return 6*b-F(11,4)
def FS(b): return max(f1(b),f2(b))

lo=F(10,19); c0=F(21,40); c1=F(17,32); c2=F(15,28); hi=F(13,24)
assert c0 < lo < c1 < c2 < hi
assert tl(lo)==F(7,38)
assert tu(lo)==F(8,19)
assert B(lo)==F(29,76)
assert tu(c1)==B(c1)==F(13,32)
assert b1(c2)==b2(c2)==F(3,7)
assert tl(c2)==F(1,4)
assert FS(c2) >= B(c2)
assert B(hi)==F(1,2)
assert tl(hi)==F(7,24) and tu(hi)==F(3,8)
# all-small guardrail crossover beta/3 = tau_L is beta=21/40.
assert tl(c0)==c0/3
for den in range(100,501):
    for num in range(int(lo*den)+1, int(hi*den)+1):
        b=F(num,den)
        if not lo < b < hi: continue
        if b<c2: assert B(b)==b1(b)
        if b>c2: assert B(b)==b2(b)
        assert FS(b)>=B(b)
        if b<c1: assert B(b)<tu(b)
        if b>c1: assert B(b)>tu(b)
        if b<c2: assert tl(b)<F(1,4)
        if b>c2: assert tl(b)>F(1,4)
        assert b/3 < tl(b)

# Nonprimitive phase descent formulas for root squarefree layer.
def dg(b,t):
    return min(F(1,2)-F(12,13)*b,(t-7*b+F(7,2))/7,(2-3*b-t)/4)
def db(b,t):
    return max(F(0),F(1,2)-2*t,(10*b-F(9,2)-2*t)/11,b-F(1,2)-t/12)
def dfs_start(t): return F(1,2)-t
b=lo; t=F(1,4)
assert dg(b,t)==F(5,532)
assert db(b,t)==F(5,209)
assert dg(b,t)<db(b,t)<dfs_start(t)

print('all_small_crossover beta/3=tau_L:',c0,float(c0),'and c0<10/19')
print('beta_lo',lo,float(lo))
print('cross_overlap',c1,float(c1))
print('cross_allsmall',c2,float(c2))
print('beta_hi',hi,float(hi))
for b in [lo,c1,c2,hi]:
    print('beta',b,'beta/3',b/3,'tau_L',tl(b),'tau_U',tu(b),'Baker',B(b),'FSblack',FS(b))
print('descent_example beta=10/19 tau=1/4: d_G',dg(lo,F(1,4)),'d_B',db(lo,F(1,4)),'d_FSupper',dfs_start(F(1,4)))
print('ALL ASSERTIONS PASSED')
