from fractions import Fraction as F
from itertools import combinations
from math import gcd

# G576 exact checker: independent strict-M1 LP, factor/box identities,
# column-exception witness, and gcd-layer count algebra.

# ------------------------------------------------------------------
# 1. Closed strict-M1 three-prime polytope in variables (beta,tau,s1).
# s2 = beta-tau-s1; K exponent kappa=tau+s1-1/2.
# ------------------------------------------------------------------
ineq = []
def add(a,b,name):
    ineq.append((tuple(map(F,a)), F(b), name))
add([-3,-1,0], -2, 'tau>=m-')
add([-4, 1,0], -2, 'tau<=m+')
add([-1, 1,1],  0, 's2>=0')
add([ 1,-1,-2], 0, 's2<=s1')
add([-3, 0,1], F(-3,2), 's1<=tinycap')
add([-2,-1,-1],F(-3,2), 's2<=tinycap')
add([ 0, 0,-1], 0, 's1>=0')
add([ 0,-1,-1],F(-1,2), 'kappa>=0')
add([-1, 0,0], F(-4,7), 'beta>=4/7')
add([ 1, 0,0], F(7,12), 'beta<=7/12')

def det3(M):
    a,b,c=M[0]; d,e,f=M[1]; g,h,i=M[2]
    return a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g)

def solve3(rows,rhs):
    D=det3(rows)
    if D==0: return None
    out=[]
    for j in range(3):
        M=[list(r) for r in rows]
        for i in range(3): M[i][j]=rhs[i]
        out.append(det3(M)/D)
    return tuple(out)

def feasible(x):
    return all(sum(a[i]*x[i] for i in range(3)) <= b for a,b,_ in ineq)

verts=set()
for idxs in combinations(range(len(ineq)),3):
    x=solve3([ineq[i][0] for i in idxs],[ineq[i][1] for i in idxs])
    if x is not None and feasible(x): verts.add(x)

vals=[]
for beta,tau,s1 in verts:
    s2=beta-tau-s1
    kap=tau+s1-F(1,2)
    eP=1-tau-2*s1
    eT=1-2*tau-s1
    vals.append((eP,eT,beta,tau,s1,s2,kap))
assert min(v[0] for v in vals)==F(1,6)
assert min(v[1] for v in vals)==F(1,12)
# hostile closure witness
assert (F(1,6),F(1,12),F(7,12),F(1,3),F(1,4),F(0),F(1,12)) in vals

# Exact margin decompositions used in RESULT.
for den in range(60,181):
    for bn in range(1,den):
        beta=F(bn,den)
        if not (F(4,7)<beta<F(7,12)): continue
        cap=3*beta-F(3,2)
        mplus=4*beta-2
        # sample rational tau,s1 respecting the full polytope
        for tn in range(1,den):
            tau=F(tn,den)
            if not (2-3*beta<tau<mplus): continue
            for sn in range(1,den):
                s1=F(sn,den); s2=beta-tau-s1
                if not (0<s2<=s1<=cap): continue
                kap=tau+s1-F(1,2)
                if kap<0: continue
                eP=1-tau-2*s1
                eT=1-2*tau-s1
                rhsP=F(1,6)+10*(F(7,12)-beta)+(mplus-tau)+2*(cap-s1)
                rhsT=F(1,12)+11*(F(7,12)-beta)+2*(mplus-tau)+(cap-s1)
                assert eP==rhsP and eT==rhsT
                assert eP>F(1,6) and eT>F(1,12)

# ------------------------------------------------------------------
# 2. Exact size identities A/P = T1/K^2 and A/T1 = P/K^2.
# Exponent check: A exponent=1/2-kappa.
# ------------------------------------------------------------------
for eP,eT,beta,tau,s1,s2,kap in vals:
    expA=F(1,2)-kap
    assert expA-tau == eT       # A/P = T1/K^2
    assert expA-s1 == eP        # A/T1 = P/K^2
    assert F(1,2)-2*kap >= F(1,3) # A/K = Q/K^2 on closure

# ------------------------------------------------------------------
# 3. Literal column-uniqueness needs a target-forced r-overlap split.
# Counterexample: ell>K^2 but ell|r,N makes L_j divisible by ell for
# multiple j, even while ell does not divide q_j.
# ------------------------------------------------------------------
a=3; r=11; N=22; q0=1; b0=(N+q0*r)//a
assert b0==11 and gcd(a,r)==1
Kbox=3; ell=11
assert ell>Kbox*Kbox
hits=[]
for j in range(Kbox):
    q=q0+a*j; L=b0+r*j
    assert a*L-q*r==N
    if L%ell==0 and q%ell!=0:
        hits.append((j,q,L))
assert len(hits)>=2, hits
# Thus 'one j' is false unless ell does not divide r.  The exception is
# target-forced because ell divides both r and L => ell|N.
assert N%ell==0 and r%ell==0

# Row uniqueness is valid on the q-L unit face: one k residue mod ell.
for ell in [11,13,17]:
    q=7
    if gcd(q,ell)!=1: continue
    sols=[k for k in range(6) if (3+q*k)%ell==0]
    assert len(sols)<=1

# ------------------------------------------------------------------
# 4. Gcd-layer algebra from G560.
# R=A*K at the hostile top, e=(a,r).
# outer=(A/e)^2*K=AR/e^2, J=K*e,
# diag=ARK/e, trivial=ARK^2.
# ------------------------------------------------------------------
for A in [120,180,240]:
    for K in [2,3,5,6]:
        R=A*K
        for e in [1,2,3,4,5,6]:
            if A%e: continue
            outer=(A//e)*(A//e)*K
            J=K*e
            diag=outer*J
            triv=outer*J*J
            assert outer*e*e == A*R
            assert diag*e == A*R*K
            assert triv == A*R*K*K

# Target forcing is exact on every gcd fiber (indeed already before descent).
for a in range(1,8):
    for q in range(2,20):
        for r in range(1,10):
            for L in range(2,30):
                N0=a*L-q*r
                if N0==0: continue
                for ell in [2,3,5,7,11,13]:
                    if q%ell==0 and L%ell==0:
                        assert N0%ell==0

print('full M1 polytope vertices:', len(verts))
print('inf log_N(P/K^2)=1/6: PASS')
print('inf log_N(T1/K^2)=1/12: PASS')
print('exact compact-cell margin identities: PASS')
print('A/P=T1/K^2 and A/T1=P/K^2: PASS')
print('literal one-j claim needs target-forced r-overlap split: REPAIR WITNESS PASS')
print('row one-k unit-face claim: PASS')
print('gcd e-layer outer/diagonal/trivial count algebra: PASS')
print('common q-L prime is target-forced on every gcd fiber: PASS')
