from fractions import Fraction
import random
import cmath


def check_gauge_invariance():
    random.seed(725)
    worst = 0.0
    for _ in range(5000):
        def z():
            return complex(random.randint(-20,20), random.randint(-20,20)) / 7
        W,I,V,M = z(),z(),z(),z()
        A = W*(M-1)*V
        B = W*(I-M*V)
        U = W*(I-V)
        worst=max(worst,abs(A+B-U))
    assert worst < 1e-10
    return worst


def local_sigma(ell,a,b,c):
    # exact hostile-certified local factor on the primitive material domain
    if c % ell == 0:
        assert a % ell != 0 and b % ell != 0
        return Fraction(ell,ell-1)
    if a % ell == 0 or b % ell == 0:
        return Fraction(ell,ell-1)
    return Fraction(ell*(ell-2),(ell-1)**2)


def check_local_projection():
    for ell in [3,5,7,11,13,17,19]:
        for c in [1,2,3,5,6,7,10,11]:
            vals=[]
            for a in range(ell):
                for b in range(ell):
                    if c % ell == 0:
                        if a==0 or b==0:
                            continue
                    else:
                        if a==0 and b==0:
                            continue
                    vals.append(local_sigma(ell,a,b,c))
            mean=sum(vals,Fraction(0))/len(vals)
            expected=(Fraction(ell,ell-1) if c%ell==0 else Fraction(ell*ell,ell*ell-1))
            assert mean==expected,(ell,c,mean,expected)
    return True


def check_centered_weight_counterexample():
    # ell=3, c=1: uniform centered local mode has exact mean zero,
    # but a nonuniform physical weight can give nonzero weighted mean.
    ell=3; c=1
    pts=[]
    for a in range(ell):
        for b in range(ell):
            if a==0 and b==0:
                continue
            pts.append((a,b,local_sigma(ell,a,b,c)))
    mean=sum(v for _,_,v in pts)/len(pts)
    centered=[(a,b,v-mean) for a,b,v in pts]
    assert sum(v for _,_,v in centered)==0
    # weight the one-zero states only
    weighted=sum(v for a,b,v in centered if (a==0) ^ (b==0))
    assert weighted != 0
    return mean,weighted


def check_constant_stage_recombination():
    # Symbolically sampled rational cells with S=A+F.
    random.seed(1725)
    for _ in range(5000):
        I=Fraction(random.randint(-30,30),random.randint(1,12))
        V=Fraction(random.randint(-30,30),random.randint(1,12))
        A=Fraction(random.randint(-30,30),random.randint(1,12))
        F=Fraction(random.randint(-30,30),random.randint(1,12))
        stageA_const=(A-1)*V
        stageA_cent=F*V
        stageB_inc=I
        stageB_const=-A*V
        stageB_cent=-F*V
        assert stageA_const+stageB_const == -V
        assert stageA_cent+stageB_cent == 0
        assert stageA_const+stageA_cent+stageB_inc+stageB_const+stageB_cent == I-V
    return True


def check_cross_term_not_sign_definite():
    # There is no algebraic sign forced on 2 Re(A conj(B)).
    examples=[(1,1),(1,-1),(1,1j),(2+3j,-4+5j)]
    signs=[]
    for a,b in examples:
        x=2*(a*b.conjugate()).real
        signs.append(x)
    assert any(x>0 for x in signs) and any(x<0 for x in signs) and any(abs(x)<1e-12 for x in signs)
    return signs


if __name__=='__main__':
    w=check_gauge_invariance()
    check_local_projection()
    mean,weighted=check_centered_weight_counterexample()
    check_constant_stage_recombination()
    signs=check_cross_term_not_sign_definite()
    print(f'gauge invariance: PASS maxerr={w:.3e}')
    print('one-prime constant projection: PASS')
    print(f'centered local mode uniform mean=0 but weighted mean nonzero: PASS mean={mean} weighted={weighted}')
    print('Stage-A/Stage-B constant+centered recombination: PASS')
    print(f'cross term sign is not algebraically fixed: PASS samples={signs}')
    print('ALL G725 CHECKS PASSED')
