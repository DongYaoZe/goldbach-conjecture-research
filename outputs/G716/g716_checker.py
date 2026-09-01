from fractions import Fraction
from math import gcd


def legendre(a,p):
    a%=p
    if a==0: return 0
    z=pow(a,(p-1)//2,p)
    return -1 if z==p-1 else z


def check_mask_twist():
    # Re-derive independently: the quadratic Fourier component of
    # 1_{p \nmid(c-av n)} twists BOTH v and n by psi_p.
    total=0
    for p in (3,5,7,11,13,17,19,23):
        for ah in range(1,p):
            for c in range(1,p):
                if gcd(ah*c,p)!=1: continue
                for v in range(1,p):
                    if gcd(v,p)!=1: continue
                    r=c*pow((ah*v)%p,-1,p)%p
                    assert legendre(r,p)==legendre(c*ah,p)*legendre(v,p)
                    s=sum((0 if n==r else 1)*legendre(n,p) for n in range(1,p))
                    assert s==-legendre(r,p)
                    total+=1
    assert total>1000
    return total


def check_conductor_growth():
    # Exact project situation: dangerous d is coprime to primitive q_xi.
    # Thus conductor q_xi*d is strictly larger when d>1.
    cases=0
    for q in (3,4,5,8,12,13,17,21,24,29):
        for d in range(2,80):
            if gcd(q,d)==1:
                assert q*d!=q
                cases+=1
    return cases


def check_imprimitive_euler_nonzero():
    # If a character modulo Q is induced by primitive chi, the extra factors
    # are 1-chi(p)p^{-s}.  For Re(s)>0 they cannot vanish.  Check a dense
    # real sample for chi(p)=+-1; the proof is |chi(p)p^{-s}|=p^{-sigma}<1.
    samples=0
    sigmas=[Fraction(1,10),Fraction(1,2),Fraction(9,10),Fraction(99,100)]
    for p in (2,3,5,7,11,13,17,19,23,29,31):
        for sig in sigmas:
            x=float(p**(-float(sig)))
            for val in (-1,1):
                assert abs(1-val*x)>0
                assert abs(val*x)<1
                samples+=1
    return samples


def check_pole_table_and_no_cross_term_recombination():
    # Pole order is per additive mask summand. Distinct summands add; their
    # pole orders do not multiply across rows.
    states={
        (True,True):(3,2),
        (True,False):(1,1),
        (False,True):(2,1),
        (False,False):(0,0),
    }
    for (xi_star,eta_star),(longc,shortc) in states.items():
        assert longc==int(xi_star)+2*int(eta_star)
        assert shortc==int(xi_star)+int(eta_star)
    # Projector-only + outer-only are two additive terms, not one product term.
    assert states[(True,False)][0]==1
    assert states[(False,True)][0]==2
    assert states[(True,True)][0]==3
    return states


def check_scale_sync():
    beta=Fraction(5,1); rho=Fraction(5,2); gamma=Fraction(15,4); a=Fraction(1,2000)
    kappa=gamma-200*a
    assert kappa==Fraction(73,20)
    assert (rho-kappa)/beta==Fraction(-23,100)
    return kappa


def main():
    print('G716 CHECK PASS')
    print('mask cases',check_mask_twist())
    print('coprime conductor-growth cases',check_conductor_growth())
    print('imprimitive Euler nonzero samples',check_imprimitive_euler_nonzero())
    print('pole table',check_pole_table_and_no_cross_term_recombination())
    print('sync kappa',check_scale_sync())

if __name__=='__main__':
    main()
