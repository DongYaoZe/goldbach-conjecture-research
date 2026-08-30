from math import gcd, isqrt


def mobius(n: int) -> int:
    x=n; mu=1; p=2
    while p*p<=x:
        if x%p==0:
            x//=p; mu=-mu
            if x%p==0:
                return 0
            while x%p==0:
                x//=p
        p += 1 if p==2 else 2
    if x>1: mu=-mu
    return mu


def primes_upto(n):
    out=[]
    for x in range(2,n+1):
        ok=True
        for p in range(2,isqrt(x)+1):
            if x%p==0:
                ok=False; break
        if ok: out.append(x)
    return out


def min_prime_factor(n):
    if n<=1: return 10**9
    for p in range(2,isqrt(n)+1):
        if n%p==0: return p
    return n


def r_smooth(n,R):
    x=n
    for p in primes_upto(R):
        while x%p==0: x//=p
    return x==1

checked=0
short=long=cp=ncp=0
route144=0
route144_bad_subset=0
norm_bad=0
for R in (5,7,11):
  ps=primes_upto(R)
  for N in range(20,101,2):
    for p in ps:
      for e in (1,2,3):
        pe=p**e
        for h in range(1,31):
          if not r_smooth(h,R): continue
          A=pe*h
          for v in range(1,R+1):
            if not (R/p < v <= R): continue
            if gcd(v,p)!=1 or mobius(v)==0: continue
            q=A*v
            if q>=N: continue
            for d in range(1,31):
              if mobius(d)==0: continue
              for m in range(1,31):
                if mobius(m)==0: continue
                rem=N-q*m
                if rem<=0 or rem%d: continue
                k=rem//d
                if k<1: continue
                checked+=1
                g=gcd(d,m); D=d//g; n=m//g
                if gcd(D,n)!=1:
                    norm_bad+=1; continue
                if N%g:
                    norm_bad+=1; continue
                N0=N//g
                c=gcd(D,A)
                if N0%c:
                    norm_bad+=1; continue
                D0=D//c; A0=A//c; N1=N0//c
                r=gcd(D0,N1)
                if v%r:
                    norm_bad+=1; continue
                E=D0//r; N2=N1//r; w=v//r
                if gcd(E,A0*n*N2)!=1:
                    norm_bad+=1; continue
                aa=gcd(g,A0); G0=g//aa
                s=gcd(G0,w); u=w//s; G=G0//s
                if E*k + A0*n*s*u != N2:
                    norm_bad+=1; continue
                actual=d//gcd(d,q)
                if actual != G*E:
                    norm_bad+=1; continue
                if gcd(E,u)!=1:
                    norm_bad+=1; continue
                # theorem-facing residue check
                if E>1 and (A0*n*s*u-N2)%E != 0:
                    norm_bad+=1; continue
                if v*v < R: short+=1
                else: long+=1
                if gcd(d,q)==1:
                    cp+=1
                    if E!=D:
                        norm_bad+=1; continue
                else:
                    ncp+=1
                # Route144 sector is contained in coprime D=E=1, hence Route163 small-D for long V.
                if min_prime_factor(d)>R and m%d==0 and v*v>=R:
                    route144 += 1
                    if gcd(d,q)!=1 or D!=1 or E!=1:
                        route144_bad_subset += 1

print('normalized tuples checked', checked)
print('short', short, 'long', long, 'coprime', cp, 'noncoprime', ncp)
print('normalization failures', norm_bad)
print('Route144 tuples', route144, 'subset failures', route144_bad_subset)
assert checked>0 and norm_bad==0 and route144_bad_subset==0
print('PASS: G398/Route164 exact normalization and Route144 subset Route163 algebra verified')
