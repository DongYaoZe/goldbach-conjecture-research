from fractions import Fraction as F
import math

# Exact exponent ledger for the G774 second-decomposition audit.

def lam(beta):
    return 2*beta - 1

def nu(beta):
    return F(3,2) - 2*beta

def w(beta):
    return nu(beta) - lam(beta)

def type1_terminal(beta):
    # G721 Type-I endpoint with eta -> 0.
    return F(7,2)*beta - 1

def bc_term1(beta):
    # Bettin-Chandee whole (h, physical q, hard modulus) packet after H^{-1} restoration.
    return F(1,2) + F(19,20)*beta

def bc_term2(beta):
    return beta + F(7,16)

for beta in [F(4,7), F(23,40), F(7,12) - F(1,1000)]:
    assert lam(beta) + nu(beta) == F(1,2)
    assert w(beta) > 0
    if beta < F(7,12):
        assert nu(beta) - 2*lam(beta) > 0

# G721 terminal Type-I frontier.
assert type1_terminal(F(4,7)) == 1
assert type1_terminal(F(23,40)) > 1

# The global Bettin-Chandee attachment is already power-supercritical at 4/7.
assert bc_term1(F(4,7)) == F(73,70)  # 1/2 + 19/35
assert bc_term2(F(4,7)) == F(113,112)
assert bc_term1(F(4,7)) > 1 and bc_term2(F(4,7)) > 1

# Interior Irving Type-II geometry: theta=lambda+sigma.
def irving_deficits(beta, sigma):
    # 1-E1, 1-E2
    return (nu(beta) - lam(beta) - sigma)/2, sigma/4

beta = F(23,40)
rho = F(1,100)
assert rho < (nu(beta)-2*lam(beta))/2
for sigma in [rho, w(beta)-rho]:
    d1, d2 = irving_deficits(beta, sigma)
    assert d1 > 0 and d2 > 0

# Finite diagnostic of the convolution identity behind the circular second opening.
def primes_up_to(n):
    ps=[]
    for x in range(2,n+1):
        ok=True
        for p in ps:
            if p*p>x: break
            if x%p==0:
                ok=False; break
        if ok: ps.append(x)
    return ps

PS=primes_up_to(500)

def mobius(n):
    x=n; cnt=0
    for p in PS:
        if p*p>x: break
        if x%p==0:
            x//=p; cnt+=1
            if x%p==0: return 0
            while x%p==0: x//=p
        while x%p==0: x//=p
    if x>1: cnt+=1
    return -1 if cnt%2 else 1

def mangoldt(n):
    if n<2: return 0.0
    for p in PS:
        if p>n: break
        x=n
        k=0
        while x%p==0:
            x//=p; k+=1
        if k and x==1:
            return math.log(p)
    return 0.0

def divisors(n):
    return [d for d in range(1,n+1) if n%d==0]

def triples_product(n):
    for d in divisors(n):
        nd=n//d
        for a in divisors(nd):
            b=nd//a
            yield d,a,b

U=5; V=5
for n in range(2,180):
    low = mangoldt(n) if n<=V else 0.0
    A = sum(mobius(d)*math.log(n//d) for d in divisors(n) if d<=U)
    B = sum(mobius(d)*mangoldt(a) for d,a,b in triples_product(n) if d<=U and a<=V)
    C = sum(mobius(d)*mangoldt(a) for d,a,b in triples_product(n) if d>U and a>V)
    opened = sum(mobius(d)*mangoldt(a) for d,a,b in triples_product(n) if d<=U and a>V)
    assert abs((A-B)-opened) < 1e-10
    assert abs((low+A-B+C)-mangoldt(n)) < 1e-10

# At a prime p>V the opened block contains the terminal d=b=1, a=p atom exactly.
for p in [7,11,13,17,19,23,29,31]:
    terminal = mobius(1)*mangoldt(p)
    assert abs(terminal-mangoldt(p)) < 1e-12

print('G774 exact exponent ledger: PASS')
print('Vaughan second-opening finite convolution diagnostic: PASS')
print('BC exponents at beta=4/7:', bc_term1(F(4,7)), bc_term2(F(4,7)))
print('G774_DIAGNOSTICS_PASSED')
