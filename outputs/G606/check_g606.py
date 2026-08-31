from math import gcd, prod
from fractions import Fraction


def factor(n):
    fs=[]; p=2
    x=n
    while p*p<=x:
        if x%p==0:
            fs.append(p)
            while x%p==0: x//=p
        p+=1
    if x>1: fs.append(x)
    return fs

def squarefree(n):
    x=n
    p=2
    while p*p<=x:
        if x%(p*p)==0: return False
        p+=1
    return True

def divisors(n):
    ds=[1]
    for p in factor(n):
        ds += [d*p for d in list(ds)]
    return sorted(ds)

def phi(n):
    r=n
    for p in factor(n): r=r//p*(p-1)
    return r

def phi_star_sqfree(d):
    if d==1: return 1
    return prod(p-2 for p in factor(d))

def w(q,d):
    return Fraction(d*phi_star_sqfree(d), phi(q)**2)

# exact conductor partition on many odd squarefree moduli
mods=[]
for q in range(3,500,2):
    if squarefree(q):
        mods.append(q)
        assert sum(w(q,d) for d in divisors(q)) == 1
        assert all(w(q,d)>=0 for d in divisors(q))

# affine gcd identity and divisor-graph degree bound
cases=0
for a0 in range(2,35):
  for q0 in range(3,80):
    J=24
    js=[j for j in range(J) if q0+a0*j>1 and gcd(a0,q0+a0*j)==1]
    for j1 in js:
      q1=q0+a0*j1
      for j2 in js:
        if j1==j2: continue
        q2=q0+a0*j2
        assert gcd(q1,q2)==gcd(q1,abs(j2-j1))
      tau=len(divisors(q1)) if squarefree(q1) else None
      if tau is not None:
        for G in (2,3,4,5,7,10,13):
          deg=sum(1 for j2 in js if j2!=j1 and gcd(q1,q0+a0*j2)>=G)
          # Any neighbor has t=gcd(q1,q2)|Delta with t|q1 and t>=G.
          rhs=sum(2*((J-1)//t) for t in divisors(q1) if t>=G)
          assert deg <= rhs
          assert rhs <= 2*(J-1)*tau/G + 1e-12
          cases += 1

# exact pair-conductor support implication / no overcount for fixed cofactor ranges
pair_cases=0
for q1 in mods[:80]:
  for q2 in mods[:80]:
    for G in (2,3,5,7):
      total=Fraction(0,1)
      for d1 in divisors(q1):
        for d2 in divisors(q2):
          if gcd(d1,d2)>=G:
            total += w(q1,d1)*w(q2,d2)
            assert gcd(q1,q2)>=G
      assert total <= 1
      if gcd(q1,q2)<G:
        assert total==0
      pair_cases += 1

# exponent ledger: outer AR/e^2, J=Ke, graph degree J/G
# gives AR*(K/e + K^2/G), before S^-4 and N^o.
# Relative to AR K^2: 1/(K e) + 1/G.
print('G606 CHECK PASS')
print('partition moduli', len(mods))
print('affine graph cases', cases)
print('pair conductor cases', pair_cases)
print('mean-square ratio = 1/(K e) + 1/G')
print('for G=K^gamma: delta=min(gamma,1+eta_e) if e=K^eta_e')
print('on critical e=K^o and 0<gamma<=1: K^{-gamma+o(1)}')
