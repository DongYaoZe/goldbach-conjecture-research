# G120 TRACE — hostile audit of Route064 full-centered kernel

Date: 2026-08-29
Durable child: `goldbach-g120-260829`
Logical session: `s_85678a01f601aa6266a1245d`
Run: `r_3d4666c569fc4e82278399d3`

## Scope / discipline

Task: independently try to break Route064's claim that restoring the entire off-divisor Route006 mean cancels Route063's apparent derivative-sized `log r` survivor. Audit exact signs, strict endpoints, factor-restricted means, small ranges, prime powers, `(k,N)>1` deletion, and alpha-invariance. No Lean/lake. No push. Writes restricted to `outputs/G120/`.

## Sources read

1. `00_RESEARCH_PROTOCOL.md` (SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`).
2. `tasks/G120.md` (SHA-256 `e8672f3519254b8732f7485a72fbdbe32c71bb6e5cd0ae7ffb00c08b09d53dee`).
3. `synthesis/PARENT_ROUTE_006_exact_triangular_signed_criterion.md` (SHA-256 `6bcffb24af24b915d092c036db7788ac6fba077b092f6ed3f1b73ec0a5ccb63e`).
4. `synthesis/PARENT_ROUTE_061_subpower_hyperbola_zero_free_extension.md` (SHA-256 `0fe650e62b402d83cc8fd6995cace5e5c150db9184b5a9955a16f0279a2ba3d1`).
5. `synthesis/PARENT_ROUTE_063_centered_dilation_derivative_concentration.md` (SHA-256 `df1f36e1b349b99d7214d58069554ba02d7fa426d405aaaf6006f4d104b98668`).
6. `synthesis/PARENT_ROUTE_064_subpower_centered_kernel_and_alpha_invariance.md` (SHA-256 `35dce3bb59c04acfcbfdc0dbcbb33ebc5d635fe6a85e7610aaef1d93dbf70786`).
7. `synthesis/PARENT_ROUTE_064_subpower_least_prime_reduction.md` (SHA-256 `58afdd84f0c20f246ad77d4863b75f860218813983ec88345c2ccabcbab08278`).
8. `outputs/G106/RESULT.md` (SHA-256 `a41b5230f9dfeb10e6a68fa40718dba8665ff5a2b5c8c2cb2f54ffc9a14d877d`).
9. Huang–Li cached primary TeX, `outputs/G35/hl_v2_src/Huang-Li_CANT_2019_updated.tex` (SHA-256 `9b9a204484ea053eac27eca53ff515075fb6c48bf29f7550711cfb2983f8ee4f`), especially the Möbius inversion / `S_1,S_2` split and the `S_2` complementary-divisor passage near source lines 550–870.

## Source-level endpoint/sign finding

Huang–Li define

`Lambda(n)=sum_{d|n} mu(d) log(1/d)`

and

`S_2(alpha)=sum Lambda(n) mu^2(m) sum_{d|m,d>alpha} mu(d) log(1/d)` with `m=N-n`.

On replacing `d=m/k`, the source correctly has the strict condition

`k < m/alpha`

and the logarithm becomes exactly

`log(k/m)`.

Thus there is no extra sign from the logarithm conversion: `log(1/d)=log(k/m)`.

The source's displayed final swapped line in equation `e4.1` drops the moving condition `k<m/alpha`; the exact swap must instead retain `n<N-alpha k`. Route006 is the repaired geometry and is the one audited here.

## Independent exact switched coefficient

Put

`x_alpha(m)=ceil(m/alpha)-1`,

so `k<m/alpha` is exactly `1<=k<=x_alpha(m)` even when `m/alpha` is an integer.

For the Route006 coprime-modulus centered scalar and squarefree `m`, switching from `n` to `m=N-n` gives the exact coefficient of `Lambda(N-m)`

`C_{N,alpha}(m)=P^*_{N,alpha}(m)-mu(m) J_N(m)`, where

`P^*_{N,alpha}(m)=mu(m) sum_{k|m, k<=x_alpha(m), (k,N)=1} mu(k) log(k/m)`

and the **whole** mean kernel is

`J_N(m)=sum_{k<=x_alpha(m),(k,N)=1} mu(k)/phi(k) log(k/m)`.

This sign is forced by `D_k = physical - mean`: the mean contribution is `-mu(m)J_N(m)`, not `+mu(m)J_N(m)`.

If one temporarily restores the noncoprime physical moduli, then on squarefree support

`P_alpha(m)=mu(m) sum_{k|m,k<m/alpha} mu(k)log(k/m)`

is exactly the physical high-divisor weight

`W_high,alpha(m)=mu^2(m) sum_{d|m,d>alpha} mu(d)log(1/d)`.

The difference `P_alpha-P^*_{N,alpha}` is supported on the usual `(k,N)>1` prime-power residue exception; it is not literally zero pointwise.

## Whole mean sign from G106

Write

`A_N(R)=sum_{k<=R,(k,N)=1} mu(k)/phi(k)`

and

`L_N(R)=sum_{k<=R,(k,N)=1} mu(k)/phi(k) log(R/k)`.

Then exactly

`J_N(m)=-L_N(x_alpha(m)) + log(x_alpha(m)/m) A_N(x_alpha(m))`.

G106 independently verifies, for `R>=alpha=exp((loglog N)^3)` (indeed whenever the strengthened threshold holds),

`L_N(R)=S(N)+O_A(log^{-A}N)` and `A_N(R)=O_A(log^{-A}N)`

to arbitrary fixed logarithmic order. Therefore whenever `x_alpha(m)>=alpha`, after taking enough slack in the `A_N` estimate,

`J_N(m)=-S(N)+O_A(log^{-A}N)`.

Hence

`C_{N,alpha}(m)=P^*_{N,alpha}(m)+S(N)mu(m)+O_A(log^{-A}N)`.

In the primitive squarefree bulk `P^*=W_high`, giving Route064's sign.

## Exact finite checker

Created `outputs/G120/exact_centered_checker.py`. It represents every logarithm as an exact rational vector in the formal basis `{log p}`; no floating-point comparison is used.

Key checks:

### 1. Rough composite

`N=202`, `alpha=3`, `m=35=5*7`, `n=167` prime.

`x=11`, `(m,N)=1`, and the physical high coefficient is exactly

`P=W_high=0`.

The checker verifies exactly `C=P-mu(m)J=-J`.

### 2. Unique small prime and strict endpoint

`N=202`, `alpha=3`, `m=105=3*35`, `n=97` prime.

Here `m/alpha=35` exactly, so the correct strict endpoint is `k<=34`. The physical high coefficient is exactly

`P=W_high=-log 3`.

If one incorrectly uses `k<=m/alpha`, the boundary `k=35` (equivalently `d=3=alpha`, which belongs to the low side) is wrongly included and the checker gives `P_wrong=0`. Thus the strict endpoint is essential and Route064/Route006 use the correct one.

### 3. `k=1`

For every squarefree `m>alpha`, the `k=1` physical contribution is

`mu(m) log(1/m)`,

while the `k=1` mean subtraction contributes

`-mu(m) log(1/m)`.

They cancel exactly. This is just `D_1=0`. The checker confirms the cancellation.

### 4. `m<=alpha`

For `N=202`, `alpha=3`, `m=3`, one has `x=0`, hence `P=J=C=0` exactly. Thus the asymptotic replacement `C≈W_high+S(N)mu(m)` must **not** be interpreted pointwise in the omitted `m<~alpha^2` range; Route064's global formula absorbs that short range into its error.

### 5. Noncoprime deletion

`N=30`, `alpha=2`, `m=21`, so `n=9=3^2` and `(3,N)>1`.

The full physical high coefficient is exactly `P_full=0`, but after imposing `(k,N)=1`,

`P_coprime=-log 7`,

so the deleted noncoprime physical contribution is `+log 7`. This is the expected prime-power residue exception and demonstrates that `P^*=W_high` is not a literal pointwise identity without the nonprimitive bookkeeping.

### 6. Factor-restricted mean is not the whole mean

For the same clean unique-small example `N=202, alpha=3, m=105`, restricting the mean to divisors `k|m` gives

`J_div=-(7/12)log3-(5/12)log5-(3/8)log7`,

and the divisor-supported centered packet is

`C_div=-(19/12)log3-(5/12)log5-(3/8)log7`.

The full `J_N(m)` also contains all off-divisor `k<=34`. The checker computes a nonzero exact off-divisor mean contribution and verifies

`C_full = C_div + C_offdiv = P - mu(m) J_full`.

Therefore Route063's divisor-supported `log r` packet cannot be promoted to the full centered scalar; restoring the whole mean is algebraically mandatory.

## Rough and unique-small signs

### Alpha-rough squarefree composite

If `P^-(m)>alpha`, all nontrivial divisors are high and the only low divisor is `1`, whose logarithmic weight is zero. Since a squarefree composite has total Möbius-log divisor sum `Lambda(m)=0`,

`W_low=0`, `W_high=0`.

Moreover an alpha-rough squarefree composite contains at least two prime factors `>alpha`; hence `m/alpha` exceeds an integer divisor `>alpha`, so `x_alpha(m)>alpha`. Thus the G106 mean estimate applies directly in this sector. In the primitive bulk,

`C_{N,alpha}(m)=+S(N)mu(m)+O_A(log^{-A}N)`.

The sign is **plus**.

### Unique small prime

Let `m=pr`, `p<=alpha<P^-(r)`, squarefree. The only low divisors are `1,p`, so

`W_low=+log p`, `W_high=-log p`.

Also `mu(m)=-mu(r)`. Therefore, whenever `x_alpha(m)>=alpha`,

`C_{N,alpha}(m)=-log p + mu(r)J_N(m)`

`=-log p-S(N)mu(r)+O_A(log^{-A}N)`.

So Route064's sign is correct in the coefficient range where G106 applies.

Qualification: `x_alpha(m)>=alpha` is **not automatic** for every unique-small-prime `m=pr`. If `p` is very small and `r` is only just above `alpha`, then `m` can lie below `~alpha^2` and the pointwise coefficient remains the exact `-log p+mu(r)J_N(m)`, not yet `-log p-S(N)mu(r)`. This short range has total length `N^{o(1)}` for the chosen alpha and is globally negligible, so Route064's global formula survives, but Section 3.2 should not be read as an unrestricted pointwise statement. If `r` has at least two alpha-rough prime factors, then `r>alpha^2` and the safe range is automatic.

Also, if the small prime `p|N` (in particular `p=2` for even `N`), then `n=N-pr` is divisible by `p`; `Lambda(n)neq0` forces `n=p^j`. Such terms belong to the nonprimitive prime-power exception rather than the primitive bulk.

## Prime-power bookkeeping

The source first replaces `Lambda(m)` by `mu^2(m)Lambda(m)`. The difference is supported only on proper prime powers `m=q^ell`, `ell>=2`, and Huang–Li bound the resulting contribution by `O(N^{1/2}(log N)^3)`. These terms are alpha-independent if the squarefree replacement is made before the low/high split, as in the source.

Separately, deleting `(k,N)>1` on the high side is alpha-dependent. Source-level reasoning gives a bound of size

`R_nc(alpha) << (N/alpha)(log N)^2`

(up to harmless log factors). At `alpha=exp((loglog N)^3)`, this is `O_A(N/log^A N)` for every fixed `A`.

## Alpha-invariance audit

With the coprime-modulus definition of `E_triangle`, the exact squarefree decomposition is not quite

`tilde r = S1 + M + E + fixed bookkeeping`.

One must write

`tilde r = S1(alpha)+M(alpha)+E(alpha)+R_nc(alpha)+PP_fixed`,

where `R_nc(alpha)` is the deleted `(k,N)>1` physical high-divisor sector and `PP_fixed` is the proper-prime-power squarefree-replacement error.

Therefore the exact subtraction identity is

`E(alpha1)-E(alpha2)`
`= -[S1(alpha1)-S1(alpha2)] - [M(alpha1)-M(alpha2)] - [R_nc(alpha1)-R_nc(alpha2)]`.

The checker verifies this exact identity on a finite toy outer weight at `N=30`, and also shows explicitly that `Delta R_nc` need not vanish: between `alpha=2` and `alpha=7`, `Delta R_nc=2log3+2log5+2log7` in that exact test.

Thus Route064 Section 5's phrase that the remaining bookkeeping is “fixed” is too strong if it is meant to include the coprimality deletion. However the asymptotic alpha-invariance conclusion **survives** for the intended admissible cutoffs, because each `R_nc(alpha_i)=O_A(N/log^A N)` in addition to the assumed/audited `S1` and `M` asymptotics. The safe statement needs this third negligible-deletion hypothesis (or must keep noncoprime moduli inside `E`).

## Adversarial verdict

I did **not** find a sign or endpoint counterexample to the parent full-centered bulk formula. The exact finite algebra forces the parent sign:

- alpha-rough primitive squarefree composite: `+S(N)mu(m)`;
- unique-small-prime primitive squarefree bulk: `-log p-S(N)mu(r)`.

I did find two nonfatal precision corrections:

1. the unique-small-prime pointwise asymptotic needs `x_alpha(m)>=alpha` (or another G106-admissible lower bound); the smaller `m=N^{o(1)}` range is only globally absorbable;
2. alpha-invariance must include the cutoff-dependent noncoprime deletion `R_nc(alpha)`. It is negligible at the intended subpower cutoff, so the invariance conclusion remains valid after repair.

Goldbach remains open.
