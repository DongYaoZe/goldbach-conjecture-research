from fractions import Fraction as F

b0=F(4,7); b1=F(7,12)

def lam(beta):
    return 2*beta-1

def eta(beta):
    # H=q^eta because q=N^(1/2), H=N^(beta-1/2)
    return 2*beta-1

def E_neutral(beta):
    # q-family triangle restoration after exact completion and a neutral
    # fixed-q full-vector operator bound: N H^(1/2)
    return F(3,4)+beta/F(2,1)

def delta_q_required(beta):
    # Need q^{-delta}; since q=N^(1/2), delta/2=E_neutral-1.
    return (2*beta-1)/2

def E_unit_floor(beta):
    # q=rp with squarefree Omega(r)=7, R=N^lambda.  One residual prime
    # is <=R^(1/7), so q/phi(q)-1 >= N^{-lambda/7+o(1)}.
    # Thus ||hat A_nonzero||_2 >= P N^{-lambda/14+o(1)} for the clean
    # positive prime projector, leaving exponent E_neutral-lambda/14.
    return E_neutral(beta)-lam(beta)/14

assert eta(b0)==F(1,7)
assert eta(b1)==F(1,6)
assert E_neutral(b0)==F(29,28)
assert E_neutral(b1)==F(25,24)
assert delta_q_required(b0)==F(1,14)
assert delta_q_required(b1)==F(1,12)
assert E_unit_floor(b0)==F(201,196)
assert E_unit_floor(b1)==F(173,168)

# Even the favorable fiction of applying the balanced headline q^{-1/32}
# losslessly to the whole full Fourier vector is still supercritical.
assert E_neutral(b0)-F(1,64)==F(457,448) > 1
assert E_neutral(b1)-F(1,64)==F(197,192) > 1
# It remains supercritical even after crediting the most favorable size
# compatible with the deterministic unit-support energy floor.
assert E_unit_floor(b0)-F(1,64)==F(3167,3136) > 1
assert E_unit_floor(b1)-F(1,64)==F(1363,1344) > 1

# BP 5.2 squarefree first term under equal frequency blocks K=q^kappa.
# After block Cauchy restoration its exponent is always >= eta/4,
# i.e. a net H^(1/4) loss relative to the full-vector neutral scale.
def bp52_first_restoration(eta_,kappa):
    return (max(eta_,kappa)+eta_+kappa-F(2,1))/4 + (1-kappa)/2

# BP 5.5 last term contains (K/q)^(1/15).  Positive L2 restoration
# over q/K equal blocks has this exponent, never negative.
def bp55_last_restoration(kappa):
    return (kappa-1)/15 + (1-kappa)/2

# BP 5.7 middle term sqrt(K/q) is exactly cancelled by positive L2
# restoration of q/K blocks.
def bp57_middle_restoration(kappa):
    return (kappa-1)/2 + (1-kappa)/2

for eta_ in (F(1,7),F(3,20),F(1,6)):
    for i in range(1,121):
        k=F(i,120)
        assert bp52_first_restoration(eta_,k) >= eta_/4
        assert bp55_last_restoration(k) >= 0
        assert bp57_middle_restoration(k) == 0

print('G980_DIAGNOSTICS_PASS')
print('beta_strip=',b0,b1)
print('H_as_q_power=',eta(b0),eta(b1))
print('neutral_full_vector_N_exponents=',E_neutral(b0),E_neutral(b1))
print('required_q_saving=',delta_q_required(b0),delta_q_required(b1))
print('unit_support_floor_exponents=',E_unit_floor(b0),E_unit_floor(b1))
print('fake_full_vector_q^-1/32=',E_neutral(b0)-F(1,64),E_neutral(b1)-F(1,64))
print('fake_full_vector_q^-1/32_after_unit_floor=',E_unit_floor(b0)-F(1,64),E_unit_floor(b1)-F(1,64))
print('BP52_positive_restoration_at_least=H^(1/4)')
print('BP55_last_term_positive_restoration_at_least=1')
print('BP57_middle_term_positive_restoration=1')
print('certified_post_4_7_interval=EMPTY')
