from fractions import Fraction as F
from math import log

rho0=F(21,50)
a0=F(50,29)
am=F(17510558011,10_000_000_000)
ap=F(17510558012,10_000_000_000)
tau=lambda a:(a-1)/a

assert tau(a0)==rho0
assert am>a0 and ap>a0
assert tau(am)>rho0 and tau(ap)>rho0
assert F(1,1)/am < F(29,50)
assert F(1,1)/ap < F(29,50)

# Exact local algebra.  With L=1-rho and D=Delta(L),
# f_BV=8/(rho L^2), f_rep=4/(rho L^2)-D/(rho L).
# Thus f_BV-f_rep=4/(rho L^2)+D/(rho L).
def f_bv(rho,L): return F(8,1)/(rho*L*L)
def f_rep(rho,L,D): return F(4,1)/(rho*L*L)-D/(rho*L)
def diff_rhs(rho,L,D): return F(4,1)/(rho*L*L)+D/(rho*L)
for rho in [F(43,100),F(11,25),F(49,100)]:
    L=1-rho
    # Test several exact nonnegative D values below the positivity wall 4/L.
    for D in [F(0), F(1,10), F(1,1), F(2,1)]:
        if D < F(4,1)/L:
            assert f_bv(rho,L)-f_rep(rho,L,D)==diff_rhs(rho,L,D)
            assert f_rep(rho,L,D)>0
            assert f_bv(rho,L)>f_rep(rho,L,D)
assert f_rep(F(9,20),F(11,20),F(0))/f_bv(F(9,20),F(11,20))==F(1,2)

# Classical kernel antiderivative checked numerically to high relative precision
# at fixed points; the identity itself follows by elementary differentiation.
def anti(u): return log(u/(1-u))+1/(1-u)
def kernel(u): return 1/(u*(1-u)**2)
for u in [0.43,0.46,0.49]:
    h=1e-6
    d=(anti(u+h)-anti(u-h))/(2*h)
    assert abs(d-kernel(u)) < 2e-8*kernel(u)

print('rho0 =', rho0, float(rho0))
print('a0 =', a0, float(a0))
print('tau(a0)=rho0: PASS')
for name,a in [('a_minus',am),('a_plus',ap)]:
    print(name, float(a))
    print('  tau-rho0 =', tau(a)-rho0, float(tau(a)-rho0))
    print('  29/50-1/a =', F(29,50)-1/a, float(F(29,50)-1/a))
print('local dominance identity: PASS exact rational samples + algebra in source')
print('zero-correction repaired/classical ratio = 1/2: PASS')
print('classical antiderivative derivative diagnostic: PASS')
print('ALL_G903_DIAGNOSTICS_PASSED')
