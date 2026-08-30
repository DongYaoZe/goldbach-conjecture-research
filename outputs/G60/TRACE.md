# G60 TRACE — hostile audit of Route038 and residual Omega=4 all-gap sector

Date: 2026-08-29  
Durable child: `goldbach-g60-260829`  
Logical session: `s_afab9b653d014cc56ff215e1`

## Scope / constraints

- Read `00_RESEARCH_PROTOCOL.md` and `tasks/G60.md`.
- User write-scope is stricter than the generic protocol: only `outputs/G60` may be modified. Therefore this child records all mathematical trace here rather than writing shared synthesis/audit files.
- No Lean/lake. No push.

## 1. Inputs read

Parent routes read in full:

- Route022 `PARENT_ROUTE_022_semiprime_nu_envelope_and_HB_unavoidability.md`
- Route023 `PARENT_ROUTE_023_cross_j_HB_cancellation.md`
- Route025 `PARENT_ROUTE_025_joint_regrouping_balanced_semiprime_obstruction.md`
- Route032 `PARENT_ROUTE_032_medium_prime_gap_partition.md`
- Route033 `PARENT_ROUTE_033_weighted_large_residue_short_prime_typeII.md`
- Route036 `PARENT_ROUTE_036_balanced_semiprime_exact_nu_window_and_new_HB_witnesses.md`
- Route037 `PARENT_ROUTE_037_medium_gap_extension_to_balanced_j3_j4.md`
- Route038 `PARENT_ROUTE_038_partial_cross_j_positive_m_slots.md`

Prior hostile results read in full:

- G52 RESULT
- G53 RESULT
- G55 RESULT
- G56 RESULT
- G58 RESULT

Primary-source HB passages were read directly from:

- `literature/lichtman_2309.08522_source.tar`, member `primesAPGold2.tex`
- `literature/maynard_2006.08250_source.tar`, member `Uniform.tex`

The recovered TeX has known transcription/typing defects in the displayed HB identity. In particular the source prints `(-1)^j`; at `k=1` this gives the wrong global sign, so the standard normalization is `(-1)^(j-1)`. Some source lemma lines also accidentally use `m_1...m_k n_1...n_k` or `mu(m_1)...mu(m_k)` inside a `j`-sum, while the later working equation uses `j` factor slots. These source defects do not affect zero-cancellation, but G60 uses the standard identity and tracks the sign of the first survivor accordingly.

## 2. Re-derivation of the fixed-positive-m sector

Use the standard order-K identity

`Lambda(n) = sum_{j=1}^K (-1)^(j-1) C(K,j) sum_{n=m_1...m_j n_1...n_j, m_i<=U} mu(m_1)...mu(m_j) log n_1`, `U=2x^(1/K)`.

Fix `t>=1` and an ordered sequence `a=(a_1,...,a_t)` with every `1<a_i<=U`. In a j-layer, select the terms whose m-slot tuple has exactly t nonunits and, after deleting all unit entries while preserving slot order, equals `a`.

This is a genuine disjoint partition of the original m-tuples:

- each original m-tuple has a unique deletion sequence;
- for a fixed ordered sequence, choosing its t occupied slot positions gives exactly `C(j,t)` tuples;
- if distinct values are permuted, e.g. `(a,b)` versus `(b,a)`, they are distinct ordered sectors and summing both restores the expected `t!` when one later wants an unordered multiset;
- repeated values, e.g. `(a,a)`, do not create an extra permutation multiplicity: there are still exactly `C(j,t)` slot choices.

Put `A=a_1...a_t` and `R=n/A`. The m cutoff is stable across all `j>=t`: the fixed nonunits already obey `a_i<=U` and every added m-slot is exactly 1.

For fixed R, summing all ordered n-factorizations gives

`A_j(R)=sum_{n_1...n_j=R} log n_1 = tau_j(R) log R / j`.

Therefore the fixed ordered-a sector is

`mu(a_1)...mu(a_t) log R * sum_{j=t}^K (-1)^(j-1) C(K,j) C(j,t) tau_j(R)/j`.

This confirms Route038 formula (3), with the caveat that `R=1` must be treated directly (`log R=0`) rather than by talking about the polynomial `tau_j(1)/j`.

## 3. Polynomial / j=0 audit

For `R=prod_p p^{e_p}>1`,

`tau_j(R)=prod_p C(e_p+j-1,e_p)`.

Thus `tau_j(R)/j` is a polynomial of degree `Omega(R)-1`. For `t>=1`, multiplying by `C(j,t)` gives a degree `t+Omega(R)-1` polynomial which is zero at every integer `j=0,...,t-1`. Consequently the sum from `j=t` to K may be extended to `j=0,...,K` and is a K-th finite difference. It vanishes whenever

`t+Omega(R)<=K`.

This works for prime powers and nonsquarefree residuals because `C(j,t)` supplies the missing zero at j=0. This is the exact distinction from Route023's `t=0` sector.

Special cases:

- `R=1`: sector contribution is 0 because the HB logarithm is 0.
- `t=0`: the missing j=0 term matters; proper prime powers survive, exactly as corrected in Route023.
- `t>=1`: no prime-power exception.

## 4. Localization / cutoff audit — first conclusion

The exact cancellation is **pre-localization algebra**. It is stable under outer weights depending only on the total HB argument n and external Route006/modulus variables, but it is not stable under arbitrary weights on the individual HB slots.

Safe weights/conditions include:

- the Route006 high-divisor/modulus coefficient (e.g. `mu(d) log d`) because it is external to the HB factorization of `Lambda(N-dk)`;
- balanced-semiprime modulus support and `(q,N)=1`/`(q,a)=1` conditions, which depend on the external modulus/target, not on j or an individual n_i;
- the total reflected interval `n~x`;
- total roughness `P^-(n)>=w` (equivalently every nonunit divisor factor is w-rough).

Unsafe if imposed before cancellation:

- independent dyadic cutoffs on labeled `n_1,...,n_j`;
- selecting one particular labeled n_i to contain a medium prime;
- a cutoff/weight whose definition changes with j;
- a dyadic cutoff attached to fixed slot labels `m_1,m_2,...` rather than to the ordered deletion sequence of nonunit m-values.

Repair for the positive m slots: partition first by the ordered deletion sequence, then dyadically localize the values `a_1,...,a_t`. This keeps the localization independent of j and of the positions of inserted unit slots. For the n side, one must carry out the exact sum over all n-factorizations before localizing survivors. Thus Route038 does **not** imply that a separately localized G58 j=2 dyadic box is zero; it implies that after reorganizing the full HB identity, its sub-sector with fixed positive m-values and `Omega(R)<=3` can be deleted pointwise before any n-slot triangle inequality.

## 5. Immediate K=5,t=2 consequence

For the G58 positive-m pair, K=5 and t=2. Hence every residual `R` with `Omega(R)<=3` cancels exactly, including prime powers and mixed nonsquarefree patterns.

The first possible survivor is `Omega(R)=4`. Its exact coefficient is being computed next, including all exponent partitions and the first-survivor leading-coefficient formula.

## 6. Next checks

1. Exact rational script for all `Omega<=4` residual exponent partitions and direct combinatorial multiplicities.
2. Quantify the `Omega(R)=4` all-gap sector after summing internal prime-factor scales; specifically test the false shortcut “four residual primes = four global log savings”.
3. Re-run G55/G56 easy-sector bookkeeping with `S>=(log x)^C` instead of stretched-exponential `S`, and identify how large C must be qualitatively to absorb diagonal/fine-cell/Mellin losses.

## 7. Exact K=5,t=2 first-survivor audit

`sector_audit.py` was run with exact rational arithmetic. It verifies every exponent partition through `Omega(R)=4`.

For `Omega<=3` the cross-j coefficient is identically zero. For `Omega(R)=4`, write

`R=prod_p p^{e_p}`, `sum e_p=4`.

The leading coefficient of `tau_j(R)/j` is `1/prod e_p!`, while `C(j,2)` has leading coefficient `1/2`. Since the standard-sign fifth finite difference contributes `5!` on a degree-five leading term, the exact first survivor is

`mu(a1)mu(a2) * (60/prod e_p!) * log R`.

The five exponent types are:

- `(4)`: `5/2 * mu(a1)mu(a2) log R`;
- `(3,1)`: `10 * ...`;
- `(2,2)`: `15 * ...`;
- `(2,1,1)`: `30 * ...`;
- `(1,1,1,1)`: `60 * ...`.

The script also checks the `t=0` contrast: a prime power `p^e` has coefficient `1/e` before multiplying by `log R=e log p`, hence leaves `log p`, whereas residuals with at least two distinct prime factors cancel in the tested range. This is exactly the missing-j=0 phenomenon and is absent for `t>=1`.

The first script run intentionally exposed a test bug: the t=0 diagnostic tried to evaluate `tau_0/0`; it was repaired to start at the actual HB lower limit `j=1`. The final run exits 0 and records `All assertions passed` in `sector_audit.txt`.

## 8. Roughness source check and the meaning of all-gap

Lichtman's primary TeX defines

`z0 = x^(1/(log log x)^3)`

and, after discarding negligible proper prime powers, explicitly retains `P^-(n)>=z0` before applying the HB identity. The displayed dyadic HB reduction then has `P^-(m_i),P^-(n_i)>=z0` for every nonunit factor.

For the parent choices `y=exp((log x)^(1/10))` and a fixed-power upper cutoff `z=x^zeta`, asymptotically

`y < z0 < z`.

The same is true, even more strongly, for `y=(log x)^C` with any fixed C. Therefore on the **rough-supported Lichtman/HB subproblem**, a nonunit original factor which is all-gap (no prime in `[y,z]`) is actually z-rough: all its prime factors exceed z.

This must be distinguished from Route032's deliberately broader gap partition, which did not rely on the roughness and therefore allowed primes `<y`. Both estimates are useful, but they have different logarithmic bookkeeping. Route038's sentence that a *rough* residual all-gap factor has all primes above the active upper cutoff is correct in this asymptotic regime; it is not correct for an arbitrary Route032 gap-sifted integer without the roughness hypothesis.

## 9. Omega=4 scale-volume audit

The dangerous shortcut is to fix four residual prime-factor scale boxes, observe four prime-density factors `1/log x`, and keep all four after summing the boxes. This is false globally.

For four residual prime factors with total product R localized but no internal product constraint, the normalized log-scales have three independent dimensions. There are `O((log x)^3)` ordinary dyadic prime-scale cells. Thus a cellwise `log^-4 x` density can degrade to only `log^-1 x` after unrestricted scale aggregation. Equivalently, for fixed `Omega(R)=4` and all prime factors `>z=x^zeta`, a direct largest-prime/Brun--Titchmarsh count gives only

`#{R~X: Omega(R)=4, P^-(R)>z} <<_zeta X/log X`.

This is the correct global order. Cross-j cancellation therefore does **not** permit treating the four residual primes as four independent global sieve savings after the n-factorizations have been collapsed into R.

There is one useful j-independent localization that can be retained. Let `W(R)` assert that R has a divisor in the original G58 `N1` dyadic window and complementary divisor in the `N2` window. `W` depends only on R, hence multiplying the complete fixed-positive-m sector by W preserves the finite-difference cancellation. It does not isolate one labeled j=2 factorization; instead it safely restricts the restructured full HB sector to totals admitting a G58-like two-block split.

For `Omega(R)=4`, summing over the finite splits `r1+r2=4`, `ri>=1`, and counting the two product blocks separately yields:

- if residual primes may be `<y` or `>z`, then
  `#{R in the two-block window} << X/log^2 x * (1+log log y)^2`;
- if all residual prime factors are `>z`, the harmonic small-prime factor disappears and the bound is simply `<< X/log^2 x`.

Reason: for a power-sized block V with exactly r prime factors avoiding `[y,z]`, at least one prime is `>z`; choosing it last and using Brun--Titchmarsh gives

`A_r(V) << V/log V * (1+log log y)^(r-1)`.

If every prime is `>z`, the reciprocal sum of the other fixed number of primes is O(1), because `sum_{z<p<=V}1/p=O_zeta(1)`. Multiplying the two residual blocks leaves two global denominator logs. `gap_scale_bookkeeping.py` records the equivalent scale-dimension accounting and exits 0.

Now restore the two positive m-blocks and the two explicit logarithmic weights (one HB logarithm and Route006's modulus/high-divisor logarithm).

### 9.1 Broad gap-sifted version (no roughness used)

Each m-block costs `log y/log x`. Hence the exact-Omega4 two-residual-block sector is bounded by

`x * (log y)^2 * (1+log log y)^2 / log^2 x`

after the two explicit logs.

Consequences:

- old `y=exp((log x)^(1/10))`: `O(x (log log x)^2 / log^(9/5) x)`, an improvement over G58's crude all-r=4 `log^(-8/5)` bound but still short of `o(x/log^2 x)`;
- `y=(log x)^C`: `O_C(x (log log x)^2 (log log log x)^2 / log^2 x)`, only an iterated-log deficit.

If only the **residual** four primes are known to exceed z, this becomes

`O(x (log y)^2 / log^2 x)`,

which at polylog y is `O_C(x (log log x)^2/log^2 x)`, still not enough.

### 9.2 Full rough-supported HB version

If the two positive m-blocks as well as the residual blocks inherit the source condition `P^->z0` and are all-gap, then they are all z-rough. Each of the two m-blocks contributes one absolute roughness density log and the two constrained residual blocks contribute two more. Before explicit weights the count is `O(x/log^4 x)`; after the two logs it is

`O(x/log^2 x)`.

This reaches the **endpoint only**. It does not provide the required little-o, and the exact first-survivor coefficient has no residual alternating sign that would supply such a saving automatically. Thus Route038 plus roughness materially removes `Omega(R)<=3` and upgrades the absolute density bookkeeping, but it still does not close the four-effective-factor sector.

If one drops the R two-block divisor-window condition after cross-j collapse, the residual contributes only one global denominator log and the corresponding absolute bound is worse. This is why localization must be reintroduced only through j-independent properties of R, not by silently retaining the original labeled n1,n2 boxes.

## 10. Route033 with a polylogarithmic lower cutoff

The G55/G56 specialized weighted-BC reconstruction survives with

`y=(log x)^C`

for **some sufficiently large fixed C**, depending on the requested logarithmic saving and the fixed decomposition/smoothing losses.

Audit of every previously dangerous sector:

1. **BC off-diagonal.** Here `nu=log_x S=O(log log x/log x)=o(1)`. At root scale `kappa=0`, G56's second-moment gaps tend to `-1/40` and `-1/16`; after outer Cauchy there remains a fixed power saving (limiting `c_BC -> 1/80`). The published BC theorem itself has no fixed-power lower bound on its dyadic variables; the primary statement is in terms of arbitrary positive dyadic sizes and coefficient norms.
2. **Exact equality `ms=a`.** G56 removes it before Cauchy and gives `Q x^o(1)`, independent of a lower power bound on S.
3. **Shared modulus prime.** The hard-hard piece still vanishes for distinct short primes and the centered remainder has a fixed x-power saving; polylog S only improves the size inequalities.
4. **Coprime zero frequency/floor errors.** Pointwise main cancellation remains exact and floor errors retain fixed power saving.
5. **Short-copy diagonal.** This is the sole term whose saving is only `S^-1/2`. If all fixed fine-cell, Mellin, dyadic and coefficient losses together cost `(log x)^P`, then at `S>=(log x)^C` the diagonal is `x(log x)^(P-C/2)`. For any fixed target `A`, choosing `C/2>P+A` makes it `o(x/log^A x)`.
6. **Fine intervals.** With G55's `Delta=log^-20 x`, the number of cells stays `O(log^21 x)`. At the lower endpoint their additive width is `Delta*S=log^(C-20)x`; choosing `C>20` makes this grow, and `C>22` gives comfortable room for the elementary short-interval upper bounds used in the collision estimate.
7. **Repeated-cell exception.** Its main term becomes `x log^2 x Delta/log y = x log^-18 x/(C log log x)`, already far below the Route006 target; the fixed-power +1/collision errors remain power-saving with the G58 cell-adapted upper z.
8. **Mellin/product-cutoff separation.** It contributes only a fixed power of log x, hence is absorbed into P above.
9. **Low conductors.** On the balanced rough semiprime modulus support G56 has `u_R=u_1` pointwise once R is below the modulus prime factors, so no short-prime Siegel--Walfisz theorem is needed at polylog S. The BC short coefficient may be an arbitrary prime-supported coefficient.

Therefore there is no structural obstruction to a polylogarithmic y in Route033. What is **not** justified is a numerical minimal C from the existing parent bookkeeping, because G55/G56 intentionally compress several harmless factors into an unspecified fixed `(log x)^P`. `polylog_route033_audit.py` records the abstract inequality and exits 0.

On the rough-supported HB sector, lowering y below z0 does not enlarge the actual set of extractable primes below z0 (there are none); it merely shows the analytic short-prime interface would still work if a broader non-rough sector required it.

## 11. Provisional hostile verdict

- Route038 positive-m finite-difference lemma: **verified algebraically**, with standard-sign/source-typo correction and R=1 handled directly.
- Ordered/nonordered/repeated positive m values: **verified**; ordered deletion sequences form a disjoint partition and give C(j,t), no missing multiplicity.
- Prime-power exception for t>=1: **refuted**; there is none. The exception is only t=0.
- Cancellation of a separately dyadically localized G58 j=2 n-box: **refuted**. Cancellation must occur before labeled n-localization; only j-independent total-R/external weights may be inserted safely.
- K=5,t=2 kills every `Omega(R)<=3`: **verified exactly**.
- First survivor `Omega(R)=4`: **verified**, coefficient `60/prod e_p!` times `mu(a1)mu(a2) log R`.
- Four residual primes give four global logarithms: **refuted** after factor-scale aggregation. With only total R fixed, only one global log remains; with a safe two-block divisor-window, two remain.
- Existing structure closes the residual all-gap box absolutely: **no**. Broad gap bookkeeping leaves iterated-log losses; full roughness reaches only `O(x/log^2 x)`, not little-o.
- Route033 can lower y to `(log x)^C`: **yes for sufficiently large fixed C**, but no audited minimal numerical C is currently available.
- Goldbach: open.

## 12. Completion

Final `RESULT.md` SHA-256:

`44f95b7c5973ecd82d7614899424e1f2617c2240baf3c120170ed40dcad7ad6d`

LWS child completion reference:

`outputs/G60/RESULT.md#sha256=44f95b7c5973ecd82d7614899424e1f2617c2240baf3c120170ed40dcad7ad6d`

`goldbach-g60-260829` was accepted by LWS as durable status `completed`, generation 1, protocol revision 4, legacy state `COMPLETED`.
