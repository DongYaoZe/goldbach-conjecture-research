from math import isqrt, log, gcd


def mobius(n):
    m=n; mu=1; p=2
    while p*p<=m:
        if m%p==0:
            m//=p; mu=-mu
            if m%p==0:return 0
            while m%p==0:m//=p
        p+=1
    if m>1:mu=-mu
    return mu

def von_mangoldt(n):
    for p in range(2,n+1):
        # primality
        if any(p%d==0 for d in range(2,isqrt(p)+1)): continue
        x=p
        while x<n: x*=p
        if x==n:return log(p)
    return 0.0

def test_regroup(B,C,U,Ns,Ks,Es):
    direct=0.0
    for u in U:
      for n in Ns:
       for k in Ks:
        for E in Es:
         if k*E+B*u*n==C:
          direct += mobius(u)*mobius(n)*mobius(E)*log(k)
    A={}
    for u in U:
      for n in Ns:
       r=u*n; A[r]=A.get(r,0)+mobius(u)*mobius(n)
    G={}
    for k in Ks:
      for E in Es:
       m=k*E; G[m]=G.get(m,0)+mobius(E)*log(k)
    regroup=sum(ar*G.get(C-B*r,0.0) for r,ar in A.items())
    assert abs(direct-regroup)<1e-10,(B,C,direct,regroup)
    # Every contributing m is in the fixed target residue class mod B.
    for r,ar in A.items():
      m=C-B*r
      if ar and G.get(m,0): assert (m-C)%B==0
    return direct

for B in [1,2,3,5]:
  for C in [60,72,90,105,120]:
    test_regroup(B,C,range(2,12),range(2,18),range(2,14),range(2,14))
print('PASS outer-product regrouping and fixed-residue support')

# Unrestricted convolution sum_{kE=m} mu(E) log k = Lambda(m)
for m in range(2,400):
    lhs=sum(mobius(E)*log(m//E) for E in range(1,m+1) if m%E==0)
    rhs=von_mangoldt(m)
    assert abs(lhs-rhs)<1e-10,(m,lhs,rhs)
print('PASS unrestricted mu*log = Lambda through m<400')

# Generic fixed-d slope-length algebra (scale identity only).
# a=Bu/d, b=k/d, K=BXY/Q, T=Qd/(BX), hence aT=Q*(u/X), bT=Y*(k/K).
for B in [2,6,10]:
 for X in [5,9]:
  for Y in [21,30]:
   for Q in [7,11]:
    K=B*X*Y/Q
    for ufac,kfac in [(1,1),(1.2,.8),(.8,1.1)]:
      u=X*ufac; k=K*kfac; d=2
      a=B*u/d; b=k/d; T=Q*d/(B*X)
      assert abs(a*T-Q*ufac)<1e-9
      assert abs(b*T-Y*kfac)<1e-9
print('PASS fixed-d slope/length scale identities')
