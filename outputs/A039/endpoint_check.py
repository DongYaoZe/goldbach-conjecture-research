from fractions import Fraction as Q

EPS=Q(1,10**10)
LAM=20*EPS
DELTA=Q(1,10**6)
S0=Q(11251,100000)
SX=Q(147,1280)+LAM/5
S1=Q(7,50)
A0=Q(175099,100000)
A1=Q(218873,125000)
PEAK=Q(25,128)

def lo1(s): return PEAK-s+DELTA
def lo2(s): return Q(19,160)-s/3-2*LAM/15+DELTA
def hi(s): return Q(25,96)-Q(4,3)*s-DELTA
def th0(s): return (1+s)/2
def th1(t): return Q(57,64)-Q(3,2)*t

verts=[]
for sa,sb,lo in [(S0,SX,lo1),(SX,S1,lo2)]:
    for s in [sa,sb]:
        for v in [lo(s),hi(s)]:
            verts.append((s,v))

nu_lo=4*EPS
nu_hi=Q(1,3)-4*EPS

def q3(s,v,nu):
    t=s+v
    return th1(t)-LAM-t-(nu-2*EPS)

checks={
    'q3_min': min(q3(s,v,nu) for s,v in verts for nu in [nu_lo,nu_hi]),
    'q1_min': min(nu-2*EPS for nu in [nu_lo,nu_hi]),
    'old_cover_min': min(th0(s)-LAM-3*s for s,v in verts),
    't_cap_min': min(Q(107,480)-(s+v) for s,v in verts),
    'freeze_power_min': min(1-s-2*v for s,v in verts),
    'outer_a0_min': min(1/A0-(th0(s)-LAM) for s,v in verts),
    'outer_a1_min': min(1/A1-(th0(s)-LAM) for s,v in verts),
    'level_gain_min': min(th1(s+v)-th0(s) for s,v in verts),
}

no_medium_gap=(1-40*EPS)*(Q(2,3)-3*EPS)-(Q(153,256)-20*EPS)
margin=Q(126034890773,31291000000000000)

for k,v in checks.items():
    assert v>0,(k,v)
    print(k, v, float(v))
assert no_medium_gap>0
assert margin>0
print('no_medium_gap',no_medium_gap,float(no_medium_gap))
print('stronger_margin',margin,float(margin))
print('half_margin',margin/2,float(margin/2))
print('PASS')
