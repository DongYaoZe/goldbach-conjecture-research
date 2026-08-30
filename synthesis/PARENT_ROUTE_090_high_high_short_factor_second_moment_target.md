# Parent Route 090 — high-high short-factor second-moment criterion

Date: 2026-08-29

Status: **parent theorem-design target, not proved.** Conditional context: Routes085/086 are exact, Route089 describes the residual phase diagram if the BC root bridge survives G165/G166. This note isolates a quantitatively sufficient post-root second-moment statement for the high-high sector.

## 1. High-high box

Take a smooth `d>1` box
\[
a\asymp A,\quad c\asymp C,\quad b\asymp B,\quad d\asymp D,
\qquad AB\asymp CD\asymp N,
\]
with both Möbius divisors above root. Write
\[
AC=N^{1+\delta},\qquad BD=N^{1-\delta},\qquad \delta\ge0.
\]
The box sum is schematically
\[
S_{A,B,C,D}(N)
=\sum_{b\asymp B}\sum_{d\asymp D}w_b w_d\,M_{b,d}(N),
\]
where `w_b,w_d` are smooth logarithmic weights and
\[
M_{b,d}(N)
:=\sum_{ba+dc=N}\mu(a)\mu(c)W_{b,d}(a,c).
\]
All local zero modes/mains remain in the Route085 ledger; the criterion below concerns the main-subtracted/high-high remainder in whatever exact form a future dispersion theorem supplies.

## 2. Cauchy normalization

Cauchy only in the **short** variables gives
\[
|S|^2
\le
\left(\sum_{b,d}|w_bw_d|^2\right)
\left(\sum_{b,d}|M_{b,d}(N)|^2\right).
\]
The first factor is
\[
\ll BD\,L^{O(1)}.
\]
For fixed `b,d`, if `g=(b,d)|N`, the one-dimensional solution lattice in a macroscopic box has length
\[
\asymp \frac{Ng}{BD}.
\]
Consequently the **diagonal** contribution to the second moment, after summing `b,d`, is only
\[
\ll N L^{O(1)}
\]
(the gcd divisor sums are polylogarithmic / `N^{o(1)}` and must be tracked exactly in any proof).

Thus the natural target is a diagonal-order second moment
\[
\boxed{
\sum_{b\asymp B}\sum_{d\asymp D}|M_{b,d}(N)|^2
\ll N L^C
}
\tag{2.1}
\]
for some fixed `C`, after the correct local mains have been subtracted if necessary.

If (2.1) holds, then
\[
|S|\ll \sqrt{NBD}\,L^{O(1)}
=N^{1-\delta/2}L^{O(1)}.
\tag{2.2}
\]
Hence every fixed `delta>0` is automatically `o(N/L)` with a fixed power margin. Even a logarithmic separation
\[
BD\le N/L^K
\]
is enough when `K` exceeds the fixed logarithmic losses.

This explains the architecture: the exact root `delta=0` is where Cauchy's diagonal is too large and a pre-Cauchy root bridge such as Route088 is needed; **beyond root, Cauchy itself is not fatal if the off-diagonal second moment can be forced down to diagonal order.**

## 3. Off-diagonal structure

Expanding (2.1) gives two solutions
\[
ba_1+dc_1=N,
\qquad
ba_2+dc_2=N.
\]
Subtracting,
\[
b(a_1-a_2)+d(c_1-c_2)=0.
\]
With `g=(b,d)`, `b=gb_0`, `d=gd_0`, `(b_0,d_0)=1`, every off-diagonal pair has
\[
a_1-a_2=d_0h,
\qquad
c_1-c_2=-b_0h,
\qquad h\ne0.
\]
Thus the off-diagonal is a structured four-Möbius correlation averaged over the short-factor family `(b,d)` and the displacement `h`. Trivially it is much larger than the diagonal; some genuine dispersion/Kloosterman/Chowla input is required.

The point of Route090 is that one does **not** need a pointwise Chowla theorem for every fixed `(b,d)`. It is enough to control this averaged second moment.

## 4. Relation to current 2026 inputs

- Guo's 2026 growing-shift result is logarithmically weighted two-point Liouville correlation and does not directly provide the ordinary four-point fixed-target second moment above.
- Pascadi 2026 gives new power savings for bilinear Kloosterman sums with square-root-length variables and general/composite moduli. It may become relevant only after the off-diagonal above is transformed to an actual Kloosterman-sum family; G167/G168 are assigned to audit this exact transfer and its Cauchy normalization.
- Wright 2026 is relevant where the post-dispersion denominator has a fixed factor / unbalanced convolution anatomy.
- The current correction to arXiv:2601.00292 must be respected; its obsolete advertised improvement is not an input.

## 5. Weakest useful theorem form

A future theorem need not prove (2.1) with no main. It is enough to decompose
\[
\sum_{b,d}|M_{b,d}|^2
=\mathcal D_{B,D}(N)+\mathcal O_{B,D}(N),
\]
where

1. `D_{B,D}` is the exact diagonal/explicit local-main contribution;
2. `O_{B,D} \ll N L^C`;
3. every main created in deriving this identity is compatible with the single Route085 whole-major ledger and is not independently discarded.

Any stronger fixed power saving in the off-diagonal immediately enlarges the logarithmic collar beyond the BC root bridge.

## 6. Strategic target

If Route088 is certified, the next concrete analytic question is therefore:

> **Can one prove diagonal-order short-factor dispersion for the high-high two-Möbius family after root, using current Kloosterman technology without introducing a new diagonal larger than `N polylog N`?**

A positive answer for all `BD<=N/L^K` would reduce the remaining `d>1` problem essentially to the exact root collar already handled by BC. The exceptional `d=1` centered atom would still have to be recombined through Route085; no Goldbach closure is claimed here.

Goldbach remains open.
