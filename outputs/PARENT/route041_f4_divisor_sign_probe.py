from fractions import Fraction
from itertools import combinations

def coeff(xs, cut=Fraction(1,2)):
    r=len(xs); c=Fraction(0)
    for mask in range(1,1<<r):
        s=sum((xs[i] for i in range(r) if mask>>i&1), Fraction(0))
        if s>cut:
            mu=-1 if (mask.bit_count()%2) else 1
            c += mu*s
    return c

def scan(r,den=40,total_eq=True):
    vals=[]; neg=[]; zero=[]; pos=[]
    # ordered positive grid xi >=1/den; sum=1 exactly
    def rec(prefix,last,remain,nleft):
        if nleft==1:
            a=remain
            if a<last: return
            xs=tuple(Fraction(v,den) for v in prefix+[a])
            c=coeff(xs)
            vals.append((c,xs))
            (neg if c<0 else zero if c==0 else pos).append((c,xs))
            return
        for a in range(last, remain//nleft+1):
            rec(prefix+[a],a,remain-a,nleft-1)
    rec([],1,den,r)
    return vals,neg,zero,pos

for r in range(2,8):
    vals,neg,zero,pos=scan(r,40)
    print('r',r,'total',len(vals),'neg',len(neg),'zero',len(zero),'pos',len(pos))
    if neg:
        print('  most negative',min(neg,key=lambda z:z[0]))
        print('  first neg',neg[:8])
    if zero: print('  first zero',zero[:5])
    if pos: print('  min positive',min(pos,key=lambda z:z[0]))

# Focus r=4 and characterize by number of singleton/pair sums above half.
vals,neg,zero,pos=scan(4,80)
from collections import defaultdict
cats=defaultdict(lambda:[0,0,0,[]])
for c,xs in vals:
    n_single=sum(x>Fraction(1,2) for x in xs)
    n_pair=sum(xs[i]+xs[j]>Fraction(1,2) for i,j in combinations(range(4),2))
    key=(n_single,n_pair)
    cats[key][0]+=1
    if c<0: cats[key][1]+=1
    elif c==0: cats[key][2]+=1
    if len(cats[key][3])<3: cats[key][3].append((c,xs))
print('\nr=4 categories den80:')
for k,v in sorted(cats.items()): print(k,'tot/neg/zero',v[:3],'examples',v[3])
