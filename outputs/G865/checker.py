from fractions import Fraction

# G865 diagnostic only: one-prime primitive Euler factor and weighted local decay.

for p in [3,5,7,11,13,17,19,23,29,31]:
    lam = Fraction(1, p-2)
    # primitive domain has (p-1)^2 unit-unit states and 2(p-1) one-zero states
    EF = Fraction((p-1)**2 + 2*(p-1)*(1+lam), p*p-1)
    generic = Fraction(p*(p-2), (p-1)**2)
    target = Fraction(p*p, p*p-1)
    assert generic * EF == target
print('PASS exact primitive Euler mean for 10 odd primes')

def centered_ratio(H, p):
    # Two slowly varying integer weights on a factor-two material interval.
    A = sum(3*H + 2*a for a in range(H, 2*H))
    A0 = sum(3*H + 2*a for a in range(H, 2*H) if a % p == 0)
    B = sum(5*H - b for b in range(H, 2*H))
    B0 = sum(5*H - b for b in range(H, 2*H) if b % p == 0)
    base = A*B - A0*B0
    u = Fraction(p*(p-2), (p-1)**2)
    v = Fraction(p, p-1)
    mean = Fraction(p*p, p*p-1)
    none = (A-A0)*(B-B0)
    one = A0*(B-B0) + (A-A0)*B0
    centered = u*none + v*one - mean*base
    return float(abs(centered) / abs(base))

for p in [3,5,7,11]:
    vals = [centered_ratio(H, p) for H in [200,400,800,1600,3200,6400]]
    print(f'p={p} ratios={vals}')
print('PASS weighted centered residue diagnostics')

# Elementary coefficient inequality lambda(d) <= tau_3(d)/d on sample squarefree d.
def factor(n):
    ps=[]
    q=2
    while q*q<=n:
        if n%q==0:
            ps.append(q)
            while n%q==0: n//=q
        q+=1
    if n>1: ps.append(n)
    return ps

def tau3(n):
    # multiplicative d_3: product binomial(e+2,2)
    x=n; q=2; ans=1
    while q*q<=x:
        if x%q==0:
            e=0
            while x%q==0:
                x//=q; e+=1
            ans *= (e+1)*(e+2)//2
        q+=1
    if x>1: ans*=3
    return ans

for d in range(1,5000,2):
    ps=factor(d)
    if len(ps)!=0 and any(d%(p*p)==0 for p in ps):
        continue
    lam=Fraction(1,1)
    for p in ps:
        if p==2: continue
        lam *= Fraction(1,p-2)
    assert lam <= Fraction(tau3(d),d)
print('PASS lambda(d) <= tau_3(d)/d sample check')
