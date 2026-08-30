from fractions import Fraction as F
from math import comb

def a(beta): return 3*beta - F(3,2)
def Delta(beta): return 5 - 9*beta
def eta(beta): return Delta(beta)/4
def T(beta): return a(beta)+eta(beta)
def Lmax(beta): return T(beta)+a(beta)
def U(beta): return 2-3*beta
def b(beta): return F(3,2)-2*beta
def fs_E1(beta,lam): return F(5,8)+F(3,4)*beta-F(1,4)*lam
def fs_E2(beta,lam): return F(1,2)+F(3,4)*beta+F(1,4)*lam

lo=F(10,19); k7=F(9,17); hi=F(15,28); may_cut=F(23,44)
assert may_cut < lo < k7 < hi
assert a(lo)==F(3,38)
assert a(hi)==F(3,28)
assert lo/a(lo)==F(20,3)
assert hi/a(hi)==5
assert k7/a(k7)==6
# strict interior beta<15/28 has beta/a>5, so at least 6 prime factors;
# below 9/17 it has beta/a>6, so at least 7.

for den in range(100,801):
    for num in range(int(lo*den)+1, int(hi*den)+1):
        beta=F(num,den)
        if not lo < beta < hi: continue
        A=a(beta); D=Delta(beta); E=eta(beta); t=T(beta); lm=Lmax(beta); u=U(beta)
        assert A>0 and D>0 and E>0
        assert t>A and lm<u and lm<F(1,2)
        rho_min=beta-lm; rho_max=beta-t
        assert F(0)<rho_min<rho_max<F(1,2)
        # selected outer block has >=2 primes; residual has >=3 because rho_min>2a
        assert rho_min > 2*A
        assert 1-fs_E1(beta,t)==(t-A)/4==D/16
        assert 1-fs_E2(beta,lm)==(u-lm)/4==3*D/16
        # robustness: if the prime cap is enlarged from a to a+xi with xi<=Delta/4,
        # the same lower raw margin Delta/16 survives.
        xi=D/4
        lm_rob=t+A+xi
        assert u-lm_rob==D/2
        assert (u-lm_rob)/4 >= D/16
        # Maynard Prop 5.3 if u is made the modulus: no rho can satisfy both
        # determinant and sequence-length conditions.
        rho_det=(12*beta-4)/5
        rho_len=F(3,2)-2*beta
        assert rho_det > rho_len
        # Props 5.1/5.2 fail immediately because x^(1/2) exceeds x^(1/2-3delta).
        delta=beta-F(1,2)
        assert F(1,2) > F(1,2)-3*delta
        # Prop 5.4: even taking R as large as total modulus, arbitrary-factor ceiling < 1/2.
        assert 2-3*beta < F(1,2)

for beta in [lo,k7,hi]:
    print('beta',beta,'a',a(beta),'beta/a',beta/a(beta),'Delta',Delta(beta),'eta',eta(beta),
          'T',T(beta),'Lmax',Lmax(beta),'U',U(beta),
          'rho-range',[beta-Lmax(beta),beta-T(beta)],'FS_margin>=',Delta(beta)/16)

# finite exact first-crossing selector
def factor_squarefree(n):
    ps=[]; x=n; p=2
    while p*p<=x:
        if x%p==0:
            x//=p
            if x%p==0: return None
            ps.append(p)
        p += 1 if p==2 else 2
    if x>1: ps.append(x)
    return ps

def kappa_k(k): return (-2)**k

def divisors(ps):
    n=len(ps)
    for mask in range(1,1<<n):
        d=1; s=0; psd=[]
        for i,p in enumerate(ps):
            if mask>>i & 1:
                d*=p; s+=1; psd.append(p)
        yield d,s,psd

def cY(d,psd,Y):
    if d<=Y: return 0
    return sum(1 for p in psd if d//p<=Y)

Y=30; checked=0
for u in range(Y+1,5001):
    ps=factor_squarefree(u)
    if not ps: continue
    k=len(ps); total=F(0); kval=F(0)
    for d,s,psd in divisors(ps):
        c=cY(d,psd,Y)
        if not c: continue
        e=u//d
        w=F(c, s*comb(k,s))
        total += w
        kval += w*kappa_k(s)*kappa_k(k-s)
        assert w == F(c,s) * F(1,comb(s+(k-s),s))
    assert total==1, (u,ps,total)
    assert kval==kappa_k(k), (u,kval)
    checked+=1
print('finite squarefree first-crossing identities checked:',checked)
print('ALL ASSERTIONS PASSED')
