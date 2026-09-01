import cmath, math, random

TAU = 2*math.pi

def e_c(a,c):
    return cmath.exp(1j*TAU*(a % c)/c)

def inv(a,c):
    return pow(a % c, -1, c)

def kloosterman(a,n,c):
    s=0j
    for y in range(c):
        if math.gcd(y,c)==1:
            s += e_c(a*y + n*inv(y,c), c)
    return s

def close(z,w,tol=1e-8):
    return abs(z-w) <= tol*(1+abs(z)+abs(w))

random.seed(787)
identity_checks=0
parseval_checks=0
tensor_checks=0
for c in range(2,41):
    units=[x for x in range(c) if math.gcd(x,c)==1]
    for _ in range(min(12,len(units)*2)):
        x=random.choice(units)
        a=random.randrange(-3*c,3*c+1)
        lhs=e_c(a*inv(x,c),c)
        rhs=sum(kloosterman(a,n,c)*e_c(-n*x,c) for n in range(c))/c
        assert close(lhs,rhs), (c,a,x,lhs,rhs)
        identity_checks+=1
    for _ in range(4):
        a=random.randrange(-3*c,3*c+1)
        lhs=sum(abs(kloosterman(a,n,c))**2 for n in range(c))
        rhs=c*math.prod([]) if False else c*len(units)
        assert abs(lhs-rhs) < 1e-7*(1+rhs), (c,a,lhs,rhs)
        parseval_checks+=1

# Direct two-modulus tensor lift, restricted to favorable coprime sector.
for _ in range(700):
    c1=random.randint(2,28); c2=random.randint(2,28)
    if math.gcd(c1,c2)!=1: continue
    q1=random.randint(1,60); q2=random.randint(1,60)
    if math.gcd(q1*c2,c1)!=1 or math.gcd(q2*c1,c2)!=1: continue
    nu=random.randint(-40,40); X1=random.randint(-80,80); X2=random.randint(-80,80)
    x1=(q1*c2)%c1; x2=(q2*c1)%c2
    lhs=e_c(nu*X1*inv(x1,c1),c1)*e_c(nu*X2*inv(x2,c2),c2)
    r1=sum(kloosterman(nu*X1,n1,c1)*e_c(-n1*x1,c1) for n1 in range(c1))/c1
    r2=sum(kloosterman(nu*X2,n2,c2)*e_c(-n2*x2,c2) for n2 in range(c2))/c2
    assert close(lhs,r1*r2), (c1,c2,q1,q2,nu,X1,X2,lhs,r1*r2)
    tensor_checks+=1

print('ALL G787 DIAGNOSTIC CHECKS PASSED')
print('inverse_fourier_kloosterman_checks', identity_checks)
print('kloosterman_parseval_checks', parseval_checks)
print('two_modulus_tensor_lift_checks', tensor_checks)
