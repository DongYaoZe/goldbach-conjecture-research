# Parent Route 067 — Wright large-residue correction and exact remaining interface

Date: 2026-08-29

Status: **source-level correction / no closure.**

G100's broad conclusion that no existing theorem closes the least-prime packet remains correct, but one of its reasons must be corrected. Wright 2026 is not restricted to fixed residue.

Primary source: `literature/wright_2604.25177/b-c_with_fixed_R_4.tex`.

Wright's improved unbalanced-convolution BV corollary states, for divisor-bounded `alpha_m,beta_n` with one Siegel-Walfisz sequence,
\[
\sum_{q\sim Q,(q,a)=1}\left|\sum_{X<mn\le2X\atop mn\equiv a\pmod q}\alpha_m\beta_n-rac1{\phi(q)}\sum_{X<mn\le2X\atop(mn,q)=1}\alpha_m\beta_n\right|\ll_A X\log^{-A}X,
\]
with cases allowing `1<=|a|<=X/12`. Its underlying dispersion theorem is explicit for every `1<=|a|<=X/3`. Thus a Goldbach-sized residue is not inherently excluded when the theorem's product scale `X` is comparable to the Goldbach scale.

At root modulus the improved case (i) permits a short multiplicative convolution factor down to/exceeding the regime `N_short<=X^{1/56-epsilon'}`; a factor of size `X^.01` passes this numerical gate.

However, the G99/G100 least-prime packet is not merely a prime-side multiplicative convolution in a progression. In exact Route006 variables it contains the reflected quotient
\[
r=(N-n)/p
\]
with coefficients/selectors such as
\[
\mu(r),\quad P^-(r)>p,\quad \mu^2(pr),
\]
and the physical p-face cancellation must occur before separate centered absolute values.

If one decomposes the prime variable `n` via Vaughan/Heath-Brown, Wright can control selected convolution factors of `n` in the progression `n==N (mod q)`. But the quotient coefficient remains a function of `N-n`; it is not a divisor-bounded sequence in one of the multiplicative factors of `n`. Conversely, if one makes `p,r` Wright's convolution variables, their product is the complement `N-n`, and the target primality condition is the additive shift `Lambda(N-pr)`, not an AP distribution statement for the product `pr`.

Therefore the exact corrected classification is:

- Wright large-residue uniformity: **passes**;
- short-factor exponent geometry: **can pass**;
- arbitrary divisor-bounded coefficients on the prime-side convolution: **passes**;
- reflected quotient Möbius/rough selector: **fails the theorem interface**;
- pre-centering least-prime face cancellation: **not supplied**;
- direct estimate of `sum mu(r) Lambda(N-pr)`: **not supplied**.

The missing theorem should therefore not be described as requiring a new large-residue technology from scratch. A more precise target is a **Wright/FR-style large-residue dispersion theorem with a reflected quotient coefficient**, or an exact transform that moves the quotient rough-Mobius selector into one of the admissible multiplicative coefficient slots without losing the p-face cancellation.

Goldbach remains open.
