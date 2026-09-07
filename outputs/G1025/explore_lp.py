from itertools import product
import numpy as np
from scipy.optimize import linprog, minimize_scalar
K=7/32
ASSIGN=list(product(range(3), repeat=2)) # positions of s,v among A,B,C

def theta1(t):
    return min((1+t)/2,(32-34*t)/39,57/64-1.5*t)

def lpmax(s,v,nu,assign):
    base=[0.0,0.0,0.0]
    base[assign[0]]+=s; base[assign[1]]+=v
    # variables A,B,C maximize A+B+C
    Aub=[]; bub=[]
    Aub.append([1,0,0]); bub.append(nu)
    Aub.append([0,1,2]); bub.append(1-2*nu)
    Aub.append([1,5,2]); bub.append(2-K-nu)
    # 2K(nu+C-B)+nu+A+5B+2C <=2
    Aub.append([1,5-2*K,2+2*K]); bub.append(2-(1+2*K)*nu)
    bounds=[(base[i],None) for i in range(3)]
    res=linprog([-1,-1,-1],A_ub=np.array(Aub),b_ub=np.array(bub),bounds=bounds,method='highs')
    return -res.fun if res.success else -1e9

def M(s,v,nu):
    vals=[lpmax(s,v,nu,a) for a in ASSIGN]
    j=int(np.argmax(vals))
    return vals[j], ASSIGN[j]

def uniform_level(s,v, ngrid=1001):
    # grid then bounded local minimization of envelope around candidates
    nus=np.linspace(1e-8,1/3-1e-8,ngrid)
    vals=np.array([M(s,v,x)[0] for x in nus])
    # cap 2/3 no-medium later
    i=int(np.argmin(vals)); best=(vals[i],nus[i],M(s,v,nus[i])[1])
    # refine intervals around local minima and assignment-switch cusps via scalar minimization of envelope
    cand=set([i])
    for j in range(1,ngrid-1):
        if vals[j]<=vals[j-1] and vals[j]<=vals[j+1]: cand.add(j)
    for j in cand:
        lo=nus[max(0,j-2)]; hi=nus[min(ngrid-1,j+2)]
        r=minimize_scalar(lambda x:M(s,v,x)[0],bounds=(lo,hi),method='bounded',options={'xatol':1e-13})
        vv=M(s,v,r.x)
        if r.fun<best[0]: best=(r.fun,r.x,vv[1])
    return min(best[0],2/3), best

if __name__=='__main__':
    for s,v in [(0.112,0.03),(0.112,0.08),(0.12,0.05),(0.14,0.05),(0.16,0.03),(0.18,0.01),(0.197,0.1945),(0.12,0.1004)]:
        th=uniform_level(s,v,401)
        print(s,v,'old',theta1(s),'uniform',th)
