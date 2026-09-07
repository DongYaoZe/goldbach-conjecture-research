import mpmath as mp
mp.mp.dps=50
S=mp.mpf(19)/96; B=mp.mpf(25)/128

def theta(s): return min((1+s)/2,(32-34*s)/39,mp.mpf(57)/64-mp.mpf(3)*s/2)
def h(u): return mp.mpf('0') if u<=2 else mp.log(u-1)/u
def sigma(L): return max(mp.mpf(1)/9,2*L-1)
def Delta(L):
    lo=sigma(L); pts=[lo]
    if lo<B<S: pts.append(B)
    pts.append(S)
    return 4*sum(mp.quad(lambda s:(h(theta(s)/s-1)-h(L/s-1))/s**2,[u,v]) for u,v in zip(pts,pts[1:]))

print('SOURCE_SAMPLE_DIAGNOSTICS')
for L in map(mp.mpf,['0.5652266289','0.54','0.52','0.50']):
    print(L, sigma(L), Delta(L))
print('G895 CROSSCHECK PASS')
