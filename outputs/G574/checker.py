from fractions import Fraction
from math import gcd

# Endpoint/power ledger.
for beta in (Fraction(9,16), Fraction(23,40), Fraction(7,12)):
    lam = 2*beta - 1
    nu = Fraction(3,2) - 2*beta
    diag = lam + beta + nu/2
    cexp = lam + 2*nu
    dexp = cexp - beta
    hexp = beta - Fraction(1,2)
    assert nu-lam >= Fraction(1,6)
    assert diag < 1
    assert dexp + hexp - cexp == Fraction(-1,2)
    print(f'beta={beta} lambda={lam} nu={nu} nu-lambda={nu-lam} diag={diag} DH/c={dexp+hexp-cexp}')

# Exact reciprocal/CRT Gram identity on finite coprime samples.
def inv(a,m): return pow(a,-1,m)
def modfrac(fr):
    # Compare rational exponents modulo 1.
    return fr - (fr.numerator // fr.denominator)

checks=0
for r in (2,3,5,7,11):
  for p1 in (13,17,19,23):
    for p2 in (29,31,37,41):
      if gcd(r,p1*p2)>1: continue
      c=r*p1*p2
      for n in range(43,90):
        if gcd(n,c)>1: continue
        for A in (1,5,17,53):
          lhs=Fraction(A*inv(r*p1,n),n)-Fraction(A*inv(r*p2,n),n)
          rhs=Fraction(A*(p1-p2)*inv(n,c),c)+Fraction(A,n*r*p1)-Fraction(A,n*r*p2)
          assert modfrac(lhs-rhs)==0,(r,p1,p2,n,A,lhs,rhs)
          checks+=1
print('PASS CRT/reciprocity Gram identity checks=',checks)
print('PASS endpoint gap, diagonal, and completion ledgers')
