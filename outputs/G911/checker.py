from fractions import Fraction
from itertools import combinations


def factor(n):
    out=[]
    p=2
    while p*p<=n:
        while n%p==0:
            out.append(p); n//=p
        p+=1
    if n>1: out.append(n)
    return out


def mu(n):
    fs=factor(n)
    return 0 if len(set(fs))<len(fs) else (-1)**len(fs)


def liouville(n):
    return (-1)**len(factor(n))

# Exact sign identity on squarefree r,d: mu(r)mu(d)=lambda(rd), overlaps allowed.
primes=[2,3,5,7,11,13,17,19,23,29,31]
r=2*3*5*7*11*13*17
checks=0
for k in range(0,6):
    for S in combinations(primes,k):
        d=1
        for p in S: d*=p
        assert mu(d)!=0
        assert mu(r)*mu(d)==liouville(r*d)
        checks+=1

# Endpoint scales beta=4/7.
beta=Fraction(4,7)
lam=2*beta-1
nu=Fraction(3,2)-2*beta
assert lam==Fraction(1,7)
assert nu==Fraction(5,14)
assert lam+nu==Fraction(1,2)

# Terminal prime-atom divisor gap: physical residual divisors are <=R, divisors using p are >=G.
assert lam < nu
# Any residual-subset exponent is in [0,lam]; adding the giant prime gives >=nu.
parts=[Fraction(i+1,280) for i in range(6)]
parts.append(lam-sum(parts))
assert all(x>0 for x in parts) and sum(parts)==lam
subset_exps=[]
for mask in range(1<<7):
    s=sum(parts[i] for i in range(7) if (mask>>i)&1)
    subset_exps.append(s)
    assert not (lam < s < nu)
    assert not (lam < nu+s < nu)

# G859 asymmetric prescribed-window endpoint ledger, then unrestricted +6 scale/density loss.
u=Fraction(12,5)
v=Fraction(4,5)
prescribed=[u-4, v-3, -1-u/4, -2-v/4]
assert max(prescribed)==Fraction(-8,5)
unrestricted=[x+6 for x in prescribed]
assert unrestricted==[Fraction(22,5),Fraction(19,5),Fraction(22,5),Fraction(19,5)]
assert max(unrestricted)==Fraction(22,5)
# To reach o(N/log N), a new coherent theorem must beat exponent -1, hence >27/5 logs over this ledger.
required=Fraction(22,5)+1
assert required==Fraction(27,5)

# G817 symmetric comparison: -7/5 prescribed -> 23/5 unrestricted.
us=Fraction(8,5)
symmetric=max(us-3, -1-us/4)
assert symmetric==Fraction(-7,5)
assert symmetric+6==Fraction(23,5)

print('G911_CHECK_PASS')
print('sign_identity_cases=', checks)
print('beta=', beta, 'lambda=', lam, 'nu=', nu)
print('terminal_divisor_gap=(', lam, ',', nu, ')')
print('G859_prescribed_best=', max(prescribed))
print('G859_unrestricted_positive_ledger=', max(unrestricted))
print('successor_log_gain_needed_strictly_more_than=', required)
print('G817_symmetric_unrestricted=', symmetric+6)
