from math import log

# Finite bookkeeping check only: verifies the exact inclusion-exclusion partition
# and sign split for arbitrary positive replacement S for mathfrak S(N).

def mobius_sieve(n):
    mu=[1]*(n+1)
    isprime=[True]*(n+1)
    primes=[]
    mu[0]=0
    for i in range(2,n+1):
        if isprime[i]:
            primes.append(i); mu[i]=-1
        for p in primes:
            if i*p>n: break
            isprime[i*p]=False
            if i%p==0:
                mu[i*p]=0; break
            mu[i*p]=-mu[i]
    return mu

def check(N,R,S=2.375):
    mu=mobius_sieve(N)
    T=La=Lc=LL=HH=Hp=Hm=0.0
    for a in range(1,N+1):
      if mu[a]==0: continue
      for c in range(1,N+1):
        if mu[c]==0: continue
        # solve ab+cd=N by enumerating d; finite diagnostic only
        maxd=(N-a)//c
        for d in range(1,maxd+1):
          rem=N-c*d
          if rem<=0 or rem%a: continue
          b=rem//a
          if b<1: continue
          G=S if d==1 else log(d)
          w=mu[a]*mu[c]*log(b)*G
          T+=w
          if a<=R: La+=w
          if c<=R: Lc+=w
          if a<=R and c<=R: LL+=w
          if a>R and c>R:
              HH+=w
              if mu[a]*mu[c]>0: Hp+=w
              elif mu[a]*mu[c]<0: Hm+=-w
    U=La+Lc-LL
    tol=1e-9*max(1,abs(T),abs(U),abs(HH))
    assert abs(T-(U+HH))<tol, (N,R,T,U,HH)
    assert abs(HH-(Hp-Hm))<tol, (N,R,HH,Hp,Hm)
    return N,R,T,U,HH,Hp,Hm

if __name__=='__main__':
    for N in [30,60,90,120,180]:
        for R in [2,3,5,7]:
            if R<N:
                print(check(N,R))
    print('route100 finite partition/sign checks: PASS')
