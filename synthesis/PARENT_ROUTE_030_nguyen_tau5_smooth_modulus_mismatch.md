# Parent Route 030 — Nguyen `tau_k` beyond-square-root theorem does not touch the rough balanced-semiprime core

Date: 2026-08-29

Status: **proved theorem-hypothesis mismatch from primary source**.

## 1. Why this theorem matters

Route029 identifies the pure fixed-`j=5` Heath--Brown sector with a localized fivefold divisor convolution.  David T. Nguyen's *Generalized divisor functions in arithmetic progressions: I* gives one of the most relevant known beyond-square-root distribution results for `tau_k`, uniformly in `k>=4` at the exponent level.  It therefore has to be matched exactly rather than dismissed by the general `tau_5` pointwise table.

## 2. Exact theorem

Nguyen sets

\[
\varpi=\frac1{1168}
\]

and defines a squarefree modulus family

\[
\mathcal D=\left\{d\ge1:(d,a)=1,\ |\mu(d)|=1,
\ (d,\prod_{p\le X^{\varpi^2}}p)<X^\varpi,
\ (d,\prod_{p\le X^\varpi}p)>X^{71/584}
\right\}.
\]

For every fixed `k>=4`,

\[
\sum_{\substack{d\in\mathcal D\\d<X^{293/584}}}
|\Delta(\tau_k;X,d,a)|
\ll X^{1-\theta_k},
\qquad
\theta_k=\min\left\{\frac1{12(k+2)},\varpi^2\right\}.
\]

The distribution exponent is

\[
\frac{293}{584}=\frac12+\frac1{584}\approx0.5017123.
\]

The theorem statement says the implied constant depends at most on `a` and `k`.

## 3. Balanced semiprimes are excluded by the smooth-part hypothesis

The Route025 core uses

\[
d=pr,\qquad p,r\asymp X^{1/4+o(1)}.
\]

Since

\[
\frac14\gg\varpi=\frac1{1168},
\]

for sufficiently large `X` both prime factors exceed `X^varpi`. Hence

\[
\left(d,\prod_{\ell\le X^\varpi}\ell\right)=1.
\]

But Nguyen requires

\[
\left(d,\prod_{\ell\le X^\varpi}\ell\right)>X^{71/584}.
\]

Therefore

\[
\boxed{
\text{every Route025 balanced rough semiprime modulus is outside Nguyen's family }\mathcal D.
}
\]

This is not a small loss at an endpoint: the required smooth part has positive-power size `X^(71/584)`, whereas the balanced rough semiprime has smooth part exactly `1`.

The older Wei--Xue--Zhang theorem quoted by Nguyen has essentially the same issue: its beyond-square-root family likewise requires a large part of `d` to be composed of primes below `X^(1/1168)`.

## 4. Second mismatch: Goldbach-size moving residue

Nguyen states the result for fixed `a!=0`, with implied constant depending on `a`.  In the reflected Goldbach application the residue is of size

\[
a=N\asymp X
\]

and changes with the main parameter.  The theorem statement therefore does not by itself supply the uniform-in-large-residue estimate required here.

This second mismatch is logically independent of the smooth-part failure.  Even a proof variant that relaxed the smooth support would still require rechecking every `a`-dependent step for uniformity up to `|a|~X`.

## 5. What Nguyen does show

The theorem is strong evidence that the integer-side `tau_5` structure is not intrinsically limited to `<1/2`: with a sufficiently factorable/smooth modulus, Zhang-style Type I/II/III arguments do cross the square-root level for every `tau_k`, `k>=4`.

Thus Route025's obstruction should be interpreted more precisely as a **rough-modulus anatomy problem**:

> the missing theorem must handle moduli whose large positive-power mass is concentrated in two large rough primes, rather than in a long product of small factors.

This is exactly the opposite anatomy from the Zhang/Wei--Xue--Zhang/Nguyen family.

## 6. Consequence for the search

A relevant theorem must combine as many as possible of:

1. localized `tau_5` / fivefold divisor convolution;
2. rough balanced semiprime modulus `pr`;
3. modulus level just above `X^(1/2)` or at least the logarithmically enlarged square-root range;
4. residue uniformity for `|a|~X`;
5. preferably a signed or semiprime-family average strong enough to survive Route006's extra `log d`.

Smooth/factorable-modulus divisor theorems alone cannot solve this core.

## 7. Classification

- Nguyen exponent `293/584>1/2`: **primary-source theorem fact**;
- Nguyen theorem applies to general squarefree moduli of that size: **false; large smooth-part condition is essential in the statement**;
- balanced `p,r~X^(1/4)` satisfies that condition: **false; its relevant smooth gcd is 1**;
- Nguyen statement is uniform for Goldbach-size moving `a~X`: **not supplied; implied constant depends on fixed `a`**;
- general `tau_5` distribution is the only remaining issue: **false; rough modulus anatomy and large residue are additional specific obstacles**;
- Goldbach conjecture: **open**.

Primary local source: `literature/nguyen_2308.06839/main.tex`.
