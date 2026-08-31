from math import gcd
import cmath

pairs=selector=projectors=phase_checks=nonunits=0
examples=[]
for a0 in range(1,6):
    for q0 in range(2,11):
        if gcd(a0,q0)!=1:
            continue
        for B0 in range(1,7):
            for c0 in range(-2,3):
                N0=a0*B0-q0*c0
                if N0==0:
                    continue
                for j1 in range(-2,3):
                    for j2 in range(-2,3):
                        if j1==j2:
                            continue
                        q1=q0+a0*j1; q2=q0+a0*j2
                        if q1<=0 or q2<=0:
                            continue
                        if gcd(a0,q1)!=1 or gcd(a0,q2)!=1:
                            continue
                        B1=B0+c0*j1; B2=B0+c0*j2
                        Delta=j2-j1
                        g=gcd(q1,q2)
                        assert g==gcd(q1,Delta)==gcd(q2,Delta)
                        q1p=q1//g; q2p=q2//g
                        assert gcd(q1p,q2p)==1
                        for k in range(-2,3):
                            u=g*k
                            b1=B1+q1*k; b2=B2+q2*k
                            assert q2*b1-q1*b2==N0*Delta
                            assert b1==B1+q1p*u and b2==B2+q2p*u
                            selector+=1
                        for u in range(-4,5):
                            b1=B1+q1p*u; b2=B2+q2p*u
                            assert q2*b1-q1*b2==N0*Delta
                            z=sum(cmath.exp(2j*cmath.pi*s*u/g) for s in range(g))/g
                            assert abs(z-(1 if u%g==0 else 0))<1e-9
                            projectors+=1
                            for s in range(g):
                                lhs=cmath.exp(2j*cmath.pi*s*u/g)
                                rhs1=cmath.exp(2j*cmath.pi*s*(b1-B1)/q1)
                                rhs2=cmath.exp(2j*cmath.pi*s*(b2-B2)/q2)
                                assert abs(lhs-rhs1)<1e-9 and abs(lhs-rhs2)<1e-9
                                phase_checks+=1
                        if gcd(q1p,g)>1 or gcd(q2p,g)>1:
                            nonunits+=1
                            if len(examples)<5:
                                examples.append((q1,q2,g,q1p,q2p,gcd(q1p,g),gcd(q2p,g)))
                        pairs+=1
print(f'affine_pairs={pairs}')
print(f'physical_selector_checks={selector}')
print(f'projector_checks={projectors}')
print(f'phase_transfer_checks={phase_checks}')
print(f'noninvertible_qprime_mod_g_pairs={nonunits}')
print('examples=',examples)
print('ALL G641 FINITE CHECKS PASSED')
