from math import gcd, isqrt
from fractions import Fraction


def vp_cell_check(limit=12):
    n=0
    for e in range(limit+1):
        for a in range(limit+1):
            for f in range(limit+1):
                m=a+f
                r=max(e-m,0)
                Sexp=m if r>0 else a
                Lexp=Sexp+r
                assert Lexp==(e if m<e else a)
                gexp=min(Sexp,r)
                wexp=r-gexp
                if r>0:
                    assert gexp==min(m,e-m)
                    assert wexp==max(e-2*m,0)
                # refined character conductor t <= r
                for t in range(r+1):
                    Lchi=Sexp+t
                    gchi=min(Sexp,t)
                    wchi=t-gchi
                    assert Lchi<=Lexp
                    assert wchi==max(t-Sexp,0)
                n+=1
    return n


def egcd(a,b):
    if b==0: return (a,1,0)
    g,x,y=egcd(b,a%b)
    return g,y,x-(a//b)*y


def inv(a,m):
    return pow(a,-1,m)


def representative(cls,g,S):
    if g==1: return 1
    u=cls
    while gcd(u,S)!=1:
        u+=g
    return u


def packet_check(S,v,c0):
    assert gcd(c0,v)==1
    g=gcd(S,v); w=v//g; M=S*c0; Mfull=S*w*c0
    classes=[1] if g==1 else [u for u in range(1,g+1) if gcd(u,g)==1]
    seen=[]
    for cls in classes:
        u=representative(cls,g,S)
        gg,d,y=egcd(u,S); assert gg==1
        b=-y; assert u*d-S*b==1
        for yy in range(1,M+1):
            if gcd(yy,M)!=1: continue
            if (yy-c0*inv(u,g))%g if g>1 else False: continue
            # Unique CRT lift Yfull mod lcm(M,v)=Mfull:
            lifts=[]
            for Yfull in range(yy, Mfull+1, M):
                if (Yfull-c0*d)%v==0:
                    lifts.append(Yfull%Mfull)
            assert len(set(lifts))==1
            Yfull=lifts[0]
            # phase after n -> w*k is insensitive to the full lift modulo Mfull
            for m,k in [(7,11),(3,5)]:
                ordinary=Fraction(m*inv(yy,M)+k*yy,M)
                # X inverse is only needed mod M; Yfull reduces to yy mod M
                generalized=Fraction(m*inv(yy,M)+k*Yfull,M)
                assert (generalized-ordinary).denominator==1
                # Bessel argument equality after c -> sqrt(w)c and k -> wk, squared form
                # (m*w*k)/(w*M^2) = (m*k)/(M^2)
                assert Fraction(m*w*k,w*M*M)==Fraction(m*k,M*M)
            seen.append(yy%M)
    units=[y%M for y in range(1,M+1) if gcd(y,M)==1]
    assert sorted(seen)==sorted(units)
    return (S,v,c0,g,w,len(classes),len(units))

if __name__=='__main__':
    print('valuation cells',vp_cell_check())
    cases=[(4,8,3),(8,4,3),(6,12,5),(12,18,5),(9,27,4),(25,125,3),(18,24,5)]
    for z in cases:
        print(packet_check(*z))
    print('G684 LOCAL SOURCE-NORMALIZATION DIAGNOSTIC PASS')
