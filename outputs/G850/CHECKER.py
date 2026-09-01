from fractions import Fraction as F

th = F(7, 32)

def f1(s): return (1+s)/2
def f2(s): return (F(32)-34*s)/39
def f3(s): return F(57,64)-F(3,2)*s
def vartheta(s): return min(f1(s), f2(s), f3(s))

def intersect(a1,b1,a2,b2):
    # a1+b1*s = a2+b2*s
    return (a2-a1)/(b1-b2)

# affine representations
branches=[(F(1,2),F(1,2)),(F(32,39),F(-34,39)),(F(57,64),F(-3,2))]
lo,hi=F(1,9),F(19,96)
pts={lo,hi}
for i in range(3):
    for j in range(i+1,3):
        s=intersect(*branches[i],*branches[j])
        if lo <= s <= hi:
            pts.add(s)

# min(vartheta-s-1/3) occurs at a breakpoint for piecewise affine vartheta
vals=[(vartheta(s)-s-F(1,3),s,vartheta(s)) for s in pts]
min_d3=min(vals)
assert min_d3[0] == F(1,16), min_d3

# global maximum of vartheta on the relevant s interval occurs at a breakpoint
max_theta=max((vartheta(s),s) for s in pts)
assert max_theta[0] == F(153,256), max_theta

raw_gap=F(2,3)-F(153,256)
assert raw_gap == F(53,768)

# Type-II reserve C*=20: compare explicit epsilon coefficients against source losses.
C=F(20)
l2_reserve=2*C-4
l3_reserve=2*C-2
l4_reserve=2*C*(1+th)-(4*th+2)
assert l2_reserve > 8
assert l3_reserve > 15
assert l4_reserve > 15

# One explicit feasible hierarchy witness (independent of endpoint compactness delta).
eps=F(1,10000)
eta=F(1,2000)
assert 4*eps <= eta
assert (1-10*eta)*(F(2,3)-3*eps) > F(153,256)
assert 18*eps < F(1,32)
assert F(1,16)-18*eps > F(1,32)

# Advertised a=221/125 lower rho margin above 21/50.
rho0=F(96,221)
margin=rho0-F(21,50)
assert margin == F(159,11050) and margin > 0

print('piecewise breakpoints:', ', '.join(str(x) for x in sorted(pts)))
print('min theta(s)-s-1/3 =', min_d3[0], 'at s =', min_d3[1])
print('max theta(s) =', max_theta[0], 'at s =', max_theta[1])
print('two-large raw gap =', raw_gap)
print('Type-II epsilon reserves L2/L3/L4 =', l2_reserve, l3_reserve, l4_reserve)
print('explicit hierarchy witness eps_L=', eps, 'eta_HB=', eta)
print('a=221/125 rho margin =', margin)
print('checks=PASS')
