from fractions import Fraction as F

# G472 exact-rational scale checker.
# beta in (9/16, 7/12), rho = log_P Q = 1/(2 beta) in (6/7, 8/9).

B0 = F(9,16)
B1 = F(7,12)

# 1) Balanced Polymath Type III: three P^(1/3) smooth factors, x=P.
# sigma_max = 1/6. Theorem 2.8(v), delta -> 0, gives
# varpi < (9/28)(1/6-1/18)=1/28, hence Q < P^(1/2+2/28)=P^(4/7).
assert F(1,6) - F(1,18) == F(1,9)
assert F(9,28) * F(1,9) == F(1,28)
assert F(1,2) + 2*F(1,28) == F(4,7)

# 2) Split q=q1*q2 and absorb q1=P^eta as the sole rough alpha factor.
# x=P^(1+eta), three smooth factors stay P^(1/3).
# Pair-product Type III condition gives sigma_max=(1-3 eta)/(6(1+eta)).
# Positive varpi in Theorem 2.8(v) requires sigma_max>1/18, i.e. eta<1/5.
# Optimizing varpi gives q2 ceiling P^((4+eta)/7).
# Since q2=P^(rho-eta), legality requires eta>(7 rho-4)/8 >= 1/4.
def sigma_rough(eta):
    return (1-3*eta)/(6*(1+eta))

def q2_ceiling_rough(eta):
    return (4+eta)/7

assert sigma_rough(F(1,5)) == F(1,18)
assert (7*F(6,7)-4)/8 == F(1,4)
assert F(1,4) > F(1,5)

# 3) Even the optimistic affine-shortening model fails.
# If one congruence modulo q1 shortens one smooth variable from P^(1/3)
# to P^(1/3-eta), the fictitious ambient product is P^(1-eta).
# Optimized theorem ceiling for q2 on the P-scale is (8-11 eta)/14.
# q2=P^(rho-eta) would require eta>(14 rho-8)/3, already >1 at rho=6/7.
def sigma_short(eta):
    return (1-3*eta)/(6*(1-eta))

def q2_ceiling_short(eta):
    return (8-11*eta)/14

assert (14*F(6,7)-8)/3 == F(4,3)

# 4) Divisor-switching mirage at the maximal balanced theorem modulus q2=P^(4/7).
# For n~P, n-a=q*m with m=P^(1-rho).  q1=P^(rho-4/7), so q1*m=P^(3/7).
for num in range(1000):
    # beta grid strictly inside the target strip
    beta = B0 + (B1-B0)*F(num+1,1002)
    rho = 1/(2*beta)
    assert F(6,7) < rho < F(8,9)
    eta = rho - F(4,7)
    assert F(2,7) < eta < F(20,63)
    assert (1-rho)+eta == F(3,7)

    # Rough-alpha split no-go: any legal eta must be simultaneously > threshold and <1/5.
    threshold = (7*rho-4)/8
    assert threshold > F(1,4)
    assert threshold > F(1,5)

    # Direct scan over rational eta confirms no legal rough-alpha split.
    for j in range(1,300):
        e = F(j,1000)
        if e >= rho:
            continue
        positive_typeIII = sigma_rough(e) > F(1,18)
        modulus_legal = rho-e < q2_ceiling_rough(e)
        assert not (positive_typeIII and modulus_legal)

# 5) Trying to use the full Route125 ambient scale x=N fails Type III pair balance:
# pair product of two P^(1/3) factors is N^(2 beta/3), and beta<7/12 gives <7/18<1/2.
assert 2*B1/3 == F(7,18)
assert F(7,18) < F(1,2)

print('G472 exact rational scale identities checked: 1000 beta cells')
print('ALL ASSERTIONS PASSED')
