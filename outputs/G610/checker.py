from math import gcd, prod


def legendre(a,p):
    a%=p
    if a==0: return 0
    r=pow(a,(p-1)//2,p)
    return -1 if r==p-1 else r


def chi4(n):
    n%=4
    return 0 if n%2==0 else (1 if n==1 else -1)


def chi8(n,minus=False):
    n%=8
    if n%2==0: return 0
    if not minus: # (2/n)
        return 1 if n in (1,7) else -1
    # (-2/n)
    return 1 if n in (1,3) else -1


def avg_local(mod,chi,a,c):
    xs=[x for x in range(mod) if gcd(x,mod)==1]
    return sum(chi(x)*chi(c-a*x) for x in xs)/len(xs)

# Odd-prime exact factor.
count=0
for p in (3,5,7,11,13,17,19):
    for a in range(p):
        for c in range(p):
            if a==0 and c==0: continue
            got=avg_local(p,lambda n,p=p:legendre(n,p),a,c)
            if a%p==0:
                want=0
            elif c%p==0:
                want=legendre(-a,p)
            else:
                want=-legendre(-a,p)/(p-1)
            assert abs(got-want)<1e-12,(p,a,c,got,want)
            count+=1
print('odd local checks:',count)

# 2-adic conductor 4 exact factor.
count4=0
for a in range(4):
    for c in range(4):
        if gcd(a,c,4)!=1: continue
        got=avg_local(4,chi4,a,c)
        if a%2==1 and c%2==0:
            want=chi4(-a)*((-1)**((c//2)%2))
        else:
            want=0
        assert abs(got-want)<1e-12,(4,a,c,got,want)
        count4+=1
print('mod4 local checks:',count4)

# 2-adic conductor 8, both primitive quadratic characters.
count8=0
for minus in (False,True):
    f=lambda n,minus=minus:chi8(n,minus)
    for a in range(8):
        for c in range(8):
            if gcd(a,c,8)!=1: continue
            got=avg_local(8,f,a,c)
            if a%2==1 and c%4==0:
                want=f(-a)*((-1)**((c//4)%2))
            else:
                want=0
            assert abs(got-want)<1e-12,(8,minus,a,c,got,want)
            count8+=1
print('mod8 local checks:',count8)

# Fully aligned pointwise identity locally.
for p in (3,5,7,11):
    f=lambda n,p=p:legendre(n,p)
    for a in range(1,p):
        c=0
        eps=f(-a)
        for n in range(2*p):
            assert f(c-a*n)==eps*f(n),(p,a,n)
for mod,f,step in ((4,chi4,2),(8,lambda n:chi8(n,False),4),(8,lambda n:chi8(n,True),4)):
    for a in range(1,mod,2):
        for c in range(0,mod,step):
            eps=avg_local(mod,f,a,c)
            assert abs(abs(eps)-1)<1e-12
            for n in range(2*mod):
                assert f(c-a*n)==eps*f(n),(mod,a,c,n,eps)
print('fully aligned pointwise identities: PASS')

# Literal 2-adic counterexamples to the stronger condition D|c.
# Mod 4: D does not divide c=2, but the same-character coefficient has magnitude 1
# and the pointwise affine eigenidentity holds.
assert 4 % 2 == 0 and 2 % 4 != 0
j4 = avg_local(4,chi4,1,2)
assert abs(j4-1.0)<1e-12
for n in range(16):
    assert chi4(2-n)==j4*chi4(n)
# Mod 8: D does not divide c=4, but both primitive quadratic characters are fully coherent.
for minus in (False,True):
    f=lambda n,minus=minus:chi8(n,minus)
    j8=avg_local(8,f,1,4)
    assert abs(abs(j8)-1.0)<1e-12
    for n in range(32):
        assert f(4-n)==j8*f(n)
print('2-adic D|c counterexamples: PASS (D/(D,2)|c is sharp)')

# Partial odd misalignment magnitude: product 1/(p-1).
def predicted_mag(odd_primes,a,c):
    for p in odd_primes:
        if a%p==0: return 0.0
    u=[p for p in odd_primes if c%p!=0]
    return prod(1/(p-1) for p in u)

for ps in ((3,5),(3,7),(5,11),(3,5,7)):
    m=prod(ps)
    # CRT product of normalized local factors; test magnitude for sample residues.
    for a in range(1,min(m,40)):
        for c in range(0,min(m,40)):
            if gcd(a,c)!=1: continue
            got=1.0
            for p in ps:
                got*=abs(avg_local(p,lambda n,p=p:legendre(n,p),a,c))
            want=predicted_mag(ps,a,c)
            assert abs(got-want)<1e-12,(ps,a,c,got,want)
print('partial-alignment magnitude checks: PASS')

print('ALL G610 CHECKS PASSED')
