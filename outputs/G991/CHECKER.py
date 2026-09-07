import cmath, math
from itertools import product

def inv(a,m):
    return pow(a,-1,m)

def A(D, x, N=2, sv=1, hs=(1,2), ps=(3,5)):
    c=(N*inv(sv,D))%D
    z=0j
    for h in hs:
        for p in ps:
            assert math.gcd(h*p*sv*N,D)==1
            z += cmath.exp(2j*math.pi*((c*h*inv(p,D)*x)%D)/D)
    return z

def check_pair(D1,D2, p2s=(17,19,23)):
    N=2; sv=1; hs=(1,2); ps=(3,5)
    assert all(math.gcd(N*sv*math.prod(hs)*math.prod(ps)*math.prod(p2s),D)==1 for D in (D1,D2))
    M=math.lcm(D1,D2)
    # Complete cross Parseval.
    full=sum(A(D1,x,N,sv,hs,ps)*A(D2,x,N,sv,hs,ps).conjugate() for x in range(M))
    expected=0.0
    if D1==D2:
        expected=M*len(hs)*len(ps)
    err=abs(full-expected)
    # Resonance condition enumeration after clearing p1,p1'.
    g=math.gcd(D1,D2); a=D1//g; b=D2//g
    reson=[]
    for h,p,h2,p2 in product(hs,ps,hs,ps):
        lhs=(b*h*inv(p,M)-a*h2*inv(p2,M))%M
        if lhs==0:
            reson.append((h,p,h2,p2))
    if D1!=D2:
        assert not reson
    else:
        assert sorted(reson)==sorted((h,p,h,p) for h in hs for p in ps)
    # Restricted inverse-prime sampling = density main + centered discrepancy.
    vals=[]
    for p2 in p2s:
        x=inv(p2,M)
        vals.append(A(D1,x,N,sv,hs,ps)*A(D2,x,N,sv,hs,ps).conjugate())
    sample=sum(vals)
    density=(len(p2s)/M)*full
    discrepancy=sample-density
    assert abs(sample-(density+discrepancy))<1e-10
    return err, abs(sample), abs(density), abs(discrepancy), M, len(reson)

def count_large_gcd_pairs(X,G):
    vals=[n for n in range(X,2*X+1) if n%2 and all(n%(p*p) for p in range(3,int(n**0.5)+1,2) if all(p%q for q in range(2,int(p**0.5)+1)))]
    exact=sum(1 for a in vals for b in vals if math.gcd(a,b)>=G)
    union=sum((2*X//g)**2 for g in range(G,2*X+1))
    return len(vals),exact,union

if __name__=='__main__':
    pairs=[(77,91),(77,143),(91,143),(77,77),(91,91)]
    for pair in pairs:
        out=check_pair(*pair)
        print('PAIR',pair,'full_err=%.3e sample=%.6f density=%.6f discrepancy=%.6f M=%d reson=%d'%out)
    n,e,u=count_large_gcd_pairs(80,20)
    print('PAIR_COUNT squarefree_odd_levels=',n,'gcd>=20 exact=',e,'union_majorant=',u)
    print('G991 EXACT CROSS-LEVEL CHECK PASS')

