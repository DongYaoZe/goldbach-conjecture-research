from fractions import Fraction as F

BETAS=[F(9,16),F(23,40),F(4,7),F(7,12)]

def lam(b): return 2*b-1
def nu(b): return F(3,2)-2*b

def irving_fixed_E1(b,th): return b+F(1,4)+th/F(2)
def irving_fixed_E2(b,th): return b/F(2)+F(3,4)-th/F(4)

def irving_max_F1(b,th,k):
    return b+b/F(2*k)+F(1,4)+th*F(k-1,2*k)
def irving_max_F2(b,th,k):
    return b+F(1,2)-th/F(2*k)

def fs_swapped_bad(b):
    # Whole reciprocal-prime average after swapping the hard prime out of modulus.
    return F(13,24)+F(5,6)*b

def irving_swapped_bad(b):
    # Fixed-a Irving Theorem 2 first term after q becomes modulus.
    return F(1,4)+F(11,8)*b

def fs_completion_global_bad(b):
    # Cauchy over residual r, then FS Thm 3.3 averaged over c=r*p1*p2.
    return F(7,12)+F(5,6)*b

print('G721 exponent diagnostics')
for b in BETAS:
    L=lam(b); V=nu(b)
    assert L+V == F(1,2)
    assert irving_fixed_E2(b,L)==1
    assert irving_fixed_E1(b,V)==1
    assert irving_fixed_E1(b,L)<1
    # A proper residual factor split theta=lambda-tau regresses by tau/4.
    tau=L/F(7) # representative positive prescribed-window exponent
    th=L-tau
    assert irving_fixed_E2(b,th)-1==tau/F(4)
    # Any block containing giant prime plus positive residual mass regresses in E1.
    assert irving_fixed_E1(b,V+tau)-1==tau/F(2)
    # Higher-moment max-numerator Irving does not repair the endpoint.
    for k in range(2,8):
        assert irving_max_F2(b,L,k)>1
    assert irving_max_F1(b,L,1)>1
    print('beta',b,'lambda',L,'nu',V,
          'fixed_endpoint_E1,E2',irving_fixed_E1(b,L),irving_fixed_E2(b,L),
          'proper_split_deficit',irving_fixed_E2(b,th)-1,
          'max_k2_endpoint_deficit',irving_max_F2(b,L,2)-1,
          'FS_swap_deficit',fs_swapped_bad(b)-1,
          'Irving_swap_deficit',irving_swapped_bad(b)-1,
          'FS_completion_global_deficit',fs_completion_global_bad(b)-1)

# Bridge-divisor deletion: L=r*d with delta=log_N d moves theta=lambda+delta
# strictly into the Irving fixed-a safe window.
for b in BETAS:
    L0=lam(b); V0=nu(b)
    gap=V0/F(2)-L0
    if gap>0:
        eta=gap/F(4)
        # Genuine Type-II smaller factor delta can be chosen in [eta, nu/2].
        for delta in (eta, V0/F(2)):
            th=L0+delta
            assert th>L0 and th<V0
            saving=min(1-irving_fixed_E1(b,th),1-irving_fixed_E2(b,th))
            assert saving>=min(eta/F(4),gap/F(2))
        print('beta',b,'bridge_margin_nu/2-lambda',gap,'sample_eta',eta,
              'bridge_saving_at_eta',min(1-irving_fixed_E1(b,L0+eta),1-irving_fixed_E2(b,L0+eta)))

# Uniform endpoint gaps quoted in RESULT.
assert fs_swapped_bad(F(9,16))-1 == F(1,96)
assert fs_swapped_bad(F(7,12))-1 == F(1,36)
assert irving_swapped_bad(F(9,16))-1 == F(3,128)
assert irving_swapped_bad(F(7,12))-1 == F(5,96)
assert fs_completion_global_bad(F(9,16))-1 == F(5,96)
assert fs_completion_global_bad(F(7,12))-1 == F(5,72)

# New Vaughan-Irving bridge: Type-I exponent after grouping residual r with d is
# 3 beta/2 + (lambda+delta) <= 7 beta/2 - 1 + eta.
def bridge_typeI(b,delta): return F(3,2)*b + lam(b) + delta
assert bridge_typeI(F(4,7),F(0)) == 1
assert bridge_typeI(F(9,16),F(0)) < 1
assert bridge_typeI(F(23,40),F(0)) > 1  # 23/40 lies beyond the new 4/7 frontier.

# Prime powers produced by replacing the giant-prime indicator with Lambda/log.
def giant_prime_power_error(b): return b + lam(b) + nu(b)/2
assert giant_prime_power_error(F(7,12)) == F(11,12)
assert giant_prime_power_error(F(7,12)) < 1

# Centering correction scale: q-family is at most Q0 times logs, whereas target is N/L.
# At the power level Q0=N^(1/2) is fixed-power below N.
print('TYPE_I_FRONTIER',F(4,7))
print('PRIME_POWER_TOP_EXPONENT',giant_prime_power_error(F(7,12)))
print('CENTERING_CORRECTION_POWER_MARGIN',F(1,2))
print('ALL_G721_DIAGNOSTICS_PASSED')
