import mpmath as mp
mp.mp.dps=50

def th(s):
    return min((1+s)/2,(32-34*s)/39,mp.mpf(57)/64-mp.mpf(3)*s/2)
def h(u):
    if u<=2: return mp.mpf('0')
    return mp.log(u-1)/u
def sigma(L): return max(mp.mpf(1)/9,2*L-1)
def Delta(L):
    lo=sigma(L); hi=mp.mpf(19)/96
    if lo>=hi: return mp.mpf('0')
    pts=[lo]
    for z in [mp.mpf(25)/128,L/3]:
        if lo<z<hi: pts.append(z)
    pts.append(hi); pts=sorted(set(pts))
    return 4*sum(mp.quad(lambda s:(h(th(s)/s-1)-h(L/s-1))/s**2,[a,b]) for a,b in zip(pts,pts[1:]))
def K(a):
    U=1/a
    pts=[mp.mpf('0.5')]
    for z in [mp.mpf(5)/9, U]:
        if pts[-1]<z<U: pts.append(z)
    pts.append(U)
    E=sum(mp.quad(lambda L:Delta(L)/(L*(1-L)),[aa,bb]) for aa,bb in zip(pts,pts[1:]))
    K0=4*(2-a-mp.log(a-1))
    return K0-E,E

for L in [mp.mpf('0.5652266289'),mp.mpf('0.54'),mp.mpf('0.52'),mp.mpf('0.50')]:
    print('Delta',L,Delta(L))
for a in [mp.mpf('1.752'),mp.mpf('1.75105580114')]:
    k,e=K(a); print('a',a,'E',e,'K',k,'diff',k-mp.mpf('1.9728'))
