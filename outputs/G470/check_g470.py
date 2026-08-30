from fractions import Fraction as F

ONE=F(1); HALF=F(1,2); THIRD=F(1,3)


def pars(beta):
    aI=F(1,4)/beta
    fm=F(2)-ONE/beta
    fp=F(3,4)/beta-ONE
    im=F(3)-F(3,2)/beta
    ip=F(2)/beta-F(3)
    gap=im-fp
    return aI,fm,fp,im,ip,gap


def irving_window(beta,k):
    if k==1:
        return None
    lo=F(2*k-1)*(2*beta-1)/(2*beta*(k-1))
    hi=F(k)/beta-F(2*k-1)
    return lo,hi


def in_open(x,a,b):
    return a<x<b


def generic_covered(theta,beta):
    aI,fm,fp,im,ip,gap=pars(beta)
    # FS Lemma 2.7, useful large-L/small-M orientation.
    if in_open(theta,fm,fp):
        return True
    # FS Cor. 2.6, large-L/small-M orientation.
    c_lo=F(4)-F(2)/beta
    c_hi=F(3,2)/beta-F(2)
    if in_open(theta,c_lo,c_hi):
        return True
    # Irving Lemma 3.1, all integer moments checked algebraically.
    for k in range(2,30):
        lo,hi=irving_window(beta,k)
        if in_open(theta,lo,hi):
            return True
    # Irving Lemma 3.2 fixed-numerator optimistic window (conductor factor suppressed).
    h3=F(3)/beta-F(5)
    if in_open(theta,fm,h3):
        return True
    return False


def check_beta(beta):
    assert F(9,16)<beta<F(7,12)
    aI,fm,fp,im,ip,gap=pars(beta)
    # The post-9/16 theorem gap is strict and contains 1/3.
    assert fp<THIRD<im
    assert gap>0
    assert gap==F(4)-F(9,4)/beta
    # A is allowed only below aI; this lies above the Irving-gap top until 7/12.
    assert im<aI
    # Needed for the v<1/3 hostile C witness.
    assert aI < 1-im
    assert gap<fm
    # In the gap both factors exceed Q^(1/3), so FS Cor. 2.5(b,c) are illegal;
    # Cor. 2.5(a), summed over q, is already >N.
    assert beta*fp > F(1,6)
    assert HALF + F(15,16)*beta > 1
    # k>=3 Irving windows end strictly below the FS upper endpoint.
    h3=F(3)/beta-F(5)
    assert h3<fp
    for k in range(3,30):
        lo,hi=irving_window(beta,k)
        assert hi<=h3
    # k=1 first term Q^(3/2)P^(1/2) is already too large.
    assert F(3,4)+beta/F(2)>1
    # FS Cor.2.6 other orientation starts above the Irving gap.
    c_lo=F(4)-F(2)/beta
    assert c_lo>im
    # Prime-specific theorem + absolute cofactor restoration cannot rescue any theta>=0.
    assert HALF + beta*F(11,12) > 1       # Baker second term at theta=0
    assert F(13,24) + beta*F(5,6) > 1    # FS prime-average second term at theta=0
    assert HALF + beta*F(9,10) > 1        # Irving Thm 1.1 Q x^(9/10) term at theta=0


def witness(beta,u,v):
    """Return a method-specific hostile Vaughan cell for u+v<1."""
    aI,fm,fp,im,ip,gap=pars(beta)
    assert u>=0 and v>=0 and u+v<1
    if u>=aI:
        return ('A', None)
    if v>=THIRD:
        if u>=THIRD:
            theta=THIRD
            assert fp<theta<im
            return ('B-balanced',theta)
        # u<1/3: choose a theta in the theorem gap above u.
        left=max(u,fp)
        theta=(left+im)/2
        assert u<theta<im and fp<theta
        s=1-v
        if theta<s:
            # C, k=1 face: d=P^theta, ell=P^(1-theta).
            assert theta>u and 1-theta>v
            return ('C-k=1',theta)
        else:
            # B, d=1 face: k=P^theta, ell=P^(1-theta).
            assert theta>=1-v and 1-theta<=v
            return ('B-d=1',theta)
    # v<1/3. Build a genuine C triple where every binary split misses all windows.
    y=(max(v,fp)+THIRD)/2
    z=(im-y)/2
    x=1-y-z
    assert y>v and fp<y<THIRD<im
    assert z>0 and z<gap and z<fm
    assert x>1-im>aI>u
    tx=1-x
    assert fp<tx<im
    assert fp<y<im
    assert not generic_covered(tx,beta)
    assert not generic_covered(y,beta)
    assert not generic_covered(z,beta)
    # Natural Type-I grouping has weighted dl side exponent x+y=1-z>1/2>aI.
    assert x+y>HALF>aI
    return ('C-triple',(x,y,z))


# Exact beta checks on a dense rational sample.
for n in range(1,200):
    beta=F(9,16) + (F(7,12)-F(9,16))*F(n,200)
    check_beta(beta)

# Cutoff-grid hostile witness checks.
count=0
classes={}
for beta in [F(451,800),F(563,1000),F(57,100),F(23,40),F(29,50),F(139,240)]:
    if not (F(9,16)<beta<F(7,12)):
        continue
    for iu in range(0,31):
        for iv in range(0,31):
            u=F(iu,60)
            v=F(iv,60)
            if u+v>=1:
                continue
            typ,data=witness(beta,u,v)
            classes[typ]=classes.get(typ,0)+1
            count+=1
            if typ in ('B-balanced','C-k=1','B-d=1'):
                assert data is not None and not generic_covered(data,beta)

# Near-critical quantitative threshold forced by A if v<1/3.
for beta in [F(451,800),F(57,100),F(23,40),F(139,240)]:
    if not (F(9,16)<beta<F(7,12)):
        continue
    aI,*_=pars(beta)
    wcrit=F(2,3)-aI
    assert F(2,9)<wcrit<F(5,21)

print('G470 exact algebra checks: PASS')
print('cutoff witnesses checked:',count)
print('witness classes:',classes)
print('gap endpoints at hostile top -> 2/7, 3/7')
print('near-critical cofactor no-go threshold -> 2/9 to 5/21')
