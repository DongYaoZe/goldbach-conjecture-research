from fractions import Fraction as F

beta=F(4,7)
lam=2*beta-1
nu=F(3,2)-2*beta
H=beta-F(1,2)
assert H==F(1,14)
assert lam==F(1,7)
assert nu==F(5,14)
assert lam+nu==F(1,2)

# Direct physical (r,p) Irving Type-II with Q=P=N^beta, L=R=N^lam, M=G=N^nu.
E1=beta+lam+nu/2
E2=beta/2+F(5,4)*lam+F(3,2)*nu
assert E1==F(25,28)
assert E2==1

# Completion modulus in the off-diagonal p1 != p2 square.
c_exp=lam+2*nu
assert c_exp==F(6,7)
# Generic gcd is supported on r after excluding giant target-divisor exceptions.
gcd_smooth_term=beta-c_exp/2+lam/2
assert gcd_smooth_term==F(3,14)
assert gcd_smooth_term < c_exp/2 == F(3,7)

# Fixed-log ledger. Whole unrestricted Omega=7 residual: -1+o(1); giant prime: -1;
# hard Lambda modulus weighted Cauchy: +1/2. Sharp interval completion adds +1/2,
# while smooth completion adds 0 fixed logs.
raw_interval = -F(1,1)-F(1,1)+F(1,2)+F(1,2)
raw_smooth   = -F(1,1)-F(1,1)+F(1,2)
assert raw_interval == -1
assert raw_smooth == -F(3,2)

full_rest=F(3,1)
cell_rest=F(1,1)
full_interval=raw_interval+full_rest
full_smooth=raw_smooth+full_rest
cell_smooth=raw_smooth+cell_rest
assert full_interval==2
assert full_smooth==F(3,2)
assert cell_smooth==-F(1,2)

# To beat N/L after full restoration, an additional L^{-sigma} must satisfy
# full_smooth - sigma < -1, hence sigma>5/2.  On one fixed global arithmetic cell: sigma>1/2.
need_full=full_smooth+1
need_cell=cell_smooth+1
assert need_full==F(5,2)
assert need_cell==F(1,2)

# Six free scale coordinates: ideal root-entropy benchmark is L^{-3}.
root_entropy=F(3,1)
assert full_smooth-root_entropy == -F(3,2) < -1

# Old G859 comparison benchmark.
prescribed= -F(8,5)
unrestricted_positive=prescribed+6
root_only=unrestricted_positive-3
assert unrestricted_positive==F(22,5)
assert root_only==F(7,5)

print('G978_CHECK_PASS')
print('beta=',beta,'H=',H,'lambda=',lam,'nu=',nu)
print('direct_TypeII_powers=',E1,E2)
print('completion_modulus_exp=',c_exp,'generic_gcd_term_exp=',gcd_smooth_term)
print('raw_interval_log_exp=',raw_interval)
print('raw_smooth_log_exp=',raw_smooth)
print('full_smooth_log_exp=',full_smooth)
print('fixed_cell_smooth_log_exp=',cell_smooth)
print('extra_gain_needed_full_strictly_more_than=',need_full)
print('extra_gain_needed_fixed_cell_strictly_more_than=',need_cell)
print('ideal_six_scale_root_entropy=',root_entropy,'=> full exponent',full_smooth-root_entropy)
print('old_G859_unrestricted_positive=',unrestricted_positive,'old_root_only=',root_only)
