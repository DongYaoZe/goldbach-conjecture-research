from fractions import Fraction
from math import gcd
from collections import defaultdict

# ---------- exponent ledger ----------
lo=Fraction(4,7); hi=Fraction(7,12)

def ledger(b):
    E1=4*b-Fraction(1,8)
    E2=3*b+Fraction(3,8)
    E3=Fraction(18,5)*b+Fraction(3,20)
    E4=Fraction(33,10)*b+Fraction(3,10)
    g=4*b-E3
    h=2*b-1
    D=h-g
    k=g/h
    return E1,E2,E3,E4,g,h,D,k

for b in (lo, Fraction(23,40), hi):
    E1,E2,E3,E4,g,h,D,k=ledger(b)
    assert E3>=E1 and E3>=E2 and E3>=E4
    print(f'beta={b}: E=({E1},{E2},{E3},{E4}) g={g} Hexp={h} deficit={D} kappa={k}')

# Dominance is strict throughout the open strip; check endpoint minima of affine differences.
assert (ledger(hi)[2]-ledger(hi)[0]) == Fraction(1,24)
assert (ledger(lo)[2]-ledger(lo)[1]) == Fraction(33,280)
assert (ledger(lo)[2]-ledger(lo)[3]) == Fraction(3,140)
assert ledger(lo)[7] == Fraction(11,20)
assert ledger(hi)[7] == Fraction(1,2)
assert ledger(lo)[6] == Fraction(9,140)
assert ledger(hi)[6] == Fraction(1,12)

# After exact (h,d)=1 inclusion-exclusion repair d=c d', h=c t,
# the norm product contributes m^-1/2 c^-1.  Add bracket powers.
aux = {
  'T1': (Fraction(-3,8), Fraction(-15,8)),
  'T2': (Fraction(-11,8), Fraction(-19,8)),
  'T3': (Fraction(-1,4), Fraction(-31,20)),
  'T4': (Fraction(-17,20), Fraction(-2,1)),
}
for name,(mp,cp) in aux.items():
    assert mp < 0 and cp < -1
    print(f'{name}: auxiliary factor m^({mp}) c^({cp}) before 1/phi(m)')

# Wright-I fixed-R theorem condition M << N^2 under M=P^2=Q^(2 beta), N=Q^(1-sigma):
# 2 beta <= 2(1-sigma), hence sigma <= 1-beta.
for b in (lo,hi):
    print(f'Wright legal sigma endpoint beta={b}: sigma <= {1-b}')

# ---------- exact finite grouping diagnostic ----------
def primes_up_to(n):
    ps=[]
    for x in range(2,n+1):
        if all(x%p for p in range(2,int(x**0.5)+1)):
            ps.append(x)
    return ps

def mobius(n):
    x=n; mu=1; p=2
    while p*p<=x:
        if x%p==0:
            x//=p; mu=-mu
            if x%p==0: return 0
            while x%p==0: x//=p
        p+=1
    if x>1: mu=-mu
    return mu

def phase_frac(num, x, mod):
    if mod==1: return Fraction(0,1)
    return Fraction((num*pow(x,-1,mod))%mod,mod)

m=2
p1s=[11,13,17,19]
p2s=[17,19,23,29]
w1={p:3*p+1 for p in p1s}
w2={p:2*p-1 for p in p2s}
alpha=defaultdict(int)
orig_pairs=[]
for p1 in p1s:
    for p2 in p2s:
        if p1==p2:  # emulate a distinct-prime physical selector
            continue
        x=m*p1*p2
        wt=w1[p1]*w2[p2]
        alpha[x]+=wt
        orig_pairs.append((x,wt))
assert sum(w for _,w in orig_pairs)==sum(alpha.values())
# bounded representation multiplicity in this two-prime model
mult=defaultdict(int)
for x,_ in orig_pairs: mult[x]+=1
assert max(mult.values())<=2
print('PASS grouped x=m p1 p2 coefficient identity; max ordered multiplicity=',max(mult.values()))

# ---------- exact h-d coprimality expansion diagnostic ----------
N0=101
Dset=[d for d in range(1,45) if mobius(d)!=0 and gcd(d,m*N0)==1]
Hset=[h for h in range(5,24) if gcd(h,m)==1]
Xset=sorted(alpha)[:8]
checks=0
for d in Dset:
  for h in Hset:
    for x in Xset:
      if gcd(x,d)!=1: continue
      lhs_coeff=mobius(d) if gcd(h,d)==1 else 0
      lhs_phase=phase_frac(N0*h,x,d)
      # inclusion-exclusion terms indexed by c | gcd(d,h)
      rhs=defaultdict(int)
      for c in range(1,gcd(d,h)+1):
        if gcd(d,h)%c: continue
        if mobius(c)==0: continue
        dp=d//c
        if c*dp!=d or gcd(c,dp)!=1: continue  # automatic for squarefree d
        if mobius(dp)==0: continue
        t=h//c
        # mu(d)mu(c)=mu(d')
        coeff=mobius(dp)
        ph=phase_frac(N0*t,x,dp)
        # exact phase descent must match the original phase
        assert ph==lhs_phase,(d,h,x,c,dp,lhs_phase,ph)
        rhs[ph]+=coeff
      assert rhs.get(lhs_phase,0)==lhs_coeff,(d,h,x,lhs_coeff,rhs)
      checks+=1
print('PASS exact (h,d)=1 Mobius expansion and phase descent checks=',checks)
print('ALL CHECKS PASS')

