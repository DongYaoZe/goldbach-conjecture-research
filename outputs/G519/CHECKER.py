from math import log
from fractions import Fraction

# Exact integer arithmetic helpers.
def mobius(n):
    if n == 1:
        return 1
    x=n; p=2; w=0
    while p*p<=x:
        if x%p==0:
            e=0
            while x%p==0:
                x//=p; e+=1
            if e>=2: return 0
            w+=1
        p += 1 if p==2 else 2
    if x>1: w+=1
    return -1 if w%2 else 1

def von_mangoldt_exact(n):
    # Return log(p) symbolically as p if n is a prime power, else None/0.
    # We compare coefficients of log p prime-by-prime below, not floats.
    if n < 2: return None
    for p in range(2,n+1):
        if not isprime(p): continue
        x=p
        while x<n: x*=p
        if x==n: return p
    return None

def isprime(n):
    if n<2: return False
    p=2
    while p*p<=n:
        if n%p==0: return n==p
        p += 1 if p==2 else 2
    return True

def divisors(n):
    return [d for d in range(1,n+1) if n%d==0]

def kappa(n):
    return sum(mobius(d)*mobius(n//d) for d in divisors(n))

def mu4(n):
    # coefficient of mu^{*4}
    s=0
    for a in divisors(n):
        for b in divisors(n//a):
            for c in divisors(n//(a*b)):
                d=n//(a*b*c)
                s += mobius(a)*mobius(b)*mobius(c)*mobius(d)
    return s

def tau(n): return len(divisors(n))

def conv_tau_mu4(n):
    return sum(tau(d)*mu4(n//d) for d in divisors(n))

# 1) mu * log = Lambda coefficientwise, checked symbolically prime by prime.
for n in range(2,401):
    coeff={}
    for d in divisors(n):
        m=n//d
        # log m = sum_p v_p(m) log p
        for p in range(2,m+1):
            if not isprime(p): continue
            y=m; e=0
            while y%p==0:
                y//=p; e+=1
            if e:
                coeff[p]=coeff.get(p,0)+mobius(d)*e
    target={}
    p=von_mangoldt_exact(n)
    if p is not None: target[p]=1
    coeff={p:c for p,c in coeff.items() if c}
    assert coeff==target,(n,coeff,target)

# 2) Sharp shell identity: shell(U,V)=E_U-E_V, with E_R the complementary tail.
# Compare log-prime coefficients exactly.
def log_coeff_shell(n,U,V):
    out={}
    for d in divisors(n):
        if U < d <= V:
            m=n//d
            for p in range(2,m+1):
                if not isprime(p): continue
                y=m; e=0
                while y%p==0: y//=p; e+=1
                if e: out[p]=out.get(p,0)+mobius(d)*e
    return {p:c for p,c in out.items() if c}

def log_coeff_tail(n,R):
    out={}
    for d in divisors(n):
        if d > R:
            m=n//d
            for p in range(2,m+1):
                if not isprime(p): continue
                y=m; e=0
                while y%p==0: y//=p; e+=1
                if e: out[p]=out.get(p,0)+mobius(d)*e
    return {p:c for p,c in out.items() if c}

for n in range(2,301):
    for U in range(1,min(n,12)):
        for V in range(U+1,min(n,20)+1):
            lhs=log_coeff_shell(n,U,V)
            eu=log_coeff_tail(n,U); ev=log_coeff_tail(n,V)
            rhs={p:eu.get(p,0)-ev.get(p,0) for p in set(eu)|set(ev)}
            rhs={p:c for p,c in rhs.items() if c}
            assert lhs==rhs,(n,U,V,lhs,rhs)

# 3) kappa = tau * mu^{*4} because zeta^{-2}=zeta^2 zeta^{-4}.
for n in range(1,180):
    assert kappa(n)==conv_tau_mu4(n),(n,kappa(n),conv_tau_mu4(n))

# 4) Critical family-count identity at Route219 scales.
# K=C/Q and C=BXY imply KQ/B=XY; fixed-d family count times t-length is also XY.
for X in [2,3,5,11]:
    for Y in [7,13,29]:
        for B in [1,2,6]:
            for Q in [3,5,17]:
                C=B*X*Y
                K=Fraction(C,Q)
                assert K*Q/B == X*Y
                for d in [1,2,5]:
                    outer=Fraction(X*K,d)
                    tlen=Fraction(Q*d,B*X)
                    assert outer*tlen == X*Y

print('OK: G519 exact convolution, shell-cancellation, kappa factorization, and critical-family identities verified')
