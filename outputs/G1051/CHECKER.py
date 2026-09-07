import cmath, math

# Finite diagnostic for G1051 exact identities on a prime modulus.
d = 31
r = d - 1

# Primitive root modulo prime d.
def factor(n):
    out=[]
    p=2
    while p*p<=n:
        if n%p==0:
            out.append(p)
            while n%p==0:n//=p
        p+=1
    if n>1: out.append(n)
    return out

def primitive_root(p):
    fs=factor(p-1)
    for g in range(2,p):
        if all(pow(g,(p-1)//q,p)!=1 for q in fs): return g
    raise RuntimeError

g=primitive_root(d)
logg={1:0}
x=1
for j in range(r):
    logg[x]=j
    x=(x*g)%d

zeta=cmath.exp(2j*math.pi/d)
omega=cmath.exp(2j*math.pi/r)

def chi(j,x):
    if x%d==0: return 0j
    return omega**(j*logg[x%d])

def e(x): return zeta**(x%d)

# Small injective frequency set with non-flat complex coefficients.
U=[1,3,7,11,14,19]
c={u:complex((2*u+3)%7-3, (3*u+1)%5-2) for u in U}
# Nonzero physical sample analog.
S2=[pow(p,-1,d) for p in [2,5,7,11,13]]
n=len(S2)
E=sum(abs(c[u])**2 for u in U)
S=sum(c.values())
q0=(abs(S)**2-E)/r

# A(x), unit-frame mean, centered covariance.
A={x:sum(c[u]*e(u*x) for u in U) for x in range(1,d)}
Uenergy=sum(abs(A[x])**2 for x in range(1,d))
nu={x:(1.0 if x in S2 else 0.0)-n/r for x in range(1,d)}
D=sum(nu[x]*abs(A[x])**2 for x in range(1,d))
W=sum((abs(A[x])**2-Uenergy/r)**2 for x in range(1,d))

# Multiplicative Fourier spectrum B and shifted K.
B={j:sum(A[x]*chi(-j,x) for x in range(1,d)) for j in range(r)}
K={j:sum(B[k]*B[(j+k)%r].conjugate() for k in range(r)) for j in range(r)}
P2={j:sum(chi(j,p) for p in [2,5,7,11,13]) for j in range(r)}
D_char=sum(P2[j]*K[j] for j in range(1,r))/(r*r)

# Additive difference spectrum and its balanced nonzero part.
C={k:0j for k in range(d)}
for u in U:
    for v in U:
        C[(u-v)%d]+=c[u]*c[v].conjugate()
Cb={k:C[k]-q0 for k in range(1,d)}
BE=sum(abs(Cb[k])**2 for k in Cb)

# Gauss factors and multiplicative transform of balanced differences.
tau={j:sum(chi(j,x)*e(x) for x in range(1,d)) for j in range(r)}
T={j:sum(Cb[k]*chi(-j,k) for k in range(1,d)) for j in range(r)}
Q={j:(tau[j]/math.sqrt(d))*P2[j] for j in range(r)}
D_twist=(math.sqrt(d)/r)*sum(Q[j]*T[j] for j in range(1,r))

# Error checks.
def relerr(a,b):
    return abs(a-b)/max(1.0,abs(a),abs(b))

errs={}
errs['D_shifted_character']=relerr(D,D_char)
errs['D_gauss_twist']=relerr(D,D_twist)
errs['T_principal_zero']=abs(T[0])
errs['T_parseval']=relerr(sum(abs(T[j])**2 for j in range(1,r)), r*BE)
errs['K_factorization']=max(relerr(K[j],r*tau[j]*T[j]) for j in range(1,r))
errs['K_HS_balanced']=relerr(sum(abs(K[j])**2 for j in range(1,r)), (r**3)*d*BE)
errs['W_balanced']=relerr(W,d*BE)
errs['Q_energy']=relerr(sum(abs(Q[j])**2 for j in range(1,r)), r*n-n*n)

# Energy-angle exact formula.
inner=sum(Q[j]*T[j] for j in range(1,r))
normQ=math.sqrt(sum(abs(Q[j])**2 for j in range(1,r)))
normT=math.sqrt(sum(abs(T[j])**2 for j in range(1,r)))
corr=abs(inner)/(normQ*normT)
rhs_corr=corr*math.sqrt(d*(n-n*n/r)*BE)
errs['corr_formula']=relerr(abs(D),rhs_corr)

# Endpoint exponent ledger.
for beta in (4/7,7/12):
    Hexp=2*beta-1
    alpha_threshold=(1-beta)/(3*beta-1)
    alpha_half_ratio_exp=(beta+0.5*(3*beta-1)-1)/2
    # FSX Theorem 2.7, optimal determinant assignment K=N=P, L=M=H, r=2.
    # Since (HP)^2 <= d^(3/2) on beta<=7/12, Delta_3 is led by H^(-3/4).
    fsx_shift_saving=3*Hexp/4
    # Restoring all rho by Cauchy leaves this positive conductor excess over dE/log^2 P.
    fsx_covariance_excess=(7*beta-3)/2-fsx_shift_saving
    fsx_covariance_excess_alt=2*beta-3/4
    print(f'beta={beta:.12f} Hexp={Hexp:.12f} alpha_threshold={alpha_threshold:.12f} alpha_half_ratio_exp={alpha_half_ratio_exp:.12f} fsx_shift_saving={fsx_shift_saving:.12f} fsx_covariance_excess={fsx_covariance_excess:.12f}')
    assert abs(fsx_covariance_excess-fsx_covariance_excess_alt) < 1e-12
    assert fsx_covariance_excess > 0

for k,v in errs.items():
    print(k, f'{v:.3e}')
assert max(errs.values()) < 1e-8, errs
print('G1051_SHIFTED_COVARIANCE_DIAGNOSTICS_PASS')
