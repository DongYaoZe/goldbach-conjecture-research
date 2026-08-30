from math import gcd, isqrt


def mobius(n):
    if n == 1: return 1
    x=n; s=0; p=2
    while p*p<=x:
        if x%p==0:
            x//=p; s+=1
            if x%p==0: return 0
            while x%p==0: x//=p
        p+=1
    if x>1: s+=1
    return -1 if s%2 else 1


def primes_upto(n):
    ps=[]
    for x in range(2,n+1):
        if all(x%p for p in range(2,isqrt(x)+1)):
            ps.append(x)
    return ps


def small_part(n,R):
    z=1
    for p in primes_upto(R):
        if n%p==0: z*=p
    return z


def rough(n,R):
    return all(n%p for p in primes_upto(R))


def is_prime(n):
    return n>=2 and all(n%p for p in range(2,isqrt(n)+1))


def prime_power_base(n):
    if n<2: return None
    if is_prime(n): return n
    for p in range(2,isqrt(n)+1):
        if not is_prime(p): continue
        z=p*p
        while z<n: z*=p
        if z==n: return p
    return None


def valid_reassembled(r,g,ell,R):
    if mobius(r)==0 or mobius(r+ell)==0: return False
    a=small_part(r,R); b=small_part(r+ell,R)
    if a>R//g or b>R//g: return False
    if gcd(g,a*b)!=1 or gcd(a,b)!=1 or gcd(a*b,ell)!=1: return False
    u=r//a; v=(r+ell)//b
    if not (rough(u,R) and rough(v,R)): return False
    return True


def main():
    checked=0; prime_bulk=0; bad_support=0
    for R in (5,7):
        for N in range(40,121,2):
            for g in range(1,min(R,8)+1):
                for ell in range(1,max(2,R)):
                    h=g*ell
                    for r in range(1,(N-h)//g):
                        if not valid_reassembled(r,g,ell,R): continue
                        a=small_part(r,R); b=small_part(r+ell,R)
                        u=r//a; v=(r+ell)//b
                        # Exact unique decomposition and sign reconstruction.
                        assert b*v-a*u==ell
                        assert mobius(a)*mobius(u)==mobius(r)
                        assert mobius(b)*mobius(v)==mobius(r+ell)
                        assert gcd(g,a)==gcd(g,b)==gcd(a,b)==1
                        checked+=1
                        p1=N-g*r; p2=N-g*(r+ell)
                        if p1<=0 or p2<=0: continue
                        if is_prime(p1) and p1>R and is_prime(p2) and p2>R:
                            # New target-coprime bulk conditions.
                            assert gcd(g*a, N*(N-h))==1
                            assert gcd(g*b, N*(N+h))==1
                            prime_bulk+=1
                        # If a target gcd fails while the corresponding Lambda support could
                        # be nonzero, the affected prime form must be a power of the forced base.
                        tests=[
                            (gcd(g*a,N),p1),
                            (gcd(g*a,N-h),p2),
                            (gcd(g*b,N),p2),
                            (gcd(g*b,N+h),p1),
                        ]
                        for d,pv in tests:
                            if d>1 and pv>1 and (base:=prime_power_base(pv)) is not None:
                                # Every prime dividing d must equal the prime-power base;
                                # otherwise Lambda(pv) would have to vanish.
                                dd=d
                                q=2
                                while q*q<=dd:
                                    if dd%q==0:
                                        assert q==base
                                        while dd%q==0: dd//=q
                                    q+=1
                                if dd>1: assert dd==base
                                bad_support+=1
    print(f'checked_reassembled={checked}')
    print(f'checked_prime_bulk={prime_bulk}')
    print(f'checked_bad_gcd_primepower_support={bad_support}')
    assert checked>100 and prime_bulk>10

if __name__=='__main__':
    main()
