# Parent Route 089 — low-divisor BV plus Bettin–Chandee root bridge isolates the strict high-high parity sector

Date: 2026-08-29

Status: **parent structural route with the BC root bridge certified by independent G165/G166 audits.** Route088 now proves the smooth fixed-share macroscopic off-zero lemma, including the root-center `N^(39/40+epsilon)` saving and the open root segment `2/5<alpha,gamma<3/5`. What remains conditional here is not the BC exponent but the complete zero-mode/global-major recombination (Route091, assigned to G170/G171) and coverage of transition/endpoints/high-high off-diagonals. This route does not claim Goldbach.

## 1. Exact d>1 coordinate

For `d>1`, Route086 is
\[
T_{>1}(N)=\sum_{ab+cd=N}\mu(a)\mu(c)\log b\log d=r_\Lambda(N).
\]
The exceptional `d=1` atom is
\[
\mathfrak S(N)C_\mu(N)
\]
and must remain coupled at global-minor level by Route085/G151.

Thus all statements below about `d>1` boxes are theorem-facing decompositions of the ordinary Goldbach convolution. Their local principal terms are retained; only discrepancies/errors may be declared controlled.

## 2. Low Möbius divisor sectors are classical BV-type pieces

Suppose a smooth physical packet is restricted to
\[
a\le Q,\qquad Q\le \sqrt N/\log^K N
\]
with `K` chosen from the requested fixed logarithmic accuracy. Recombine the complete other convolution first:
\[
\sum_{cd=m}\mu(c)\log d=\Lambda(m).
\]
Then the `a`-low packet becomes
\[
\sum_{a\le Q}\mu(a)
\sum_b \log b\,\Lambda(N-ab)W(a,b,N).
\]
For fixed `a`, the prime variable lies in the reduced residue `N mod a` after the globally negligible/nonprimitive cases are separated exactly as in the existing G116/Route006 infrastructure. Smooth `b` weights are handled by partial summation. Maximal Bombieri--Vinogradov therefore gives arbitrary fixed logarithmic saving for the **discrepancy** after summing `a<=Q`; its principal term is kept.

The same argument with the two product sides interchanged controls the sector
\[
c\le Q.
\]

Consequently no new theorem is needed whenever at least one Möbius divisor lies a fixed logarithmic distance below the square-root cutoff.

## 3. Why a root bridge is needed

Classical BV does not give the required all-orders pointwise-in-target modulus average all the way through the exact square-root endpoint. Earlier project routes repeatedly encountered this root-minus-log transition.

Route088 proposes to handle a smooth box
\[
a\asymp A,\qquad c\asymp C,
\]
with both additive products macroscopic, by Poisson/determinant dispersion. If the BC plus-sign transfer is valid, the off-zero/local-discrepancy error is
\[
\ll (AC)^{17/20}(A+C)^{1/4}N^{o(1)}.
\]
In particular
\[
A=C=N^{1/2}L^{O(1)}
\]
gives
\[
N^{39/40+o(1)},
\]
so polylogarithmically many dyadic/smooth boxes remain far below `N/log^A N` for every fixed `A` after absorbing the fixed power margin.

More generally the BC root-line window is
\[
2/5<\log_N A,\log_N C<3/5,
\qquad AC\asymp N.
\]
The purpose here is not to maximize that region but to certify a robust bridge across the double-square-root transition left by BV.

## 4. Resulting residual geometry

Choose a large fixed `K`. After removing, in the theorem-facing sense,

1. every packet with `a<=sqrt(N)/L^K` by low-divisor BV;
2. every packet with `c<=sqrt(N)/L^K` by the symmetric BV argument;
3. the double-root collar covered by Route088/BC, if G165/G166 certify it;

all surviving `d>1` boxes have both Möbius divisors beyond the easy low-divisor range:
\[
a,c>\sqrt N/L^K,
\]
with the central double-root neighborhood itself excised.

Because `ab` and `cd` are macroscopic, the complementary logarithmic factors satisfy schematically
\[
b\ll \sqrt N L^K,\qquad d\ll\sqrt N L^K,
\]
and become genuinely short when `a,c` are power-above-root.

This is the **high-high parity sector**: two long signed Möbius variables coupled by
\[
ab+cd=N
\]
to two shorter dense/logarithmic variables.

Mixed boxes such as `a` only logarithmically above root and `c=N^{0.8}` are still part of this high-high sector even though only one exponent is power-above `1/2`; Route089 does not pretend Route088 covers them.

## 5. Relation to the fixed odd-d diagnostic

G162 corrects the false prematurely localized `b=d=2` diagnostic. After legal one-side recombination, every fixed even `d` collapses by parity. The first robust fixed small factor is odd `d=3`, leaving
\[
(\log3)\sum_c\mu(c)\Lambda(N-3c)w(c/N).
\]
Such fixed-odd-`d` strips live naturally on the high-high/short-d side after the easy low-divisor and root mechanisms have been used. They are therefore diagnostics for the residual sector, not objections to the BC root bridge.

## 6. The centered atom must remain coupled

The exact exceptional term
\[
\mathfrak S(N)C_\mu(N)
\]
is not a `d>1` smooth determinant box and is not removed by BV or BC. Route085 proves only the global coupled-minor identity
\[
\mathcal R_{\rm cent,\mathfrak m}(N)
=r_{\mathfrak m}(N)+\mathfrak S(N)C_{\mu,\mathfrak m}(N).
\]
Thus a final theorem is allowed to exploit cancellation between the remaining high-high `d>1` minor and the centered atom. Bounding either separately is stronger than necessary.

## 7. Strategic consequence if Route088 passes

The active theorem target should no longer be described as a generic square-root/family-size endpoint. Existing infrastructure plus BC would have removed:

- all low-divisor BV sectors;
- the central double-root transition;
- several factorable Maynard subregions already located by G161.

The surviving geometry is then substantially narrower:

> **fixed-even-target high-high Möbius parity dispersion with two short complementary factors, globally coupled to the `d=1` centered Möbius-prime minor.**

That is much closer to a Chowla/affine-Möbius obstruction than to the old generic prime-AP endpoint.

Goldbach remains open.
