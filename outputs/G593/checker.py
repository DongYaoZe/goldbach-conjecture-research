from fractions import Fraction as F
from itertools import combinations

# G593 exact algebra diagnostics. Finite checks are not evidence for Goldbach.

def solve3(A,y):
    M=[list(map(F,row))+[F(rhs)] for row,rhs in zip(A,y)]
    for c in range(3):
        p=next((r for r in range(c,3) if M[r][c]),None)
        if p is None:
            return None
        M[c],M[p]=M[p],M[c]
        q=M[c][c]
        M[c]=[z/q for z in M[c]]
        for r in range(3):
            if r!=c and M[r][c]:
                f=M[r][c]
                M[r]=[M[r][j]-f*M[c][j] for j in range(4)]
    return tuple(M[i][-1] for i in range(3))

# Variables beta,tau,s1; s2=beta-tau-s1. Inequalities are expr>=0.
base={
 'beta>=4/7': ((F(1),0,0),-F(4,7)),
 'beta<=7/12': ((-F(1),0,0),F(7,12)),
 'tau>=m-': ((F(3),F(1),0),-F(2)),
 'tau<=m+': ((F(4),-F(1),0),-F(2)),
 's2>=0': ((F(1),-F(1),-F(1)),0),
 's2<=s1': ((-F(1),F(1),F(2)),0),
 's1<=cap': ((F(3),0,-F(1)),-F(3,2)),
}

def value(item,x):
    a,c=item
    return sum(F(ai)*xi for ai,xi in zip(a,x))+F(c)

def vertices(ineq):
    out=set()
    for ns in combinations(ineq,3):
        sol=solve3([ineq[n][0] for n in ns],[-F(ineq[n][1]) for n in ns])
        if sol is not None and all(value(it,sol)>=0 for it in ineq.values()):
            out.add(sol)
    return out

v_all=vertices(base)
high=dict(base)
high['kappa>=0']=((0,F(1),F(1)),-F(1,2))
v_high=vertices(high)
assert len(v_all)==6
assert len(v_high)==4
for V in (v_all,v_high):
    assert min(F(1)-t-2*s for b,t,s in V)==F(1,6)
    assert min(F(1)-2*t-s for b,t,s in V)==F(1,12)
assert (F(7,12),F(1,3),F(1,4)) in v_high

# Independent target-forced full-column witness.
def affine(a,c,N,q0,j,k):
    assert (q0*c+N)%a==0
    B0=(N+q0*c)//a
    q=q0+a*j
    r=c+a*k
    b=B0+q0*k+c*j+a*j*k
    assert a*b-q*r==N
    return q,r,b

a,c,N,q0,k,ell,K=3,2,10,1,1,5,2
hits=[]
for j in range(K):
    q,r,b=affine(a,c,N,q0,j,k)
    assert r%ell==0 and b%ell==0 and N%ell==0
    hits.append((q,b))
assert ell>K*K and len(hits)==2 and all(q%ell for q,b in hits)

# Reduced step a0, not physical a.
e,a0,ell=5,2,5
physical_a=e*a0
res=[(1+a0*j)%ell for j in range(ell)]
assert physical_a%ell==0 and a0%ell!=0 and len(set(res))==ell

# Exact gcd-layer count algebra at R=A*K (hostile top).
for A in [120,180,240]:
    for K in [2,3,5,6]:
        R=A*K
        for e in [1,2,3,4,5,6]:
            if A%e:
                continue
            outer=(A//e)*(A//e)*K
            J=K*e
            assert outer*e*e==A*R
            assert outer*J*e==A*R*K
            assert outer*J*J==A*R*K*K

print('G593 exact diagnostics PASS')
print('high-R closure vertices: 4; larger M1 closure vertices: 6')
print('inf P/K^2 exponent: 1/6')
print('inf T1/K^2 exponent: 1/12')
print('target-forced multi-j column witness: PASS')
print('reduced a0 step diagnostic: PASS')
print('gcd-layer outer/diagonal/trivial algebra: PASS')
