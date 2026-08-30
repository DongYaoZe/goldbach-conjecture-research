from fractions import Fraction as F
from math import gcd

# Basic arithmetic functions for finite selector checks.
def factor(n):
    fs=[]
    d=2
    while d*d<=n:
        if n%d==0:
            e=0
            while n%d==0:
                n//=d; e+=1
            fs.append((d,e))
        d += 1 if d==2 else 2
    if n>1: fs.append((n,1))
    return fs

def squarefree(n):
    return all(e==1 for _,e in factor(n))

def kappa_sqfree(n):
    # kappa=mu*mu on squarefree n is (-2)^omega(n)
    return (-2)**len(factor(n))

# Symbolic endpoint identities represented by exact rational arithmetic.
lo=F(15,28); cross=F(7,13); hi=F(13,24)

def a(beta): return 3*beta-F(3,2)
def b(beta): return F(3,2)-2*beta
def c(beta): return 12*beta-6
def low27(beta): return 2*beta-F(3,4)
def up27(beta): return 1-beta

def E1(beta,tau): return F(1,2)+beta/F(2)+tau/F(2)
def E2(beta,tau): return F(5,8)+beta-tau/F(2)
def Rev2(beta,tau): return F(5,8)+beta/F(2)+tau/F(2)
def B1(beta,tau): return F(11,20)+beta-tau/F(5)
def B2(beta,tau): return F(1,2)+beta-tau/F(12)

assert c(cross)==up27(cross)
assert c(lo)==b(lo)==F(3,7)
assert b(hi)==F(5,12) and c(hi)==F(1,2) and up27(hi)==F(11,24)

# The source inequalities E1,E2<1 are exactly the claimed window.
for beta in [F(43,80), F(7,13), F(13,24)]:
    for tau in [F(1,3), F(5,12), F(11,24), F(6,13)]:
        assert (E1(beta,tau)<1) == (tau<up27(beta))
        assert (E2(beta,tau)<1) == (tau>low27(beta))

# Medium lower endpoint is above the Lemma-2.7 lower line throughout task range.
assert b(lo)-low27(lo)>0
assert b(hi)-low27(hi)>0
# Linear difference 9/4-4 beta decreases, so positivity at hi suffices.
assert b(hi)-low27(hi)==F(1,12)

# Upper medium endpoint crossover is exactly beta=7/13.
assert c(F(43,80)) < up27(F(43,80))  # below 7/13
assert c(F(97,180)) > up27(F(97,180))  # above 7/13 and below 13/24
assert c(cross)==up27(cross)

# Landmark exponents.
assert E1(lo,b(lo))==F(55,56)
assert E2(lo,b(lo))==F(53,56)
assert E1(cross,c(cross))==1
assert E2(cross,c(cross))==F(97,104)
assert E1(hi,b(hi))==F(47,48)
assert E2(hi,b(hi))==F(23,24)

# Remaining rho interval for tau in [1-beta,c].
for beta in [F(97,180), hi]:
    rho_at_c=beta-c(beta)
    rho_at_u=beta-up27(beta)
    assert rho_at_c==6-11*beta
    assert rho_at_u==2*beta-1
    assert rho_at_c <= rho_at_u

# Reverse Lemma-2.7 orientation's second term would require tau < 3/4-beta.
# But medium lower b exceeds that line by 3/4-beta >0 in the task range.
for beta in [lo, cross, hi]:
    assert b(beta) > F(3,4)-beta
    assert not (Rev2(beta,b(beta))<1)

# Baker second term threshold is exactly c.
for beta in [lo, cross, hi]:
    assert B2(beta,c(beta))==1
# On the remaining collar tau>=1-beta, Baker first term is saving for beta<13/24.
for beta in [F(97,180), F(27,50)]:
    assert beta < hi
    assert B1(beta,up27(beta))<1
assert B1(hi,up27(hi))==1

# Required residual saving on Baker second term.
def sigma_need(beta,tau):
    return (c(beta)-tau)/(12*(beta-tau))
def sigma_star(beta):
    return (13*beta-7)/(12*(2*beta-1))
for beta in [F(97,180), F(27,50), F(13,24)]:
    assert sigma_need(beta,up27(beta))==sigma_star(beta)
assert sigma_star(cross)==0
assert sigma_star(hi)==F(1,24)
assert sigma_star(F(27,50)) < F(1,24)

# Descent: at lambda>1/2-tau, trivial exponent <1 whenever tau<1-beta.
for beta,tau in [(F(97,180),F(9,20)),(F(27,50),F(9,20))]:
    if tau < up27(beta):
        lam0=F(1,2)-tau
        assert F(1,2)-lam0+beta == beta+tau < 1

# Finite exact selector check. Choose a toy deterministic good-prime set.
G={5,11,17,29}
for u in range(2,5000):
    if not squarefree(u):
        continue
    primes=[p for p,e in factor(u)]
    good=[p for p in primes if p in G]
    omega=len(primes)
    lambdas={}
    if good:
        for p in primes:
            lambdas[p]=F(1,len(good)) if p in G else F(0,1)
    else:
        for p in primes:
            lambdas[p]=F(1,omega)
    assert sum(lambdas.values(),F(0,1))==1
    rhs=sum(lambdas[p]*kappa_sqfree(u//p) for p in primes)*(-2)
    assert rhs==kappa_sqfree(u)
    # If exactly one good divisor exists, it gets all the weight.
    if len(good)==1:
        gp=good[0]
        assert lambdas[gp]==1
        assert all(lambdas[p]==0 for p in primes if p!=gp)

print('G396 checker: PASS')
print('new full-medium breakpoint beta = 7/13')
print('direct FS Lemma-2.7 window: 2beta-3/4 < tau < 1-beta')
print('remaining collar for beta>7/13: 1-beta <= tau <= 12beta-6')
print('sharp uniform Baker-compatible residual target: R^(-1/24-eps)')
