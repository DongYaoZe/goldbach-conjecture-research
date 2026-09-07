import sys,os,math
sys.path.insert(0,os.path.dirname(__file__))
import legal_polytope as L

PEAK=25/128
S0=1/9
S1=19/96

def proposed(s,v):
    old=L.theta(s); z=old; tag='old'
    if s <= PEAK+1e-12:
        vmax=min(s,107/480-s,(25/32-4*s)/3)
        if v <= vmax+1e-12 and L.theta(s+v)>z:
            z=L.theta(s+v);tag='product'
    if s >= PEAK-1e-12:
        vmin=25/32-3*s
        if v>=vmin-1e-12 and v<=s+1e-12 and L.theta(v)>z:
            z=L.theta(v);tag='switched'
    return z,tag

bad_cover=[]; extra=[]; stats={'old':0,'product':0,'switched':0}
N=45
for i in range(N):
    s=S0+(S1-S0)*(i+0.5)/N
    for j in range(N):
        v=s*(j+0.5)/N
        T,tag=proposed(s,v);stats[tag]+=1
        if not L.merged_coverage(s,v,T-2e-7):
            bad_cover.append((s,v,T,tag))
        # Is there any current-interface level materially above proposed?
        if L.merged_coverage(s,v,T+2e-5):
            extra.append((s,v,T,tag))
print('stats',stats,'bad_cover',len(bad_cover),'extra_above_2e-5',len(extra))
print('bad first',bad_cover[:15])
print('extra first',extra[:30])

# Probe potential extra points more tightly by bisection.
for s,v,T,tag in extra[:20]:
    lo=T; hi=0.625
    for _ in range(36):
        m=(lo+hi)/2
        if L.merged_coverage(s,v,m):lo=m
        else:hi=m
    print('EXTRA',s,v,tag,'proposed',T,'max',lo,'delta',lo-T)
