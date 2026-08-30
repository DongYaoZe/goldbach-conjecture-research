# Parent Route 024 — 2026 composite-modulus Kloosterman advances do not black-box away the balanced Goldbach barrier

Date: 2026-08-29

Status: **[current-literature interface audit / proved black-box mismatch]**. Two very recent results materially strengthen bilinear forms with complete Kloosterman sums:

1. Alexandru Pascadi, *Non-Abelian Amplification and Bilinear Forms with Kloosterman Sums*, **Geom. Funct. Anal.**, published 21 August 2026, DOI `10.1007/s00039-026-00746-0`; for square-root-length sums it gives a particularly strong saving for balanced composite moduli, about `c^(-1/12)` for a product of two comparable primes.
2. Valentin Blomer and Alexandru Pascadi, *Bilinear forms with Kloosterman sums via quadratic characters*, arXiv:2607.24311v1 (27 July 2026); Theorem 1.1 gives a `c^(-1/32+o(1))` saving at square-root length for **every** modulus, and Theorem 1.6 gives a correspondingly improved exceptional-spectrum large sieve.

The Blomer--Pascadi TeX source is archived locally under `literature/blomer_pascadi_2607.24311/`.

These results are highly relevant technically, but they do **not** make Route020/022 disappear by substituting a stronger theorem for Lichtman's `DI12`. The balanced-semiprime failure at `nu=1/5` already occurs in conditions produced *before* that spectral input is invoked.

## 1. Where `DI12` enters Lichtman's proof

In `lemma:Factorable`, after dispersion and Cauchy--Schwarz Lichtman reaches a squared reciprocal-phase sum. Its `k=0` diagonal is bounded before `DI12` and yields

\[
N^2R^2S<x^{1-o(1)}.
\tag{1}
\]

Only the `k\ne0` off-diagonal is converted into the quintilinear Kloosterman form and estimated by `thm:DI12`. The two subsequent spectral conditions are

\[
a^\theta NR^2S^5Q<x^{2-o(1)},
\tag{2}
\]
\[
(NR/S)^{2\theta}NR^2S^5Q<x^{2-o(1)}.
\tag{3}
\]

At `MainProp` level these become, in addition to (2)--(3),

\[
Q_1<Nx^{-\epsilon},
\tag{4}
\]
\[
N^2Q_2Q_3^2<x^{1-o(1)}.
\tag{5}
\]

Thus a better complete-Kloosterman or exceptional-spectrum theorem can directly affect the analogues of (2)--(3), but not automatically (4)--(5).

## 2. Balanced semiprime failure at `nu=1/5` is already pre-spectral

Let

\[
N=x^{1/5},\qquad q=pr\asymp x^T,\qquad T>1/2,
\]

with a balanced semiprime

\[
p,r\asymp x^{T/2}.
\]

There are only two possibilities for a direct placement.

### A factor uses the `Q1` role

Then (4) requires

\[
T/2<1/5,
\]

hence `T<2/5`, impossible already for any `T>1/2`.

### The two primes use the `Q2,Q3` roles

Balanced placement in (5) gives

\[
\frac25+\frac T2+2\frac T2<1,
\]

i.e.

\[
\boxed{T<2/5.}
\tag{6}
\]

Again this fails before the `DI12` off-diagonal is considered.

Therefore:

\[
\boxed{
\text{Replacing Lichtman's `DI12` by the 2026 Pascadi / Blomer--Pascadi spectral or complete-Kloosterman bounds cannot by itself admit the balanced }pr\text{ box at }\nu=1/5.
}
\tag{7}
\]

This statement is about a **black-box replacement inside the existing proof**, not about a proof reorganized before Cauchy.

## 3. A more aggressive pre-square completion also fails naively

Before expanding the square, the oscillatory inner piece in Lichtman's proof has the schematic form

\[
T_{b,c,f}
=
\sum_{s\sim S}\lambda_s
\sum_{|h|\le H}
 e\!\left(\frac{A h\overline{s}}c\right),
\tag{8}
\]

where the other factors have been frozen. Fourier completion of the `s`-sequence gives exactly

\[
T_{b,c,f}
=
\frac1c\sum_{h}\sum_{n\bmod c}
\widehat\lambda(n)
S(n,Ah;c),
\tag{9}
\]

up to harmless sign conventions. Parseval gives

\[
\|\widehat\lambda\|_2=\sqrt c\,\|\lambda\|_2.
\]

For the balanced direct `Q2,Q3` geometry, write their total exponent as `T`; then at `nu=1/5`

\[
c\asymp x^{\nu+T},
\qquad
H\asymp x^{\nu+2T-1},
\qquad
S\asymp x^{T/2}.
\tag{10}
\]

The Fourier-dual `n` in (9) occupies a full interval of length `c`. In Blomer--Pascadi Theorem 5.5, setting the second bilinear length equal to `c` forces its displayed saving factor to contain

\[
\frac{N^{1/15}}{c^{1/15}}=1.
\]

So this black box yields no compensating power saving in this full-dual-variable regime. After the outer factor `1/c` and Parseval, its scale is at least

\[
\sqrt{HcS}\,x^{o(1)},
\]

whereas the direct trivial bound for (8) is `HS`. Their exponent ratio is

\[
\frac12\bigl((\nu+T)-(\nu+2T-1+T/2)\bigr)
=
\boxed{\frac12-\frac34T}.
\tag{11}
\]

At the square-root boundary `T=1/2`, the completed bound is therefore worse by

\[
\boxed{x^{1/8+o(1)}}.
\]

It remains worse throughout `T<2/3`. Thus the most literal attempt to insert the new complete-Kloosterman theorem *before* Lichtman's square expansion is also a dead end.

## 4. What the 2026 results still leave open

The negative conclusions above do **not** make the new papers irrelevant. They identify the correct insertion point more sharply.

A possible new proof could start from `GeneralDispersion` with the entire semiprime modulus coefficient retained, avoid assigning one prime to the `Q1` role, and exploit the arithmetic support before the Cauchy step that creates (1). After Cauchy, the raw phase can be written schematically as

\[
e\!\left(
\frac{ah(n_1-n_2)\overline{n_2r_1}}{n_1r_2}
\right),
\tag{12}
\]

with two copies `r1,r2` of the original semiprime-supported modulus variable. The recent complete-Kloosterman technology may conceivably become useful after a different completion/grouping of these variables, but no published theorem has yet been matched to (12) with the required fixed Goldbach target and arithmetic semiprime weights.

At the critical `nu=1/5,T=1/2` scale, the natural modulus in (12) is about `x^(7/10)` while the Poisson frequency has length only about `x^(1/5)=c^(2/7)`, far shorter than the square-root regime where the new bilinear theorem is strongest. Any successful use therefore has to exploit additional multiplication variables (`n2` and the prime factors of `r1`), not just the `h`-sum.

## 5. Classification

- Pascadi GAFA publication date / composite-modulus theorem: **current primary literature**;
- Blomer--Pascadi arXiv:2607.24311 Theorems 1.1, 1.6, 5.5: **current primary preprint**;
- conditions (4)--(5) arise before `DI12`: **verified from Lichtman's recovered TeX**;
- balanced `nu=1/5,T>1/2` violates (4)--(5) without using `theta`: **exact elementary calculation**;
- black-box replacement `DI12 -> 2026 Kloosterman theorem` solves Route020: **false**;
- naive Fourier completion of the pre-square `s,h` fraction gains from Blomer--Pascadi Theorem 5.5: **false at the critical scale; it is worse by `x^(1/8+o(1))` at `T=1/2`**;
- a reorganized semiprime-supported dispersion proof using the new methods before Cauchy is impossible: **not claimed / open**;
- Goldbach conjecture: **open**.
