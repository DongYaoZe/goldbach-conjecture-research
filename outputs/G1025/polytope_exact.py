from fractions import Fraction as Q

# Exact coefficient-level/source-shrink algebra for G1025.
K=Q(7,32)
EPS=Q(1,10_000_000_000)
SHRINK=20*EPS
ASHIFT=8*EPS
PEAK=Q(25,128)
T0=Q(107,480)
S0=Q(1,9)
SX=Q(9,80)
S1=Q(19,96)


def th_first(x): return (1+x)/2
def th_mid(x): return (Q(32)-34*x)/39
def th_desc(x): return Q(57,64)-Q(3,2)*x
def theta(x): return min(th_first(x),th_mid(x),th_desc(x))


def endpoint_patterns(s,v,T):
    """nu->0 closure bounds, with the vanishing residual factor put in A.

    Each tuple is (name,B,C).  R=T-s-v.  The other residual factor is in B or C;
    exposed s,v are each in B/C.  Source constraints at nu=0 are then checked.
    """
    R=T-s-v
    out=[]
    for sb in (0,1):
        for vb in (0,1):
            b0=(s if sb else 0)+(v if vb else 0)
            for resB in (0,1):
                B=b0+(R if resB else 0)
                C=T-B
                p2=B+2*C
                p3=K+5*B+2*C
                p4=2*K*(C-B)+5*B+2*C
                out.append(((sb,vb,resB),p2,p3,p4))
    return out


def exact_global_checks():
    assert S0 < SX < PEAK < S1 < Q(1,5)
    assert theta(PEAK)==Q(153,256)
    assert th_desc(T0)-T0==Q(1,3)  # origin of the old artificial cutoff

    # All nu=0 patterns with the remaining residual in B are below the old level.
    # The only potentially largest such pattern is exposed s,v both in C:
    # T <= 3(32(s+v)+19)/160 < 3(64s+19)/160.
    # Check the two linear s-pieces against theta(s).
    b_at_peak=Q(3,160)*(64*PEAK+19)
    b_at_s1=Q(3,160)*(64*S1+19)
    assert b_at_peak < th_first(PEAK)
    assert b_at_s1 == th_desc(S1)

    # Other residual-in-B patterns have the even smaller uniform ceiling 0.475.
    weak=Q(3,160)*(32*S1+19)
    assert weak==Q(19,40) and weak < theta(S0)
    assert Q(57,160) < theta(S0)
    assert Q(1,2) < theta(S0)

    # Therefore the only endpoint patterns that can beat the old level are:
    # both exposed in B, residual in C -> theta(s+v);
    # s in B,v in C,residual C -> theta(s);
    # s in C,v in B,residual C -> theta(v).
    return True


def product_main_margins(t,branch):
    """Main product assignment: ell,p in B; residual split A,C.
    Set A=nu-8eps and T*=theta(t)-20eps.  Returns reserves to RHS 1,2,2.
    """
    T=(th_first(t) if branch=='first' else th_desc(t))-SHRINK
    # P2,P3,P4 after substitution.
    p2=2*T-t+16*EPS
    p3=K+2*T+3*t+8*EPS
    p4=(2+2*K)*T+(3-4*K)*t+(8+16*K)*EPS
    return 1-p2,2-p3,2-p4


def product_tail_margins(t):
    """Tail product assignment: ell in B,p in A; residual split A,B,C=0.
    Evaluate worst source inequalities at nu=R*=T*-t.
    """
    T=th_desc(t)-SHRINK
    R=T-t
    nu=R
    # A=nu-8eps, B=T-A, C=0.
    A=nu-ASHIFT;B=T-A
    p2=2*nu+B
    p3=K+nu+A+5*B
    p4=2*K*(nu-B)+nu+A+5*B
    return 1-p2,2-p3,2-p4


def switched_margins(v,branch):
    """Low/high switched assignments have identical source exponents after A=nu-8eps:
    A=nu-8eps, B=v, C=T*-v-nu+8eps.
    """
    T=(th_first(v) if branch=='first' else th_desc(v))-SHRINK
    # nu cancels from all three non-P1 constraints.
    p2=2*T-v+16*EPS
    p3=K+3*v+2*T+8*EPS
    p4=(2+2*K)*T+(3-4*K)*v+(8+16*K)*EPS
    return 1-p2,2-p3,2-p4


def source_shrink_checks():
    # Main product assignment: reserves are minimized at the anatomy peak / exact branch.
    for t,br in [(S0,'first'),(PEAK,'first'),(PEAK,'desc'),(T0,'desc')]:
        r=product_main_margins(t,br)
        assert min(r)>0,(t,br,r)
    # Expected exact worst reserves.
    r=product_main_margins(PEAK,'first')
    # P2 and P3 are the tight anatomy faces at PEAK; P4 has macroscopic slack.
    assert r[0]==24*EPS and r[1]==32*EPS and r[2]>Q(1,10)

    # Product tail is only needed around/after T0; it overlaps the main assignment.
    for t in [T0, T0+Q(1,100000), Q(223,1000)]:
        r=product_tail_margins(t)
        assert min(r)>0,(t,r)
    rt=product_tail_margins(T0)
    # The tail starts exactly where its P3 face would touch without shrink.
    assert rt[1]==8*EPS and rt[2]>Q(1,10)

    # Main covers nu <= R*+8eps; tail is valid from nu=R*, hence 8eps overlap.
    T=th_desc(T0)-SHRINK;R=T-T0
    assert (R+ASHIFT)-R==ASHIFT
    # Tail reaches nu=1/3 with huge factor-split room throughout the thin extension.
    s=SX; t=(Q(25,32)-s)/3; v=t-s; T=th_desc(t)-SHRINK; R=T-t
    assert R+v+ASHIFT > Q(1,3)
    assert R-v-ASHIFT > 0

    # Switched branch source reserves on both sides of v=PEAK.
    for v,br in [(Q(3,16),'first'),(PEAK,'first'),(PEAK,'desc'),(S1,'desc')]:
        r=switched_margins(v,br)
        assert min(r)>0,(v,br,r)
    rs=switched_margins(PEAK,'first')
    assert rs[0]==24*EPS and rs[1]==32*EPS and rs[2]>Q(1,10)

    # Low switched assignment covers nu<=R*+8eps; high covers nu>=s+8eps.
    # Away from an O(eps) diagonal strip they overlap.  A 16eps diagonal inset suffices.
    DIAG=16*EPS
    s=S1;v=s-DIAG;T=th_desc(v)-SHRINK;R=T-s-v
    assert R>=s
    assert T-v+ASHIFT > Q(1,3)
    return True


def numerical_spot_checks():
    # The old 107/480 wall is not a legal boundary: this exact rational point is beyond it,
    # still in the positive product-gain region.
    s=Q(14,125)       # .112
    v=Q(111,1000)     # .111
    t=s+v
    assert t>T0 and t<(Q(25,32)-s)/3
    assert theta(t)>theta(s)
    # Its descending residual level is just below 1/3, requiring the tail assignment.
    R=theta(t)-t
    assert R<Q(1,3)
    return {'s':s,'v':v,'t':t,'R':R,'old':theta(s),'new':theta(t)}

if __name__=='__main__':
    exact_global_checks();source_shrink_checks();z=numerical_spot_checks()
    print('EXACT_GLOBAL_CHECKS=PASS')
    print('SOURCE_SHRINK_CHECKS=PASS')
    for k,v in z.items(): print(k,'=',v,float(v))
    print('old_cutoff_residual_identity=',th_desc(T0)-T0,float(th_desc(T0)-T0))
    print('thin_extension_s_interval=',S0,SX,float(S0),float(SX))
