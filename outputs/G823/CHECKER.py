from fractions import Fraction as F

etas=[F(1,7),F(1,6)]

def beta(eta): return (1+eta)/2

def bc_nontriv_lo(eta):
    # delta/4 + eta/20 - 1/5 > 0
    return F(4,5)-eta/F(5,1)

def bc_global_hi(eta):
    # 6/5 + 3 delta/4 + 19 eta/20 < 2
    return F(16,15)-F(19,15)*eta

def bc_top_def1(eta): return (19*eta-1)/20
def bc_top_def2(eta): return eta-F(1,8)
def wright_top_def(eta): return (21*eta-1)/20
def irving_top_def(eta): return (11*eta-1)/8
def bg_frontier(eta): return 1-eta/F(3,1)
def bg_top_def(eta): return eta/2
def bp_optimistic_stack_def(eta): return eta/2-F(1,32)
def dfi_top_save(eta): return (1-5*eta)/48
def dfi_top_def(eta): return eta-dfi_top_save(eta)
def kc_alpha():
    # exact alpha = (29-5 sqrt(33))/8 is irrational; report decimal separately
    return None

for eta in etas:
    b=beta(eta)
    print('eta',eta,float(eta),'beta',b,float(b))
    print('small-divisor cutoff delta <',1-eta,float(1-eta))
    print('BC nontrivial shell lower',bc_nontriv_lo(eta),float(bc_nontriv_lo(eta)))
    print('BC global-safe upper',bc_global_hi(eta),float(bc_global_hi(eta)))
    print('BC top deficits',bc_top_def1(eta),float(bc_top_def1(eta)),bc_top_def2(eta),float(bc_top_def2(eta)))
    print('Wright top deficit',wright_top_def(eta),float(wright_top_def(eta)))
    print('Irving top deficit',irving_top_def(eta),float(irving_top_def(eta)))
    print('BG global-safe frontier delta <',bg_frontier(eta),float(bg_frontier(eta)))
    print('BG top deficit',bg_top_def(eta),float(bg_top_def(eta)))
    print('BP optimistic-stack deficit',bp_optimistic_stack_def(eta),float(bp_optimistic_stack_def(eta)))
    print('DFI save/deficit',dfi_top_save(eta),float(dfi_top_save(eta)),dfi_top_def(eta),float(dfi_top_def(eta)))
    assert 1-eta < bc_global_hi(eta)
    assert bc_nontriv_lo(eta) < bc_global_hi(eta)
    assert bc_top_def1(eta) > 0 and bc_top_def2(eta)>0
    assert wright_top_def(eta)>0 and irving_top_def(eta)>0 and bg_top_def(eta)>0
    assert bg_frontier(eta) > bc_global_hi(eta)
    assert bp_optimistic_stack_def(eta)>0 and dfi_top_def(eta)>0

# Verify Bourgain-Garaev k1=k2=1 shell exponents.
# Prime-prime theorem: S_d(h) <= P^2(D^-1/2 + D^1/2/P) Q^o(1).
# The coherent divisor coefficient/pair count contributes D, while H^-1 cancels the H h-count.
# Hence global exponents are delta/2+1+eta and 3delta/2+beta.
for eta in etas:
    b=beta(eta)
    frontier=bg_frontier(eta)
    assert F(3,2)*frontier+b == 2
    assert frontier < 1
    # At top delta=1 the excess is eta/2.
    assert F(3,2)+b-2 == eta/2
    # First branch is harmless even at delta=1.
    assert F(1,2)+1+eta < 2
    # In complement notation E=Q^xi, delta=1-xi, excess is (eta-3xi)/2.
    for xi in [F(0), eta/F(6,1), eta/F(3,1)]:
        delta=1-xi
        excess=F(3,2)*delta+b-2
        assert excess == (eta-3*xi)/2
        assert excess >= 0

# Verify BC shell exponents from direct substitution.
# eta=log_Q H, beta=(1+eta)/2, D=Q^delta, E=Q^(1-delta).
# after H^{-1}: term1 exponent = delta + (1+eta) + (1-delta)/4 - beta/10
#                       = 6/5 + 3delta/4 + 19eta/20
#                  term2 = delta + (1+eta) - delta/8
#                       = 1+eta+7delta/8
for eta in etas:
    b=beta(eta)
    for delta in [F(4,5),F(6,7),F(9,10),F(1,1)]:
        direct1=delta+(1+eta)+(1-delta)/4-b/10
        simp1=F(6,5)+F(3,4)*delta+F(19,20)*eta
        direct2=delta+(1+eta)-delta/8
        simp2=1+eta+F(7,8)*delta
        assert direct1==simp1 and direct2==simp2

print('G823 EXACT EXPONENT DIAGNOSTICS PASS')
