from math import log, gcd
from collections import defaultdict

R=7
Q=64
D=42
N=420

primes=[2,3,5,7]

def prime_powers():
    ans=[]
    for p in primes:
        q=p
        while q<=Q:
            ans.append((q,p))
            q*=p
    return sorted(ans)

def squarefree_ds():
    ans=[]
    for d in range(1,D+1):
        ok=True
        n=d
        for p in primes:
            e=0
            while n%p==0:
                e+=1;n//=p
            if e>1: ok=False
        if n!=1: ok=False
        if ok: ans.append(d)
    return ans

qs=prime_powers(); ds=squarefree_ds()

# multiplicity/l1 audit for all small t
checks=0
max_ratio=0.0
for t in range(1,61):
    groups=defaultdict(list)
    for q,p in qs:
        for d in ds:
            z=q*d
            g=gcd(z,t)
            A=z//g
            groups[A].append((g,z,q,p,d))
    for A,items in groups.items():
        l1=sum(log(p) for g,z,q,p,d in items)
        rhs=0.0
        for g in sorted({g for g,_,_,_,_ in items}):
            z=A*g
            rhs += 2*log(z) if z>1 else 0.0
        if l1>rhs+1e-12:
            raise AssertionError((t,A,l1,rhs,items))
        if rhs>0: max_ratio=max(max_ratio,l1/rhs)
        # For fixed (A,g), z is fixed; hence residue/endpoint depend only on A,g.
        for g in {g for g,_,_,_,_ in items}:
            zs={z for gg,z,_,_,_ in items if gg==g}
            if zs!={A*g}: raise AssertionError((t,A,g,zs))
        checks+=1

# Explicit endpoint-variation witness: same A, different g.
t=6; A=5; Nw=60
w=[]
for g in [1,2,3,6]:
    z=A*g
    if gcd(z,t)==g and Nw%g==0:
        B=t//g; C=Nw//g
        # inverse of B mod A
        inv=pow(B,-1,A)
        residue=(C*inv)%A
        Y=(Nw-z)/t
        w.append((g,z,residue,Y))
if len({row[3] for row in w})<2:
    raise AssertionError(w)

# exact direct vs repaired (A,g) regrouping for toy main sum with lambda_d=mu(d)
def mob_sqfree(d):
    cnt=0;n=d
    for p in primes:
        if n%p==0:
            n//=p;cnt+=1
    return -1 if cnt%2 else 1

def direct(t,N):
    total=0.0
    for q,p in qs:
        for d in ds:
            lam=mob_sqfree(d)
            z=q*d
            k=1
            while z*k+t<=N:
                rem=N-z*k
                if rem%t==0:
                    m=rem//t
                    # small toy Mobius, brute factor
                    mm=m; mu=1
                    for r in range(2,int(mm**0.5)+1):
                        if mm%(r*r)==0: mu=0; break
                    if mu:
                        # compute omega by trial division
                        nn=mm; om=0; rr=2
                        while rr*rr<=nn:
                            if nn%rr==0:
                                om+=1
                                while nn%rr==0: nn//=rr
                            rr+=1
                        if nn>1: om+=1
                        mu=-1 if om%2 else 1
                    total += log(p)*lam*mu
                k+=1
    return total

def regroup(t,N):
    grouped=defaultdict(float)
    for q,p in qs:
        for d in ds:
            z=q*d; g=gcd(z,t); A=z//g
            grouped[(A,g)] += log(p)*mob_sqfree(d)
    total=0.0
    for (A,g),coef in grouped.items():
        if N%g: continue
        z=A*g; B=t//g; C=N//g
        inv=pow(B,-1,A) if A>1 else 0
        residue=(C*inv)%A if A>1 else 0
        Y=(N-z)//t
        if Y<1: continue
        sm=0
        for m in range(1,Y+1):
            if A>1 and m%A!=residue: continue
            mm=m
            # brute mobius
            mu=1; nn=mm; om=0; r=2
            square=False
            while r*r<=nn:
                if nn%(r*r)==0: square=True; break
                if nn%r==0:
                    om+=1
                    while nn%r==0: nn//=r
                r+=1
            if square: mu=0
            else:
                if nn>1: om+=1
                mu=-1 if om%2 else 1
            sm+=mu
        total += coef*sm
    return total

for t in [1,2,3,4,6,10,12,18,30]:
    for NN in [120,180,240]:
        a=direct(t,NN); b=regroup(t,NN)
        if abs(a-b)>1e-9: raise AssertionError((t,NN,a,b))

print(f'multiplicity L1 bound: PASS ({checks} (t,A) groups; max ratio {max_ratio:.4f})')
print('same-A endpoint variation witness:', w)
print('direct vs repaired (A,g) regrouping: PASS')
print('overlap example z=12, base p=2 decompositions:', [(q,d) for q,p in qs for d in ds if p==2 and q*d==12])
