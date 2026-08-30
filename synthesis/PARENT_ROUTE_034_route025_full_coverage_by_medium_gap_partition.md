# Parent Route 034 — Route025 full coverage by the medium-gap partition

Date: 2026-08-29

Status: **proved coverage reduction conditional only on the weighted analytic lemma Route033.**

## 1. Obstruction family being covered

Route025 and the independent hostile audit G53 show that the genuine direct-MainProp obstruction is the single pure Heath–Brown `j=5` geometry

\[
m_1=\cdots=m_5=1,\qquad n_1,\dots,n_5\asymp x^{1/5},
\]

paired with a near-balanced squarefree semiprime modulus

\[
q=pr,\qquad p,r=x^{1/4+o(1)},\qquad q=x^{1/2+o(1)}.
\]

The 30 oriented within-`j` regroupings audited by G53 are only the `1|4` and `2|3` subproduct orientations of these same five original variables. They do not define different underlying tuples.

## 2. Tuplewise dichotomy

Fix

\[
y=\exp((\log x)^{1/10}),\qquad z=x^{1/100}.
\]

For every original five-tuple exactly one of the following holds.

### Gap-sifted sector

Every `n_i` has no prime divisor in `[y,z]`.

G55 independently verified the dimension-one beta-sieve estimate

\[
\#\{n\asymp x^{1/5}:(n,\prod_{y\le p\le z}p)=1\}
\ll x^{1/5}(\log x)^{-9/10}.
\]

Hence all five variables give

\[
\ll x(\log x)^{-9/2}
\]

five-tuples. For each nonzero reflected difference `N-n_1\cdots n_5=O(x)`, only `O(1)` near-balanced semiprime divisors can occur; the exact-zero difference contributes only `x^{1/2+o(1)}`. Restoring the HB logarithm and Route006 `\log q` therefore gives

\[
O(x/\log^{5/2}x)+x^{1/2+o(1)}=o(x/\log x).
\]

This sector is unconditionally negligible.

### Medium-prime sector

At least one original `n_i` has a prime divisor in `[y,z]`.

Choose the first original index `i` with this property and the first occupied multiplicative prime cell `I_\ell`. After deleting the same-cell repeated-prime exception (G55 verified its total contribution is `o(x/\log x)`), the Fouvry–Radziwill factorization uniquely writes

\[
n_i=bsc,\qquad s\in I_\ell,
\]

with the coefficient on `bc` depending on `(i,\ell)` but not on the exact prime `s`. The residual joint cutoff `s\cdot m\asymp x` is separated by Mellin inversion/second fine partition at only polylogarithmic cost. If the sole HB logarithm lies on `n_i`, use

\[
\log(bsc)=\log s+\log(bc),
\]

so each resulting term remains separable.

Thus every medium-prime tuple is reduced to a Route033 short-prime weighted large-residue Type-II cell with

\[
y\le S\le x^{1/100},\qquad Q=x^{1/2+o(1)},
\]

and bounded arithmetic modulus weights supported on the same near-balanced semiprime family.

## 3. Why this covers every G53 regrouping witness

The partition above is performed **before** selecting any `1|4` or `2|3` MainProp regrouping. It is a partition of the original five variables themselves. Consequently every one of G53's 30 oriented subproduct witnesses belongs to exactly one of the two sectors above.

No factor-ratio or slot assignment survives outside this dichotomy. In particular the open box

\[
0.251<u_p,u_r<0.252
\]

used by G53 is included because Route033 only uses the rough balanced-semiprime support and `Q=x^{1/2+o(1)}`, not the failed MainProp slot geometry.

## 4. Conditional deletion of Route025

If Route033 is established with a fixed power saving uniformly over its stated fine cells, summing the polylogarithmically many `(i,\ell)` cells gives

\[
\boxed{\text{entire Route025/G53 pure-}j=5\text{ near-balanced semiprime obstruction}=o(x/\log x).}
\]

This is a full-coverage statement for the theorem-interface obstruction of Route025, not merely for one representative balanced point.

## 5. Remaining scope

This does not by itself prove Goldbach. One must still verify, in the parent Route006 signed high-divisor decomposition, that all non-pure-`j=5` HB cells are already controlled at the required `o(x/\log x)` scale or admit the same medium-gap treatment. Cross-`j` cancellation (Route023) is not used here.
