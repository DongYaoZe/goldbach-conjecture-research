from fractions import Fraction
from itertools import combinations

def coeff(xs):
    c=Fraction(0); r=len(xs)
    for mask in range(1,1<<r):
        s=sum((xs[i] for i in range(r) if mask>>i&1),Fraction(0))
        if s>=Fraction(1,2):
            c += (-1 if mask.bit_count()%2 else 1)*s
    return c

def scan(r,den=40):
    vals=[]; neg=[]; zero=[]; pos=[]
    def rec(pre,last,rem,k):
        if k==1:
            if rem<last:return
            xs=tuple(Fraction(v,den) for v in pre+[rem]); c=coeff(xs)
            vals.append((c,xs)); (neg if c<0 else zero if c==0 else pos).append((c,xs)); return
        for a in range(last,rem//k+1): rec(pre+[a],a,rem-a,k-1)
    rec([],1,den,r);return vals,neg,zero,pos
for r in range(2,6):
    vals,neg,zero,pos=scan(r)
    print('r',r,'total',len(vals),'neg',len(neg),'zero',len(zero),'pos',len(pos))
    if neg: print(' most negative',min(neg,key=lambda z:z[0]),'first',neg[:8])
    if pos: print(' min positive',min(pos,key=lambda z:z[0]))
print('r4 named')
for xs in [(18,18,32,32),(20,20,30,30),(25,25,25,25),(13,16,21,50),(12,12,38,38),(10,20,30,40)]:
    q=tuple(Fraction(a,100) for a in xs); print(xs,coeff(q))
vals,*_=scan(4); from collections import defaultdict
cats=defaultdict(lambda:[0,0,0,[]])
for c,xs in vals:
    ns=sum(x>=Fraction(1,2) for x in xs)
    np=sum(xs[i]+xs[j]>=Fraction(1,2) for i,j in combinations(range(4),2))
    v=cats[(ns,np)]; v[0]+=1; v[1]+=int(c<0); v[2]+=int(c==0)
    if len(v[3])<4:v[3].append((c,xs))
for k,v in sorted(cats.items()):print('cat',k,'tot/neg/zero',v[:3],'ex',v[3])
