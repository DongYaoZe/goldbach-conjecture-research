from fractions import Fraction
import random, math

# Diagnostic model for the squarefree local projector algebra.
# A basis state is labelled by a subset T of ramified-Iwahori directions.
# P_D keeps exactly states T subset D. This models V^K subset V^{K0(p)}
# prime by prime; the mathematical proof in RESULT.md is the nested-projection lemma.

def project(vec, D, k):
    out=[]
    for mask,z in enumerate(vec):
        out.append(z if (mask & ~D)==0 else 0j)
    return out

def inner(x,y):
    return sum(a.conjugate()*b for a,b in zip(x,y))

def add_scaled(dst, c, src):
    for i,z in enumerate(src): dst[i]+=c*z

random.seed(931)
k=6
n=1<<k
for _ in range(400):
    d1=random.randrange(1<<k); d2=random.randrange(1<<k)
    v=[complex(random.uniform(-1,1),random.uniform(-1,1)) for _ in range(n)]
    lhs=project(project(v,d2,k),d1,k)
    rhs=project(v,d1&d2,k)
    assert max(abs(a-b) for a,b in zip(lhs,rhs)) < 1e-12
print('PASS squarefree nested projector identity trials=400')

# Verify the signed common-ambient quadratic expansion with gcd/intersection kernel.
Ds=[m for m in range(1,1<<k)]
# In subset notation mu(d)=(-1)^omega(d).
def mu_mask(m): return -1 if m.bit_count()%2 else 1
xs={d:[complex(random.uniform(-1,1),random.uniform(-1,1)) for _ in range(n)] for d in Ds}
agg=[0j]*n
for d in Ds:
    add_scaled(agg,mu_mask(d),project(xs[d],d,k))
lhs=inner(agg,agg).real
rhs=0j
for d1 in Ds:
    for d2 in Ds:
        rhs += mu_mask(d1)*mu_mask(d2)*inner(xs[d1],project(xs[d2],d1&d2,k))
assert abs(lhs-rhs.real) < 1e-8 and abs(rhs.imag)<1e-8
print('PASS signed gcd-kernel quadratic identity levels=%d error=%.3e'%(len(Ds),abs(lhs-rhs.real)))

# Blomer--Pascadi 2026, Thm 5.5, top additive cell A=N=c,
# with short physical h-length M=H=c^eta.
# First displayed component exponent = 3 eta/16 - 1/32.
# The second component contains (1+c^eta)^(1/16), hence exponent eta/16 >0.
# Their Polya-type Thm 5.7 contains N^(1/2)/c^(1/2)=1, hence no power gain.
for eta in [Fraction(1,7),Fraction(1,6)]:
    first=3*eta/Fraction(16)-Fraction(1,32)
    second=eta/Fraction(16)
    print(f'BP top-cell eta={eta}: first_exp={first}={float(first):+.9f}, second_exp={second}={float(second):+.9f}, polya_neutral=0')
    assert second>0
    assert first<=0
print('PASS BP top-cell obstruction: general theorem has positive-loss component; Polya bound has neutral component')
print('G931 DIAGNOSTICS PASS (finite/model checks are diagnostic only)')
