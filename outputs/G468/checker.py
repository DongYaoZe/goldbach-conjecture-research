from fractions import Fraction
from math import gcd


def mobius_sieve(n):
    mu=[1]*(n+1)
    prime=[True]*(n+1)
    mu[0]=0
    ps=[]
    lp=[0]*(n+1)
    mu[1]=1
    for i in range(2,n+1):
        if lp[i]==0:
            lp[i]=i; ps.append(i); mu[i]=-1
        for p in ps:
            if p>lp[i] or i*p>n: break
            lp[i*p]=p
            if i%p==0:
                mu[i*p]=0
            else:
                mu[i*p]=-mu[i]
    return mu


def inv(a,q):
    return pow(a,-1,q)


def Fval(a,b,c,d):
    return b*c*d + a*c*d - a*b*d - a*b*c


def is_perm(a,b,c,d):
    return (a==c and b==d) or (a==d and b==c)


def run(M,Q):
    ms=list(range(M,2*M))
    qs=list(range(Q,2*Q))
    mu=mobius_sieve(2*Q+10)

    # Direct signed Cayley energy.
    direct=0
    unsigned=0
    jq={}
    for q in qs:
        if mu[q]==0: continue
        cnt=0
        for a in ms:
          if gcd(a,q)!=1: continue
          ia=inv(a,q)
          for b in ms:
            if gcd(b,q)!=1: continue
            lhs=(ia+inv(b,q))%q
            for c in ms:
              if gcd(c,q)!=1: continue
              ic=inv(c,q)
              for d in ms:
                if gcd(d,q)!=1: continue
                if lhs==(ic+inv(d,q))%q:
                    cnt+=1
        jq[q]=cnt
        direct += mu[q]*cnt
        unsigned += cnt

    # Exact tuple/divisor reassembly, split F=0 / F!=0.
    rebuilt=diag=off=0
    diag_tuples=perm_tuples=nonperm_diag=0
    for a in ms:
      for b in ms:
       for c in ms:
        for d in ms:
          A=a*b*c*d
          F=Fval(a,b,c,d)
          if F==0:
              diag_tuples += 1
              if is_perm(a,b,c,d): perm_tuples += 1
              else: nonperm_diag += 1
          inner=0
          for q in qs:
              if mu[q]==0 or gcd(q,A)!=1: continue
              if F==0 or F%q==0:
                  inner += mu[q]
          rebuilt += inner
          if F==0: diag += inner
          else: off += inner

    # Exact permutation diagonal via 2 r_q^2-r_q.
    perm_signed=0
    perm_unsigned=0
    for q in qs:
        if mu[q]==0: continue
        r=sum(1 for m in ms if gcd(m,q)==1)
        pc=2*r*r-r
        perm_signed += mu[q]*pc
        perm_unsigned += pc

    assert rebuilt==direct
    assert diag+off==direct

    print(f'M={M} Q={Q} squarefree_q={len(jq)}')
    print('unsigned J sum',unsigned,'signed J sum',direct,'diag signed',diag,'off signed',off)
    print('rational diagonal tuples',diag_tuples,'permutation tuples',perm_tuples,'nonperm rational',nonperm_diag)
    print('permutation unsigned',perm_unsigned,'permutation signed',perm_signed)
    print('exact tuple/divisor reassembly PASS')


for M,Q in [(4,11),(5,17),(6,23),(10,29)]:
    run(M,Q)

beta=Fraction(7,12)
# Route200 P-exponent deficit at hostile top.
deltaP=Fraction(2,3)-Fraction(3,1)/(8*beta)
# If signed diagonal obtains Q^{-delta_q}, a fourth root gains
# P^{-delta_q/(8 beta)} because Q=P^{1/(2 beta)}.
deltaq=8*beta*deltaP
assert deltaP==Fraction(1,42)
assert deltaq==Fraction(1,9)
print('hostile top deficit in P exponent =',deltaP)
print('required formal signed-diagonal Q exponent delta_q =',deltaq)
print('check: Q^{-1/9} fourth-root gain = P^{-1/42} PASS')
