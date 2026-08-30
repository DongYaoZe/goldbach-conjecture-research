from collections import defaultdict
from fractions import Fraction


def factor(n):
    out = {}
    p = 2
    x = n
    while p*p <= x:
        while x % p == 0:
            out[p] = out.get(p, 0) + 1
            x //= p
        p += 1 if p == 2 else 2
    if x > 1:
        out[x] = out.get(x, 0) + 1
    return out


def mu(n):
    f = factor(n)
    if any(e > 1 for e in f.values()):
        return 0
    return -1 if len(f) % 2 else 1


def divisors(n):
    ds = [1]
    for p,e in factor(n).items():
        old = ds[:]
        pp = 1
        extra = []
        for _ in range(e):
            pp *= p
            extra += [d*pp for d in old]
        ds += extra
    return sorted(ds)


def logvec(n):
    return {p: Fraction(e) for p,e in factor(n).items()}


def addv(dst, src, c=Fraction(1)):
    for p,v in src.items():
        dst[p] += c*v
        if dst[p] == 0:
            del dst[p]


def q_direct(n, R):
    z = defaultdict(Fraction)
    for a in divisors(n):
        if a <= R:
            continue
        ma = mu(a)
        if not ma:
            continue
        addv(z, logvec(n//a), Fraction(ma))
    return dict(z)


def E_from_Q(N, R):
    z = defaultdict(Fraction)
    for y in range(R+1, N):
        my = mu(y)
        if not my:
            continue
        q = q_direct(N-y, R)
        addv(z, q, Fraction(my))
    return dict(z)


def E_ab(N, R, alo=None, ahi=None):
    z = defaultdict(Fraction)
    for a in range(R+1, N):
        if alo is not None and a <= alo:
            continue
        if ahi is not None and a > ahi:
            continue
        ma = mu(a)
        if not ma:
            continue
        b = 1
        while a*b < N-R:
            y = N-a*b
            my = mu(y)
            if my:
                addv(z, logvec(b), Fraction(ma*my))
            b += 1
    return dict(z)


def E_residual_swapped(N, R, Q):
    z = defaultdict(Fraction)
    # Exact integer endpoint form of sum over a>Q, a*b < N-R.
    for b in range(2, N+1):
        any_a = False
        for a in range(max(R,Q)+1, N):
            if a*b >= N-R:
                break
            any_a = True
            ma = mu(a)
            my = mu(N-a*b)
            if ma and my:
                addv(z, logvec(b), Fraction(ma*my))
        if not any_a and b > (N-R-1)//(max(R,Q)+1):
            break
    return dict(z)


def small_radical(n, R):
    s = 1
    for p in factor(n):
        if p <= R:
            s *= p
    return s


def first_crossing(n, R):
    prod = 1
    for j,p in enumerate(sorted(factor(n)),1):
        prod *= p
        if prod > R:
            return prod,p,j
    return None


def check():
    pairs = 0
    splits = 0
    for R in [1,2,3,4,5,7,10,13]:
        for N in range(max(6,R+3), 95):
            a = E_from_Q(N,R)
            b = E_ab(N,R)
            assert a == b, ("E expansion",N,R,a,b)
            pairs += 1
            for Q in [R, R+1, max(R, N//4), max(R, int(N**0.5))]:
                low = E_ab(N,R,ahi=Q)
                high = E_ab(N,R,alo=Q)
                s = defaultdict(Fraction); addv(s,low); addv(s,high)
                assert dict(s) == a, ("split",N,R,Q)
                assert high == E_residual_swapped(N,R,Q), ("swap",N,R,Q)
                splits += 1

    # G232 centered stopping dichotomy for squarefree n>R.
    stops = 0
    for R in [3,5,10,17,30]:
        for n in range(R+1,1200):
            if mu(n) == 0:
                continue
            c,p,j = first_crossing(n,R)
            sr = small_radical(n,R)
            assert (p <= R) == (sr > R), ("dichotomy",R,n,c,p,j,sr)
            assert (p > R) == (sr <= R), ("dichotomy2",R,n,c,p,j,sr)
            stops += 1

    assert first_crossing(22,10) == (22,11,2)
    print(f"route111 exact centered-collar identities: PASS ({pairs} N,R pairs; {splits} splits; {stops} stopping cases)")

if __name__ == '__main__':
    check()
