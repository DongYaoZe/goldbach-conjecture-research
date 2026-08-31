from fractions import Fraction
from math import gcd

# G561 exact algebra/exponent checker. Finite sanity only, not proof of cancellation.

def inv(a,m):
    return pow(a,-1,m)

# Check CRT form of the Gram pair phase.
count=0
for r in range(2,18):
    for p1 in [19,23,29,31,37,41,43]:
        for p2 in [19,23,29,31,37,41,43]:
            if p1==p2 or gcd(r,p1*p2)!=1: continue
            c=r*p1*p2
            for n in range(2,35):
                if gcd(n,c)!=1: continue
                for A in [1,2,5,11]:
                    # finite-phase numerator x=A(p1-p2) n^{-1} mod c
                    x=(A*(p1-p2)*inv(n,c))%c
                    # CRT local residues for z_p1 * conjugate(z_p2)
                    lhs=x
                    # Verify local characters by comparing residues after CRT decomposition.
                    # e_c(lhs) local mod m uses lhs * inv(c/m,m) (mod m).
                    loc_r=(lhs*inv(p1*p2,r))%r
                    loc_p1=(lhs*inv(r*p2,p1))%p1
                    loc_p2=(lhs*inv(r*p1,p2))%p2
                    assert loc_r == (A*(inv(p2,r)-inv(p1,r))*inv(n,r))%r
                    assert loc_p1 == (-A*inv(r,p1)*inv(n,p1))%p1
                    assert loc_p2 == ( A*inv(r,p2)*inv(n,p2))%p2
                    count+=1

# Exponent and completion-ratio checks.
for beta in [Fraction(9,16),Fraction(23,40),Fraction(7,12)]:
    lam=2*beta-1
    nu=Fraction(3,2)-2*beta
    # c = R G^2 = N^(lambda+2nu)=N^(2-2beta)
    cexp=lam+2*nu
    dexp=cexp-beta
    ratio=dexp/cexp
    assert cexp == 2-2*beta
    assert dexp == 2-3*beta
    assert ratio < Fraction(13,28)
    assert ratio < Fraction(5,12)
    # equality critical exponent from G550
    critical=beta/Fraction(2,1)+Fraction(5,4)*lam+Fraction(3,2)*nu
    assert critical == 1
    # Cauchy diagonal after summing fixed-r family: R * P * sqrt(G), hence exponent 2 beta - 1/4.
    ediag=lam+beta+nu/Fraction(2,1)
    assert ediag == 2*beta-Fraction(1,4)
    assert ediag <= Fraction(11,12)
    # If completion is paired with the material h-average, lengths are D=c/P and H=P/N^(1/2).
    hexp=beta-Fraction(1,2)
    assert dexp+hexp-cexp == Fraction(-1,2)  # DH/c=N^{-1/2}.
    # Pascadi's composite-modulus black-box has a relative-to-Weil term d*c/(D*H^3).
    # Even at the optimistic d=1 this has exponent nu>0, so it is supercritical.
    pascadi_fatal=cexp-dexp-3*hexp
    assert pascadi_fatal == nu and pascadi_fatal>0
    # Blomer-Pascadi's general theorem contains (D/c)^(1/15)=P^(-1/15),
    # whereas beating Weil here would require sqrt(DH/c)=N^(-1/4).
    bp_term=-beta/Fraction(15,1)
    bp_needed=Fraction(-1,4)
    assert bp_term > bp_needed
    print('beta', beta, 'lambda', lam, 'nu', nu, 'diag', ediag, 'c_exp', cexp, 'dual_exp', dexp, 'dual/c', ratio, 'Pascadi_fatal', pascadi_fatal, 'BP_term', bp_term)

print('gram_crt_checks',count)
print('PASS')
