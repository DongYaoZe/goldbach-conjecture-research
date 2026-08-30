# Parent Route 109 — the centered nonboundary Möbius selector inherits rough-Möbius Fourier cancellation

Date: 2026-08-30
Status: **exact coefficient factorization + Route082/G153 Fourier consequence; fixed-N convolution still open.**

Route108 isolates a centered exceptional class with complete small radical
\[
s_R(n):=\prod_{\substack{p\mid n\\p\le R}}p\le R.
\]
Instead of summing separately over Buchstab stopping data, define the global signed selector
\[
\boxed{
\nu_R(n):=\mu(n)1_{s_R(n)\le R}.
}
\tag{109.1}
\]
This sequence has an exact one-piece Dirichlet convolution factorization.

Let
\[
b_R(s):=\mu(s)1_{s\le R},
\tag{109.2}
\]
and let
\[
a_R(u):=\mu(u)1_{P^-(u)>R}
\tag{109.3}
\]
be the canonical `R`-rough Möbius sequence of Route082/G153 (with the convention `P^-(1)=+infinity`). Then
\[
\boxed{\nu_R=b_R*a_R.}
\tag{109.4}
\]

---

## 1. Coefficientwise proof and uniqueness

Consider a nonzero term in
\[
(b_R*a_R)(n)
=\sum_{s\mid n}\mu(s)1_{s\le R}
 \mu(n/s)1_{P^-(n/s)>R}.
\tag{109.5}
\]
If `mu(n)=0`, both sides of (109.4) vanish: any square factor either lies in `s`, making `mu(s)=0`, or remains in `n/s`, making `mu(n/s)=0` (and a repeated small prime cannot be split between two squarefree factors while keeping the quotient R-rough).

Now assume `n` squarefree. For `n/s` to be `R`-rough, `s` must contain **every** prime divisor of `n` not exceeding `R`. Thus the only possible divisor is
\[
s=s_R(n).
\tag{109.6}
\]
It is admitted exactly when `s_R(n)<=R`. In that case the unique term is
\[
\mu(s_R(n))\mu(n/s_R(n))=\mu(n).
\]
If `s_R(n)>R`, no admissible divisor exists. This proves (109.4) coefficientwise and shows there is no multiplicity/overlap issue.

---

## 2. Macroscopic Fourier cancellation

Let `X` be macroscopic with
\[
\log X\asymp\log N,
\qquad
R=\exp((\log\log(3N))^3)=N^{o(1)}.
\]
Then from (109.4), for every real `theta`,
\[
\sum_{n\le X}\nu_R(n)e(n\theta)
=\sum_{s\le R}\mu(s)
 \sum_{u\le X/s}a_R(u)e(su\theta).
\tag{109.7}
\]
For every `s<=R`, the inner length `X/s` is still macroscopic:
\[
\log(X/s)\asymp\log N.
\]
Route082/G153 proves, uniformly in the phase and at the present roughness cutoff,
\[
\sup_\beta
\left|\sum_{u\le Y}a_R(u)e(u\beta)\right|
\ll_B \frac{Y}{(\log N)^B}
\tag{109.8}
\]
for every fixed `B` and macroscopic `Y`.

Applying (109.8) with `Y=X/s` and `beta=s theta`, then summing only the reciprocal lengths,
\[
\begin{aligned}
\sup_\theta\left|\sum_{n\le X}\nu_R(n)e(n\theta)\right|
&\ll_B \frac{X}{L^B}
  \sum_{s\le R}\frac{|\mu(s)|}{s}\\
&\ll \frac{X\log R}{L^B}.
\end{aligned}
\tag{109.9}
\]
Since `log R=(loglog N)^3` is smaller than every fixed positive power of `L`, choosing one spare logarithmic exponent gives
\[
\boxed{
\sup_\theta
\left|\sum_{n\le X}\nu_R(n)e(n\theta)\right|
\ll_A \frac{X}{L^A}
}
\tag{109.10}
\]
for every fixed `A`.

Dyadic localization follows by differencing, and fixed-BV smooth weights follow by partial summation with spare logarithms, exactly as in Route082.

The important aggregation point is that the cost is `sum 1/s`, not the cardinality `R`. Therefore the complete-small-radical centered sequence can be treated globally without a catastrophic triangle over `R` or `R^2` stopping data.

---

## 3. Relation to Route108's centered exception

On the nonboundary class `s_R(y)<=R`, the centered atom is
\[
\mathfrak S(N)\mu(y)=\mathfrak S(N)\nu_R(y).
\]
Route108 further classifies which of these terms can make `Q_R^G(y)>0`, but for signed analytic work one should keep the entire `nu_R` sequence rather than project to the positive-parity subset; the latter would destroy Möbius cancellation.

Thus a natural signed centered nonboundary packet is
\[
\boxed{
\mathcal E_R^{\rm nb}(N)
:=\sum_{x+y=N} Q_R(x)\nu_R(y).
}
\tag{109.11}
\]
If `x` is also restricted to the nonboundary class, Route108 gives an explicit deterministic formula for `Q_R(x)`; if `x` is a threshold crossing, that part belongs to the boundary sector already assigned to G230/G232.

---

## 4. Why Fourier cancellation alone is not closure

Equation (109.10) is strong one-variable pseudorandomness, but it does not by itself give
\[
\mathcal E_R^{\rm nb}(N)=o(N/\log N).
\]
Indeed
\[
\mathcal E_R^{\rm nb}(N)
=\int_0^1 S_{Q_R}(\theta)S_{\nu_R}(\theta)e(-N\theta)d\theta.
\tag{109.12}
\]
Using only `sup|S_nu|<<N/L^A` together with Cauchy/Parseval on `S_Q` loses a factor of order `N^{1/2}` and cannot be absorbed by fixed powers of `log N`. Route153 already warned about exactly this fixed-N joint-correlation gap.

The usefulness of (109.10) is instead structural:

- it eliminates the false `R^2` aggregation barrier for the centered nonboundary sequence;
- it can be inserted after another transformation supplies reciprocal length, a short modulus average, or an `L^1` bound for the partner sequence;
- it gives G232 a single canonical object to carry through Buchstab/dispersion instead of many stopping cells.

---

## 5. Possible next interfaces

The remaining nonboundary/nonboundary centered correlation has the first-side coefficient from Route108:

1. R-rough `x`: `Q_R(x)=Lambda(x)-log x`;
2. exactly one distinct small prime `ell` and a rough cofactor: `Q_R(x)=-log ell`;
3. at least two small primes with complete radical: `Q_R(x)=0`.

Thus only the first two classes need coupling with `nu_R`. A promising theorem design would combine a sieve/roughness decomposition of the first side with (109.10) or a corresponding AP/dispersion version of `nu_R`, **before** absolute values.

No such fixed-N estimate is proved here.

---

## 6. Classification

- `nu_R=mu * 1_{s_R<=R}` as in (109.1): **definition**.
- exact factorization `nu_R=b_R*a_R`: **PROVED coefficientwise**.
- unique contributing small divisor: **PROVED**.
- macroscopic uniform Fourier cancellation (109.10): **PROVED from Route082/G153 with only reciprocal-log aggregation**.
- dyadic/smooth variants: **same partial-summation consequence as Route082**.
- use of positive-parity subset instead of signed `nu_R`: **not legitimate if Möbius cancellation is needed**.
- fixed-N convolution (109.11) controlled by (109.10) alone: **NO**.
- Goldbach conjecture: **OPEN**.
