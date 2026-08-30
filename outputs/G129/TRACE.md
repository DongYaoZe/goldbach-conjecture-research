# G129 TRACE — convex/smooth cutoff audit

Date: 2026-08-29
Durable child: `goldbach-g129-260829`
Logical session: `s_5d61a62a97799ee94c63b01d`

## Mandate

Audit whether G119/G120 cutoff invariance can be exploited by convexly averaging fixed-power cutoffs, thereby replacing the sharp divisor cutoff by a monotone survival weight `F(log d/log N)`, and whether this simultaneously improves the boundary problem below eta=1/4 and the sign/parity problem near eta=1/3.

Constraints obeyed: no Lean/lake; no push; project writes only under `outputs/G129`.

## 1. Session/bootstrap

- Started a NEW Local Shell durable logical session in Goal mode.
- Bound it with
  `PYTHONPATH=src python -m lws child-bind-session goldbach-g129-260829 --session-id s_5d61a62a97799ee94c63b01d`.
- Read `00_RESEARCH_PROTOCOL.md` and `tasks/G129.md`.

## 2. Parent routes and audits read

Primary parent route chain read:

- `synthesis/PARENT_ROUTE_059_variable_alpha_rough_composite_reduction.md`
- `060_small_factor_dilation_pairing.md`
- `061_subpower_hyperbola_zero_free_extension.md`
- `062_general_small_prime_boundary_identity.md`
- `063_centered_dilation_derivative_concentration.md`
- `064_subpower_centered_kernel_and_alpha_invariance.md`
- `065_alpha_tradeoff_parity_density.md`
- `066_full_subpower_infrastructure_candidate.md`
- `067_wright_large_residue_correction.md`
- `068_eta_one_third_sign_phase.md`
- `069_eta_phase_minimal_survivor_and_signed_target.md`

Additional routes used to test closure:

- `PARENT_ROUTE_011_high_k_BV_wedge.md`
- `PARENT_ROUTE_035_canonical_omega4_two_dimensional_upper_sieve.md`
- `PARENT_ROUTE_057_canonical_Omega3_excision_bound.md`

Audits read/rechecked:

- `outputs/G97/RESULT.md`, `G98/RESULT.md`: fixed-power infrastructure and compact-eta uniformity.
- `G108/RESULT.md`: exact small-prime boundary identity; eta<1/4 support-small transition packet; centered factor-restricted Route011 is illegal.
- `G114/RESULT.md`: modern theorem interface mismatch for the rough Möbius quotient / growing residue.
- `G118/RESULT.md`: transition physical main is not killed merely by BV discrepancy; first survivor is rough Möbius/Buchstab correlation.
- `G119/RESULT.md`, `G120/RESULT.md`: exact full-centered coefficient and alpha invariance including endpoint/sign checks.
- `G121/RESULT.md`: eta>=1/3 rough sign phase and nonrough negative cells.
- `G122/RESULT.md`: Chen/Wu/P2 audit; parity-only Omega3 cell; linear-sieve lower-function obstruction.
- `G123/RESULT.md`: full eta phase diagram; boundary-friendly eta in [1/5,1/4), sign-friendly eta=1/3, and the surviving negative semiprime.

## 3. Primary-source interface checks

I inspected the locally cached primary source statements actually used by this audit.

### Huang–Li

`outputs/G35/hl_v2_src/Huang-Li_CANT_2019_updated.tex`:

- Section 3.1: S1 expansion with modulus `[b^2,d]`, the `b>B` tail, noncoprime removal, and the modulus range `d<=alpha`.
- Equation labelled `e4.1`: exact complementary-divisor switch for S2.
- This confirms that changing alpha changes a literal divisor boundary; averaging can be done algebraically, but does not by itself alter the prime-progression variable side.

### Wright / Assing–Blomer–Li / Maynard

- `literature/wright_2604.25177/b-c_with_fixed_R_4.tex`: the distribution theorem is formulated for convolution variables in progressions `mn == a mod q` with explicit residue-size and factor-length conditions; the residue/interface problem identified in Route067 remains.
- `literature/assing_blomer_li_2005.13915.tex`: the relevant dispersion setup has fixed arithmetic residue parameters in the convolution/congruence structure; it is not a theorem about arbitrary F-weighted complementary divisors.
- `literature/maynard_2006.08250_source.tar`, `Uniform.tex`: Maynard's results gain beyond 1/2 through conveniently factored moduli and carefully structured convolution factors; even the uniform-residue versions require those factor geometries. Smoothing a complement-divisor cutoff does not manufacture these hypotheses.

### Wu / linear sieve

Locally cached primary text in `outputs/G128/wu_0709.3764.txt` and `matomaki_zuniga_2405.19063.txt` confirms:

- Wu's double-sieve setup is a positive/negative linear combination of standard sifted quantities; its small-p handling has an explicit p<N^{1/4}-type boundary in the cited discussion.
- Standard linear-sieve lower function satisfies `sf(s)=0` for `0<s<=2`.
- Neither source gives a certificate for the signed full-centered coefficient produced below.

## 4. Convex invariance derivation

Let fixed admissible exponents be

`0 < eta_1,...,eta_J < 1/2`, `alpha_j=N^{eta_j}`,

with convex weights `theta_j>=0`, `sum theta_j=1`.

G119/G120 give, after restoring the cutoff-dependent nonprimitive packet, for any pair j,k,

`E_triangle(alpha_j)-E_triangle(alpha_k)=O_A(N/log^A N)`.

Therefore

`sum_j theta_j E_triangle(alpha_j)=E_triangle(alpha_*)+O_A(N/log^A N)`

for any reference admissible alpha_*. This is already enough for finite mixtures.

I also rederived it from the exact raw decomposition. If `G_np(alpha)` denotes the nonprimitive correction in whichever primitive normalization is used, then

`R_sq = S1(alpha)+M_triangle(alpha)+E_triangle(alpha)+G_np(alpha)`.

For every fixed alpha=N^eta in a compact admissible eta-range,

- `S1(alpha)=S(N)N+O_A(N/log^A N)`,
- `M_triangle(alpha)=-S(N) C_mu(N)+O_A(N/log^A N)`,
- `G_np(alpha)=O_A(N/log^A N)`.

A convex average preserves the same two main terms and the same arbitrary-log error. Hence the nonprimitive sector does not produce an extra mixture term. This point matters: one is not allowed to average only the coprime formulas and silently drop the cutoff-dependent gcd sector.

Finite fixed J causes no loss. G97/G98 also support uniformity when all eta stay in a fixed compact subinterval of `(0,1/2)`, which is enough for an integral/probability-measure version on `[eta_-,1/3]` with eta_->0.

## 5. The survival function F

Order the exponents and define

`eta_- = min eta_j`, `eta_+ = max eta_j`,

and

`F(t) = sum_j theta_j 1_{t <= eta_j}`.

Thus F is a nonincreasing survival function with

- `F(t)=1` for `t<=eta_-`,
- `0<=F(t)<=1` on `(eta_-,eta_+]`,
- `F(t)=0` for `t>eta_+`.

For squarefree composite m, the sharp physical high-divisor coefficient can be written by the complete divisor identity as

`W_high,alpha_j(m)=sum_{d|m, d<=alpha_j} mu(d) log d`.

Convexly averaging yields exactly

`W_F(m)=sum_{d|m} mu(d) log d F(log d/log N)`.

On the full-centered squarefree bulk, the mean kernel contributes

`+ S(N) mu(m)`

(up to the G119/G120 arbitrary-log pointwise kernel error on the fixed-power bulk; the small complementary range is globally power-negligible). Hence

`C_F(m)=W_F(m)+S(N)mu(m)+o(1)`

on the bulk.

A genuinely smooth nonincreasing F is the survival function of a probability measure nu on cutoffs: `F(t)=nu([t,eta_+])`. If one invokes the compact-uniform fixed-power estimates, the same averaging proof passes from finite mixtures to such measures. This is a repackaging, not a stronger analytic theorem.

## 6. Exact cell formulae

Write a squarefree m as `m=prod_i p_i`, and put

`x_i=log p_i/log N`, `x_I=sum_{i in I} x_i`.

Then exactly

`W_F(m)/log N = sum_{empty I} (-1)^|I| x_I F(x_I)`.

### Semiprime pq

For x<=y,

`W_F(pq)/log N = -xF(x)-yF(y)+(x+y)F(x+y)`

and

`C_F(pq)=W_F(pq)+S(N)+o(1)`.

### Omega3 pqr

`W_F(pqr)/log N`

`= -xF(x)-yF(y)-zF(z)`

`  +(x+y)F(x+y)+(x+z)F(x+z)+(y+z)F(y+z)`

`  -(x+y+z)F(x+y+z)`.

Since mu(pqr)=-1,

`C_F(pqr)=W_F(pqr)-S(N)+o(1)`.

### Smooth-core reduction

If `m=a r`, with every prime factor of r bigger than `N^{eta_+}`, then every divisor containing a factor of r lies beyond the support of F. Hence

`W_F(ar)=sum_{d|a} mu(d)log d F(log d/logN)`.

If additionally `a<=N^{eta_-}`, every divisor of a lies where F=1, so

`W_F(ar)=sum_{d|a}mu(d)log d=-Lambda(a)`.

For squarefree a this gives:

- a=1: W_F=0;
- a=p: W_F=-log p;
- a composite: W_F=0.

This is the exact smooth-cutoff analogue of the sharp smooth-core table.

## 7. First hard no-go row: macroscopic semiprime is invariant

Take any fixed `rho<eta_-` and a macroscopic semiprime box

`p ~ N^rho`, `q ~ N^{1-rho}`,

with constants adjusted so `pq~cN`, `0<c<1`. Then for every cutoff in the mixture,

- p is below the cutoff;
- q is above `N^{eta_+}` (in G129 eta_+<=1/3);
- pq is above every cutoff.

Therefore

`F(rho)=1`, `F(log q/logN)=0`, `F(log(pq)/logN)=0`,

and exactly

`W_F(pq)=-log p`,

`C_F(pq)=S(N)-log p+o(1)`.

The coefficient is independent of every theta_j and every shape of F between eta_- and eta_+.

Letting rho approach eta_- from below gives the hard derivative floor

`sup bad semiprimes (-W_F/logN) >= eta_- - o(1)`.

This is precisely G123's least-prime semiprime obstruction, now shown to be invariant under every admissible convex mixture.

It can be placed at m~cN, so it is not killed by the eta<1/4 small-support boundary argument. It is an interior least-prime/rough-quotient cell, not the Route062 transition packet.

## 8. Second hard no-go row: pure parity Omega3 is invariant

Choose fixed exponents x,y>0 with

`x+y<eta_-`,

and take

`p1~N^x`, `p2~N^y`, `q~N^{1-x-y}`

with constants making `p1 p2 q ~ cN`. Since `1-x-y > 1-eta_- > eta_+` in the G129 range, q and every divisor involving q lie beyond the support of F. Meanwhile p1,p2,p1p2 lie in the plateau F=1. Hence

`W_F(p1p2q)`

`= -log p1-log p2+log(p1p2)=0`.

But mu(p1p2q)=-1, so

`C_F(p1p2q)=-S(N)+o(1)`.

Again this is independent of all mixture weights. It is exactly the parity-only smooth-core cell highlighted by G122, now shown to survive every monotone survival weight that has a positive lower cutoff eta_->0.

The factors can be chosen coprime to N, so nonprimitive bookkeeping does not remove this family.

## 9. Endpoint mass at eta=1/3 can make another Omega3 cell worse

For a finite mixture supported in `[eta_-,1/3]`, let lambda be the total mass placed exactly at eta=1/3.

Take three primes just below `N^{1/3}` in fixed multiplicative boxes with product `m~cN`. For all fixed cutoffs eta<1/3 these primes are rough. At eta=1/3 the three single primes are low but their pair products are high. Hence

`W_F(m)=-lambda log m+o(logN)`

and

`C_F(m)=-lambda log m-S(N)+o(logN)`.

Thus endpoint mass does not create a positive interpolation of the rough sign; on this nonrough top-cutoff cell it adds a negative derivative. If lambda=0, the cell remains parity-negative at `-S(N)`.

This is not the main global no-go (the invariant macroscopic semiprime already suffices), but it is a useful warning against treating eta=1/3 sign safety as convex under alpha averaging.

## 10. Optimization consequence

The main coefficient optimization is degenerate because the hostile rows in Sections 7 and 8 contain no F-variable.

For fixed eta_-, every coefficient-only minimax problem over monotone F has:

- unavoidable semiprime derivative floor eta_- (normalized by log N, in the limit rho->eta_-^-);
- unavoidable pure parity Omega3 coefficient `-S(N)`.

Within G123's clean boundary-friendly phase `[1/5,1/4)`, the derivative-only floor is minimized at eta_-=1/5. Taking eta_-<1/5 lowers that one number but reintroduces a rough Omega5 negative layer (and lower eta introduces further odd layers). Taking eta_- closer to 1/4 reduces rough density but raises the invariant semiprime derivative floor. No convex interpolation changes this Pareto conflict.

I initially attempted a SciPy LP through the Local Shell workbuddy Python; that environment has no NumPy. Rather than install anything (forbidden/unnecessary), I replaced it by a pure-stdlib exact checker. `mixture_check.py` verifies the convex-average/F identity on random squarefree cells and the two invariant rows. Its saved output is `mixture_check.txt`; maximum direct-vs-F discrepancy was `1.457e-16`.

## 11. Existing-tool stress test

### Route011

Route011 controls whole high-k dyadic blocks. The invariant semiprime can be arranged with the hard complementary orientation at low k, and one may not recenter an isolated factor-restricted piece. Convex averaging does not change that theorem interface.

### Route035

Route035 is an Omega4 two-dimensional upper-sieve lemma. It does not cover either the semiprime or the Omega3 parity row.

### Route057

Route057 is a specific canonical Omega3 excision geometry (quarter-quarter-half/root-core type), not the complete fixed-exponent Omega3 smooth-core sector. The parity row may be chosen far from that geometry.

### Chen/Wu / beta sieve

The semiprime row belongs to P2 support but carries the signed coefficient `S(N)-log p`; the existing Chen/Wu certificate counts/weights P2 in a different positive observable and supplies no monotone comparison to this full-centered signed weight. The parity row is Omega3 and is absent from P2 altogether. Standard lower beta-sieve behavior at small s remains a separate obstruction at the sign-friendly endpoint.

### Modern dispersion theorems

Maynard/Wright/Assing-Blomer-Li/Runbo-Li-type improvements act on specifically factorized prime-side convolution/modulus variables and residue classes. Replacing a sharp complement-divisor indicator by F does not alter the growing Goldbach residue, the reflected quotient, or the theorem-facing variable side. Therefore smoothing produces no new audited theorem interface.

## 12. Conclusion reached before writing RESULT

The convex/smooth cutoff idea is algebraically valid and gives a clean new representation, but it is not a new source of cancellation. The two most important current obstructions survive *exactly*:

1. macroscopic semiprime derivative: `S(N)-log p` for every F;
2. smooth-core Omega3 parity cell: `-S(N)` for every F.

Hence no finite convex mixture between eta<1/4 and eta=1/3 closes the parent architecture with the currently audited tools. A future theorem must attack one of these invariant signed correlations directly; changing the cutoff profile cannot remove them.
