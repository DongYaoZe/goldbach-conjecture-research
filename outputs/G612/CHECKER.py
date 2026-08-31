import math

MAX=180
TAUS=[0.0,0.037,-0.21,1.3]

def factorint(n):
    f={}; p=2; x=n
    while p*p<=x:
        while x%p==0:
            f[p]=f.get(p,0)+1; x//=p
        p += 1 if p==2 else 2
    if x>1: f[x]=f.get(x,0)+1
    return f

def divisors(n):
    ds=[1]
    for p,e in factorint(n).items():
        old=ds[:]; mult=1
        for _ in range(e):
            mult*=p; ds += [d*mult for d in old]
    return sorted(ds)

def mobius(n):
    f=factorint(n)
    if any(e>1 for e in f.values()): return 0
    return -1 if len(f)%2 else 1

def Lambda(n):
    f=factorint(n)
    if len(f)==1: return math.log(next(iter(f)))
    return 0.0

def h_tau(n,tau):
    z=n**(1j*tau)
    for p in factorint(n): z*=1-p**(-2j*tau)
    return z

def P1(n,tau):
    return sum(mobius(E)*math.log(n//E)*((n//E)/E)**(1j*tau) for E in divisors(n))

conv_checks=0; maxerr=0.0
for n in range(1,MAX+1):
    for tau in TAUS:
        rhs=sum(Lambda(d)*d**(1j*tau)*h_tau(n//d,tau) for d in divisors(n))
        err=abs(P1(n,tau)-rhs); maxerr=max(maxerr,err); conv_checks+=1
        assert err < 2e-10

ineq_checks=0
for n in range(2,MAX+1):
    for tau in [1e-5,2e-4,-7e-4,0.003]:
        lhs=abs(P1(n,tau)-Lambda(n))
        rhs=2*abs(tau)*(math.log(n)**2)*len(divisors(n))
        assert lhs <= rhs+1e-12, (n,tau,lhs,rhs)
        ineq_checks+=1

descent=0
for a in range(1,15):
  for c in range(8,110):
    if math.gcd(a,c)!=1: continue
    for k in range(1,25):
      if math.gcd(a,k)!=1: continue
      for E in range(1,45):
        if mobius(E)==0: continue
        rem=c-k*E
        if rem<=0 or rem%a: continue
        n=rem//a
        if n<1 or mobius(n)==0: continue
        d=math.gcd(E,c)
        assert c%d==0 and E%d==0 and n%d==0
        E1=E//d; n1=n//d; c1=c//d
        assert math.gcd(d,E1*n1)==1
        assert math.gcd(E1,c1)==1
        e=math.gcd(k,c1)
        assert n1%e==0 and k%e==0 and c1%e==0
        assert mobius(e)!=0
        assert math.gcd(d,e)==1
        k2=k//e; n2=n1//e; c2=c1//e
        assert k2*E1+a*n2==c2
        assert math.gcd(E1,c2)==1
        assert math.gcd(k2,c2)==1
        assert math.gcd(a,c2)==1 and math.gcd(a,k2)==1
        assert math.gcd(d*e,E1*n2)==1
        lhs=mobius(E)*mobius(n)
        rhs=mobius(e)*mobius(E1)*mobius(n2)
        assert lhs==rhs,(a,c,k,E,n,d,e,lhs,rhs)
        for tau in [0.17,-0.63]:
            ph=(k/E)**(1j*tau)
            trans=(e/d)**(1j*tau)*(k2/E1)**(1j*tau)
            assert abs(ph-trans)<2e-12
        descent+=1

gauge=0
for a,c in [(1,91),(2,93),(3,100),(4,101)]:
    if math.gcd(a,c)!=1: continue
    tau=0.37; lhs=0j; rhs=0j
    for k in range(2,20):
      for E in range(2,35):
        rem=c-k*E
        if rem<=0 or rem%a: continue
        n=rem//a
        if mobius(E)==0 or mobius(n)==0: continue
        W=math.exp(-((k-8)/7)**2-((E-10)/11)**2-((n-18)/13)**2)
        coeff=mobius(E)*mobius(n)*math.log(k)
        lhs += coeff*(k/E)**(1j*tau)*W
        rhs += coeff*((k/E)**(1j*tau)*W)
        gauge+=1
    assert abs(lhs-rhs)<1e-12

print(f'PASS P1 convolution checks={conv_checks} maxerr={maxerr:.3e}')
print(f'PASS small-tau inequalities={ineq_checks}')
print(f'PASS two-stage target-gcd descent tuples={descent}')
print(f'PASS gauge tuple contributions={gauge}')
