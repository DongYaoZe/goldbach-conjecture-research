from math import gcd


def factor(n):
    d=2; fs=[]
    while d*d<=n:
        e=0
        while n%d==0:
            n//=d; e+=1
        if e: fs.append((d,e))
        d += 1 if d==2 else 2
    if n>1: fs.append((n,1))
    return fs


def mu(n):
    if n==1: return 1
    ans=1
    for p,e in factor(n):
        if e>=2: return 0
        ans=-ans
    return ans


def divisors(n):
    ds=[1]
    for p,e in factor(n):
        ds=[d*(p**j) for d in ds for j in range(e+1)]
    return sorted(ds)


def sR(n,R):
    z=1
    for p,e in factor(n):
        if p<=R: z*=p
    return z


def rough_mu(n,R):
    for p,e in factor(n):
        if p<=R: return 0
    return mu(n)


def nu(n,R):
    return mu(n) if sR(n,R)<=R else 0


def conv_nu(n,R):
    return sum(mu(s)*rough_mu(n//s,R) for s in divisors(n) if s<=R)


def nonzero_openings(n,R):
    return [(s,n//s,mu(s)*rough_mu(n//s,R)) for s in divisors(n)
            if s<=R and mu(s)*rough_mu(n//s,R)]


def check(R, ymax):
    # Route109 factorization and uniqueness.
    for n in range(1,ymax+R+1):
        assert conv_nu(n,R)==nu(n,R), (R,n,conv_nu(n,R),nu(n,R))
        ops=nonzero_openings(n,R)
        assert len(ops)<=1, (R,n,ops)
        if nu(n,R):
            assert len(ops)==1
            s,u,c=ops[0]
            assert s==sR(n,R)
            assert c==nu(n,R)

    checked=0
    for h in range(1,R):
        for y in range(1,ymax+1):
            oy=nonzero_openings(y,R)
            oz=nonzero_openings(y+h,R)
            # Product expansion agrees coefficientwise.
            expanded=sum(c1*c2 for s,u,c1 in oy for t,v,c2 in oz)
            assert expanded==nu(y,R)*nu(y+h,R)
            for s,u,c1 in oy:
                for t,v,c2 in oz:
                    g=gcd(s,t)
                    assert h%g==0
                    a=s//g; b=t//g; ell=h//g
                    # nonzero b_R factors are squarefree; g,a,b are pairwise coprime
                    assert mu(g)!=0 and mu(a)!=0 and mu(b)!=0
                    assert gcd(g,a)==gcd(g,b)==gcd(a,b)==1
                    assert b*v-a*u==ell
                    # Because h<R and u,v are R-rough, all residual gcds collapse.
                    assert gcd(a,ell)==gcd(b,ell)==1
                    assert gcd(u,b)==gcd(v,a)==1
                    assert gcd(u,v)==1
                    assert (a*u+ell)%b==0 and v==(a*u+ell)//b
                    # Common selector sign cancels exactly.
                    assert mu(s)*mu(t)*mu(u)*mu(v)==mu(a)*mu(b)*mu(u)*mu(v)
                    checked += 1
    return checked


if __name__=='__main__':
    total=0
    for R in (5,7,11,13):
        c=check(R,220)
        total += c
        print(f'R={R}: verified {c} matched nonzero opening tuples')
    print('CERTIFIED finite checks: nu_R=b_R*a_R; tv-su=h; g=(s,t)|h;')
    print('for 0<h<R, (a,b,g) pairwise coprime, (ab,ell)=1, (u,v)=1,')
    print('v=(a*u+ell)/b, and the common g Mobius sign cancels.')
    print('total tuples checked:', total)
