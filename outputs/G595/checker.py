import cmath, math, random

def mu(n):
    if n==1: return 1
    x=n; s=0; p=2
    while p*p<=x:
        if x%p==0:
            x//=p; s+=1
            if x%p==0: return 0
            while x%p==0: x//=p
        p += 1 if p==2 else 2
    if x>1: s+=1
    return -1 if s%2 else 1

def divisors(n):
    return [d for d in range(1,n+1) if n%d==0]

def Lambda(n):
    if n<2: return 0.0
    x=n; p=2
    while p*p<=x:
        if x%p==0:
            y=x
            while y%p==0: y//=p
            return math.log(p) if y==1 else 0.0
        p += 1 if p==2 else 2
    return math.log(n)

def P(q,m,tau):
    z=0j
    for E in divisors(m):
        k=m//E
        if math.gcd(k,q)==1:
            z += mu(E)*math.log(k)*(k/E)**(1j*tau)
    return z

def h_tau(n,tau):
    # exact coefficient of zeta(s-itau)/zeta(s+itau)
    return sum(mu(b)*(n//b)**(1j*tau)*b**(-1j*tau) for b in divisors(n))

def P_conv(m,tau):
    z=0j
    for h in divisors(m):
        r=m//h
        z += h_tau(h,tau)*Lambda(r)*r**(1j*tau)
    return z

# P1 = Lambda_tau * h_tau
mx=0.0; checks=0
for m in range(2,121):
    for tau in [0.0,0.07,-0.21,0.8,2.0]:
        err=abs(P(1,m,tau)-P_conv(m,tau)); mx=max(mx,err); checks+=1
        assert err<2e-9,(m,tau,P(1,m,tau),P_conv(m,tau),err)
print('P1=Lambda_tau*h_tau:',checks,'checks; maxerr',mx)

# independent all-tau gcd collapse
mx=0.0; checks=0; vanished=0
for q in range(1,41):
  for C in range(12,101):
    g=math.gcd(q,C); a=q//g; c=C//g
    if math.gcd(a,c)!=1: raise AssertionError
    for n in range(1, min(12,(C-1)//max(q,1)+1)):
      M=c-a*n
      if M<=0: continue
      for tau in [0.0,0.13,-0.57,1.1]:
        lhs=P(q,g*M,tau)
        ok=(mu(g)!=0 and math.gcd(M,g)==1)
        rhs=(mu(g)*g**(-1j*tau)*P(1,M,tau)) if ok else 0j
        err=abs(lhs-rhs); mx=max(mx,err); checks+=1
        if not ok: vanished+=1
        assert err<3e-9,(q,C,n,g,M,tau,lhs,rhs,err)
print('all-tau gcd collapse:',checks,'checks; forced-zero',vanished,'maxerr',mx)

# affine Type-II parameterization and gcd(a,k)=1 guard
checks=0
for a in range(1,13):
  for c in range(20,100):
    if math.gcd(a,c)!=1: continue
    for k in range(1,16):
      sols=[(E,n) for E in range(1,c//k+1) for n in range(1,c//a+1) if k*E+a*n==c]
      if not sols: continue
      assert math.gcd(a,k)==1,(a,c,k)
      E0,n0=sols[0]
      for E,n in sols:
        # differences must be E=E0+a*t, n=n0-k*t
        dE=E-E0
        assert dE%a==0
        t=dE//a
        assert n==n0-k*t
        checks+=1
print('affine parameterization:',checks,'solution checks')
print('ALL G595 EXACT CHECKS PASSED')

def liouville(n):
    x=n; om=0; p=2
    while p*p<=x:
        while x%p==0:
            om+=1; x//=p
        p += 1 if p==2 else 2
    if x>1: om+=1
    return -1 if om%2 else 1

# selected reflected-Liouville identity on nonzero Mobius support
checks=0
for a in range(1,10):
  for c in range(20,100):
    if math.gcd(a,c)!=1: continue
    for k in range(1,15):
      for E in range(1,c//k+1):
        rem=c-k*E
        if rem<=0 or rem%a: continue
        n=rem//a
        if mu(E)==0 or mu(n)==0: continue
        x=k*E
        lhs=mu(E)*mu(n)
        rhs=liouville(a)*liouville(k)*liouville(x)*liouville(c-x)
        assert lhs==rhs,(a,c,k,E,n,lhs,rhs)
        checks+=1
print('selected reflected Liouville:',checks,'checks')
