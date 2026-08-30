# G62 TRACE — hostile audit of the high-order HB four-effective-factor endpoint

Date: 2026-08-29

Durable child: `goldbach-g62-260829`

Logical session: `s_43357043dd52cba4b2f9bab0`

Goal-mode run: `r_c4fc483e078d21486af4edb2`

Scope: only `outputs/G62` was written. No Lean/lake. No push.

## 0. Audit target

Decide whether the stable high-order Heath--Brown four-effective-factor layer is already covered by a published theorem at

\[
q=pr=x^{1/2+o(1)},\qquad p,r=x^{1/4+o(1)},
\]

for the Goldbach residue and with enough error to control the parity-sensitive block. Central stress test: four long localized factors near `x^(1/4)` plus at most a tiny/divisor-bounded HB residual coefficient.

Hostile rule: no theorem transfer unless coefficient class, localization, modulus support, residue dependence, and error scale all match the source statement.

## 1. Inputs inspected

### Protocol / task
- `00_RESEARCH_PROTOCOL.md`
- `tasks/G62.md`

### Mandatory parent routes
- Routes021, 025, 030, 033, 035, 037, 039, 040.
- Also Routes010 and 014 for G62 question 6 (one-sided/global-margin fallback).

### Prior audits
- G51, G53, G55, G56, G58, G59.
- G61 was initially available only as TRACE/probes; its completed RESULT appeared during G62 and was reread before synthesis.

### Primary sources checked directly
- Maynard archive `literature/maynard_2006.08250_source.tar`, `Uniform.tex`: `lmm:DoubleDivisor`, `prpstn:Triple`, `prpstn:MainProp`, `prpstn:SecondProp`, `prpstn:Zhang`, and the explicit discussion of four `x^(1/4+O(delta))` convolutions.
- Lichtman archive `literature/lichtman_2309.08522_source.tar`, `primesAPGold2.tex`: DoubleDivisor/MainProp/factorability interfaces.
- ABL local TeX `literature/assing_blomer_li_2005.13915.tex`, cross-checked against the detailed G51/G55/G56 coefficient reconstruction.
- Fouvry--Radziwiłł local source archive, `FouvryRadzi7.tex`: complete `tau_k` corollary and general unbalanced convolution ranges.
- Nguyen local source `literature/nguyen_2308.06839_source`, decompressed in memory: main modulus set, fixed-residue dependence, and exponent-of-distribution definition/table.

### Current-literature check
Fresh web search through 2026-08-29 for `d_4/tau_4` AP results past root. Directly relevant new published item found:
- Tomos Parry, *The distribution of d_4(n) in arithmetic progressions*, IJNT, published 2026-05-08, DOI `10.1142/S1793042126500892`: exponent `4/7` only after averaging over `a mod q`, with prime moduli.

No directly relevant published 2025--26 theorem found combining localized fourfold weights, balanced semiprime root moduli, a specified/uniform large residue, and Goldbach-strength error. This is a negative literature check, not a novelty claim.

## 2. Algebraic endpoint reconstruction

Route040 exact compression:

\[
A_{K,s}=\sum_{j=s}^K(-1)^{j-1}\binom Kj\binom{j-1}{s-1}=(-1)^{s-1}.
\]

Therefore

\[
A_{K,4}=-1
\]

for every fixed `K>=4`. Four-effective-factor parity is order-stable.

Quantifier correction: fixed `K` gives `m_1...m_4<=16x^(4/K)`, a small fixed power rather than literal `x^o(1)`. The usual intended quantifier is: prescribe `eta`, then choose fixed `K>4/eta`. The pure `m=1` F4 term makes this distinction irrelevant to survival.

## 3. Maynard checks

### DoubleDivisor
Two displayed unweighted divisor variables, individual modulus, full primitive-residue uniformity, arbitrary log saving, `q<=X^(2/3-eps)`.

Four-quarter insertion with two factors absorbed:

\[
M\asymp x^{1/2},\quad X\asymp x^{1/2},\quad q\le x^{1/3-o(1)}
\]

versus required `x^(1/2+o(1))`: exponent gap `1/6`.

Pairing factors into two half-products changes the displayed coefficient to localized `tau_2`-type weights on both sides; this is not the unweighted DoubleDivisor statement.

### Triple
For balanced modulus factors `Q~R~x^(1/4)`, residual constraint is dominated by

\[
M<x^{1/8-o(1)}.
\]

A fourth quarter long variable forces `M>=x^(1/4-o(1))`, so gap at least `1/8`.

### MainProp / SecondProp / Zhang
- MainProp small modulus factor around `<=x^(1/10-o(1))`; balanced factor `x^1/4`; gap `3/20`.
- SecondProp uses a genuine extra small third modulus factor, absent for a literal balanced semiprime.
- Zhang has `Q_1^7Q_2^12<x^(4-10eps)`; balanced `Q_1=Q_2=x^1/4` gives `x^(19/4)`, exponent excess `3/4`.
- Maynard explicitly states the four `x^(1/4+O(delta))` convolution obstruction for the fully uniform problem.

Conclusion: no Maynard black box covers G62.

## 4. Lichtman / ABL checks

Lichtman DoubleDivisor retains the same 2-explicit-variable geometry; two absorbed quarter factors force the modulus ceiling down to about `x^1/3`. Pair-products again create weighted displayed variables outside the proposition.

Lichtman's well-factorable interfaces are not a theorem that the indicator of a balanced semiprime modulus automatically satisfies.

ABL: G51/G55/G56 reconstruction remains decisive. Flexible coefficients live on non-modulus variables; arbitrary prime/semiprime arithmetic weights cannot simply be inserted onto the moving modulus factors. High-order HB changes the sequence side, not this modulus-coefficient scope.

## 5. Divisor-function AP results

### Fouvry--Radziwiłł complete tau_k
Primary corollary:

\[
Q\le x^{17/33-\epsilon},\qquad
\sum_{q\sim Q}|\Delta(\tau_k;x,q,a)|
\ll_\epsilon x/(\log x)^{1-\epsilon}.
\]

Important: `17/33=1/2+1/66`, so this genuinely crosses root. It is the closest dangerous citation.

Fatal gaps:
1. complete `tau_4`, not one multidyadic four-factor cell with HB log / residual coefficient;
2. centered discrepancy prevents monotone deletion of the other factor-size cells;
3. only `x/log^(1-eps)` error, larger than `x/log^2` by `log^(1+eps)`;
4. common residue in a stated range, not full `sup_a`; this fourth point may be irrelevant if Goldbach normalization fits, but 1--3 already kill the transfer.

Their arbitrary-log bilinear/unbalanced theorem requires a genuinely short/Siegel--Walfisz side. One quoted range is

\[
N\le Q^{-11/12}X^{17/36-\epsilon};
\]

at `Q=X^1/2` this is only `N<=X^(1/72-eps)`, not a half-length pair-product. Exact `X^1/2:X^1/2` remains outside the beyond-root unbalanced mechanism.

### Linnik / Nguyen
Nguyen defines exponent `theta` with a loss `X^(theta-epsilon)`, so classical `theta_4=1/2` does not include root-plus-polylog.

Nguyen's beyond-root theorem requires a special squarefree modulus set satisfying

\[
(d,\prod_{p\le X^{1/1168}}p)>X^{71/584}.
\]

Balanced rough semiprime `d=pr`, `p,r~X^1/4`, has gcd `1` and fails maximally. Its implied constant also depends on fixed `a`.

### Parry 2026
Published `d_4` exponent `4/7`, but gain requires averaging over residue `a mod q` and prime modulus. A distinguished Goldbach residue modulo balanced semiprime cannot be extracted from that statement. Complete `d_4` also leaves the localization issue.

## 6. 2+2 character-large-sieve test

Pair to `A(u)` and `B(v)` on `u,v~x^1/2`. After character orthogonality, generic Cauchy + multiplicative large sieve encounters

\[
\frac{Q^2+U}{Q}\|A\|_2^2
\]

and the analogous term for `B`. With `Q~U~V~x^1/2`, `Q^2~x` dominates. Natural divisor-weight second moments yield order `x` times log powers, not `o(x/log^2)`. Balanced-semiprime restriction alone does not improve the generic inequality enough.

Conclusion: no routine two-`tau_2` regrouping closure.

## 7. Sieve fallback checks

Route035 deletes only the canonical physical four-prime sector by a 2D upper sieve. Generic HB F4 factors may be composite / convolution-weighted, so no domination transfer.

Route037/G58 generic four-gap bound is `x log^(-8/5)`, leaving `log^(2/5)` deficit against the direct `x/log^2` target.

Route010 counterexample witness:

\[
\mathcal E_{\triangle,H}\le -(2e^\gamma\log2-o(1))N/(\log N)^2,
\]

with `2e^gamma log2=2.4690906498...`.

Route014 budgeted one-hole witness:

\[
-(e^\gamma-o(1))\frac{N}{J_q}
\left(\frac{\log y}{q^2}+\frac1y\right),
\qquad y=\min(q^2,\log N).
\]

Because F4 coefficient is `-1`, a one-sided bound on the positive F4 discrepancy could be enough **if and only if** an exact sign/normalization bridge identifies F4 with the remaining parent hole and all other blocks are already within budget. The Route010/014 constants cannot be pasted onto F4 without this bridge.

## 8. Weakest sufficient input formulated

Safe direct target: for the actual localized fourfold HB weight `F_{4,alpha}`, actual balanced prime-pair modulus support and actual parent modulus weight,

\[
\sum_{p\sim x^{1/4}}\sum_{r\sim x^{1/4}}
|\omega_{p,r}|\,|\Delta(F_{4,\alpha};x,pr,a_N)|
=o(x/\log^2x).
\]

This is much weaker than a general uniform-residue complete-`tau_4` theorem. An equivalent natural formulation is a balanced `2+2` dispersion theorem for two half-length localized `tau_2`-type coefficient sequences, allowing the tiny HB residual and semiprime modulus support.

Potentially weaker after a bridge: control only the positive part of `Delta(F4)` below the exactly transported parent negative-margin budget.

## 9. G61 scope update incorporated

Completed G61 refutes Route039's stronger wording that the first stable survivor is uniquely four quarter-scale long factors. It verifies only the **factor count** four as first stable low-effective-factor layer and exhibits non-quarter survivor boxes, e.g. around `(0.18,0.18,0.32,0.32)`.

Therefore G62's central quarter endpoint is genuinely uncovered, but solving only that symmetric box would not close the full F4 layer. A future input must cover the broader four-factor region or combine with a new switching/partition reduction.

## 10. Final disposition

**NO published black-box coverage found.** The closest complete `tau_4` theorem has sufficient modulus exponent but fails localization and logarithmic strength. The strongest new 2026 `d_4` theorem gains beyond root only by residue averaging and prime moduli. Maynard/Lichtman have the right uniform-residue strength but fail the fourfold balanced geometry by explicit fixed exponent gaps.

The endpoint is a real theorem-interface mismatch. Goldbach remains open.
