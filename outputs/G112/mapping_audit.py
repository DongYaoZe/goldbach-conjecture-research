from math import gcd

def is_prime(n):
    if n<2: return False
    d=2
    while d*d<=n:
        if n%d==0: return False
        d += 1 if d==2 else 2
    return True

def audit(N,p):
    rows=[]
    H,a=divmod(N,p)
    for r in range(1,N//p+1):
        q=N-p*r
        if q<1: continue
        k=H-r
        assert q==p*k+a
        assert r==H-k
        assert (N-q)%p==0 and (N-q)//p==r
        rows.append((r,q,k))
    # A representation mu(r) Lambda(q) = mu(q+h) Lambda(q) would need h=r-q constant.
    diffs={r-q for r,q,k in rows[:min(20,len(rows))]}
    return H,a,rows,diffs

print('Affine slope invariant: L_mu(r)=r has slope 1; L_Lambda(r)=N-p*r has slope -p.')
print('Under any nonconstant affine reparametrization r=A*n+B, the slopes become A and -p*A,')
print('so their ratio remains -p. Unit-slope additive-shift HLC forms have ratio +1.')
print('For every positive prime p, -p != +1; hence no common affine reparametrization turns both forms into n+constant.')
print()
for N,p in [(100,3),(100,7),(122,5),(210,11)]:
    H,a,rows,diffs=audit(N,p)
    print(f'N={N}, p={p}: N=p*H+a with H={H}, a={a}.')
    print('  exact progression normal form: r=H-k, q=N-pr=p*k+a')
    print('  first pairs (r,q,k):',rows[:4])
    print('  values r-q over first entries:',sorted(diffs)[:8], 'count=',len(diffs))
    if len(rows)>=2:
        assert len(diffs)>1, 'unexpected constant additive shift'
print('\nAll exact change-of-variable identities and nonconstant-shift checks passed.')
