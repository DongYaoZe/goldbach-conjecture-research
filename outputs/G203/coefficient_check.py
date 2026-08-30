from collections import defaultdict
from math import isqrt


def is_prime(n):
    if n < 2: return False
    if n % 2 == 0: return n == 2
    p = 3
    while p*p <= n:
        if n % p == 0: return False
        p += 2
    return True


def mobius(n):
    m=n; s=0; p=2
    while p*p <= m:
        if m%p==0:
            m//=p; s+=1
            if m%p==0: return 0
            while m%p==0: m//=p
        p += 1 if p==2 else 2
    if m>1: s+=1
    return -1 if s%2 else 1


def tau3(n):
    # ordered triples abc=n
    c=0
    for a in range(1,n+1):
        if n%a: continue
        m=n//a
        for b in range(1,m+1):
            if m%b==0: c+=1
    return c

# Two different prime boxes remove ordering ambiguity; the same-box diagonal test is separate.
Q1=[p for p in range(5,12) if is_prime(p)]
Q2=[p for p in range(13,24) if is_prime(p)]
P1=[p for p in range(5,12) if is_prime(p)]
P2=[p for p in range(13,24) if is_prime(p)]
B=range(2,17)
D=range(2,17)

def wb(b): return b+1

def wd(d): return 2*d+1

A=defaultdict(int)
C=defaultdict(int)
for q1 in Q1:
    for q2 in Q2:
        a=q1*q2
        assert mobius(a)==1
        for b in B:
            A[a*b]+=wb(b)
for p1 in P1:
    for p2 in P2:
        c=p1*p2
        assert mobius(c)==1
        for d in D:
            C[c*d]+=wd(d)

# Direct six-variable sum versus grouped additive convolution for many targets.
for N in range(300,2200):
    direct=0
    for q1 in Q1:
      for q2 in Q2:
       for b in B:
        x=q1*q2*b
        for p1 in P1:
         for p2 in P2:
          for d in D:
           if x+p1*p2*d==N:
            direct += wb(b)*wd(d)
    grouped=sum(A[x]*C.get(N-x,0) for x in A)
    assert direct==grouped, (N,direct,grouped)

# Repeated prime factors are killed by the original Mobius coefficient.
for q in [p for p in range(5,24) if is_prime(p)]:
    assert mobius(q*q)==0

# Restricted prime-product coefficient is not tau_3, nor a scalar multiple of it.
positive=[x for x,v in A.items() if v]
assert positive
witness_pos=positive[0]
witness_zero=next(n for n in range(min(positive),max(positive)+1) if A.get(n,0)==0 and tau3(n)>0)
ratio1=(A[witness_pos],tau3(witness_pos))
# Find a second positive point with a different A/tau3 ratio.
witness_pos2=next(x for x in positive[1:] if A[x]*tau3(witness_pos)!=A[witness_pos]*tau3(x))
ratio2=(A[witness_pos2],tau3(witness_pos2))
print('PASS grouped additive identity for N=300..2199')
print('PASS repeated-prime semiprime diagonal has mu(q^2)=0')
print('restricted coefficient nonidentity witness:', witness_pos, ratio1, 'vs', witness_pos2, ratio2)
print('support mismatch witness A(x)=0<tau3(x):', witness_zero, tau3(witness_zero))
