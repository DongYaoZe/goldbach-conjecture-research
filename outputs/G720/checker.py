from fractions import Fraction

# Exact exponent ledger for the maintained strict U1 equality strip.
# beta in (9/16, 7/12), Q0=N^(1/2), P=N^beta.
lo = Fraction(9,16)
hi = Fraction(7,12)

# Pointwise FS Thm 3.1 after exact reciprocity.
# weighted hard-prime main term is L*(P^(15/16)+Q0^(1/4)P^(2/3)).
# In the maintained strip the first power term dominates.
def pt1(beta): return Fraction(15,16)*beta
def pt2(beta): return Fraction(1,8)+Fraction(2,3)*beta
def pt_gap(beta): return Fraction(15,16)*beta-Fraction(1,2)

# Average FS Thm 3.3 over d~Q0.
def av1(beta): return Fraction(13,20)+Fraction(3,5)*beta
def av2(beta): return Fraction(13,24)+Fraction(5,6)*beta
def av_gap(beta): return av2(beta)-1

# Medium-denominator Thm 3.2 second term relative to natural P.
def med_gap(beta): return Fraction(1,8)-Fraction(1,5)*beta

# Check endpoints and monotonicity identities.
assert pt1(lo) > pt2(lo) and pt1(hi) > pt2(hi)
assert pt_gap(lo) == Fraction(7,256)
assert pt_gap(hi) == Fraction(3,64)
assert av2(lo) > av1(lo) and av2(hi) > av1(hi)
assert av_gap(lo) == Fraction(1,96)
assert av_gap(hi) == Fraction(1,36)
assert med_gap(lo) > 0 and med_gap(hi) > 0  # FS 3.2 second term is supertrivial here.

# Source range checks.
# FS 3.1: P^(3/4) <= Q0 <= P^(4/3).
assert Fraction(3,4)*hi < Fraction(1,2)
assert Fraction(4,3)*lo > Fraction(1,2)
# FS 3.3: P <= Q0^(3/2) = N^(3/4).
assert hi < Fraction(3,4)

print('beta strip:', lo, hi)
print('pointwise gap above N:', pt_gap(lo), 'to', pt_gap(hi))
print('average gap above N:', av_gap(lo), 'to', av_gap(hi))
print('FS3.2 second-term excess over P:', med_gap(hi), 'to', med_gap(lo))
print('G720 exponent checks: PASS')
