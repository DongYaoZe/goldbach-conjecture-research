import math
from scipy.integrate import solve_ivp
segments=[]
def hist(s):
    if s<=2: return (1.0,0.0)
    if s<=3: return (1.0,math.log(s-1.0))
    idx=int(math.floor(s))-3
    if abs(s-round(s))<1e-12 and s>=4: idx-=1
    idx=max(0,min(idx,len(segments)-1))
    return tuple(segments[idx].sol(s))
for n in range(3,101):
    y0=(1.0,math.log(2.0)) if n==3 else hist(float(n))
    def rhs(t,y):
        z=hist(t-1.0)
        return [z[1]/(t-1.0), z[0]/(t-1.0)]
    sol=solve_ivp(rhs,(n,n+1),y0,rtol=2e-12,atol=2e-14,method='DOP853',dense_output=True,max_step=.1)
    segments.append(sol)
def Phi(u):
    if u<=3:return 1/u
    idx=int(math.floor(u))-3
    if abs(u-round(u))<1e-12:idx-=1
    idx=max(0,min(idx,len(segments)-1))
    return segments[idx].sol(u)[0]/u
for u in [3,4,5,6,8,10,20,50,100]:print(u,Phi(u))
print('limit',1/(2*math.exp(0.5772156649015329)))
