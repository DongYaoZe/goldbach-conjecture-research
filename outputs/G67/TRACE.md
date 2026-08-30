# G67 TRACE — independent long-Lambda survivor audit

Date: 2026-08-29
Durable child: `goldbach-g67-260829`
Durable logical session: `s_37ddb21a41ebc7e12e02d192`
Session run: `r_4bdcc6429d15a46c73a1c796`

## 0. Scope / protocol

User constraint: write only under `outputs/G67`.  No Lean/lake.  No push.

Read `00_RESEARCH_PROTOCOL.md` and `tasks/G67.md`.  G67 asks for a fresh hostile replication of the long-Lambda survivor attack, complete nested Vaughan/HB case analysis, exact published theorem-interface tests including residue/normalization, bare-AP versus Route006 separation, and a weakest new input if a survivor remains.

## 1. Durable session setup

Started a new Local Shell durable logical session in Goal mode and bound it with

`$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g67-260829 --session-id s_37ddb21a41ebc7e12e02d192`

Binding succeeded.

## 2. Parent material read

Read both RESULT and TRACE where present for:

- G58
- G59
- G61
- G63

Read mandatory synthesis routes:

- Route033 — weighted large-residue / short-prime Type II
- Route037 — medium-gap extension
- Route039 — high-order HB binary/triple reduction
- Route045 — stable-tail prime triple
- Route046 — long-Lambda survivor
- Route048 — Motohashi main-vs-error correction
- Route049 — stable-tail tau3 / Goldbach circularity

Also read both Route006 formulations to distinguish the bare AP kernel from the actual reflected triangular functional:

- `PARENT_ROUTE_006_BV_signed_scalar_criterion.md`
- `PARENT_ROUTE_006_exact_triangular_signed_criterion.md`

I treated parent conclusions as hypotheses to attack, not as proofs to copy.

## 3. Primary sources checked

### Maynard

Local archive: `literature/maynard_2006.08250_source.tar`
SHA-256: `C7AD67993081A9901AE8C7A6C2D6641AFAB3B3E645BB1DBF2CDFCB73F0550AF0`
Member read: `Uniform.tex`.

Checked literally:

- `lmm:HeathBrown` and the surrounding reduction;
- `lmm:DoubleDivisor`;
- `prpstn:MainProp`;
- `prpstn:Triple`;
- `SecondProp`, `Zhang`, and `ExtendedTypeII` constraints;
- the explicit discussion that four `x^{1/4+O(delta)}` factors are an obstruction without extra residue structure.

The source display of the HB identity has the known sign/index typo.  G61 independently coefficient-checked the standard corrected form with `(-1)^{j-1}`.  G67 only uses that the all-unit boundary coefficient is nonzero; with the corrected form it is exactly 1.

### Lichtman

Local archive: `literature/lichtman_2309.08522_source.tar`
SHA-256: `A9DDB5EB9B402AA9B934DFDF5CF8F347BEA64DBD2C82B6DD58299AC144A8425F`
Member read: `primesAPGold2.tex`.

Checked literally:

- `proposition:MainProp` including all four scale inequalities, 1-boundedness, SW, rough support, and residue uniformity;
- `proposition:DoubleDivisor`;
- `lemma:Fundamental`;
- HB reduction context.

At balanced semiprime factors the source inequalities reproduce the G58 low/high useful N windows
`(epsilon,1/32-15epsilon)` and `(1/4+epsilon,9/32-15epsilon)`.

### Assing--Blomer--Li

Local TeX: `literature/assing_blomer_li_2005.13915.tex`
SHA-256: `5805686CB7BF581FF50DC8BA02893F41D91DE3876DF944AA01827421C3B53A7F`

Checked literally:

- Theorem `PrimeAp`: `Q<=x^{1/2+delta}`, `a1<=x^{1+delta}`, `a2<=x^delta`, polylog auxiliary `c,d`, fixed residue `a1 inverse(a2)` through the modulus average.
- Theorem `thm-dr`: structured quintilinear Kloosterman-fraction form, coprimalities, smoothness, arbitrary `b_{n,r,s}`, and explicit spectral/finite-place losses.

### Bettin--Chandee

Local compressed source: `literature/bettin_chandee_1502.00769_source`
SHA-256: `2755E3FDBF4F5E12E5EC1763FB3FCFFF2BFC5D5874657E8A105FCE8BC49CBB22`

Decompressed and checked the main trilinear theorem for
`sum alpha_m beta_n nu_a e(theta a inverse(m)/n)` and its `l2` normalization.  This is a post-dispersion Kloosterman-fraction interface, not a centered AP theorem.

### Pascadi

No task-local primary source file was present.  Read arXiv HTML v2 of
Alexandru Pascadi, *Non-abelian amplification and bilinear forms with Kloosterman sums*, arXiv:2511.08445v2 (21 Jun 2026).

Checked Theorem 7.1 and Corollary 7.9.  Theorem 7.1 is a fixed-composite-modulus bilinear Kloosterman theorem with factorization `c=dd'e`; Corollary 7.9 includes a short average over `c~C`, `q|c`, and retains an explicit `C^{2+o(1)}/q` outer normalization.  These facts are exactly why a raw fixed-c saving cannot simply be substituted into an earlier AP dispersion calculation.

### Blomer--Pascadi

Local source archive: `literature/blomer_pascadi_2607.24311_source`
SHA-256: `8F4F462836983626796B5C1DAE20C4AFF30C881CADAD4B6795AB54D1F358DE91`

Read `main.tex`, including the fixed-modulus bilinear Kloosterman results and exceptional-spectrum large-sieve application.  In the balanced square-root length regime the new fixed-c theorem saves a power, but the large-sieve proof still carries its outer Kuznetsov/modulus normalization.  It is not a direct four-factor AP discrepancy theorem.

## 4. Independent reconstruction of the G67 object

From the exact stable-tail compression,

`sum_{s>=4} (-1)^(s-1) F_s = -Lambda * H^3`, `H=1_{n>1}`.

The bare cell under attack has scales

`Lambda: x^a`, `H1: x^b1`, `H2: x^b2`, `H3: x^b3`

inside

`0.175<a,b1<0.185`, `0.315<b2,b3<0.325`, sum 1.

This is relative-open in the hyperplane `a+b1+b2+b3=1`.

## 5. Second HB decomposition: decisive boundary computation

For a local HB identity of order K applied at scale `M=x^a`, the j-th term has j small Möbius factors and j unit factors, one carrying the logarithm.  Select the boundary factorization

- every small Möbius factor = 1;
- every non-log unit factor = 1;
- the log factor = m.

Its coefficient is `(-1)^(j-1) C(K,j) log m`.  Therefore

`sum_{j=1}^K (-1)^(j-1) C(K,j) = 1`.

This was independently sanity-checked in `outputs/G67/nested_geometry_audit.py` for K=1,2,5,9,26,40.

Consequently the nested decomposition contains `L(m)=log m` at full scale `x^a`.  After restoring the three outer H factors, this is `L*H^3`, i.e. the old `F4` geometry.

Prime-support check: for fixed K>=2 and prime p~M, p exceeds the HB cutoff `2M^(1/K)` for large M, so no small Möbius variable can equal p.  If p is placed in a nondistinguished unit factor, the distinguished log factor is 1 and contributes zero.  Thus the only nonzero prime path is exactly the all-unit/log boundary, which contributes log p.  The hoped-for 'prime structure creates a useful extra factor' mechanism is therefore backwards.

The complementary nested sectors sum to `Lambda-L`.  Exact cancellation of the boundary against them reconstructs Lambda.  This is the precise circularity.

## 6. Exhaustive nested case organization

For every j and every dyadic nested cell write small-factor exponents rho_i and unit-factor exponents sigma_i, with

`0<=rho_i<=a/K+o(1)` and `sum(rho_i+sigma_i)=a`.

Every cell is either:

A. the exact all-unit/log boundary above;
B. non-boundary with at least one nonunit nested factor and some legal published window / medium-prime extraction;
C. non-boundary but missing all legal windows (including all-gap sectors).

B can contain genuinely treatable cells.  This does not matter for closure because A exists for every j and its cross-j coefficient is nonzero.  C provides additional potential survivors, so ignoring it is favorable to the proof attempt.

Vaughan identities have the same prime-boundary phenomenon: on a prime above the short cutoffs the divisor variables collapse to 1 and a logarithmic boundary remains.

## 7. Epsilon geometry audit

Used epsilon = 1e-4 as a concrete source-compatible fixed slack.

Lichtman balanced MainProp windows:

- low `(0.0001,0.02975)`;
- high `(0.2501,0.27975)`.

All proper subset exponent intervals of the backbone box were enumerated:

singletons: `(0.175,0.185)`, `(0.315,0.325)`;
pairs: `(0.350,0.370)`, `(0.490,0.510)`, `(0.630,0.650)`;
triples: `(0.665,0.695)`, `(0.805,0.835)`.

None intersects either useful MainProp window.

Maynard Triple at separated balanced root has residual `<x^(1/8)/log^C`.  Every choice of three displayed independent unit macros leaves either the whole Lambda/HB macro or at least the outer b1 macro, hence residual exponent >0.175.

DoubleDivisor: even the most favorable two displayed variables leave residual exponent >0.350 versus the root ceiling 0.25-o(1).

Fundamental/Type I: every individual macro is <0.325 versus the root long-variable scale >0.5+epsilon.

Reproducibility output: `nested_geometry_audit.txt`.
SHA-256 script: `AC184D59FABD75C60273E56C87B76EA698E870D98FAAD12D094B4E56BAFC0E36`
SHA-256 output: `296DEE317561AC182CAC571C7EEEA3EECD1E2B2214EC4C0965E54102297762A7`

## 8. Remaining published mechanisms

- Maynard MainProp: balanced modulus prime is x^.25, above theorem R ceiling x^.1; R=1 violates lower scale.
- SecondProp: needs genuine small third modulus factor; sequence HB does not create one.
- Zhang: balanced separated assignment gives exponent 19/4 on `Q1^7 Q2^12`, exceeding 4-10epsilon.
- ExtendedTypeII: requires Q2 below x^(1/16-...) and a genuine strict Q3 window near x^.1; all balanced two-prime assignments fail.
- Route033/BC: useful when a medium prime is exposed; does nothing to the exact all-unit boundary.  All-gap r=4 logarithmic saving remains insufficient.

## 9. ABL residue test

Direct ABL `PrimeAp` cannot be applied to the local Lambda variable after fixing outer factors:

1. its natural prime scale is X=x^a, while the AP modulus has global size x^.5, far beyond a square-root-level theorem in X;
2. the natural residue is fixed numerator times inverse(product of the three outer variables), whose denominator is power-sized; ABL permits only a2<=X^delta;
3. replacing the denominator by a reduced residue representative makes the numerator modulus-dependent, contrary to the fixed a1,a2 modulus average.

ABL `thm-dr` is not a direct AP theorem; one must derive its Kloosterman form with all normalizations intact.

## 10. Modern Kloosterman theorem test

Bettin--Chandee, Pascadi, and Blomer--Pascadi accept arbitrary coefficient sequences only **after** the problem has reached their specific Kloosterman bilinear/trilinear form.  A second HB decomposition alone does not produce that form.  Existing Maynard/Lichtman/ABL dispersion transports retain their outer modulus normalization and their modulus-factor constraints, which are precisely what fail in the G67 balanced-root geometry.

Therefore the modern fixed-c power savings are promising raw ingredients for a *new* dispersion proof, but are not a published direct closure of G67.

## 11. Route006 distinction

Read exact triangular Route006 formula:

`S2(alpha)=sum_{k<K} mu(k) sum_{n<N-alpha k, n=N mod k} Lambda(n) mu(N-n) log(k/(N-n))`.

Thus after the stable-tail substitution `n=m h1 h2 h3`, the reflected `mu(N-n)` and logarithm depend on the total product and the endpoint depends on k.  They cannot be assigned to an independent Maynard residual/displayed slot.

The stable-tail pointwise algebra may be multiplied by this external total-product weight **if cross-s compression occurs first**.  But theorem estimates for independently localized factor cells do not automatically inherit that compression.

Hence:

- bare AP already has the second-HB no-go;
- actual Route006 is strictly harder and needs an additional reflected-coupling transport.

## 12. Proof direction tried and why it stops

Positive attempts checked:

1. raise HB order K to create many tiny factors;
2. use prime support to force a favorable factor;
3. feed tiny/medium factors to Lichtman or Route033;
4. use Maynard Triple on three H factors and absorb HB residue;
5. use ABL PrimeAp on the Lambda variable;
6. use BC/Pascadi/BP after a presumed dispersion step;
7. use cross-j cancellation of the difficult boundary.

Outcomes:

1. some non-boundary cells improve, but unit boundary persists for all K;
2. prime support forces cutoff factors to 1;
3. only selected cells are deleted;
4. residual exponent .175-.185 is above 1/8;
5. local modulus/residue interface fails;
6. no legal published transport preserving outer normalization was found;
7. exact cancellation reconstructs Lambda and returns to the original stable-tail problem.

## 13. Weakest new theorem isolated

Bare AP: a special long-Lambda/log-residual extension of Maynard Triple at balanced root, uniformly in primitive residues and modulus coefficients, covering residual exponent through 0.185 for the explicit box.  This is substantially narrower than a general tau4 theorem.

Actual Route006: the same estimate must additionally accept, or be transported through, the coupled reflected weight `mu(N-total_product) log(k/(N-total_product))`, moving endpoint, and signed outer k-sum.

## 14. Files written

Only under `outputs/G67`:

- `TRACE.md`
- `RESULT.md`
- `nested_geometry_audit.py`
- `nested_geometry_audit.txt`

No Lean/lake.  No push.

## 15. Completion hash

`RESULT.md` SHA-256: `FA271A10CFA92123681E700B8A7B57E43664B5FF92D2C6BAECB8E3AB3A1E6E3E`

Completion reference intended for LWS: `sha256:FA271A10CFA92123681E700B8A7B57E43664B5FF92D2C6BAECB8E3AB3A1E6E3E`.
