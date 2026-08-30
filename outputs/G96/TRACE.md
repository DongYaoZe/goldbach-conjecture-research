# G96 TRACE — complement-side root-endpoint coverage audit

Date: 2026-08-29  
Durable child: `goldbach-g96-260829`  
Logical session: `s_f4bd156abde76b2ed5772590`  
Active run: `r_a5937c00d3093b97d6f42c5a`

## 0. Execution constraints

Task packet: `tasks/G96.md`.

Constraints obeyed:

- new durable logical session started in Goal mode;
- bound to `goldbach-g96-260829` before substantive work;
- all writes restricted to `outputs/G96/`;
- no Lean/lake command;
- no push;
- hostile/independent variable-side audit rather than trusting parent labels;
- primary-source definitions checked directly where the theorem-variable semantics mattered.

Binding command, run from `D:\Documents\tools\localshell-web-supervisor`:

```powershell
$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g96-260829 --session-id s_f4bd156abde76b2ed5772590
```

Binding succeeded.

## 1. Protocol and task packet read

Read:

- `00_RESEARCH_PROTOCOL.md`
- `tasks/G96.md`

Task target extracted literally: partition the **complement-side physical root endpoint** after Routes033–035 and 053–057 by `Omega(m)`, reciprocal root-high status, semiprime factor ratio, medium/all-gap status, ordering, and low-complement cases; map cells to exact excision, upper sieve, medium-gap Bettin–Chandee, BV/root-minus-log, or OPEN; never identify prime-side HB/F4 factors with complement factors.

## 2. Parent routes read

Read the cited and immediately necessary parent material:

- `synthesis/PARENT_ROUTE_006_BV_signed_scalar_criterion.md`
- `synthesis/PARENT_ROUTE_006_exact_triangular_signed_criterion.md`
- `synthesis/PARENT_ROUTE_011_high_k_BV_wedge.md`
- `synthesis/PARENT_ROUTE_025_joint_regrouping_balanced_semiprime_obstruction.md`
- `synthesis/PARENT_ROUTE_031_small_prime_extraction_and_fivefold_rough_tail.md`
- `synthesis/PARENT_ROUTE_032_medium_prime_gap_partition.md`
- `synthesis/PARENT_ROUTE_033_weighted_large_residue_short_prime_typeII.md`
- `synthesis/PARENT_ROUTE_034_route025_full_coverage_by_medium_gap_partition.md`
- `synthesis/PARENT_ROUTE_035_canonical_omega4_two_dimensional_upper_sieve.md`
- `synthesis/PARENT_ROUTE_036_balanced_semiprime_exact_nu_window_and_new_HB_witnesses.md`
- `synthesis/PARENT_ROUTE_037_medium_gap_extension_to_balanced_j3_j4.md`
- `synthesis/PARENT_ROUTE_042_F4_root_minus_log_BV.md`
- `synthesis/PARENT_ROUTE_044_low_divisor_F4_BV_endpoint.md` (noting its explicit withdrawal)
- `synthesis/PARENT_ROUTE_047_motohashi_BV_correction.md`
- `synthesis/PARENT_ROUTE_053_reciprocal_high_divisor_log_difference.md`
- `synthesis/PARENT_ROUTE_054_low_complement_PNT_average_obstruction.md`
- `synthesis/PARENT_ROUTE_055_post_G65_G81_endpoint_map.md`
- `synthesis/PARENT_ROUTE_056_composite_sector_excision.md`
- `synthesis/PARENT_ROUTE_057_canonical_Omega3_excision_bound.md`

One initial filename guess for Route025 was wrong (`...balanced_semiprime_modulus_cell.md`); the local directory listing exposed the correct file `PARENT_ROUTE_025_joint_regrouping_balanced_semiprime_obstruction.md`, which was then read. No write was involved.

## 3. Required hostile audits read

Read:

- `outputs/G55/RESULT.md`
- `outputs/G56/RESULT.md`
- `outputs/G57/RESULT.md`
- `outputs/G60/RESULT.md`
- `outputs/G70/RESULT.md`
- `outputs/G74/RESULT.md`
- `outputs/G80/RESULT.md`
- `outputs/G89/RESULT.md`

Also read `outputs/G53/RESULT.md` because G96 asks for the semiprime factor-ratio partition and Route025's parent summary depends on G53's exhaustive MainProp-slot audit.

I looked only at the task statements of G90–G95 to understand adjacent dispatch scope; I did not import a later child's conclusion into G96.

## 4. Primary-source checks

### 4.1 Huang–Li exact low/high and complementary variable

Directly inspected cached primary TeX:

`outputs/G35/hl_v2_src/Huang-Li_CANT_2019_updated.tex`

Relevant source lines around 561–607 and 811–846 show:

- `Lambda_alpha(n)` is the divisor sum with `d <= alpha`;
- `widetilde Lambda_alpha(n)` is the divisor sum with `d > alpha`;
- the squarefree Goldbach split is `S1(alpha)+S2(alpha)`;
- changing a high divisor `d` to its complement gives the moving condition
  `k < (N-n)/alpha`;
- after reordering, `S2` has actual progression modulus `k < (N-1)/alpha`.

This primary check fixes the semantic rule used throughout RESULT: `k` is the actual Route006 progression modulus, while `d=m/k` is the high divisor.

### 4.2 Bettin–Chandee theorem variable semantics

Directly inspected cached primary TeX:

`outputs/G55/bettin_chandee_primary.tex`

The abstract and Theorem `thm:boundTri` define a trilinear Kloosterman-fraction sum with arbitrary coefficient sequences `alpha_m`, `beta_n`, `nu_a`.  Route033 maps its **prime-side extracted short prime** to one of these analytic variables and carries the balanced semiprime as the progression/modulus coefficient.

Consequence: a prime factor of the physical complement is not automatically Route033's short prime.  Numerical size coincidence is insufficient.

## 5. Exact set-theoretic reductions independently checked

### 5.1 Mutual-root criterion

For a Route006 physical high term `m=kd`, `d>alpha` and `m<N`:

- if `k>alpha`, then `k,d<N/alpha=K`;
- conversely both root-high implies `k>alpha`.

Hence `k>alpha` is exactly the mutual-root branch; `k<=alpha` is the one-sided low-complement branch.

### 5.2 Reciprocal parity coefficient

For squarefree `m=kd`, the two ordered mutual-high terms sum to

`-mu(d) log d - mu(k) log k`.

If `Omega(m)` is odd, `mu(k)=-mu(d)`, giving a log ratio.  If even, the signs agree, giving a full derivative logarithm.  This reproduces Routes053/055 without assuming it closes the remaining low-complement terms.

### 5.3 `Omega=2`

If `m=p1 p2` is root-capable, both primes exceed `alpha`.  The low divisor set is only `{1}`, so `W_low=0`; since `Lambda(m)=0`, `W_high=0`.  This gives an exact zero-price closure and proves no composite survivor exists below `Omega=3`.

### 5.4 `Omega=3`, noncanonical `p2>alpha`

For `m=p1 p2 p3`, ordered, if `p2,p3>alpha`, then

`p1 < N/(p2 p3) < N/alpha^2 = (log N)^(2L)`.

Thus the only nontrivial low coefficient is `log p1=O_L(loglog N)`.  Combining exact Route056 excision with the same standard two-linear-form upper-sieve mechanism used in Routes035/057 yields a polylog-loss `N/log^2 N` price, hence `o(N/log N)`.  This removes the noncanonical `Omega=3` branch.

### 5.5 `Omega=3`, canonical crossing

The remaining root-capable ordered pattern is exactly

`p1,p2 <= alpha < D=p1p2`, `p3>alpha`.

Re-derived:

- low coefficient `+log D`;
- mutual root pair `log(p3/D)`;
- low-complement terms `k=1,p1,p2` sum `-log p3`;
- high total `-log D`.

Route057 safely excises the polylog-balanced core.  G89 proves that a fixed-power factor-ratio strip cannot be deleted with a uniform little-o price.  This is the first OPEN cell.

### 5.6 `Omega=4`

With ordered `p1<p2<p3<p4`:

- if `p1p2>alpha`, Route035/G57 applies to the canonical `2+2` root family and its quarter-root shell;
- if `p1p2<=alpha` but `p3>alpha`, the low divisors are exactly the full divisor lattice of `p1p2`, so `W_low=Lambda(p1p2)=0`, hence zero-price exact cancellation;
- if `p1p2<=alpha` and `p3<=alpha`, the residual mutual-root branch must be defined set-theoretically by the existence of a proper divisor `a` with `alpha<a<m/alpha`.  It contains canonical `1+3` crossings (`p1p2p3>alpha`, `p4>alpha`) and also nonprefix `2+2` crossings such as `p1p4>alpha`, `p2p3>alpha` even when `p4<=alpha`.  These are not Route035's canonical `p1p2 | p3p4` sector and remain higher-complexity OPEN in the cited material.

### 5.7 Higher `Omega`

No blanket complement theorem was found in the cited routes.  Exact closure is available whenever the low-divisor set is the full divisor lattice of a proper composite core.  Polylog factor boxes can often be upper-sieved.  Arbitrary truncated low-divisor crossings with fixed-power scale aggregation are not certified and are conservatively OPEN.

## 6. Hostile scope findings

1. Route034's “full coverage” is full coverage of the Route025 pure-`j=5` **prime-side theorem-interface obstruction**, not of Route006 complement sectors.
2. Route057's theorem statement covers only a polylog-balanced canonical `Omega=3` core.  A sentence that can be read as deleting the “whole canonical sector” is too broad; G89 explicitly blocks that interpretation.
3. F4/HB effective factors are prime-side algebraic factors and do not define `Omega(m)`.
4. Route033 medium/all-gap events live on original HB variables.  They may be analytic overlays on a complement term, but do not themselves partition physical complement factors or remove low-companion terms.
5. The clean complement-side BV terminal mechanism is Route011's high-`k` wedge.  Root-minus-log F4/Motohashi results do not turn the G80 factor-restricted low-complement packet into an ordinary BV error.

## 7. Final conclusion written to RESULT

`RESULT.md` concludes:

- complement-side physical root endpoint is **not fully controlled**;
- the unique minimal survivor is the off-balanced canonical `Omega=3` cell
  `m=p1p2p3`, `p1,p2<=alpha<p1p2`, `p3>alpha`, outside Route057's polylog-balanced core;
- higher-`Omega` crossings are not all certified, but they are strictly higher in factor complexity and do not affect minimality;
- any completion theorem must control the whole physical off-balanced packet or prove a sharp reserve-compatible sector price, not only one semiprime-modulus discrepancy term.

## 8. Final combinatorial stress test

After the first RESULT draft, I noticed that an `Omega=4` branch written only as a canonical `1+3` crossing was not exhaustive: with `p1p2<=alpha` and all singleton primes below `alpha`, nonprefix pairings such as `(p1p4)(p2p3)` can have both factors above `alpha`.  I repaired RESULT to define the residual branch by the exact divisor condition `alpha<a<m/alpha` and explicitly included these nonprefix `2+2` crossings.

A task-local in-memory randomized divisor test then sampled 67,259 root-capable `Omega=3` tuples and 142,357 root-capable `Omega=4` tuples under an abstract `alpha,N` model.  Every `Omega=3` tuple satisfied exactly the claimed top-level dichotomy (`p2>alpha` or canonical `p1p2>alpha,p3>alpha`), and every `Omega=4` tuple landed in `P2>alpha`, the exact small-core lattice case `P2<=alpha<p3`, or the repaired residual mutual-root branch.  The test passed all assertions.  It created no workspace file.

## 9. Artifact bookkeeping

Created only:

- `outputs/G96/RESULT.md`
- `outputs/G96/TRACE.md`

Final readback completed after the `Omega=4` repair.  The immutable result checksum is

`SHA256(RESULT.md) = 0994c5d1cda38335b543dc9f344b7fd717162293f0d7af07021e9c9aed106b7a`.

Written:

- `outputs/G96/RESULT.sha256`

Checksum re-verification succeeded (`checksum-ok`).  A task-local secret scan over `outputs/G96/*` returned no findings.  `git status --short -- outputs/G96` shows only the untracked task-local directory `?? outputs/G96/`; no push or commit was performed.

The durable child completion reference is therefore

`sha256:0994c5d1cda38335b543dc9f344b7fd717162293f0d7af07021e9c9aed106b7a`.
