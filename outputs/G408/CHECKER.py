from math import gcd

def mobius(n):
    x=n; mu=1; p=2
    while p*p<=x:
        if x%p==0:
            x//=p; mu=-mu
            if x%p==0:return 0
            while x%p==0:x//=p
        p+=1
    if x>1:mu=-mu
    return mu

def isprime(n):
    return n>=2 and all(n%p for p in range(2,int(n**.5)+1))

cnt=0
for N in range(20,141,2):
  for p in [x for x in range(2,12) if isprime(x)]:
    for e in range(1,4):
      pe=p**e
      for h in range(1,20):
        A=pe*h
        for v in range(1,25):
          if mobius(v)==0 or gcd(v,p)>1: continue
          q=A*v
          if q>=N: continue
          for d in range(1,N):
            if mobius(d)==0: continue
            for m in range(1,N//q+1):
              if mobius(m)==0: continue
              rem=N-q*m
              if rem<=0 or rem%d: continue
              k=rem//d
              g=gcd(d,m); D=d//g; n=m//g
              assert gcd(D,n)==1 and gcd(g,D)==1 and gcd(g,n)==1
              assert N%g==0
              M0=N//g
              F=gcd(D,A)
              assert M0%F==0
              D1=D//F; M1=M0//F
              H=gcd(D1,M1)
              assert v%H==0
              E=D1//H; w=v//H; C=M1//H; A0=A//F
              assert gcd(A0,E)==gcd(n,E)==gcd(C,E)==gcd(w,E)==1
              assert E*k+A0*n*w==C
              # second gcd layer
              T=gcd(g,A)
              assert T==gcd(g,A0)  # F is coprime to g
              g1=g//T
              assert gcd(g1,A)==1 and gcd(g1,H)==1 and gcd(g1,E)==1
              J=gcd(g1,w)
              assert w%J==0
              u=w//J; G=g1//J
              assert gcd(u,J)==1 and gcd(u,G)==1 and gcd(J,E)==1
              assert E*k+A0*n*J*u==C
              assert gcd(A0*n*J,E)==1 and gcd(C,E)==1
              actual=d//gcd(d,q)
              assert actual==G*E, ('mod',actual,G,E,N,p,e,h,v,d,m,k)
              assert gcd(D,q)==F*H
              assert gcd(g,q)==T*J
              lhs=mobius(v)*mobius(d)*mobius(m)
              rhs1=mobius(F)*mobius(E)*mobius(n)*mobius(w)
              rhs2=mobius(F)*mobius(E)*mobius(J)*mobius(n)*mobius(u)
              assert lhs==rhs1==rhs2, ('sign',lhs,rhs1,rhs2,N,p,e,h,v,d,m,k,F,H,E,J,u)
              assert gcd(u,p*H*g1)==1
              cnt+=1
print('OK fully normalized tuples',cnt)
