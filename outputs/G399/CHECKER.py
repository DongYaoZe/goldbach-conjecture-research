from math import isqrt, gcd
from collections import defaultdict


def factor(n):
    out=[]; d=2
    while d*d<=n:
        if n%d==0:
            e=0
            while n%d==0:
                n//=d; e+=1
            out.append((d,e))
        d += 1 if d==2 else 2
    if n>1: out.append((n,1))
    return out


def mu(n):
    s=1
    for _,e in factor(n):
        if e>1: return 0
        s=-s
    return s


def primes_upto(n):
    return [k for k in range(2,n+1) if len(factor(k))==1 and factor(k)[0][1]==1]


def smooth(n,R):
    return all(p<=R for p,_ in factor(n))


def rad(n):
    r=1
    for p,_ in factor(n): r*=p
    return r


def log_vector(n):
    # formal log n = sum e_p log p
    return dict(factor(n))


def lambda_vector(n):
    f=factor(n)
    if len(f)==1:
        return {f[0][0]:1}
    return {}


def addvec(dst, src, mult=1):
    for k,v in src.items():
        dst[k]+=mult*v
        if dst[k]==0: del dst[k]


def test_mu_log(limit=120):
    for x in range(1,limit+1):
        got=defaultdict(int)
        for d in range(1,x+1):
            if x%d: continue
            md=mu(d)
            if md==0: continue
            k=x//d
            addvec(got, log_vector(k), md)
        if dict(got)!=lambda_vector(x):
            raise AssertionError((x,dict(got),lambda_vector(x)))
    return limit


def enumerate_reps(R,Q):
    # literal short collar e>=2: R/p < v < sqrt(R)
    reps=[]
    for p in primes_upto(R):
        e=2
        while p**e<=Q:
            pe=p**e
            for v in range(1,isqrt(R-1)+1):
                if not (R < p*v): continue
                if gcd(p,v)!=1 or mu(v)==0: continue
                # v<=R implies all prime divisors <=R automatically
                h=1
                while pe*v*h<=Q:
                    if smooth(h,R):
                        q=pe*v*h
                        # physical restrictions should be automatic
                        if not (q>R and smooth(q,R) and rad(q)>R):
                            raise AssertionError(('physical restriction fail',R,p,e,v,h,q))
                        reps.append((p,e,v,h,q))
                    h+=1
            e+=1
    return reps


def formal_packet(R,N,Q):
    # coefficients keyed by (pivot prime, Lambda-prime); exact log p * log ell basis
    full=defaultdict(int); typI=defaultdict(int); typII=defaultdict(int); reassembled=defaultdict(int)
    reps=enumerate_reps(R,Q)
    for p,e,v,h,q in reps:
        cv=mu(v)
        # direct d,k,m packet, diagnostic B=0 split: a^2 q <= N
        for m in range(1,(N-1)//q+1):
            mm=mu(m)
            if mm==0: continue
            x=N-q*m
            # reassembled complete packet via Lambda
            for ell,c in lambda_vector(x).items():
                reassembled[(p,ell)] += cv*mm*c
            for d in range(1,x+1):
                if x%d: continue
                md=mu(d)
                if md==0: continue
                k=x//d
                g=gcd(d,q); a=d//g
                side=typI if a*a*q<=N else typII
                for ell,exp in log_vector(k).items():
                    c=cv*md*mm*exp
                    full[(p,ell)] += c
                    side[(p,ell)] += c
    # strip zeros
    full={k:v for k,v in full.items() if v}
    typI={k:v for k,v in typI.items() if v}
    typII={k:v for k,v in typII.items() if v}
    reassembled={k:v for k,v in reassembled.items() if v}
    if full!=reassembled:
        raise AssertionError(('mu*log reassembly fail',R,N,Q,full,reassembled))
    recomb=defaultdict(int)
    for k,v in typI.items(): recomb[k]+=v
    for k,v in typII.items(): recomb[k]+=v
    recomb={k:v for k,v in recomb.items() if v}
    if full!=recomb:
        raise AssertionError(('full split fail',R,N,Q,full,recomb))
    return len(reps),len(full)


def main():
    n_mu=test_mu_log()
    pairs=0; reps=0
    for R in [5,7,11,13]:
        for N in range(30,111,2):
            Q=min(N-1,R**3)
            nr,_=formal_packet(R,N,Q)
            reps+=nr; pairs+=1
    print(f'OK: mu*log=Lambda formal identity checked for x<= {n_mu}')
    print(f'OK: e>=2 short-collar physical restrictions + exact full=Type-I+Type-II checked on {pairs} (R,N) pairs')
    print(f'raw representation instances traversed: {reps}')

if __name__=='__main__':
    main()
