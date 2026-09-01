from math import gcd

# Diagnostic only: exact conductor/pole bookkeeping for G734.
# We model primitive real quadratic conductors by their prime support.  The
# dangerous mask product d is always odd, squarefree, and coprime to q_xi.


def primes(n):
    out=[]
    p=2
    while p*p<=n:
        if n%p==0:
            out.append(p)
            while n%p==0:
                n//=p
        p+=1
    if n>1: out.append(n)
    return out


def squarefree_odd_divisors(n):
    ps=[p for p in primes(n) if p%2]
    vals=[1]
    for p in ps:
        vals += [v*p for v in vals]
    return sorted(vals)

# 1. projector-only: xi=chi*, eta=xi*psi_d, (d,q*)=1 => cond eta=q*d>q*.
proj_checks=0
for qstar in [3,4,5,8,12,15,20,24,35,40,60,84,105]:
    for d in [3,5,7,11,13,15,21,35]:
        if d>1 and gcd(d,qstar)==1 and all(d%(p*p) for p in primes(d)):
            qeta=qstar*d
            assert qeta>qstar
            assert gcd(qstar,d)==1
            proj_checks+=1

# 2. outer-only: eta=chi*, eta=xi*psi_d with coprime primitive
# conductors => q*=q_xi*d exactly; hence d is an odd squarefree divisor of q*.
outer_checks=0
pure_two_absence=0
for qstar in [3,4,5,8,12,15,20,24,35,40,60,84,105,120]:
    ds=[d for d in squarefree_odd_divisors(qstar) if d>1]
    if qstar in (4,8):
        assert not ds
        pure_two_absence+=1
    for d in ds:
        qxi=qstar//d
        assert qxi*d==qstar
        assert gcd(qxi,d)==1 or any(p*p==1 for p in [])  # expected only for primitive CRT splits
        # Only retain coprime conductor splits, which are the legal mask products.
        if gcd(qxi,d)==1:
            outer_checks+=1

# 3. pole-order ledger.  Values count exceptional near-one denominator directions;
# localized physical asymptotics are NOT asserted by this table.
ledger={
    ('match','short'):2,
    ('match','long'):3,
    ('projector_only','short'):1,
    ('projector_only','long'):1,
    ('outer_only','short'):1,
    ('outer_only','long'):2,
    ('none','short'):0,
    ('none','long'):0,
}
assert ledger[('projector_only','short')]==ledger[('projector_only','long')]==1
assert ledger[('outer_only','long')]==ledger[('outer_only','short')]+1

# 4. One excluded nonzero residue has nonzero quadratic Fourier coefficient.
# For Legendre symbol psi mod p, sum_{x in units, x != r} psi(x) = -psi(r).
def legendre(a,p):
    a%=p
    if a==0:return 0
    return 1 if pow(a,(p-1)//2,p)==1 else -1
orth_checks=0
for p in [3,5,7,11,13,17,19,23,29,31]:
    for r in range(1,p):
        lhs=sum(legendre(x,p) for x in range(1,p) if x!=r)
        rhs=-legendre(r,p)
        assert lhs==rhs and rhs in (-1,1)
        orth_checks+=1

print('G734 diagnostic: PASS')
print('projector-only conductor checks:',proj_checks)
print('outer-only legal coprime conductor splits:',outer_checks)
print('pure-2 exceptional conductor absence checks:',pure_two_absence)
print('quadratic excluded-residue nonvanishing checks:',orth_checks)
print('pole ledger:',ledger)
