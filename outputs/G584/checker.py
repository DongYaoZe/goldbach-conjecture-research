from fractions import Fraction
from math import gcd

# Exact equality exponents.
for beta in [Fraction(9,16), Fraction(23,40), Fraction(7,12)]:
    h = beta - Fraction(1,2)
    r = 2*beta - 1
    g = Fraction(3,2) - 2*beta
    p = beta
    assert r == 2*h
    assert r + g == Fraction(1,2)
    assert h + r + g == p
    assert p - (h+r) == g
    assert g - (h+r) == 3 - 5*beta
    assert 3 - 5*beta > 0
    print('beta', beta, 'H', h, 'R', r, 'G', g, 'G/(HR)', 3-5*beta)

# Exact bounded-shift divisibility lemma on a finite universe.
# If A p1 - B p2 = k n, A,B<n, n prime, then gcd(A,B)|k.
# Also for k != 0 with p1=p2=p, p!=n and p>|k|, no solution is possible.
primes = [11,13,17,19,23,29,31,37,41,43]
n = 101
hits = 0
for A in range(1,60):
    for B in range(1,60):
        for p1 in primes:
            for p2 in primes:
                d = A*p1-B*p2
                if d % n:
                    continue
                k = d//n
                if k == 0 or abs(k)>20:
                    continue
                hits += 1
                assert k % gcd(A,B) == 0
                if p1 == p2 and p1 > abs(k):
                    raise AssertionError((A,B,p1,p2,k))
print('finite nonzero-shift hits checked', hits)

# General-solution parameterization check for coprime a,b.
for a in range(1,12):
    for b in range(1,12):
        if gcd(a,b) != 1:
            continue
        c = 3
        n0 = 101
        sols=[]
        for x in range(-200,201):
            for y in range(-200,201):
                if a*x-b*y == c*n0:
                    sols.append((x,y))
        if len(sols) >= 2:
            x0,y0=sols[0]
            for x,y in sols[1:]:
                assert (x-x0) % b == 0
                t=(x-x0)//b
                assert y-y0 == a*t
print('linear parameterization PASS')

# Harmonic pair ledger: sum_{h1,h2<=H} 1/max(h1,h2) = 2H-H_H.
for H in [10,100,1000]:
    s=sum(Fraction(1,max(i,j)) for i in range(1,H+1) for j in range(1,H+1))
    harmonic=sum(Fraction(1,m) for m in range(1,H+1))
    assert s == 2*H-harmonic
    print('H',H,'pair harmonic / H',float(s/H))

print('CHECK=PASS')
