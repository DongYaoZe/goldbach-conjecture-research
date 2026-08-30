#!/usr/bin/env python3
"""Exact arithmetic/finite checker for Goldbach child G387.

Checks:
1. exact rational exponent ledgers for the G356 coefficient-blind scale and
   the Fouvry-Shparlinski Section-2 conditional transfers;
2. threshold identities beta=8/15, 6/11, 9/16;
3. required direct fixed savings at beta=10/19, 8/15, 13/24;
4. exact balanced-divisor symmetrization of kappa=mu*mu on squarefree
   all-small u, and examples showing the balanced multiplicity is genuinely
   arithmetic (not a function of omega alone).
"""
from fractions import Fraction as F


def factor_squarefree(n):
    x=n
    ps=[]
    p=2
    while p*p<=x:
        if x%p==0:
            x//=p
            if x%p==0:
                return None
            ps.append(p)
            while x%p==0:
                x//=p
        p+=1
    if x>1:
        ps.append(x)
    return ps


def divisors_from_primes(ps):
    ds=[1]
    for p in ps:
        ds += [d*p for d in list(ds)]
    return sorted(ds)


def kappa_squarefree(n):
    ps=factor_squarefree(n)
    if ps is None:
        raise ValueError('not squarefree')
    return (-2)**len(ps)


def balanced_divisors(n):
    ps=factor_squarefree(n)
    if ps is None:
        return []
    return [d for d in divisors_from_primes(ps)
            if d**3 >= n and d**3 <= n*n]


def check_exponents():
    walls=[('BC',F(10,19)),('benchmark',F(8,15)),('13/24',F(13,24)),('9/16',F(9,16))]
    expected={
        'BC': (F(77,76),F(151,152),F(445,456),F(56,57)),
        'benchmark': (F(61,60),F(1,1),F(353,360),F(89,90)),
        '13/24': (F(49,48),F(129,128),F(71,72),F(287,288)),
        '9/16': (F(33,32),F(263,256),F(1,1),F(65,64)),
    }
    for name,b in walls:
        eorth=F(3,4)+b/F(2)
        e25=F(1,2)+F(15,16)*b
        e26=F(5,8)+F(2,3)*b
        e24=F(1,2)+F(11,12)*b
        got=(eorth,e25,e26,e24)
        assert got==expected[name], (name,got,expected[name])
        print(name,'beta=',b,'Eorth=',eorth,'E25=',e25,'E26=',e26,'E24=',e24)

    # Threshold identities at alpha=1/2.
    assert F(1,2)+F(15,16)*F(8,15)==1
    assert F(1,2)+F(11,12)*F(6,11)==1
    assert F(5,8)+F(2,3)*F(9,16)==1

    # Direct saving sigma from Eorth < 1+sigma.
    assert (F(3,4)+F(10,19)/2)-1 == F(1,76)
    assert (F(3,4)+F(8,15)/2)-1 == F(1,60)
    assert (F(3,4)+F(13,24)/2)-1 == F(1,48)

    # Selector-complexity margins for Corollary 2.6 quality.
    assert 1-(F(5,8)+F(2,3)*F(10,19)) == F(11,456)
    assert 1-(F(5,8)+F(2,3)*F(8,15)) == F(7,360)
    assert 1-(F(5,8)+F(2,3)*F(13,24)) == F(1,72)

    # Collapsing one balanced factor row-by-row is already supercritical.
    # Best possible balanced row is t=beta/3, giving 5/8+5beta/6.
    assert F(5,8)+F(5,6)*F(1,2) == F(25,24)
    print('PASS exact exponent and saving ledgers')


def check_balanced_symmetrization(limit=5000):
    tested=0
    for u in range(2,limit):
        ps=factor_squarefree(u)
        if ps is None or not ps:
            continue
        if max(ps)*max(ps) >= u:  # strict all-small relative to sqrt(u)
            continue
        B=balanced_divisors(u)
        assert B, ('G356 balance failure',u,ps)
        ku=kappa_squarefree(u)
        total=0
        for d in B:
            e=u//d
            assert d*e==u
            assert __import__('math').gcd(d,e)==1
            assert kappa_squarefree(d)*kappa_squarefree(e)==ku
            total += kappa_squarefree(d)*kappa_squarefree(e)
        assert total == len(B)*ku
        tested+=1
    assert tested>0
    print('PASS balanced symmetrization for',tested,'squarefree all-small u <',limit)

    # Same omega, different balanced multiplicity: r_B is not only an omega weight.
    B30=balanced_divisors(30)
    B70=balanced_divisors(70)
    assert len(factor_squarefree(30))==len(factor_squarefree(70))==3
    assert len(B30)==2 and len(B70)==4
    print('PASS arithmetic multiplicity witness: r_B(30)=2, r_B(70)=4')


if __name__=='__main__':
    check_exponents()
    check_balanced_symmetrization()
    print('all G387 exact checks passed')