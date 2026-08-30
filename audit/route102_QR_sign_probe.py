from math import log

def mobius(n):
    mu=[0]*(n+1);mu[1]=1;ps=[];comp=[False]*(n+1)
    for i in range(2,n+1):
        if not comp[i]:ps.append(i);mu[i]=-1
        for p in ps:
            if i*p>n:break
            comp[i*p]=True
            if i%p==0:mu[i*p]=0;break
            mu[i*p]=-mu[i]
    return mu

def divs(n):return [d for d in range(1,n+1) if n%d==0]
def Q(mu,R,n):return sum(mu[a]*log(n/a) for a in divs(n) if a>R)
def M(mu,R,n):return sum(mu[d] for d in divs(n) if d<=R)
N=3000;mu=mobius(N)
for R in [1,2,3,5,7,10,17,30,50,100]:
    pos=[];neg=[];zero=[]
    for n in range(2,N+1):
        q=Q(mu,R,n)
        if q>1e-10:pos.append((n,q,M(mu,R,n)))
        elif q<-1e-10:neg.append((n,q,M(mu,R,n)))
        else:zero.append(n)
    print('R',R,'pos',len(pos),'neg',len(neg),'zero',len(zero),'firstpos',pos[:8],'firstneg',neg[:4])
