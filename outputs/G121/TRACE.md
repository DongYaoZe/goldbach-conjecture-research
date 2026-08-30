# G121 TRACE

Date: 2026-08-29  
Durable child: `goldbach-g121-260829`  
Logical session: `s_9b6766a39ab79f6edefc6658`  
Session run: `r_846bfd2ea74283fe6e59fc50`

## Constraints honored

- Read `00_RESEARCH_PROTOCOL.md` and `tasks/G121.md` first.
- Wrote only under `outputs/G121/`.
- No Lean/lake command.
- No git push.
- Used a new durable logical session in Goal mode and bound it with `lws child-bind-session`.

## Source/audit trail

Read directly:

- `synthesis/PARENT_ROUTE_006_exact_triangular_signed_criterion.md`
- `synthesis/PARENT_ROUTE_059_variable_alpha_rough_composite_reduction.md`
- `synthesis/PARENT_ROUTE_062_general_small_prime_boundary_identity.md`
- `synthesis/PARENT_ROUTE_064_subpower_centered_kernel_and_alpha_invariance.md`
- `synthesis/PARENT_ROUTE_068_eta_one_third_sign_phase.md`
- Route008/Route010 singular-series and counterexample-margin excerpts
- `outputs/G91/RESULT.md`
- `outputs/G97/RESULT.md`
- `outputs/G98/RESULT.md`
- `outputs/G119/RESULT.md`
- `outputs/G120/RESULT.md`

A local file named by the Huang--Li arXiv identifier `2005.03811` was searched for but was not present in the current literature tree. The needed fixed-power coefficient input was therefore taken from the already source-level hostile audits G97/G98, while the finite sign/endpoints were independently rederived here.

## Chronological audit

### 1. Durable setup

Started logical session `s_9b6766a39ab79f6edefc6658`, run `r_846bfd2ea74283fe6e59fc50`, created a five-step Goal plan, and bound durable child task `goldbach-g121-260829` with the required LWS command.

Confirmed `outputs/G121` did not exist before G121 began writing. The repository already contained many unrelated modified/untracked files from the shared research workspace; none were touched.

### 2. Exact Route006 switch

Re-derived

\[
n<N-\alpha k\iff k<m/\alpha,
\qquad
x_m=\lceil m/\alpha\rceil-1.
\]

For squarefree `m`, the physical congruence `n congruent N (mod k)` is `k|m`, but the centered mean retains every primitive `k<=x_m`. This gives

\[
C_{N,\alpha}(m)=P^*_{N,\alpha}(m)-\mu(m)J_N(m).
\]

The sign of the mean subtraction was checked independently from the definition of `D_k`.

### 3. Route064 duplicate audit comparison

G119 and G120 independently reach the same sign and endpoint. Both emphasize that unrestricted `W_high` differs pointwise from the primitive physical coefficient when `(m,N)>1`, though the difference is globally negligible. G120 also finite-checks the strict endpoint and the off-divisor mean.

No contradiction was found with their central full-centered formula.

### 4. Rough-sector pointwise estimate at fixed power

Observed that a rough squarefree composite automatically satisfies `m>alpha^2`. Therefore `x_m>alpha-1`, so for fixed `alpha=N^eta`, `x_m` itself is fixed-power sized. This is stronger than the global mean split needed in Route059 and directly places every rough composite in the Huang--Li/G97 coefficient regime.

Derived

\[
J_N(m)=-S(N)+O_eta(log N exp(-c_eta sqrt(log N))).
\]

Thus no separate subpower-G106 hypothesis is needed for the fixed-power rough sign.

### 5. Exact eta boundary

If a rough squarefree `m` has `j` prime factors, then `m>alpha^j=N^{j eta}`. Therefore `j eta>=1` is impossible and

\[
Omega(m)<=ceil(1/eta)-1.
\]

At `eta=1/3`, three rough factors imply `m>N` because each factor is strictly `>alpha`; equality is already excluded. This corrects Route068's endpoint wording.

### 6. Smooth-core identity

For `m=ar`, with `a` the product of all prime factors `<=alpha` and `r` alpha-rough, proved that if `a<=alpha` then low divisors are exactly `d|a`. Hence

\[
W_low=Lambda(a).
\]

For squarefree composite `m`, `W_high=-Lambda(a)`.

### 7. Hostile check of the crossing slogan

Noticed that if `a` is squarefree composite and `a<=alpha`, then `Lambda(a)=0`, so both physical low/high coefficients vanish, but centered parity remains `S(N)mu(a)mu(r)` in the bulk. Therefore a negative centered term does not require `a>alpha` or nonzero `W_high`.

Constructed a dependency-free finite checker to test this with the complete mean rather than a divisor-restricted surrogate.

### 8. Finite checker

Created:

- `outputs/G121/sign_phase_probe.py`
- `outputs/G121/sign_phase_probe.txt`

The checker reports:

```
threshold N=100000 eta=0.333333333333 alpha=46.415888 first_rough_Omega>=3=[]
threshold N=100000 eta=0.320000000000 alpha=39.810717 first_rough_Omega>=3=[(82861, [41, 43, 47])]
smooth_core_identity_checked=7461
rough_example alpha=251.188643 m=80441=257*313 n=919559 prime=True x=320 J=-1.687731717514 C=1.687731717514
noncrossing_negative alpha=251.188643 m=67487=7*31*311 a=217<=alpha r=311>alpha n=932513 prime=True Wlow=-0.000e+00 Whigh=-0.000e+00 mu=-1 x=268 J=-1.751174803523 C=-1.751174803523
ALL_ASSERTIONS_PASS
```

The finite computation is corroboration, not proof of the asymptotic statements.

### 9. Lower-bound deletion audit

After the exact full-mean switch, each primitive rough composite has a pointwise positive centered coefficient for sufficiently large `N`, and the outer weight `Lambda(N-m)` is nonnegative. Therefore the rough sum is nonnegative and can be omitted from a lower bound.

This operation is legal because it is performed **after** assigning the complete `J_N(m)` to each complement. It does not create a new rough-restricted AP mean. G91's factor-restricted-mean warning is therefore respected.

For a counterexample deficit `E_triangle <= -(e^gamma-o(1))N/log N`, subtracting a nonnegative rough contribution only makes the remaining nonrough contribution at least as negative.

### 10. Exceptions

Tracked separately:

- prime complements: do not satisfy the composite cancellation; on a Goldbach counterexample their reflected Lambda-support is proper-prime-power only;
- proper prime-power complements: removed by the squarefree `mu^2` replacement and restored as the standard `O(sqrt N polylog N)` bookkeeping;
- short `x_m` / `m<=alpha`: do not have pointwise `J=-S`, but are globally power-negligible for fixed `eta<1/2`;
- nonprimitive `(k,N)>1`: unrestricted `W_high` is not pointwise equal to the primitive physical coefficient; nonzero terms force `N-m` to be a prime power associated with a prime divisor of `N`, and the full packet is globally power-negligible.

## Final hostile disposition

1. Route068 rough-semiprime sign: **survives**.
2. Route068 `+S(N)` full-centered rough sign: **survives with primitive/global-bookkeeping qualification**.
3. Claimed threshold `eta>1/3`: **not sharp; correct threshold is `eta>=1/3`**.
4. `a<=alpha => W_low=Lambda(a)`: **survives exactly**.
5. “all negative mass is nonrough”: **survives modulo negligible bookkeeping**.
6. “all negative mass is only in smooth-core crossing `a>alpha` / nonzero-`W_high` sectors”: **refuted**.
7. Dropping favorable rough mass in a one-sided lower bound: **legal only after complete centering; illegal as an unsourced factor-recenter operation**.
8. Goldbach: **open**.

## Finalization

- Frozen `RESULT.md` SHA-256: `234d7bd64e868f888eeffad8d3056b6bb601b6846f3fd03b1f7840403134eaf2`.
- Persisted the digest in `RESULT.sha256`.
- Re-ran `sign_phase_probe.py`; all assertions passed.
- `git status --short -- outputs/G121` showed only the new G121 output directory.
- LWS `child-complete` returned `durable_task_status=completed`, `generation=1`, `protocol_revision=4`, and `legacy_task_state=COMPLETED` with completion ref `sha256:234d7bd64e868f888eeffad8d3056b6bb601b6846f3fd03b1f7840403134eaf2`.
- No Lean/lake command was run. No push was performed.
