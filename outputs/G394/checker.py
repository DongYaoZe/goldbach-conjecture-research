from fractions import Fraction as F

# benchmark beta=10/19, tau=1/4
beta=F(10,19); tau=F(1,4); h=beta-F(1,2)
rho=beta-tau
assert h==F(1,38)
assert rho==F(21,76)
lam_R=F(1,2)-rho
lam_P=F(1,2)-tau
assert lam_R==F(17,76)
assert lam_P==F(1,4)
assert h < lam_R < lam_P

# Descended direct-FS exponents from the third and second Lemma-2.4 branches.
def E31(l): return F(5,8)-F(5,4)*l+F(3,4)*beta-F(1,4)*tau
def E32(l): return F(1,2)-l+F(3,4)*beta+F(1,4)*tau
def E21(l): return F(5,8)-F(5,4)*l+F(1,2)*beta+F(1,4)*tau
def E22(l): return F(1,2)-l+beta-F(1,4)*tau
assert E31(0)==F(291,304)
assert E32(0)==F(291,304)
assert E21(0)==F(289,304)
assert E22(0)==F(293,304)
assert E31(h)==F(281,304)
assert E32(h)==F(283,304)
assert E21(h)==F(279,304)
assert E22(h)==F(285,304)

# trivial descended family exponent Q'PR = N^(1/2-lambda+beta)
def Etriv(l): return F(1,2)-l+beta
assert Etriv(h)==1

# source-length margins at the transition lambda=h
qexp=F(1,2)-h
assert qexp==F(9,19)==F(36,76)
assert qexp-rho==F(15,76)
assert qexp-tau==F(17,76)

# General Route153 union. Set beta=1/2+h.
# Every cell in either interval has tau>3h and tau<1/2-2h.
# Therefore for lambda<=h: P,R<q' since q' exponent >=1/2-h.
for den in (48,60,72,84,96,108,120):
    for hn in range(1, max(2, den//12)):
        hh=F(hn,den)
        if not (0<hh<F(1,12)): continue
        bb=F(1,2)+hh
        for tn in range(1,den):
            tt=F(tn,den)
            I1=(3*hh<tt<F(1,2)-3*hh)
            I2=(4*hh<tt<F(1,2)-2*hh)
            if not (I1 or I2): continue
            assert tt>2*hh
            assert tt<F(1,2)-hh
            # At lambda=h, both source lengths fit strictly under q'.
            qp=F(1,2)-hh
            assert tt<qp
            assert bb-tt<qp
            # length-failure thresholds lie beyond trivial onset h
            assert tt-hh>hh                  # R>q' begins at lambda=tau-h
            assert F(1,2)-tt>hh             # P>q' begins at lambda=1/2-tau

# Finite exact phase-descent guardrail.
from math import gcd
phase_checks=0
for q in range(2,120):
    for K in range(1,180):
        d=gcd(K,q); qp=q//d; ap=K//d
        assert gcd(ap,qp)==1
        for x in range(1,min(q,40)):
            if gcd(x,q)!=1: continue
            iq=pow(x,-1,q)
            iqp=pow(x,-1,qp) if qp>1 else 0
            # Compare rational phases modulo 1 without floating point.
            if qp>1:
                assert (K*iq*qp - ap*iqp*q) % (q*qp) == 0
            else:
                assert (K*iq) % q == 0
            phase_checks += 1

Dstar_exp=F(1,2)-max(tau,rho)
assert Dstar_exp==F(17,76)
Ebad=beta+max(tau,rho)
assert Ebad==F(61,76)

print('PHASE_CHECKS=',phase_checks)
print('BENCHMARK h=',h,'Rexp=',rho)
print('BENCHMARK lambda_R=',lam_R,'lambda_P=',lam_P)
print('BENCHMARK E3 primitive=',E31(0),E32(0),'at lambda=h=',E31(h),E32(h))
print('BENCHMARK E2 primitive=',E21(0),E22(0),'at lambda=h=',E21(h),E22(h))
print('BENCHMARK qprime@h=',qexp,'margins R/P=',qexp-rho,qexp-tau)
print('TRIVIAL_ONSET lambda=h=',h)
print('GENERAL_GRID_ASSERTIONS=PASS')
