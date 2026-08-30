# G170 TRACE — exact Route088 zero-mode recombination audit

Date: 2026-08-29
Durable child: `goldbach-g170-260829`
Logical session: `s_0d339e89161d18e4c80d31a5`
Run: `r_5902614fcc1212982be75405`

## Scope discipline

- Governing protocol read first.
- New durable Goal-mode logical session started and bound to the requested child id before substantive work.
- No Lean/lake commands run.
- No push performed.
- No destructive git operation performed.
- Workspace writes for this child are confined to `outputs/G170/`.

## Sources read

### Protocol and task

- `00_RESEARCH_PROTOCOL.md`
- `tasks/G170.md`

### Parent routes

- `synthesis/PARENT_ROUTE_006_BV_signed_scalar_criterion.md`
- `synthesis/PARENT_ROUTE_006_exact_triangular_signed_criterion.md`
- `synthesis/PARENT_ROUTE_064_subpower_centered_kernel_and_alpha_invariance.md`
- `synthesis/PARENT_ROUTE_064_subpower_least_prime_reduction.md`
- `synthesis/PARENT_ROUTE_080_mixed_subpower_one_third_coordinate_bridge.md`
- `synthesis/PARENT_ROUTE_083_hyperbolic_recombination_before_localization_rule.md`
- `synthesis/PARENT_ROUTE_085_full_centered_minor_only_reduction.md`
- `synthesis/PARENT_ROUTE_086_symmetric_two_Mobius_coupled_minor_coordinate.md`
- `synthesis/PARENT_ROUTE_088_symmetric_Poisson_Bettin_Chandee_candidate.md`
- `synthesis/PARENT_ROUTE_091_zero_mode_two_variable_Selberg_kernel_candidate.md`

### Prior audits

- G106 RESULT/TRACE
- G116 RESULT/TRACE
- G150 RESULT/TRACE
- G151 RESULT/TRACE
- G165 RESULT/TRACE
- G166 RESULT/TRACE
- Route091-linked G07, G21, G28 RESULT files

### Primary sources

1. `literature/bettin_chandee_1502.00769_source`
   - Checked Corollary c1 and its proof.
   - Main term has exact density `(n1,n2)/(n1 n2)` under `(n1,n2)|Delta`, agreeing with the Route088 zero mode after gcd extraction.
2. `outputs/G35/hl_v2_src/Huang-Li_CANT_2019_updated.tex`
   - Checked the standard binary Goldbach singular series.
   - Checked the Goldston--Yildirim coefficient lemma and the explicit Perron/zero-free-region model used by Huang--Li.

## Independent derivation log

### A. Exact algebra

1. Re-derived `Lambda=mu*log` and hence
   `r_Lambda(N)=sum_{ab+cd=N} mu(a)mu(c) log b log d`.
2. Verified ordinary `d=1` and `b=1` are exactly zero because `log 1=0`.
3. For `g=(a,c)`, wrote `a=ga0,c=gc0,N=gN0`; on Möbius support `g,a0,c0` are pairwise coprime and `mu(a)mu(c)=mu(a0)mu(c0)`.
4. Re-derived the congruence `d = N0 * inverse(c0) mod a0` and zero-frequency density `1/a0=g/a`.
5. Changed to `y=cd`, giving `g/a * dd = g/(ac) dy = dy/[a,c]` and exact cumulative kernel `K_N(N-y,y)`.

### B. Euler factors

For
`F_N(s,t)=sum mu(a)mu(c) 1_{(a,c)|N}/([a,c] a^s c^t)`:

- `p not|N`: double-divisible state forbidden, factor `1-p^(-1-s)-p^(-1-t)`.
- `p|N`: all squarefree states allowed, factor `1-p^(-1-s)-p^(-1-t)+p^(-1-s-t)`.
- After extracting `zeta(1+s)^(-1) zeta(1+t)^(-1)`, generic corrections are `1+O(p^(-2+2delta))`; target-prime corrections are `1+O(p^(-1+2delta))`.
- G106-style product-constraint bounds give only poly-`loglog N` growth on the zero-free rectangles used here.
- At `(0,0)`, generic factor is `1-1/(p-1)^2`; target factor is `p/(p-1)`.
- For even `N`, `p=2` gives exactly `2`; odd target primes multiply by `(p-1)/(p-2)` relative to generic.
- Result is exactly the standard binary Goldbach `mathfrak S(N)`.

### C. Perron audit

1. Used logarithmic Mellin inversion with `1/s^2`, avoiding an endpoint half-weight because the kernel vanishes at equality.
2. Did not import G106 mechanically.  Shifted contours sequentially.
3. First `s` shift crosses only `s=0`; residue is `zeta(1+t)^(-1) H_N(0,t)Y^t/t^2`.
4. Second `t` shift crosses only `t=0`; residue is `H_N(0,0)=mathfrak S(N)`.
5. With `T_R=exp(c sqrt(log R))`, `delta_R~1/sqrt(log R)`, all horizontal/tail/left-side terms are `poly(log N) exp(-c sqrt(log R))`.
6. At `R>=alpha0=exp((loglog(3N))^3)`, this beats every fixed negative power of `log N`.

### D. Endpoint audit

Used the absolute identity `(a,c)=sum_{r|a,c} phi(r)` to get
`sum_{a<=X,c<=Y}(a,c)/(ac) << log^3 N`, hence `|K_N(X,Y)|<<log^5 N`.
The collars `y<alpha0` and `N-y<alpha0` therefore cost at most `alpha0 log^5 N = O_A(N/log^A N)`.

### E. Smooth-partition trap and repair

Hostile check: changing a smooth Poisson interpolation between integer points near `b=1` or `d=1` changes `h=0` even though it does not change the sampled discrete sum; the complementary nonzero frequencies compensate.  Therefore exact `h=0` invariance under arbitrary off-lattice smoothing is false.

Repair: legal first-chart changes are carried as explicit compact boundary correctors.  Their Mellin transform has no logarithmic cutoff pole; the arithmetic factor retains the reciprocal-zeta zero.  Hence there is no residue, and a zero-free contour shift makes the central contribution arbitrary-log small.  The subpower additive endpoint collar is handled absolutely.  The `d=1` centered atom is not smoothed and remains separate.

A numerical scale diagnostic of the entire artificial continuous strip `1<d<2` was also run for `N=100,200,400,800`; its values were approximately `-2.60,-3.63,-3.48,-3.98`, with ratio to `N` decaying rapidly.  This only supported the analytic no-residue diagnosis; it was not used as proof.

### F. Route085/086 sign and main ledger

- Re-opened Route085 and Route086 exact equations.
- Verified `T_N=r_Lambda+S C_mu`.
- Verified `d>1` carries the ordinary `r_Lambda` part; `d=1` equals `S C_mu` exactly.
- Route085/G151 says `C_mu` has arbitrary-log-small major and the unresolved object is `r_minor + S C_mu,minor`.
- Thus the recombined d>1 zero modes reconstruct the already-known ordinary major `S N`; there is no extra centered main.
- Certified Route088 off-zero root boxes may be removed only after retaining each `M0_box` in a global ledger.  Full `sum M0_box=S N+small` is then recombined with Route085.  Sectorwise zero-mode deletion remains illegal.

## Independent finite sanity checks

Computed `K_N(R,R)` directly for modest `R` using a Möbius sieve and exact gcd/lcm weights.

- `N=30`, approximate `S(N)=3.520869`; `K(100)=3.07646`, `K(300)=3.33019`, `K(800)=3.43915`, `K(1500)=3.47613`.
- `N=210`, approximate `S(N)=4.225043`; `K(100)=3.40419`, `K(300)=3.80060`, `K(800)=4.00660`, `K(1500)=4.08687`.
- `N=1000`, approximate `S(N)=1.760435`; `K(100)=1.81179`, `K(300)=1.80302`, `K(800)=1.78595`, `K(1500)=1.77830`.

Exact local-factor numerical checks:

- `p=2`: generic factor `0`, target factor `2`.
- `p=3`: target/generic ratio `2=(p-1)/(p-2)`.
- `p=5`: ratio `4/3`.
- `p=7`: ratio `6/5`.
- `p=11`: ratio `10/9`.

These are diagnostics only.

## Final classification

- Route091 exact algebra: **certified**.
- Exact local Euler factors / singular-series residue: **certified**.
- New two-variable coefficient lemma down to `alpha0`: **certified by independent sequential Perron derivation**.
- Additive zero-mode endpoints: **certified negligible**.
- Smooth partition: **certified with explicit first-chart boundary-normalization condition; literal arbitrary-extension invariance rejected**.
- Route085 recombination: **consistent; no missing or doubled main**.
- Route088 certified root off-zero boxes: **legally removable from the residual only after global zero-mode ledger retention/recombination**.
- Goldbach closure: **not obtained**.

## Final artifact hash

- `RESULT.md` SHA-256: `34860e4f45c67f87c301e340034a9d559cdc0aaa72eb68273791d571bbef1cd5`
