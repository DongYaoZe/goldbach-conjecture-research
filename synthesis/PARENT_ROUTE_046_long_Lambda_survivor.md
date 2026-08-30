# Parent Route 046 — long-Lambda survivor in the stable pure tail

Date: 2026-08-29

Status: **[sourced partial coverage + explicit relative-open theorem-interface survivor]**.

Route045 rewrites the completed stable pure effective-factor tail as
\[
-\Lambda*H^{*3},\qquad H=\mathbf 1_{n>1}.
\]
Localize a four-factor cell by
\[
M=x^{a+o(1)},\qquad N_i=x^{b_i+o(1)},\qquad
 a+b_1+b_2+b_3=1,
\]
where `M` carries `Lambda` and the three `N_i` carry unit weights.  Work at a balanced factorized root modulus `pr`, `p,r=x^{1/4+o(1)}`.

## 1. Sourced deletions

The following regions are directly covered by already-audited tools.

1. **Maynard Triple:** if
\[
a<1/8-o(1),
\]
put `alpha_m=Lambda(m)/log x` in the arbitrary residual slot and the three H factors in the three smooth displayed slots (Route045).

2. **Lichtman MainProp with the prime factor itself as the SW/rough coefficient:** `Lambda(m)/log x` is 1-bounded, Siegel--Walfisz, and supported on rough integers at a fixed positive-power prime scale.  With balanced modulus factors in `Q1,Q2`, the zero-slack useful window is
\[
\boxed{1/4<a<9/32}
\]
(with the fixed-epsilon source shrinkage audited in G58).  Thus this strip is deleted.

3. **Maynard DoubleDivisor:** fix `m` and one H-factor, say `n_1`, as an outer residual of size `x^{a+b_1}`.  Apply `lmm:DoubleDivisor` to the remaining two unit variables at total scale `X=x^{1-a-b_1}`.  Since the actual modulus is `x^{1/2+o(1)}`, the source condition `q<=X^{2/3-epsilon}` requires
\[
\boxed{a+b_1<1/4-o(1)}.
\]
Summing the fixed residual with `Lambda(m)` weight costs only divisor/polylog norms.  Hence any cell with `a+min b_i<1/4` is deleted.

4. **Type-I / fundamental endpoint:** if a displayed H factor exceeds `x^{1/2+epsilon}`, it can be summed directly in the progression, so cells with `max b_i>1/2` are noncritical.

These are conservative deletions; further regroupings may enlarge the covered region.

## 2. Explicit relative-open survivor

The point
\[
\boxed{(a,b_1,b_2,b_3)=(0.18,0.18,0.32,0.32)}
\]
and a sufficiently small relative-open neighborhood around it survive all four mechanisms:

- `a>1/8`, so Triple's short arbitrary residual fails;
- `a` is separated from `(1/4,9/32)`, so direct balanced MainProp on the Lambda factor fails;
- `a+min b_i=0.36>1/4`, so the DoubleDivisor residual is much too long;
- `max b_i=0.32<1/2`, so Type-I fails.

A rational-grid reproducibility scan is in `outputs/PARENT/route045_long_lambda_geometry.py/.txt`.

This box is closely aligned with the four-effective-factor survivor already found independently by G61/G58.  The stable-tail factorization therefore narrows the coefficient structure but does not remove the geometric boundary.

## 3. Why generic tau3 distribution does not delete it

After fixing `m=x^a`, the remaining three variables form a localized ternary-divisor type sequence of length
\[
Y=x^{1-a}.
\]
The root modulus has exponent relative to Y equal to
\[
\frac{1/2}{1-a}.
\]
At `a=.18` this is about `.6098`.

Nguyen's primary survey/table for generalized divisor functions records the general **averaged L1** exponent for `tau_3` as only
\[
1/2+1/34\approx0.5294
\]
(Fouvry--Kowalski--Michel, for prime moduli), not `2/3`.  Statements involving `2/3` in Nguyen's surrounding work concern different variance/hyperbola setups and may not be substituted for the uniform-residue L1 theorem needed here.  Nguyen's Theorem 4 is a Barban--Davenport--Halberstam/hyperbola second-moment statement averaged over all reduced residue classes; it is not a pointwise large-residue `tau_3` AP theorem for this fixed target.

Hence the `a=.18` cell is not covered by a generic ternary-divisor theorem currently cited.

## 4. Current sharp interpretation

The stable pure tail problem may now be stated more narrowly:

> control balanced-root large-residue progression discrepancies for `Lambda * H^3` in the long-prime region `a>=1/8`, after deleting the direct MainProp strip `1/4<a<9/32`, DoubleDivisor cells `a+min b_i<1/4`, and long-unit Type-I cells.

An explicit survivor is the `.18,.18,.32,.32` box.  A new theorem could exploit the special prime coefficient, a coupled prime--ternary-divisor dispersion estimate, or cross-localization cancellation.  Generic `tau_4`, generic `tau_3`, or the existing black-box prime large sieves do not presently close it.

No Goldbach conclusion follows.
