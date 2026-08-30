# G58 TRACE — hostile audit of Route036/037 and four-effective-factor boundary

Date: 2026-08-29
Durable child: `goldbach-g58-260829`
Logical session: `s_6edd39ec7a00a71b50bd9ce4`

## 0. Scope / protocol

Read `00_RESEARCH_PROTOCOL.md` and `tasks/G58.md`. Honored constraints: only wrote under `outputs/G58`; no Lean/lake; no push; no destructive workspace operation.

Required project material read: Routes006/019/020/022/025/032/033/034/036/037 and G52/G53/G55/G56 RESULTs. Primary source excerpts inspected from Lichtman and Maynard; BC/FR primary extracts from G55/G56 were rechecked.

Primary-source provenance used here:

- `literature/lichtman_2309.08522_source.tar`, SHA-256 `A9DDB5EB9B402AA9B934DFDF5CF8F347BEA64DBD2C82B6DD58299AC144A8425F`.
- `literature/maynard_2006.08250_source.tar`, SHA-256 `C7AD67993081A9901AE8C7A6C2D6641AFAB3B3E645BB1DBF2CDFCB73F0550AF0`.
- G56 BC primary extract, SHA-256 `6DF1439B3E777A73D62134B432490B55BB6210CDFECC280FD6C07D09803C039E`.
- G55 FR primary extract, SHA-256 `D5B1AC7F5D6BBDFFB304CA1A50BCC61BAE38465DF6D833FA223F3985B4F0E38D`.

Task-local source extracts: `_lichtman_src.txt`, `_maynard_uniform.txt`.

## 1. Exact balanced MainProp epsilon audit

Used Lichtman's source hypotheses, with `theta=7/32`, `N=x^nu`, `Q_i=x^{u_i}`, and Goldbach-sized `|a|=x^{1+o(1)}`:

- A: `u1 < nu-epsilon`;
- B: `2nu+u2+2u3 < 1-8epsilon`;
- C: `7/32+nu+u1+5u2+2u3 < 2-15epsilon`;
- D: `(7/16)(nu+u3-u2)+nu+u1+5u2+2u3 < 2-15epsilon`.

For balanced semiprime factors `p,r=x^{1/4+o(1)}`, exact rational substitution gives:

1. `(Q1,Q2)=(p,r)`: `nu>1/4+epsilon`; limiting upper bound C gives `nu<9/32-15epsilon`. B gives `3/8-4epsilon`, D gives `39/92-(240/23)epsilon`, both weaker for small epsilon.
2. `(Q1,Q3)`: A requires `nu>1/4+epsilon`, B requires `nu<1/4-4epsilon`; impossible.
3. `(Q2,Q3)`: A (with `Q1=1`) requires `nu>epsilon`; limiting C gives `nu<1/32-15epsilon`. B gives `1/8-4epsilon`, D gives `4/23-(240/23)epsilon`, weaker.
4. bundled `Q1=x^{1/2}`: A `nu>1/2+epsilon`, B `nu<1/2-4epsilon`; impossible.
5. bundled `Q2=x^{1/2}`: C already has negative upper endpoint; impossible.
6. bundled `Q3=x^{1/2}`: B gives `nu<-4epsilon` while A gives `nu>epsilon`; impossible.

Thus Route036's *zero-slack open union* is correct, but the literal source windows are

`epsilon < nu < 1/32-15epsilon`

or

`1/4+epsilon < nu < 9/32-15epsilon`.

Both are nonempty for sufficiently small fixed `epsilon<1/512`. For each fixed `nu` in the zero-slack open intervals one may choose epsilon afterward with reserve. Reproducible exact arithmetic: `balanced_nu_epsilon_audit.txt` / `.py`.

## 2. Perfectly balanced j=3 and j=4 regrouping

For the six equal `j=3` factors (`1/6` each), every nontrivial subproduct after complement orientation has exponent `1/6` or `1/3` below `1/2`; neither meets a strict balanced MainProp window.

For the eight equal `j=4` factors (`1/8` each), the oriented exponents are `1/8,1/4,3/8`. The only closure contact is `nu=1/4`, but source A in the high window needs `nu>1/4+epsilon`; hence the endpoint is not usable. An `o(1)` near-balanced perturbation cannot supply a fixed epsilon margin.

This check grants every subproduct as coefficient-legal; therefore any coefficient restriction can only remove candidates, not create an escape.

## 3. Route037 extraction from a Möbius HB variable

Hostile checks:

- If the chosen original HB variable carries `mu(v)`, only squarefree `v` contribute. For selected prime `s|v`, write `v=st`; then automatically `(s,t)=1` and `mu(v)=mu(s)mu(t)=-mu(t)`. Thus the short factor is still a prime-supported coefficient and the remainder remains bounded.
- The fine-cell construction needs uniqueness of the chosen medium prime. Two distinct primes from the same fine cell are discarded by the same G55 collision estimate. A repeated *identical* prime is already absent on `mu(v) != 0` support.
- If the selected variable is the HB logarithmic variable, `log(bsc)=log s+log(bc)` gives two separable terms. If another variable is selected, the HB log is entirely part of the long coefficient.
- Collapsing all long factors gives a coefficient bounded by a fixed divisor function (times at most one log), because the number of original factors is fixed. This is exactly the flexibility used in the G55/G56 BC reduction; BC itself allows arbitrary coefficient sequences through their L2 norms.
- The short coefficient is a prime indicator/sign on one fine cell. Any inherited roughness merely deletes low cells; it does not spoil the BC cell. G56's repaired centered-kernel proof needs no favorable structure in the collapsed long coefficient beyond divisor bounds.
- The Route006 `log d` belongs to the semiprime modulus coefficient and is another explicit logarithmic loss; G56 already audited arbitrary semiprime modulus weights (including harmless polylog factors) after specialization.

Conclusion: the extension from `1`/`log` HB variables to original Möbius variables is valid at the *single medium-prime cell* interface.

## 4. All-gap fixed-cell audit; first correction to Route037

Route037 fixes `y=exp((log x)^(1/10))`, `z=x^(1/100)` and states the product bound for every positive-length factor. The literal universal `z` is too broad.

For a fixed dyadic factor `V=x^{v+o(1)}`, G55's one-dimensional sieve implementation uses a level comparable to `V^(1/2)`, while the same-cell collision error contributes `z^2` before multiplying by the other coordinates. With `z=x^.01`, a factor with e.g. `v=.005` is still a fixed positive power but the copied proof has neither the required sieve-level separation nor a power-saving `x z^2/V` collision term.

Repair: for every fixed-power cell choose

`z_i=x^{zeta_i}`, `0<zeta_i<min(1/100,v_i/4)`.

Then `log y/log z_i` is still a constant times `(log x)^(-9/10)`, the sieve parameter has fixed positive reserve, and the collision/remainder terms are power-saving. Hence for fixed `r`, `v_i>0`, `sum v_i=1`,

`#E_all << x (log x)^(-9r/10)+x^(1-c+o(1))`.

This multiplication does **not** assume probabilistic independence: after absolute values, dropping the joint product/coprimality conditions enlarges the set to a Cartesian product, so the one-coordinate upper bounds multiply deterministically. In the congruence hard term, a nonzero fixed product has only O(1) balanced semiprime divisors; the exact diagonal is power-negligible. The centered mean is handled by the usual `sum 1/phi(q)` bound and the already-counted modulus log.

Restoring the HB log and Route006 `log d` gives

`x (log x)^(2-9r/10)+x^(1-c+o(1))`.

At Route037's per-dyadic target `o(x/log^2 x)`, this succeeds exactly when `9r/10-2>2`, i.e. integer `r>=5`. At `r=5` the spare margin is only `log^(-1/2)`; at `r=4` the bound is `x/log^(8/5)`.

Reproducible note: `medium_gap_audit.txt`.

## 5. Second scope correction: fixed cell vs entire HB layer

The preceding is a *fixed dyadic cell* estimate. A naive triangle inequality over as many as `O((log x)^(r-1))` scale cells is not absorbed by the `r=5` half-log margin. Therefore Route037 should not be promoted to a global all-HB-cells theorem from (2.2) alone.

This does not affect the advertised removal of the *perfectly balanced j=3 and j=4 witness cells*: those are specific fixed-power cells (`1/6` and `1/8`), for which the universal `z=.01` is already safe and the local estimates are much stronger (`log^(-17/5)` and `log^(-26/5)` after the two logs).

A global layer estimate would need aggregation before dyadic triangle inequalities, stronger log savings, or a separate argument for scale summation.

## 6. Exact j=2 four-factor polytope

Write the positive-length exponents

`a=log_x m1`, `b=log_x m2`, `c=log_x n1`, `d=log_x n2`,

with `0<a,b<=1/5`, `c,d>0`, `a+b+c+d=1`. The `n_i` are the two explicit unweighted/rough HB variables (one has the HB log); the `m_i` carry Möbius signs.

### 6.1 Sourced mechanisms

**Direct Type-I / Fundamental.** Summing an individual unweighted rough `n_i` first needs length at least `q x^epsilon`, so at root scale it needs `c>1/2+epsilon` or `d>1/2+epsilon`. A grouped product is weighted by convolution and is not the one-variable Fundamental lemma.

**Lichtman DoubleDivisor.** With the two actual `n1,n2` distinguished, residual `M=m1m2=x^{a+b}`, root-scale `Q=x^(1/2)` requires

`1/2 <= (1-a-b)(2/3-3epsilon)`.

Equivalently

`a+b <= (1-18epsilon)/(4-18epsilon) = 1/4-(27/8)epsilon+O(epsilon^2)`.

The proposition does not allow replacing a distinguished unweighted `n_i` by a grouped Möbius/divisor-convolution variable.

**Balanced Lichtman MainProp.** Even granting every original-variable subproduct as a legal `N` sequence, its oriented exponent must lie in one of the strict windows from section 1. This is a pure geometry test.

**Route033.** If any one of the four original variables has a medium prime factor, the repaired G55/G56 extraction applies. Hence only the all-gap four-factor sector survives this mechanism.

**Maynard adjacent propositions.** Primary source check:
- Maynard `prpstn:MainProp` requires a two-factor split with the smaller role `R <= x^(1/10-o(1))`; separated balanced factors fail, while bundling the whole modulus leaves a unit role that violates the lower/upper source scales.
- `prpstn:SecondProp` also needs a genuine small third modulus slot. Exhausting the two-prime separated/bundled assignments gives either `Q3` too large, `Q2` too large relative to `Q3`, or a strict-epsilon failure when the other slots are units.
- `prpstn:Zhang`: separated `Q1=Q2=x^(1/4)` violates `Q1^7 Q2^12 < x^(4-o(1))` since the exponent is `19/4`; bundling into `Q2` is worse, while bundling into `Q1=x^(1/2)` makes its required `N` interval empty.
- `prpstn:Triple` needs three smooth/unweighted variables and an arbitrary residual `M`; separated balanced factors force `M<x^(1/8-o(1))`, while a bundled unit modulus role forces an even impossible `M<1/log^C` type bound. The j=2 cell has only two unweighted `n_i`; moreover the open box below has even one Möbius factor longer than `x^.17`, so no possible arbitrary residual is below `x^.125`.
- triply well-factorable modulus theorems are not arbitrary balanced-semiprime coefficient theorems; a literal semiprime cannot satisfy arbitrary three-way positive-power factorization.

No sourced standard theorem checked here supplies a missing slot.

### 6.2 Explicit surviving relative-open box

Take the relative-open region inside `a+b+c+d=1`

`0.17<a,b<0.19`, `0.31<c,d<0.33`.

It is nonempty (center `(0.18,0.18,0.32,0.32)`) and respects `a,b<1/5`.

All nontrivial original-variable subproducts, after orienting by complement to exponent <=1/2, lie only in

- `(0.17,0.19)` (an `m` single / complementary triple),
- `(0.31,0.33)` (an `n` single / complementary triple),
- `(0.34,0.38)` (`m1m2` or complement `n1n2`),
- `(0.48,0.50]` (mixed pair, after complement orientation).

These are disjoint from both balanced MainProp closure windows `(0,1/32)` and `(1/4,9/32)` by fixed margins, so source epsilon only strengthens failure.

Also:

- Type-I fails since both `n` exponents are below `.33`.
- DoubleDivisor fails since `a+b>.34`, while even zero-slack needs `a+b<=.25`.
- Maynard MainProp/SecondProp/Zhang fail on the balanced modulus geometry; Triple fails structurally and by its `M<x^.125` requirement.
- If a medium prime occurs, Route033 handles the cell.
- If all four variables avoid the medium band, the independent gap sieve gives after both logs only `O(x/log^(8/5)x)` with Route037's parameters, not `o(x/log^2 x)`.

Thus **full r=4 coverage is not proved by the sourced mechanisms**. Reproducible interval/DoubleDivisor check: `j2_open_box_audit.txt` / `.py`.

## 7. Reflected-prime upper sieve warning

The r-factor HB expansion is an exact expansion of the reflected `Lambda`. One cannot then append an independent `1/log x` factor by saying “the reflected number must also be prime” while retaining the HB logarithm/cell estimates: that uses the prime support twice.

Two legitimate but distinct architectures are possible:

1. retain `Lambda`/prime support and apply a before-HB upper-sieve or switching argument, paying/using its constants and signs from scratch; or
2. expand `Lambda` by HB and estimate the resulting signed convolution cells, where the single HB logarithm is already the explicit log weight and composite-cell cancellation lives across the identity.

Mixing (1)'s prime-density saving into (2)'s separately bounded HB cells is invalid. This G58 audit therefore does **not** count a reflected-prime sieve as a fifth independent gap factor. A before-HB upper-sieve deletion is a separate theorem/route and requires its own audit.

## 8. Sharp remaining target for r=4

With Route037's fixed `y=exp((log x)^.1)`, the all-gap r=4 fixed cell is short by exactly a factor `log^(2/5)x` relative to `x/log^2x`. Thus one concrete sufficient new input is any uniform extra cancellation/saving `o(log^(-2/5)x)` on that all-gap j=2 cell, after the two explicit logarithmic weights.

The `2/5` is parameter-dependent, not conceptually sacred. Taking `y=exp((log x)^eta)` makes the gap bound `x log^{-2+4eta}` after the two logs. Pure independent one-dimensional sieving approaches the `x/log^2` endpoint as `eta->0+` but cannot produce the required little-o by itself without an additional structural saving. With polylogarithmic lower cutoff (if the short-prime cell proof is rebalanced accordingly), the deficit can be reduced to polylog-log factors, but an extra gain is still needed.

Natural non-cross-j targets include:

- a weighted DoubleDivisor/triple-divisor theorem allowing a Möbius/divisor-convolution distinguished variable;
- a four-factor dispersion estimate exploiting the two Möbius signs in the all-gap sector;
- a direct signed estimate that couples several HB cells before triangle inequality;
- a separate, correctly one-time before-HB sieve/switching estimate.

Cross-j cancellation is therefore **not logically the only route**. It is a visible structural route because the complete HB identity cancels composite reflected inputs, but Route023's audited exact cancellation only covered a special pure-`m_i=1` sector and does not itself close this positive-length j=2 box.

## 9. Bottom line

- Route036 zero-slack balanced-semiprime window: verified; strict epsilon version corrected explicitly.
- j=3/j=4 perfectly balanced direct-MainProp witnesses: verified as genuine direct-interface misses; Route037 medium-gap/BC removes those fixed cells.
- Route037 Möbius-variable medium-prime extraction: verified.
- Route037 fixed-cell r>=5 logarithmic threshold: verified.
- Route037 literal universal fixed `z=x^.01` for every positive-power factor: too broad; repaired by factor-dependent `z_i`.
- Route037 as a global all-dyadic-cells r>=5 theorem: not established by the displayed half-log margin alone.
- full r=4 coverage: refuted as a consequence of the sourced mechanisms; explicit open exponent box survives.
- extra reflected-prime upper-sieve `1/log` after HB: rejected as double counting.
- Goldbach conjecture: open.

## 10. Final artifact hash

RESULT.md SHA-256: `971DC3EE605319C137C47DFF3C16277D24A98DE8B938C0692AD36FB89631EB5A`

