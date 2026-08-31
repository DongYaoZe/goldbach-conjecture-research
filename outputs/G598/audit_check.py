from fractions import Fraction as F
import math

# Exact ledger checks.
C_unrestricted = F(1,2) + 1 + 1 + 2 + 1 - 1
assert C_unrestricted == F(9,2)

def C_J(J):
    return F(1,2) + 1 + 2 + 1 - 1 - J

assert C_J(4) == F(-1,2)
assert C_J(5) == F(-3,2)
assert C_J(5) < -1 and not (C_J(4) < -1)

C_cell = F(1,2) + 1 + 1 + 1 - 1  # no +2 arithmetic-scale restoration
assert C_cell == F(5,2)

def C_cell_J(J):
    return F(1,2) + 1 + 1 - 1 - J
assert C_cell_J(2) == F(-1,2)
assert C_cell_J(3) == F(-3,2)
assert C_cell_J(3) < -1 and not (C_cell_J(2) < -1)

# Small exact check of B(n)=sum_{ell|n,ell<=V} Lambda(ell) M(n/ell,U)
# against the original triple convolution.
def mobius_table(N):
    mu=[0]*(N+1); lp=[0]*(N+1); ps=[]; mu[1]=1
    for i in range(2,N+1):
        if lp[i]==0:
            lp[i]=i; ps.append(i); mu[i]=-1
        for p in ps:
            if i*p>N or p>lp[i]: break
            lp[i*p]=p
            mu[i*p]=0 if p==lp[i] else -mu[i]
    return mu,lp

N=5000
mu,lp=mobius_table(N)
Lambda=[0.0]*(N+1)
for n in range(2,N+1):
    p=lp[n]; t=n
    while t%p==0:
        t//=p
    if t==1:
        Lambda[n]=math.log(p)

U=31; V=97
M=[0]*(N+1)
for d in range(1,U+1):
    if mu[d]:
        for n in range(d,N+1,d):
            M[n]+=mu[d]

for n in range(1,N+1):
    grouped=0.0
    for ell in range(1,min(V,n)+1):
        if n%ell==0 and Lambda[ell]:
            grouped += Lambda[ell]*M[n//ell]
    triple=0.0
    for d in range(1,min(U,n)+1):
        if mu[d] and n%d==0:
            q=n//d
            for ell in range(1,min(V,q)+1):
                if q%ell==0 and Lambda[ell]:
                    triple += mu[d]*Lambda[ell]
    assert abs(grouped-triple) < 1e-10

print('G598 exact checks: PASS')
print('central restored C0 =', C_unrestricted)
print('prescribed J=4 exponent =', C_J(4), '; J=5 exponent =', C_J(5))
print('fixed arithmetic-scale cell C0 =', C_cell)
print('fixed-cell J=2 exponent =', C_cell_J(2), '; J=3 exponent =', C_cell_J(3))
print('finite grouped-B identity checked through n =', N)
