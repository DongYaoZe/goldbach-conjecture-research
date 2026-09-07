"""G1025 diagnostic: exhaustive two-factor well-factorable source cells.

For fixed exposed prime exponents s>v>0 and desired total modulus exponent T,
the residual modified linear-sieve level is R=T-s-v. Ordinary well-factorability
lets us split that residual weight into two independent 1-bounded factors of
exponents r and R-r. To preserve the literal 1-bounded coefficient hypotheses
of Lichtman Prop. 5.2 without importing extra structure, place those two factors
in distinct Q1/Q2/Q3 source bins. The exposed primes may be assigned freely;
recoverability follows from ell>p>P+(residual).

For each assignment the four principal Prop. 5.2 inequalities are linear in
HB-medium exponent nu and residual split r. We project the feasible polygon to
an interval of nu, take the union over all assignments, and ask whether it covers
the full principal medium interval [0,1/3]. This is a diagnostic at zero source
epsilon; a proof must later add a fixed inward shrink.
"""
from itertools import product, permutations
import math
import numpy as np
from scipy.optimize import linprog, brentq

K=7/32
BINS=range(3)  # A,B,C
RES_PAIRS=list(permutations(BINS,2))  # residual factors in distinct bins
EXP_ASSIGN=list(product(BINS, repeat=2))  # bins for ell(s), p(v)


def theta(t):
    return min((1+t)/2,(32-34*t)/39,57/64-1.5*t)


def assignment_interval(s,v,T,res_pair,exp_assign,tol=1e-10):
    R=T-s-v
    if R < -tol:
        return None
    R=max(0.0,R)
    # bin exponents = c_i + q_i*r, where residual pair (i,j)
    c=np.zeros(3); q=np.zeros(3)
    c[exp_assign[0]] += s
    c[exp_assign[1]] += v
    i,j=res_pair
    q[i]+=1.0
    c[j]+=R; q[j]-=1.0
    # vars x=[nu,r]. A_ub x <= b_ub
    A=[]; b=[]
    # r in [0,R]
    A += [[0,-1],[0,1]]; b += [0,R]
    # nu in [0,1/3]
    A += [[-1,0],[1,0]]; b += [0,1/3]
    # P1 A < nu -> qA*r - nu <= -cA
    A.append([-1,q[0]]); b.append(-c[0])
    # P2 2nu+B+2C <=1
    A.append([2,q[1]+2*q[2]]); b.append(1-c[1]-2*c[2])
    # P3 K+nu+A+5B+2C <=2
    A.append([1,q[0]+5*q[1]+2*q[2]]); b.append(2-K-c[0]-5*c[1]-2*c[2])
    # P4 2K(nu+C-B)+nu+A+5B+2C <=2
    A.append([1+2*K, q[0]+(5-2*K)*q[1]+(2+2*K)*q[2]])
    b.append(2-c[0]-(5-2*K)*c[1]-(2+2*K)*c[2])
    A=np.array(A,float); b=np.array(b,float)
    bounds=[(None,None),(None,None)]
    lo=linprog([1,0],A_ub=A,b_ub=b,bounds=bounds,method='highs')
    if not lo.success: return None
    hi=linprog([-1,0],A_ub=A,b_ub=b,bounds=bounds,method='highs')
    if not hi.success: return None
    return max(0.0,lo.x[0]), min(1/3,hi.x[0])


def intervals(s,v,T):
    out=[]
    for rp in RES_PAIRS:
        for ea in EXP_ASSIGN:
            z=assignment_interval(s,v,T,rp,ea)
            if z is not None and z[1]>=z[0]-1e-9:
                out.append((z[0],z[1],rp,ea))
    return out


def merged_coverage(s,v,T,eps=2e-8,return_details=False):
    iv=sorted(intervals(s,v,T), key=lambda x:(x[0],-x[1]))
    target_lo=eps; target_hi=1/3-eps
    cur=target_lo; used=[]
    for a,b,*meta in iv:
        if b < cur-1e-8: continue
        if a > cur+1e-8: break
        if b>cur:
            cur=b; used.append((a,b,*meta))
        if cur>=target_hi-1e-8:
            return (True,used,iv) if return_details else True
    return (False,used,iv) if return_details else False


def max_level(s,v,lo=None,hi=0.625):
    if lo is None: lo=max(theta(s),s+v)
    if not merged_coverage(s,v,lo):
        return float('nan')
    if merged_coverage(s,v,hi): return hi
    # coverage empirically monotone in T in the relevant range; bracket boundary.
    return brentq(lambda T: (1.0 if merged_coverage(s,v,T) else -1.0),lo,hi,xtol=1e-10)


def report(s,v):
    old=theta(s)
    candidates={'old':old,'theta(s+v)':theta(s+v),'theta(v)':theta(v)}
    # binary search rather than discontinuous brentq
    lo=old
    if not merged_coverage(s,v,lo):
        print('WARNING old not covered',s,v,lo)
    hi=0.625
    for _ in range(42):
        mid=(lo+hi)/2
        if merged_coverage(s,v,mid): lo=mid
        else: hi=mid
    ok,used,alliv=merged_coverage(s,v,lo,return_details=True)
    print(f's={s:.9f} v={v:.9f} old={old:.12f} max2wf={lo:.12f} gainlevel={lo-old:.12g}',candidates)
    print(' cover pieces',[(round(a,7),round(b,7),rp,ea) for a,b,rp,ea in used])

if __name__=='__main__':
    pts=[
      (0.112,0.03),(0.112,0.08),(0.12,0.05),(0.14,0.05),(0.16,0.03),
      (0.18,0.01),(0.19,0.003),(0.194,0.001),(0.196,0.001),(0.197,0.001),
      (0.197,0.19),(0.197,0.1945),(0.12,0.075),(0.12,0.1004)
    ]
    for s,v in pts:
        report(s,v)
