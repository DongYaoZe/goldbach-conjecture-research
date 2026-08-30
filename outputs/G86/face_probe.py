import math
from itertools import combinations

def divisors_squarefree(ps):
    out=[1]
    for p in ps: out += [d*p for d in list(out)]
    return sorted(out)
def mu_sf(d, ps):
    if d==1: return 1
    r=0
    for p in ps:
        if d%p==0: r+=1
    return -1 if r%2 else 1

def H(ps, alpha):
    return sum(-mu_sf(d,ps)*math.log(d) for d in divisors_squarefree(ps) if d>alpha)

def pface(Aps,p,alpha):
    ps=Aps+[p]
    return sum(-mu_sf(p*e,ps)*math.log(p*e) for e in divisors_squarefree(Aps) if p*e>alpha)

for Aps,p,alpha in [([11,13],107,100),([7,11],107,100),([13],107,100)]:
    A=math.prod(Aps)
    print('Aps=',Aps,'A=',A,'p=',p,'alpha=',alpha)
    print('  p-face=',pface(Aps,p,alpha))
    print('  H(pA)=',H(Aps+[p],alpha),'H(A)=',H(Aps,alpha),'difference=',H(Aps+[p],alpha)-H(Aps,alpha))
    print()
