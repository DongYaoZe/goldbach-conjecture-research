from fractions import Fraction as F

beta=F(10,19); tau=F(1,4)
# Direct-FS source length endpoint
lam_R=F(1,2)-(beta-tau)
lam_P=F(1,2)-tau
# Trivial descended q'-family threshold: Q'PR=N^(1/2-lambda+beta)<N.
lam_triv=beta-F(1,2)
# Descended Baker power thresholds
# E1=beta+11/10*(1/2-lam)-tau/5 < 1
lam_B1=(beta+F(11,20)-tau/F(5)-1)*F(10,11)
# E2=beta+(1/2-lam)-tau/12 <1
lam_B2=beta+F(1,2)-tau/F(12)-1
# Route143 theorem-3.3 source crossover P=Q' and P=Q'^(3/2)
lam_Q=F(1,2)-tau
lam_3_2=F(1,2)-F(2,3)*tau
# Too-giant exponent after residual restoration
E_bad=beta+F(2,3)*tau

print('beta=',beta,'tau=',tau)
print('direct source length lambda <=',min(lam_R,lam_P),'R endpoint',lam_R,'P endpoint',lam_P)
print('trivial descended family saves for lambda >',lam_triv)
print('Baker thresholds:',lam_B1,lam_B2,'binding',max(lam_B1,lam_B2),'source upper',lam_Q)
print('Route143 P>=Q starts lambda=',lam_Q,'P<=Q^(3/2) until lambda=',lam_3_2)
print('too-giant exponent=',E_bad)
assert lam_R==F(17,76)
assert lam_triv==F(1,38)
assert lam_P==F(1,4)
assert lam_B1==F(5,209)
assert lam_B2==F(5,912)
assert lam_Q==F(1,4)
assert lam_3_2==F(1,3)
assert E_bad==F(79,114) < 1
# At lambda=0, all four direct-FS exponents have power margin.
s=F(1,2)
E31=F(5,4)*s+F(3,4)*beta-F(1,4)*tau
E32=s+F(3,4)*beta+F(1,4)*tau
E21=F(5,4)*s+F(1,2)*beta+F(1,4)*tau
E22=s+beta-F(1,4)*tau
print('direct exponents lambda=0:',E31,E32,E21,E22,'max=',max(E31,E32,E21,E22))
assert max(E31,E32,E21,E22)<1
# Power inequalities improve monotonically as lambda increases; lengths are the direct limiter.
# Coverage union: direct [0,17/76], Baker (5/209,1/4], Route143 [1/4,1/3], too-giant (1/3,1/2].
assert F(5,209) < F(17,76)
assert lam_triv < lam_R

# Finite sanity check of phase descent e_q(K*xbar)=e_q'(K/D*xbar).
from math import gcd
for q in range(2,120):
    for K in range(1,160):
        D=gcd(K,q); qp=q//D; Kp=K//D
        if qp==1: continue
        for x in range(1,q):
            if gcd(x,q)!=1: continue
            invq=pow(x,-1,q); invp=pow(x,-1,qp)
            # Equality modulo 1 after cross multiplication.
            assert (K*invq*qp - Kp*invp*q) % (q*qp) == 0
print('ALL EXACT DESCENT ASSERTIONS PASS')
