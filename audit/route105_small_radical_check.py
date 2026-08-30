from math import prod

def mobius(n):
    mu=[0]*(n+1);mu[1]=1;ps=[];comp=[False]*(n+1)
    for i in range(2,n+1):
        if not comp[i]:ps.append(i);mu[i]=-1
        for p in ps:
            if i*p>n:break
            comp[i*p]=True
            if i%p==0:mu[i*p]=0;break
            mu[i*p]=-mu[i]
    return mu,ps

def divs(n):return [d for d in range(1,n+1) if n%d==0]
def M(mu,R,n):return sum(mu[d] for d in divs(n) if d<=R)
def smallrad(ps,R,n):
    s=1
    for p in ps:
        if p>R or p>n: break
        if n%p==0:s*=p
    return s

def B(mu,R,s):return sum(mu[d] for d in divs(s) if d<=R)
def check():
    MAX=1000;mu,ps=mobius(MAX)
    for R in [2,3,5,7,10,17,30,50,100]:
        for n in range(1,MAX+1):
            s=smallrad(ps,R,n)
            assert M(mu,R,n)==B(mu,R,s),(R,n,s,M(mu,R,n),B(mu,R,s))
            if s==1: assert M(mu,R,n)==1
            elif s<=R: assert M(mu,R,n)==0,(R,n,s,M(mu,R,n))
    print('route105 small-prime-radical support identities: PASS')
if __name__=='__main__':check()
