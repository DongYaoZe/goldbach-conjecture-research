import cmath
import math


def primitive_root(p):
    factors=[]
    x=p-1
    q=2
    while q*q<=x:
        if x%q==0:
            factors.append(q)
            while x%q==0:
                x//=q
        q+=1
    if x>1:
        factors.append(x)
    for g in range(2,p):
        if all(pow(g,(p-1)//q,p)!=1 for q in factors):
            return g
    raise RuntimeError('no primitive root')


def kloosterman(p,u,v):
    z=0j
    for x in range(1,p):
        z += cmath.exp(2j*math.pi*((u*x + v*pow(x,-1,p))%p)/p)
    return z


def character_table(p):
    g=primitive_root(p)
    log={1:0}
    x=1
    for j in range(p-1):
        log[x]=j
        x=(x*g)%p
    tabs=[]
    for k in range(p-1):
        vals={0:0j}
        for x,j in log.items():
            vals[x]=cmath.exp(2j*math.pi*k*j/(p-1))
        tabs.append(vals)
    return tabs

maxerr=0.0
cases=0
meanerr=0.0
for p in [5,7,11,13,17,19,23,29,31,37,41,43]:
    tabs=character_table(p)
    ep=[cmath.exp(2j*math.pi*x/p) for x in range(p)]
    for t in range(1,p):
        lhs=0j
        for k,chi in enumerate(tabs):
            if k==0:
                continue
            tau_bar=sum(chi[x].conjugate()*ep[x] for x in range(1,p))
            eps_bar=tau_bar/math.sqrt(p)
            lhs += eps_bar*eps_bar*chi[t]
        rhs=((p-1)/p)*kloosterman(p,1,t)-1/p
        maxerr=max(maxerr,abs(lhs-rhs))
        cases+=1
    centered=sum(kloosterman(p,1,t)-1/(p-1) for t in range(1,p))
    meanerr=max(meanerr,abs(centered))

assert maxerr < 1e-10, maxerr
assert meanerr < 1e-10, meanerr
print(f'PASS epsilon2 centered-Kloosterman cases={cases} maxerr={maxerr:.3e} meanerr={meanerr:.3e}')

# Blomer-Pascadi Polya-Vinogradov-style theorem exponent audit.
# Hard-prime modulus c=n=P.  H=c^eta with eta=1-1/(2 beta), beta in (9/16,7/12).
# Additive Fourier variable a is split into c^(1-theta) blocks of length c^theta.
# The theorem factor relative to the full c operator baseline has exponents:
# t1=(eta+theta)/2-3/4, t2=theta/2-1/2, t3=eta/2-1/4.
# Per-block saving s=-max(t1,t2,t3), and best positive restoration costs (1-theta)/2.
max_net=-999.0
arg=None
for ib in range(1,1000):
    beta=9/16 + (7/12-9/16)*ib/1000
    eta=1-1/(2*beta)
    for it in range(1001):
        theta=it/1000
        t1=(eta+theta)/2-3/4
        t2=theta/2-1/2
        t3=eta/2-1/4
        E=max(t1,t2,t3)
        s=max(0.0,-E)
        cost=(1-theta)/2
        net=s-cost
        if net>max_net:
            max_net=net
            arg=(beta,eta,theta,s,cost,t1,t2,t3)
        if net>1e-12:
            raise AssertionError((net,beta,eta,theta,s,cost,t1,t2,t3))
print('PASS BP-PolyaV block-restoration max_net={:.3e} at beta={:.9f} eta={:.9f} theta={:.3f}'.format(max_net,arg[0],arg[1],arg[2]))

# Natural denominator-Fourier block length Q0=P/H=c^(1-eta): theorem saving and block restoration cancel exactly.
maxnatural=0.0
for ib in range(1,1000):
    beta=9/16 + (7/12-9/16)*ib/1000
    eta=1-1/(2*beta)
    theta=1-eta
    t1=(eta+theta)/2-3/4
    t2=theta/2-1/2
    t3=eta/2-1/4
    s=-max(t1,t2,t3)
    cost=(1-theta)/2
    maxnatural=max(maxnatural,abs(s-cost))
assert maxnatural<1e-12, maxnatural
print(f'PASS natural-Q0 block exact cancellation maxerr={maxnatural:.3e}')
print('G779 diagnostics PASS')
print('finite checks are diagnostic only')

# Full one-prime/denominator dualization orientation check.
import random
random.seed(779)
fullerr=0.0
fullcases=0
for pmod in [7,11,13,17,19,23,29]:
    tabs=character_table(pmod)
    ep=[cmath.exp(2j*math.pi*x/pmod) for x in range(pmod)]
    for trial in range(12):
        target=random.randrange(1,pmod)
        h=random.randrange(1,pmod)
        r=random.randrange(1,pmod)
        support=[x for x in range(1,pmod) if x != r][:max(2,(pmod-1)//3)]
        coeff={x:complex(random.uniform(-1,1),random.uniform(-1,1)) for x in support}
        lhs=0j
        for k,chi in enumerate(tabs):
            if k==0:
                continue
            tau_bar=sum(chi[x].conjugate()*ep[x] for x in range(1,pmod))
            prime_poly=sum(coeff[x]*chi[x].conjugate() for x in support)
            lhs += tau_bar*chi[(-target)%pmod]*chi[h]*chi[r].conjugate()*prime_poly
        lhs /= (pmod-1)
        rinv=pow(r,-1,pmod)
        rhs=0j
        for a in range(1,pmod):
            B=sum(coeff[x]*ep[(a*x)%pmod] for x in support)
            t=(target*h*a*rinv)%pmod
            rhs += B*(kloosterman(pmod,1,t)-1/(pmod-1))/pmod
        fullerr=max(fullerr,abs(lhs-rhs))
        fullcases+=1
assert fullerr<1e-10, fullerr
print(f'PASS full U1 denominator-dualization cases={fullcases} maxerr={fullerr:.3e}')

# Stronger source-interface guardrails: prime-modulus fourth-moment theorem and uniform general theorem.
def fourth_moment_factor_exp(m,n):
    # c_2=1. Returns exponent of F(M,N,c,1)^(1/4) relative to c^1.
    A=max(m,n)+m+n-2
    B=m/2 + (max(1,m+n)+max(1,2*n))/4 - 1 + min(1-m,0.5)/4
    Cinner=max(2*n-2, n/2+m+max(1,2*n)-2.5)
    Fexp=max(A,B,Cinner/4)
    return Fexp/4

def general_factor_exp(m,n):
    t1=m/8+(max(1,m+n)+max(1,2*n))/16-.25+min(1-m,.5)/16
    t2=max(2*n-2, n/2+m+max(1,2*n)-2.5)/16
    t3=max(m,n)/3-.2
    t4=max(m/2+n/6,m/6+n/2)-7/18
    t5=max(m,n)/15-1/15
    return max(t1,t2,t3,t4,t5)

max_fourth=-999.0
max_general=-999.0
for ib in range(1,1000):
    beta=9/16 + (7/12-9/16)*ib/1000
    eta=1-1/(2*beta)
    for it in range(1001):
        theta=it/1000
        cost=(1-theta)/2
        best4=-999.0
        bestg=-999.0
        for m,n in ((eta,theta),(theta,eta)):
            e4=fourth_moment_factor_exp(m,n)
            s4=max(0.0,-e4)
            best4=max(best4,s4-cost)
            eg=general_factor_exp(m,n)
            sg=max(0.0,-eg)
            bestg=max(bestg,sg-cost)
        max_fourth=max(max_fourth,best4)
        max_general=max(max_general,bestg)
        if best4>1e-12 or bestg>1e-12:
            raise AssertionError(('BP stronger theorem beats restoration', beta,eta,theta,best4,bestg))
print(f'PASS BP prime fourth-moment restoration max_net={max_fourth:.3e}')
print(f'PASS BP general-theorem restoration max_net={max_general:.3e}')
