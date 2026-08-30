from math import isqrt, log


def primes_upto(n):
    sieve = [True] * (n + 1)
    sieve[:2] = [False, False]
    for p in range(2, isqrt(n) + 1):
        if sieve[p]:
            for j in range(p*p, n+1, p):
                sieve[j] = False
    return [p for p in range(2, n+1) if sieve[p]]


def mu(n):
    x=n; s=0; p=2
    while p*p<=x:
        if x%p==0:
            x//=p; s+=1
            if x%p==0: return 0
            while x%p==0: x//=p
        p+=1
    if x>1: s+=1
    return -1 if s%2 else 1


def pminus(n):
    if n==1: return 10**9
    p=2
    while p*p<=n:
        if n%p==0: return p
        p+=1
    return n


def smooth(n,R):
    x=n; p=2
    while p*p<=x:
        while x%p==0:
            if p>R: return False
            x//=p
        p+=1
    return x==1 or x<=R


def direct_tuples(N,R,Q):
    out=[]
    for p in primes_upto(R):
      pe=p
      while pe<=Q:
        for v in range(R//p+1,R+1):
          if not (p*v>R) or v*v<R or v%p==0 or mu(v)==0: continue
          for h in range(1,Q//(pe*v)+1):
            if not smooth(h,R): continue
            q=pe*v*h
            if q>Q: continue
            for d in range(1,N+1):
              if mu(d)==0 or pminus(d)<=R: continue
              # d and q are automatically coprime in this sector
              # Use B=0 finite diagnostic for the survivor inequality.
              if not (d*d*q>N): continue
              for m in range(d,N//q+1,d):
                if mu(m)==0: continue
                rem=N-q*m
                if rem<=0 or rem%d: continue
                k=rem//d
                out.append((p,pe,v,h,d,k,m,mu(d)*mu(m)))
        pe*=p
    return sorted(out)


def reparam_tuples(N,R,Q):
    out=[]
    for p in primes_upto(R):
      pe=p
      while pe<=Q:
        for v in range(R//p+1,R+1):
          if not (p*v>R) or v*v<R or v%p==0 or mu(v)==0: continue
          for h in range(1,Q//(pe*v)+1):
            if not smooth(h,R): continue
            q=pe*v*h
            if q>Q: continue
            for d in range(1,N+1):
              if N%d or mu(d)==0 or pminus(d)<=R: continue
              if not (d*d*q>N): continue
              Nd=N//d
              for n in range(1,Nd//q+1):
                if mu(n)==0 or __import__('math').gcd(d,n)!=1: continue
                k=Nd-q*n
                if k<=0: continue
                m=d*n
                # Exact sign cancellation in the d|m sector.
                assert mu(d)*mu(m)==mu(n)
                out.append((p,pe,v,h,d,k,m,mu(n)))
        pe*=p
    return sorted(out)


checks=0
for R in (3,5,7,11):
    for N in range(20,121,2):
        Q=min(N-1, R**3)
        a=direct_tuples(N,R,Q)
        b=reparam_tuples(N,R,Q)
        if a!=b:
            print('FAIL',R,N,len(a),len(b))
            onlya=[x for x in a if x not in b][:3]
            onlyb=[x for x in b if x not in a][:3]
            print('only direct',onlya,'only reparam',onlyb)
            raise SystemExit(1)
        checks+=1
print(f'OK: exact d|m rough-sector reparameterization/sign checked on {checks} (R,N) pairs')
