import cmath
import math


def primes_upto(n):
    out=[]
    for p in range(2,n+1):
        if all(p%d for d in range(2,int(p**0.5)+1)):
            out.append(p)
    return out


def e_q(x,q):
    return cmath.exp(2j*math.pi*(x%q)/q)


def inv(a,q):
    return pow(a,-1,q)


def K_prime(q,nu,A,H,z0):
    s=0j
    for b in range(1,q):
        inner=0j
        for r in range(q):
            inner += e_q(b*(z0+H*r)**2 + nu*r,q)
        s += e_q(b*A,q)*inner
    return s/q


def root_formula_prime(q,nu,z,H,z0):
    hi=inv(H%q,q)
    roots={((z-z0)*hi)%q, ((-z-z0)*hi)%q}
    return sum(e_q(nu*r,q) for r in roots) - (1 if nu%q==0 else 0)


def ramanujan_squarefree(q,n):
    # q is squarefree in the tests below.
    ans=1
    x=q
    p=2
    while p*p<=x:
        if x%p==0:
            ans *= (p-1) if n%p==0 else -1
            x//=p
        p+=1
    if x>1:
        p=x
        ans *= (p-1) if n%p==0 else -1
    return ans


def K0_squarefree(q,z,H,z0):
    total=0
    for r in range(q):
        D=(z0+H*r)**2-z*z
        total += ramanujan_squarefree(q,D)
    assert total%q==0
    return total//q


def legendre(a,p):
    a%=p
    if a==0: return 0
    v=pow(a,(p-1)//2,p)
    return -1 if v==p-1 else v

prime_cases=0
zero_cases=0
for q in [p for p in primes_upto(31) if p>=3]:
    for H in range(1,8):
        if H%q==0: continue
        for z0 in range(-3,4):
            for t in range(-3,4):
                z=z0+H*t
                A=-z*z
                for nu in range(0,min(q,6)):
                    lhs=K_prime(q,nu,A,H,z0)
                    rhs=root_formula_prime(q,nu,z,H,z0)
                    if abs(lhs-rhs)>1e-8:
                        raise AssertionError((q,H,z0,t,nu,lhs,rhs))
                    prime_cases+=1
                k0=K_prime(q,0,A,H,z0)
                expected=0 if z%q==0 else 1
                if abs(k0-expected)>1e-8:
                    raise AssertionError(("zero",q,H,z0,t,k0,expected))
                if z%q:
                    eps2=1 if q%4==1 else -1
                    char_form=eps2*legendre(A,q)
                    if char_form!=1:
                        raise AssertionError(("char",q,A,char_form))
                zero_cases+=1

sqfree_cases=0
for q in [15,21,33,35,39,55,65,77,85,91,105]:
    # all listed q are odd squarefree
    for H in range(1,8):
        if math.gcd(H,q)!=1: continue
        for z0 in range(-4,5):
            for t in range(-4,5):
                z=z0+H*t
                got=K0_squarefree(q,z,H,z0)
                expected=1 if math.gcd(z,q)==1 else 0
                if got!=expected:
                    raise AssertionError(("sqfree",q,H,z0,t,z,got,expected))
                sqfree_cases+=1

# Square-class Gram collapse: for good primes, normalized zero-mode columns are identical.
gram_cases=0
for q in [11,13,17,19,23,29,31]:
    eps2=1 if q%4==1 else -1
    zs=[z for z in range(1,20) if z%q]
    vals=[eps2*legendre(-z*z,q) for z in zs]
    if any(v!=1 for v in vals):
        raise AssertionError(("gram",q,vals))
    gram_cases += len(vals)

print(f"prime_on_shell_root_formula=PASS {prime_cases}")
print(f"prime_zero_mode_collapse=PASS {zero_cases}")
print(f"odd_squarefree_zero_mode_collapse=PASS {sqfree_cases}")
print(f"quadratic_character_square_class_gram=PASS {gram_cases}")
print("checks=PASS (diagnostic only)")
