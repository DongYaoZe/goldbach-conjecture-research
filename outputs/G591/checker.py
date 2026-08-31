from math import gcd

# Diagnostic only: local root-count formula for L1=u+b t, L2=v+a t
# with determinant a*u-b*v=c*n, (a,b)=1, and gcd(a*b,c)=1.
def primes_below(n):
    out=[]
    for x in range(2,n):
        ok=True
        d=2
        while d*d<=x:
            if x%d==0:
                ok=False; break
            d+=1
        if ok: out.append(x)
    return out

checks = 0
for n in [101, 103, 107]:
    for a in range(1, 12):
        for b in range(1, 12):
            if gcd(a,b) != 1:
                continue
            for c in range(1, 7):
                if gcd(a*b,c) != 1:
                    continue
                # Pick v and force u integral when possible from a*u-b*v=c*n.
                for v in range(-12, 13):
                    num = c*n + b*v
                    if num % a:
                        continue
                    u = num//a
                    for ell in primes_below(41):
                        roots = sum(1 for t in range(ell)
                                    if ((u+b*t)*(v+a*t)) % ell == 0)
                        if ell == n:
                            expected = 1
                        elif (a*b) % ell == 0:
                            expected = 1
                        elif (c*n) % ell == 0:
                            expected = 1
                        else:
                            expected = 2
                        # At ell=2, expected=2 means local obstruction for large odd primes;
                        # retain the algebraic root count as the diagnostic expectation.
                        assert roots == expected, (n,a,b,c,u,v,ell,roots,expected)
                        checks += 1

# Harmonic gcd-family majorant used for polylog k restoration.
def harmonic_gcd_sum(g,H):
    s = 0.0
    for h1 in range(1,H+1):
        for h2 in range(1,H+1):
            s += gcd(g,h1)*gcd(g,h2)/max(h1,h2)
    return s

def tau(g):
    return sum(1 for d in range(1,g+1) if g%d==0)

for g in range(1,41):
    for H in [20,50,100]:
        lhs = harmonic_gcd_sum(g,H)
        rhs = 2.5*H*tau(g)**2
        assert lhs <= rhs + 1e-9, (g,H,lhs,rhs)

print(f"CHECK=PASS local_root_checks={checks} harmonic_gcd_majorants=120")
