from fractions import Fraction
import cmath

def rank_frac(M):
    A=[[Fraction(x) for x in row] for row in M]
    m,n=len(A),len(A[0]); r=0
    for c in range(n):
        piv=next((i for i in range(r,m) if A[i][c]),None)
        if piv is None: continue
        A[r],A[piv]=A[piv],A[r]
        z=A[r][c]; A[r]=[x/z for x in A[r]]
        for i in range(m):
            if i!=r and A[i][c]:
                z=A[i][c]; A[i]=[A[i][j]-z*A[r][j] for j in range(n)]
        r+=1
        if r==m: break
    return r

def kron(A,B):
    return [[A[i][j]*B[u][v] for j in range(len(A[0])) for v in range(len(B[0]))]
            for i in range(len(A)) for u in range(len(B))]

# p^2 Cauchy feature vectors from two legitimate tempered spherical GL2 local parameters:
# alpha=(i,-i): (s_(2),s_(1,1))=(-1,1)
# beta=(e^{i pi/6},e^{-i pi/6}): (2,1)
U=[[-1,1],[2,1]]
K=[[sum(U[i][a]*U[j][a] for a in range(2)) for j in range(2)] for i in range(2)]
KK=kron(K,K)
print('side_gram=',K,'rank=',rank_frac(K),'det=',K[0][0]*K[1][1]-K[0][1]*K[1][0])
print('product_gram_rank=',rank_frac(KK))
assert rank_frac(K)==2 and rank_frac(KK)==4
# Any single standard RS p^2 Gram has at most the two Schur features (2),(1,1), hence rank <=2.
print('single_RS_p2_rank_upper=2; therefore no universal single-RS PSD cover can dominate this rank-4 product Gram')

# Natural GL4 tensor lift scalar counterexample at one pair point.
u2,u11=-1,1; v2,v11=2,1
one=(u2*u2+u11*u11)*(v2*v2+v11*v11)
pair=(u2*v2+u11*v11)**2+(u2*v11+u11*v2)**2
print('natural_tensor_p2: product=',one,'pair_RS=',pair)
assert one==10 and pair==2

# Route344 prime residual character packet. For v=p, (S,p)=1:
# principal |A|^2=1/(p-1)^2,w=1; p-2 primitive nonprincipal chars |A|^2=p/(p-1)^2,w=p.
for p in [3,5,7,11,101]:
    parseval=Fraction(1,(p-1)**2)+(p-2)*Fraction(p,(p-1)**2)
    weighted=Fraction(1,(p-1)**2)+(p-2)*Fraction(p*p,(p-1)**2)
    assert parseval==1
    print('p=',p,'parseval=',parseval,'sum_A2_w=',weighted,'ratio_to_p=',float(weighted/p))
print('PASS')
