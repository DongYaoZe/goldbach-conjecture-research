import math

def I(a):
    return a*math.log(a)-a+1

assert abs(I(2)-(2*math.log(2)-1)) < 1e-14
for a in [1.01,1.1,1.25,1.5,2,3,5,10,20]:
    assert I(a) >= -1e-12
    fixed2 = a*math.log(2)-1
    assert I(a) + 1e-12 >= fixed2
for a1,a2 in [(1.01,1.1),(1.1,1.5),(1.5,2),(2,5),(5,10)]:
    assert I(a2) > I(a1)

def find_a(target):
    a=1.0001
    while I(a) <= target:
        a *= 1.01
    return a
for target in [1,5,10,20,50,100]:
    a=find_a(target)
    assert I(a)>target
assert abs((3*(4/7)-1) - 5/7) < 1e-14
print('PASS I(2)=2log2-1 =', I(2))
print('PASS optimized z=a exponent dominates fixed z=2 samples')
print('PASS arbitrary requested log budgets admit finite a')
print('PASS M2 lower HP exponent = 5/7')
print('G1045 diagnostics PASS')
