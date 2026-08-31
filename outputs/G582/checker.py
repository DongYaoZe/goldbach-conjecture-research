from fractions import Fraction as F
from math import gcd, tau, pi
import cmath

# Exponent ledger.
natural=F(3)
target=F(11,4)
assert natural-target==F(1,4)

# Pascadi fixed-c: c=P^2, M=P,N=1,d=f=P.
pascadi=F(1,2)+2-F(1,6)
assert pascadi==F(7,3)
assert pascadi-2==F(1,3)

# Blomer--Pascadi H(P,1,P^2).
h_exps=[F(-1,16),F(-1,8),F(-1,15),F(-5,18),F(-1,15)]
assert max(h_exps)==F(-1,16)
bp=F(1,2)+2-F(1,16)
assert bp==F(39,16)
assert bp-2==F(7,16)

# Pascadi fixed-a favorable short moving-argument envelope.
avg_before=1+3-F(1,6)
assert avg_before==F(23,6)
avg_after=avg_before-1
assert avg_after==F(17,6)
assert avg_after-2==F(5,6)

# Sparse quadratic-level target and square-root-b calibration.
assert F(4)-1==natural
assert target+1==F(15,4)
sqrt_b=F(3,2)+2-1
assert sqrt_b==F(5,2)
assert target-sqrt_b==F(1,4)

# Finite CRT diagnostics for S(A(a-b),k;ab).
def inv(x,m):
    return pow(x,-1,m)

def kloost(m,n,c):
    z=0j
    for x in range(1,c+1):
        if gcd(x,c)==1:
            z += cmath.exp(2j*pi*((m*x+n*inv(x,c))%c)/c)
    return z

cases=0
maxerr=0.0
for a in range(2,16):
    for b in range(2,16):
        if gcd(a,b)!=1:
            continue
        c=a*b
        for A in range(1,5):
            for k in range(-3,4):
                lhs=kloost(A*(a-b),k,c)
                rhs=kloost(-A,k*inv(b,a),a)*kloost(A,k*inv(a,b),b)
                err=abs(lhs-rhs)
                maxerr=max(maxerr,err)
                assert err<1e-8
                assert gcd(a-b,a*b)==1
                cases+=1

print('natural_second_moment_exponent =', natural)
print('target_exponent =', target)
print('required_gain =', natural-target)
print('Pascadi_fixed_c =', pascadi, 'excess_vs_trivial =', pascadi-2)
print('Blomer_Pascadi_fixed_c =', bp, 'excess_vs_trivial =', bp-2)
print('Pascadi_fixed_a_favorable_after_prefactor =', avg_after)
print('square_root_b_final =', sqrt_b, 'room_below_target =', target-sqrt_b)
print('CRT_cases =',cases,'max_error =',f'{maxerr:.3e}')
print('G582_EXACT_CHECKS=PASS')
