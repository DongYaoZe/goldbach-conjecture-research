import math

def factorint(n):
    n=abs(n)
    f={}
    p=2
    while p*p<=n:
        while n%p==0:
            f[p]=f.get(p,0)+1
            n//=p
        p += 1 if p==2 else 2
    if n>1:
        f[n]=f.get(n,0)+1
    return f

def liouville(n):
    assert n!=0
    return -1 if sum(factorint(n).values())%2 else 1

# 1. G729 reflection polynomial identity on many integral samples.
count=0
for c2 in range(20,55):
  for P in range(1,9):
    for x0 in range(2,2*c2-1):
      for t in range(-3,4):
        for s in range(1,4):
          a=x0-2*P*t
          b=2*c2-x0+2*P*t
          c=x0-2*P*(t+s)
          d=2*c2-x0+2*P*(t+s)
          if 0 in (a,b,c,d):
              continue
          B0=liouville(a)*liouville(b)
          B1=liouville(c)*liouville(d)
          Q=a*b*c*d
          assert B0*B1 == liouville(Q)
          count += 1

# 2. Route362 discriminant algebra from arbitrary physical X,Y,s.
disc=0
for a in range(1,7):
  for k in range(1,7):
    for g in range(1,5):
      for h in range(1,5):
        P=a*k*g*h
        for X in range(1,8):
          for Y in range(1,8):
            c2=k*g*X+a*h*Y
            for s in range(-3,4):
              Xp=X+a*h*s
              Yp=Y-k*g*s
              if Xp<=0 or Yp<=0: continue
              M=X*Yp
              z=k*g*X-a*h*Yp
              assert (c2-P*s)**2-4*P*M == z*z
              assert X*Yp-Xp*Y == -c2*s
              disc += 1

# 3. Sparse-shift density loss: restricting a positive full shift sum can cost P.
# Take a correlation profile supported entirely on multiples of 2P.
sparse=0
for P in range(1,25):
  H=200*P
  vals=[1 if h%(2*P)==0 else 0 for h in range(1,H+1)]
  full=sum(vals)/H
  sub=[vals[2*P*m-1] for m in range(1,H//(2*P)+1)]
  subavg=sum(sub)/len(sub)
  assert abs(subavg-(2*P)*full) < 1e-12
  sparse += 1

# 4. Existential sign change is compatible with near-maximal mean.
existence=0
for T in range(3,200):
    seq=[1]*(T-1)+[-1]
    assert 1 in seq and -1 in seq
    mean=sum(seq)/T
    assert abs(mean-(1-2/T))<1e-12
    existence += 1

# 5. Strict non-extremality can have only a one-unit deficit.
nonext=0
for T in range(2,200):
    S=T-1
    assert abs(S)<T
    assert (T-abs(S))==1
    nonext += 1

print(f'PASS reflection-polynomial identities={count}')
print(f'PASS discriminant/one-count identities={disc}')
print(f'PASS sparse-shift factor tests={sparse}')
print(f'PASS existential-sign toy tests={existence}')
print(f'PASS nonextremality-deficit toy tests={nonext}')
print('ALL G731 DIAGNOSTIC CHECKS PASSED')
