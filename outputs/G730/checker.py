from math import gcd
from fractions import Fraction


def squarefree(n):
    n=abs(n)
    p=2
    while p*p<=n:
        if n%(p*p)==0:
            return False
        p+=1
    return True


def liouville(n):
    n=abs(n)
    if n==0:
        raise ValueError
    parity=0
    p=2
    while p*p<=n:
        while n%p==0:
            n//=p
            parity^=1
        p+=1
    if n>1:
        parity^=1
    return -1 if parity else 1


def inv(a,m):
    return pow(a,-1,m)

cases=0
phase_cases=0
onecount_cases=0
for g in range(1,7):
  for h in range(1,7):
    if gcd(g,h)!=1: continue
    for a in range(1,8):
      if gcd(a,g)!=1: continue
      for k in range(1,10):
        for s in range(1,6):
          for X in range(1,30):
            Xp=X+a*h*s
            if gcd(X,Xp)!=1: continue
            if gcd(a*h,g*Xp)!=1: continue
            for Yp in range(1,40):
              Y=Yp+k*g*s
              c2=k*g*Xp+a*h*Yp
              # Physical endpoints.
              E,E2=g*X,g*Xp
              n,n2=h*Y,h*Yp
              if not all(squarefree(z) for z in (E,E2,n,n2)): continue
              if gcd(E,n)!=1 or gcd(E2,n2)!=1: continue
              if k*g*X+a*h*Y != c2: raise AssertionError('endpoint')
              M=X*Yp
              if M+c2*s != Xp*Y: raise AssertionError('determinant')
              if liouville(M)*liouville(M+c2*s) != liouville(X)*liouville(Xp)*liouville(Y)*liouville(Yp):
                  raise AssertionError('lambda compression')
              # Exact divisor-pair / quotient selector.
              if M%X: raise AssertionError('X|M')
              if (M+c2*s)%Xp: raise AssertionError("X'|M+c2s")
              B=g*Xp
              b=(c2*inv(a*h,B))%B
              if Yp%B != b: raise AssertionError('single AP selector')
              Q=g*X*Xp
              R=(X*b)%Q
              if M%Q != R: raise AssertionError('M AP selector')
              # The apparent long reciprocal phase collapses on X'-X=ahs.
              if (s*inv(X,Xp)+inv(a*h,Xp))%Xp != 0:
                  raise AssertionError('s/X collapse')
              for ell in range(-4,5):
                  # e_Q(-ell R) = e_{gX'}(-ell b), checked as rationals mod 1.
                  f1=Fraction(-ell*R,Q)
                  f2=Fraction(-ell*b,B)
                  if (f1-f2).denominator != 1:
                      raise AssertionError('phase reduction')
                  A=a*h
                  # additive reciprocity: inv(A,B)/B + inv(B,A)/A = integer + 1/(AB)
                  lhs=Fraction(inv(A,B),B)+Fraction(inv(B,A),A)-Fraction(1,A*B)
                  if lhs.denominator != 1:
                      raise AssertionError('additive reciprocity')
                  # Hence -inv(A,B)/B == inv(B,A)/A - 1/(AB) mod 1.
                  r1=Fraction(-ell*c2*inv(A,B),B)
                  r2=Fraction(ell*c2*inv(B,A),A)-Fraction(ell*c2,A*B)
                  if (r1-r2).denominator != 1:
                      raise AssertionError('reciprocal short-modulus phase')
                  phase_cases+=1
              # One-count reconstruction from the single AP residue.
              kk=(c2-a*h*Yp)//(g*Xp)
              if kk!=k: raise AssertionError('k reconstruction')
              YY=Yp+kk*g*s
              if YY!=Y: raise AssertionError('Y reconstruction')
              onecount_cases+=1
              cases+=1

print('PHYSICAL_SELECTOR_CASES',cases)
print('FOURIER_RECIPROCITY_CASES',phase_cases)
print('ONECOUNT_RECONSTRUCTIONS',onecount_cases)
print('ALL_G730_DIAGNOSTICS_PASSED')
