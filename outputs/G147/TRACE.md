# G147 TRACE — hostile audit of signed affine cutoff engineering

Date: 2026-08-29  
Durable child: `goldbach-g147-260829`  
Logical session: `s_ce580d30e2f4de7085098d7e`  
Session run: `r_6461c78c87f320e827dd9b81`

## Scope and hard constraints

Task: independently audit signed affine combinations of the audited Route064/072 cutoff representations, allowing real coefficients `theta_j` with `sum theta_j=1`, and determine whether negative weights, repeated cutoffs, endpoint atoms, or N-dependent finite families can remove all fixed-power hostile cells or push them below the currently certified subpower core.

Observed constraints:

- wrote only under `outputs/G147/`;
- no Lean/lake command;
- no push;
- no synthesis edit;
- retained the whole Route006 mean and did not infer sectorwise estimates from whole alpha-invariance.

## Durable setup

Started a new Goal-mode Local Shell logical session and bound it exactly as requested:

```text
goldbach-g147-260829 session=s_ce580d30e2f4de7085098d7e
```

## Inputs read

Protocol/task and parent routes read directly:

- `00_RESEARCH_PROTOCOL.md`
- `tasks/G147.md`
- `synthesis/PARENT_ROUTE_064_subpower_centered_kernel_and_alpha_invariance.md`
- `synthesis/PARENT_ROUTE_064_subpower_least_prime_reduction.md`
- `synthesis/PARENT_ROUTE_069_eta_phase_minimal_survivor_and_signed_target.md`
- `synthesis/PARENT_ROUTE_070_preCauchy_additive_product_interface.md`
- `synthesis/PARENT_ROUTE_071_convex_cutoff_smoothing_semiprime_no_go.md`
- `synthesis/PARENT_ROUTE_072_physical_alpha_invariance_and_grouping_target.md`
- `synthesis/PARENT_ROUTE_074_affine_cutoff_engineering_no_go.md`
- `synthesis/PARENT_ROUTE_074_signed_cumulative_Buchstab_LP_target.md`

Required hostile audits read/rechecked, including provenance/trace material:

- G106, G116, G119, G120, G123, G128, G129, G130, G133.

Primary-source material inspected directly:

1. Huang--Li v2 TeX `outputs/G35/hl_v2_src/Huang-Li_CANT_2019_updated.tex`, especially source lines 556--605 and 811--854. It confirms the exact convention
   `d<=alpha` on the low side, `d>alpha` on the high side, and the strict complementary condition `k<(N-n)/alpha` before the source's later dropped moving condition. This fixes the indicator in the affine kernel as `1_{t<=eta}` and is decisive for the minimum-endpoint audit.
2. J. Wu 2008 cached primary text/PDF: checked Lemma 2.2 proof passage where `S4` is explicitly dropped by non-negativity.
3. Matomaki--Zuniga Alterman 2025 cached primary text/PDF: checked the passage replacing the negative part by `W^+(n)=max(W(n),0)` in the switching setup.
4. Runbo Li 2026 cached primary text/PDF: checked the stated `19101/32000` distribution level, switching use, and the one-sided Chen certificate inherited from Wu.

Selected SHA-256 provenance:

```text
67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3  00_RESEARCH_PROTOCOL.md
4B7F0CFF9A41A4D22CB4A66932E3C5D444827AF124E7623A6E9FBB26D5E98991  tasks/G147.md
95F3A9DA15C4BC252ED20DD00C7364AFDC3F61E48A181E17D3EE47A192DE6106  Route064 centered kernel
F0A3540802F9C3358FACB80A210B66DFAABB2644D76F886EB4ADC0C343FDC070  Route069
1C7A1D147A85C9F3CBFC0D4B7C3ABF48E25D9C3E771C06F9679F82EF380DCF86  Route070
50F823D02250A57CD30E284004748EAFCEF719DF670F8A77A7E857F2731EAEE9  Route071
7AF3E184457E08B3DA8C61DCFC975EF572BF03E100AB253196C5F07675E99033  Route072
813EA80B9B0118FE5577662BEF6DD2150605A8126E075CDBABA2EEF9545CACD6  Route074 affine no-go
C22ED200C55F7F8271CF666DDBD3EEBDC9753383D47783A3F4FC096631AD71E4  Route074 signed LP target
9B9A204484EA053EAC27ECA53FF515075FB6C48BF29F7550711CFB2983F8EE4F  Huang--Li v2 TeX
6715A00765161E566DF6CF12A8155474E9BCB07A3B2F198395A8334E35A42392  Wu 2008 PDF
D647614DF18640E77156C0B2C89CCE15024EE4DB30AEAD5B205D565D05F47E12  Matomaki--Zuniga PDF
1C0B3B34E42F55F6DDE4612DEF89316BF11C9555EEFEAC1A27827E12D3292E15  Runbo Li 2026 PDF
```

## Audit A — exact signed error accounting

Let `E_j(N)` denote one audited centered cutoff representation and suppose, relative to one reference scalar `E_*(N)`,

```text
E_j(N)=E_*(N)+R_j(N).
```

For real coefficients with `sum_j theta_j=1`, exactly

```text
sum_j theta_j E_j - E_* = sum_j theta_j R_j.
```

Therefore the only unconditional error transport is

```text
|sum theta_j R_j| <= ||theta||_1 max_j |R_j|,
||theta||_1 := sum_j |theta_j|.
```

Signed cancellation between unknown representation errors cannot be assumed.

Consequences:

1. Fixed finite coefficients: `||theta||_1=O(1)`, so arbitrary-logarithmic accuracy survives.
2. Fixed or growing finite family with `||theta||_1 <= (log N)^K` for one fixed `K`: if the underlying cutoff estimates are uniform across the family, ask them for `A+K+O(1)` logarithmic powers and retain `O_A(N/log^A N)`.
3. A bound on each individual coefficient is not enough when the number of cutoffs grows; the correct quantity is total variation / `l1` norm.
4. Super-polylogarithmic `||theta||_1` is not licensed by a theorem that only gives every *fixed* logarithmic order. One would need a quantitatively stronger uniform error theorem.
5. N-dependent cutoffs add a separate issue: the cutoff error itself must be uniform over the selected family. G133/Route072 give compact fixed-power uniformity away from `eta=0,1/2`; G116 gives the specific complete subpower cutoff `alpha0=exp((loglog N)^3)`. They do not give a uniform continuum theorem all the way from that moving subpower endpoint through an arbitrarily growing N-dependent cloud of exponents.

Thus coefficient growth and cutoff-family uniformity are independent constraints.

## Audit B — exact affine physical kernel and exact centered bookkeeping

For sharp cutoffs `alpha_j=N^{eta_j}`, define

```text
F(t)=sum_j theta_j 1_{t<=eta_j}.
```

For squarefree composite `m`, the exact unrestricted physical high-divisor coefficient at one cutoff is

```text
W_alpha(m)=sum_{d|m,d<=alpha} mu(d) log d.
```

Therefore the affine physical coefficient is exactly

```text
W_F(m)=sum_{d|m} mu(d) log d F(log d/log N).
```

No positivity is used.

For the primitive Route006 centered coefficient, keep the exact whole mean. With

```text
P^*_{alpha_j,N}(m)
 = mu(m) sum_{k|m, k<m/alpha_j, (k,N)=1} mu(k) log(k/m),

J_{alpha_j,N}(m)
 = sum_{k<=ceil(m/alpha_j)-1,(k,N)=1}
   mu(k)/phi(k) log(k/m),
```

we have the exact affine primitive coefficient

```text
C_F^*(m)
 = sum_j theta_j P^*_{alpha_j,N}(m)
   - mu(m) sum_j theta_j J_{alpha_j,N}(m).
```

Only after restoring the globally negligible nonprimitive physical packet, and only on a common bulk where every `J_j` has the audited asymptotic, may this be simplified to

```text
C_F(m)
 = W_F(m) + S(N) mu(m)
   + O(||theta||_1 * epsilon_N).
```

The parity term has coefficient exactly `sum theta_j=1`. This is why signed cutoff weights do not dilute `S(N)mu(m)`.

This distinction prevents a hidden factor-restricted recentering: the exact mean remains the whole off-divisor Route006 kernel until the global/bulk estimate is invoked.

## Audit C — complete finite-dimensional freedom after repeated cutoffs are aggregated

Aggregate all repeated cutoffs and sort the distinct exponents

```text
eta_1 < eta_2 < ... < eta_r,
weights w_i,
sum_i w_i=1.
```

Then exactly

```text
F(t)=1                         for t <= eta_1,
F(t)=sum_{k=i}^r w_k          for eta_{i-1}<t<=eta_i  (i>=2),
F(t)=0                         for t > eta_r.
```

So negative weights really do provide arbitrary real intermediate plateau heights. Given desired intermediate heights, the weights are just successive jumps. Repeated cutoffs add no new degree of freedom beyond their aggregate weight.

But the two outer values are forced by normalization.

### Endpoint sharpening of Route074

The lower plateau is stronger than the parent's displayed `t<eta_-` statement:

```text
F(t)=1 for every t<=eta_-.
```

This follows from Huang--Li's actual low-side convention `d<=alpha`. Hence a divisor exactly at the minimum cutoff, if such an integer endpoint occurs, is still frozen.

At the upper endpoint the correct statement is different:

```text
F(t)=0 for t>eta_+,
F(eta_+) = total affine weight placed at eta_+,
```

which can be any real number. This endpoint atom does not help against the no-go cells below, because their large factors are chosen strictly above `eta_+`.

## Audit D — exact hostile cells untouched by every signed affine kernel

Assume only `sum theta_j=1`, and write `alpha_-` and `alpha_+` for the minimum and maximum cutoffs.

### Frozen semiprime

For a squarefree semiprime

```text
m=pq,
p<=alpha_-,
q>alpha_+,
pq>alpha_+,
```

all three divisor weights are forced:

```text
F(log p/logN)=1,
F(log q/logN)=0,
F(log(pq)/logN)=0.
```

Therefore, exactly,

```text
W_F(pq)=-log p.
```

On the common primitive bulk,

```text
C_F(pq)=S(N)-log p+small.
```

No theta_j appears. Negative weights, repeated cutoffs, and upper endpoint atoms are irrelevant.

### Frozen pure-parity Omega3

Take

```text
m=p1 p2 q,
a=p1p2<=alpha_-,
q>alpha_+.
```

Every divisor of `a` lies in the lower plateau and every divisor containing `q` lies in the upper plateau. Hence

```text
W_F(m)
 = sum_{d|a} mu(d) log d
 = 0
```

because `a` is squarefree composite. Since `mu(m)=-1`, on the bulk

```text
C_F(m)=-S(N)+small.
```

Again this is independent of all affine weights.

These are algebraic no-go cells, not aggregate lower bounds: whether the reflected factor `N-m` is prime on a large subfamily remains an analytic correlation problem. The conclusion is that cutoff engineering itself cannot change their coefficients.

## Audit E — N-dependent affine attempts

The plateau proof is pointwise in N. Thus even if the number of cutoffs, their locations, and their real weights all depend on N, the identities

```text
F_N(t)=1 below/on the current minimum,
F_N(t)=0 strictly above the current maximum
```

remain exact.

The only algebraic way to shrink the frozen semiprime derivative is therefore to lower the minimum cutoff itself. Oscillation in the interior cannot do it.

There are then two analytic failure modes for an attempted escape:

1. move `alpha_min` below the currently audited full subpower infrastructure: this requires a new cutoff theorem, not affine algebra;
2. keep current cutoffs but use enormous coefficients so that tiny differences between the mean kernels become order one. Such coefficients also multiply the global representation errors by `||theta||_1` and are not licensed by current arbitrary-fixed-log estimates.

At the G106 pointwise coefficient level near `alpha0`, the natural mean errors are of shape `poly * exp(-c (loglog N)^(3/2))`. Amplifying such errors to compensate an order `(loglog N)^3` derivative would require super-polylogarithmic total variation of inverse-exponential type. That is far outside the error budget supplied by the full Route064/072 representation theorems. This observation is qualitative; no cancellation in unknown errors is assumed.

## Audit F — minimum certified subpower cutoff

Let

```text
ell=loglog(3N),
alpha0=exp(ell^3).
```

G106 and G116 certify the relevant coefficient, low-side, mean, nonprimitive, and whole Route011 infrastructure at this scale.

Consider any analytically legal affine family whose cutoffs are all at least `alpha0`. The common frozen lower plateau therefore includes every divisor `d<=alpha0`, irrespective of where the actual minimum of the family is.

For large N there are many primes in `(alpha0/2,alpha0)`; one can choose `p` away from the finitely many prime divisors of N. In a semiprime factor-geometry box with

```text
alpha0/2 < p < alpha0,
q ~ cN/p,
m=pq ~ cN,
```

we have `q` and `m` above every admissible fixed-power maximum `<N^(1/2)` and

```text
W_F(pq)=-log p
       =-(1+o(1)) ell^3.
```

Using the standard uniform growth `S(N)<<ell`, the bulk centered coefficient is

```text
C_F(pq)=-(1+o(1)) ell^3.
```

This strengthens the `p~sqrt(alpha0)` stress test in Route071/074: the derivative obstruction can be placed arbitrarily near the upper edge of the certified subpower plateau.

Likewise choose two small primes with `p1p2<=alpha0` and a large prime `q` so that `m=p1p2q~cN`. Then

```text
W_F(m)=0,
C_F(m)=-S(N)+small.
```

Thus affine engineering cannot push all bad cells *below* the certified subpower core. Both a derivative semiprime and a pure-parity Omega3 geometry survive inside its frozen range.

To make the derivative plateau uniformly no larger than the singular-series scale would heuristically require

```text
log alpha_min = O(loglog N),
```

i.e. a polylogarithmic-scale minimum cutoff (up to constants/target geometry). This is far below the currently audited complete `exp(ell^3)` cutoff. This is a scale diagnosis, not a theorem that a polylog cutoff is admissible.

## Audit G — relation to Route072 and Route070

After sorting distinct cutoffs, the affine scalar has the exact telescoping form

```text
sum_i w_i E(alpha_i)
 = E(alpha_1)
   + sum_{i=2}^r h_i [E(alpha_i)-E(alpha_{i-1})],

h_i=sum_{k=i}^r w_k.
```

The coefficients `h_i` are exactly the intermediate step heights of `F`.

This makes the strongest currently legal grouping transparent:

- Route072 controls fixed-power **whole consecutive cutoff differences / whole physical annuli**, not their semiprime-, least-prime-, Omega-, or boundary-restricted pieces.
- Therefore signed affine engineering is a linear preconditioner on already-small whole annuli. It can shape intermediate divisor bands for a future theorem, but by itself gives no stronger global scalar bound.
- If one wants to exploit the reshaped coefficient arithmetically, the natural narrower interface is Route070: carry the induced signed divisor/least-prime weight into the special pre-Cauchy `q=pc` coefficient and estimate the joint additive-product equation `ab+pcd=N` before a sign-destroying Cauchy or positive sieve.
- The affine kernel does not make the special Route070 coefficient well-factorable, does not remove the reflected prime quotient, and does not affect the frozen endpoint cells. Thus Route070's missing signed joint estimate remains genuinely new.

The direct primary-source checks of Wu and Matomaki--Zuniga also confirm why a one-sided positive switching certificate cannot simply be multiplied by the oscillatory `F`-weighted centered coefficient.

## Reproducible exact checker

Created and ran only:

`outputs/G147/affine_cutoff_check.py`

It uses exact rational arithmetic and checks:

- exact equality between direct affine sharp-cutoff averaging and the `F`-kernel divisor formula;
- 500 random signed/repeated-cutoff cases;
- a deliberately oscillatory kernel with negative weights;
- `F(eta_min)=1` exactly;
- a nonzero maximum endpoint atom;
- strict upper plateau `F=0`;
- frozen semiprime `W_F/logN=-1/10`;
- frozen Omega3 physical coefficient `W_F=0`.

Run output:

```text
PASS exact affine kernel identity: 500 random signed/repeated-cutoff cases
aggregated cutoffs/weights = [(1/5,-1),(1/4,-4),(1/3,6)]
F(eta_min) = 1 (must equal 1)
F(eta_max) = 6 (endpoint atom may be nonzero)
F(t>eta_max) = 0
frozen semiprime W_F/logN = -1/10
frozen Omega3 physical W_F/logN = 0
```

The computation is corroboration only; the subset/divisor algebra above is the proof.

## Adversarial conclusion before final write

Route074's central no-go survives. Signed coefficients genuinely enlarge the intermediate-kernel design space, but they do not alter the normalized lower plateau, the zero upper tail, or the coefficient-one parity term. The most important refinements are:

1. affine error amplification is governed by `||theta||_1` and requires uniform cutoff estimates;
2. the minimum endpoint itself is frozen (`t<=eta_min`), while the maximum endpoint may carry an atom;
3. the subpower semiprime obstruction can be strengthened from `~(1/2)ell^3` to `~ell^3` by choosing `p` just below `alpha0`;
4. any attempt to use huge N-dependent coefficients to amplify tiny mean differences leaves the currently certified representation-error regime before it changes the plateau algebra.

No Goldbach proof is claimed.

## Final result hash

``text
SHA-256  129281ca8313ab66ed60da3f15fdd8d958fa34fd91143e6cea762925c0820503  RESULT.md
``
