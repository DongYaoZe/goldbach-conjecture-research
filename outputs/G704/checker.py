from fractions import Fraction
import math

# exact exponent ledger
lo=Fraction(9,16); hi=Fraction(7,12)
def eG(b): return Fraction(3,2)-2*b
def eA_N(b): return 3*b-Fraction(3,2)
def eT(b): return 3-5*b
def eSqrtG(b): return eG(b)/2
def alphaP(b): return eA_N(b)/b
assert eT(lo)==eSqrtG(lo)
assert alphaP(lo)==Fraction(1,3)
assert alphaP(hi)==Fraction(3,7)
assert eG(lo)==Fraction(3,8)
assert eG(hi)==Fraction(1,3)
assert eT(hi)==Fraction(1,12)
assert eSqrtG(hi)==Fraction(1,6)
for b in [Fraction(91,160), Fraction(4,7), Fraction(23,40), Fraction(139,240)]:
    if lo < b < hi:
        assert eT(b)<eSqrtG(b)
        assert Fraction(1,3)<alphaP(b)<Fraction(3,7)
print('endpoint/crossing ledger PASS')
print('beta=9/16: G',eG(lo),'A_N',eA_N(lo),'T',eT(lo),'sqrtG',eSqrtG(lo),'A_as_P',alphaP(lo))
print('beta=7/12: G',eG(hi),'A_N',eA_N(hi),'T',eT(hi),'sqrtG',eSqrtG(hi),'A_as_P',alphaP(hi))

# exact Diophantine parameterization checks for coprime slopes
checks=0
for A in range(1,18):
  for B in range(1,18):
    if math.gcd(A,B)!=1: continue
    for C in range(-45,46):
      if C==0: continue
      sols=[]
      for p1 in range(2,80):
        for p2 in range(2,80):
          if A*p1-B*p2==C:
            sols.append((p1,p2))
      if len(sols)<2: continue
      p10,p20=sols[0]
      for p1,p2 in sols[1:]:
        dp1=p1-p10; dp2=p2-p20
        assert dp1%B==0 and dp2%A==0
        t=dp1//B
        assert dp2//A==t
        checks+=1
print('Diophantine affine-family checks',checks,'PASS')
print('ALL G704 EXACT CHECKS PASSED')
