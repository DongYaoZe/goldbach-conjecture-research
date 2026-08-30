# Parent Route 043 — Iwaniec prime-modulus true-order large sieve at the F4 2+2 endpoint

Date: 2026-08-29

Status: **[primary-source mismatch / endpoint no-go for the direct tensor route]**.

## 1. Why this route was worth rechecking

For the stable pure F4 central cell, write the balanced semiprime modulus as
\[
q=pr,\qquad p,r\asymp P=x^{1/4},
\]
and pair the four quarter-scale HB factors as
\[
u=n_1n_2\asymp P^2=x^{1/2},\qquad v=n_3n_4\asymp P^2.
\]
Unlike the earlier fivefold `3+2` split, each pair sequence lies exactly at the natural prime-modulus large-sieve endpoint `length = P^2`.  This makes Iwaniec's 2022 true-order prime-modulus theorem a natural candidate after CRT factorization of characters modulo `pr`.

## 2. What Iwaniec actually proves

In *The large sieve with prime moduli*, Rev. Mat. Iberoam. 38 (2022), Theorem 2 assumes
\[
N\le Q^2(\log Q)^{-8},\qquad D=Q/\sqrt N,
\]
and for coefficients supported away from a chosen set of small prime divisors gives a quadratic constant schematically
\[
\frac{Q^2}{\log D}.
\]
Thus its true-order gain degenerates as `N` approaches `Q^2`.

The endpoint theorem is Theorem 4.  At exactly `N=Q^2` it obtains the true family-size constant
\[
\frac{Q^2}{\log Q},
\]
but only for the **cropped** coefficients
\[
a_n\left(1-\frac{\log n}{\log N}\right).
\tag{crop}
\]
The theorem is also stated in primitive-character form.  The coefficient support condition (1.8) is compatible with sufficiently rough sequences, so roughness is not the decisive obstruction here; the endpoint crop is.

## 3. The crop is fatal for an un-cropped localized tau2/F4 pair

Our localized pair coefficient is supported on `u\asymp P^2` and does not contain (crop).  If Theorem 4 is used with `Q=P` and `N=P^2`, then on any fixed multiplicative interval a bounded distance below the endpoint,
\[
1-\frac{\log u}{\log P^2}\asymp \frac1{\log P}.
\]
Therefore recovering the original un-cropped quadratic form from the cropped theorem loses `log^2 P`, turning the nominal `P^2/log P` constant into at best `P^2 log P`, worse than the classical endpoint `P^2` constant.

The same conclusion persists if one enlarges the prime-modulus theorem parameter.  Put
\[
Q'=Pt> P,\qquad N'=(Q')^2.
\]
On `u\asymp P^2`, for subpower/moderate `t`,
\[
1-\frac{\log u}{\log N'}\asymp \frac{\log t}{\log P}.
\]
Theorem 4 then yields, after removing the crop, an effective quadratic constant of order at least
\[
\boxed{
P^2t^2\frac{\log P}{(\log t)^2}.
}
\tag{1}
\]
Optimizing over `t>1` does not give a logarithmic improvement; the minimum scale is `\gg P^2\log P` in the subpower regime.  If `t=P^delta` so that the crop is bounded below by a constant, the theorem pays the fixed power `P^{2delta}` instead.

Theorem 2 gives no loophole: for `u` a constant proportion of `P^2`, `D=P/sqrt(u)` is only constant, so `1/log D` supplies no growing logarithmic saving.  To make `log D\asymp log P` one would need the pair length polynomially below `P^2`, which leaves the stable balanced 2+2 endpoint.

## 4. CRT tensorization cannot create a missing gain

A primitive character modulo the balanced squarefree semiprime factors as `chi_p chi_r`.  Fixing `(r,chi_r)` turns the pair coefficient into another sequence of the same length `P^2`, merely twisted by `chi_r`.  Hence the first prime-factor large-sieve application already faces the endpoint obstruction above.  Repeating in the second prime factor cannot recover a logarithm lost at the first step.

Even in an ideal composite theorem the total primitive-character family has size
\[
\asymp P^4/(\log P)^2,
\]
which is the generic quadratic lower bound recorded in Route027.  Thus a direct generic tensor argument cannot beat family size.  Any improvement for F4 must use the special localized `tau_2` convolution / pre-Cauchy multilinear structure, not merely prime-modulus true-order large sieves applied sequentially.

## 5. Scope

This does **not** prove that Iwaniec's methods cannot be adapted to a specialized bilinear `tau_2` theorem.  It only closes the direct black-box route:

> Iwaniec 2022 Theorems 2/4, even combined with CRT and sequential application over `p,r`, do not supply a net logarithmic saving for the un-cropped root-endpoint F4 `2+2` coefficients.

The safe missing input remains a specialized balanced `2+2` dispersion estimate or a cross-layer/sign-preserving reorganization.
