import math

PMAX=2_000_000
QMAX=251

def primes_upto(n):
    s=bytearray(b'\x01')*(n+1); s[:2]=b'\x00\x00'
    for p in range(2,int(n**0.5)+1):
        if s[p]: s[p*p:n+1:p]=b'\x00'*(((n-p*p)//p)+1)
    return [i for i in range(2,n+1) if s[i]]
ps=primes_upto(PMAX)
odds=[p for p in ps if p>2]

C2=1.0
for p in odds:
    C2*=1-1/(p-1)**2

# tailB[p index] = product b_r for r strictly after index.
b=[1-1/(p*(p-1)) for p in odds]
tail=[1.0]*(len(odds)+1)
for i in range(len(odds)-1,-1,-1):
    tail[i]=tail[i+1]*b[i]

# prefix singular-series factor through each odd prime.
prefS=[]
s=2*C2
for p in odds:
    s*= (p-1)/(p-2)
    prefS.append(s)

egamma=math.exp(0.5772156649015329)
rows=[]
for iq,q in enumerate(odds):
    if q>QMAX: break
    aq=(q-1)/(q-2)
    best=(float('inf'),None,None)
    # y=q means include primes <q, omit q, no >q additions.
    # S_pref(q)/a_q is exactly support through q except q.
    maxy=min(PMAX//4, int(4*q*q+100))
    for iy in range(iq, len(odds)):
        y=odds[iy]
        if y>maxy: break
        # D_{q,y}: full prefix to y except q.
        S=prefS[iy]/aq
        Bplus=tail[iy+1]
        A=b[iq]*Bplus
        F=S*(1-A)
        if F<best[0]: best=(F,y,iy)
    M,y,_=best
    L=2*C2
    for p in odds[:iq]: L*= (p-1)/(p-2)
    L/=q*(q-1)
    asym=2*egamma*math.log(q)/(q*q)
    rows.append((q,y,y/(q*q),M,L,M/L,M/asym))

print('q y* y/q^2 M(q)_trunc L(q)_trunc M/L M/(2e^gamma logq/q^2)')
for r in rows:
    print('%4d %7d %8.4f %.10g %.10g %7.4f %7.4f'%r)
