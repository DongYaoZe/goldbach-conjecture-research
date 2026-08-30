# Parent Route 026 — what an ideal true-order semiprime character large sieve would actually buy

Date: 2026-08-29

Status: **proved scaling certificate / conditional interface analysis**.  This route does not assert a new sparse large sieve theorem.  It quantifies the maximum direct payoff of the natural `Q^2/log^2 Q` family-size improvement for the balanced-semiprime `j=5` endpoint.

## 1. The balanced endpoint

Take the joint Route025 box at prime-AP scale `x`:

\[
q=pr\asymp Q=x^{1/2},\qquad p,r\asymp Q^{1/2},
\]

and group the five `x^{1/5}` integer variables as `2+3`:

\[
N=x^{2/5},\qquad M=x^{3/5},\qquad NM=x.
\]

Let `alpha_n,beta_m` denote the corresponding localized divisor-convolution coefficients.  Their second moments are divisor-bounded:

\[
\|\alpha\|_2^2\ll N(\log x)^{O(1)},\qquad
\|\beta\|_2^2\ll M(\log x)^{O(1)}.
\]

For a reduced residue `a mod q`, character orthogonality gives the nonprincipal discrepancy schematically as

\[
\Delta(q)=\frac1{\phi(q)}\sum_{\chi\ne\chi_0}A(\chi)B(\chi),
\]

up to the standard imprimitive/conductor bookkeeping.

## 2. Classical endpoint

The ordinary primitive-character large sieve has constant `Q^2+L` for a sequence of length `L`.  Since both `N,M<Q^2=x`, after dividing the quadratic form by `q~Q` one gets

\[
\sum_{q\sim Q}\frac1{\phi(q)}\sum_\chi |A(\chi)|^2
\ll Q\|\alpha\|_2^2,
\]

and similarly for `B`.  Cauchy therefore gives exactly

\[
Q\sqrt{NM}=Qx^{1/2}=x,
\]

apart from logarithms.  This recovers the familiar no-saving endpoint.

## 3. Hypothetical true-order balanced-semiprime family

The number of balanced semiprime moduli is

\[
|\mathcal S|\asymp Q/(\log Q)^2,
\]

and the total number of primitive characters in this family is naturally of order

\[
Q^2/(\log Q)^2.
\]

Suppose optimistically that one had a multiplicative large sieve of true family size, for both coefficient sequences,

\[
\sum_{q\in\mathcal S}\frac q{\phi(q)}
\sum_{\chi\bmod q}^{*}|A(\chi)|^2
\ll
\frac{Q^2}{(\log Q)^2}\|\alpha\|_2^2
\]

(and analogously for `B`), with only negligible extra logarithms.  Dividing by `q~Q` yields quadratic constants `Q/log^2 Q`.  Hence Cauchy gives

\[
\sum_{q\in\mathcal S}|\Delta(q)|
\ll
\frac{Q\sqrt{NM}}{(\log Q)^2}
=
\boxed{\frac{x}{(\log x)^2}}
\]

up to fixed constant conversions between `log Q` and `log x`.

Thus the entire two-log gain is exactly the sparsity of the semiprime character family; there is no hidden power gain.

## 4. Route006 carries an extra logarithmic coefficient

The dangerous high-divisor coefficient is

\[
-\mu(d)\log d.
\]

On a dyadic balanced-semiprime modulus box `d~Q=x^{1/2}`, `log d~log x`.  Therefore the preceding *ideal* true-order family bound would directly give only

\[
\boxed{\frac{x}{\log x}}
\]

for the weighted semiprime layer, again ignoring harmless fixed powers of logarithms from localized divisor coefficients.

This is one logarithm larger than the universal Route010/007 worst-case dyadic target `x/log^2 x`.

## 5. Consequence for support-coupled regimes

This does not make true-order semiprime large sieve useless.  Route012--014 show that if the least missing prime `q(N)` is fixed/small, a counterexample must produce a block of order `-c_q x/log x`.  A sufficiently sharp **little-o** version of the weighted `x/log x` estimate, or a constant strictly below the support-coupled margin, could therefore eliminate such regimes.

But in the primorial-like extremal regime, where the proved positive margin itself is only `~e^gamma x/log x` in total and the dyadic witness is `~x/log^2 x`, family sparsity alone cannot close the argument.  At least one additional logarithmic cancellation (or a different use of signs/cross-layer structure) is still required.

## 6. What would be enough

Any one of the following would cross the remaining logarithmic gap:

1. a semiprime-character large sieve stronger than family size by an additional `1/log Q` for these special localized `tau_2/tau_3` coefficients;
2. a signed estimate for the `log d` weight recovering one logarithm by cancellation rather than absolute Cauchy;
3. cross-parity/cross-`j` cancellation which removes the derivative `log d` cost before the large-sieve step;
4. support-margin coupling strong enough to require only the `x/log x` scale in the relevant `N` regime.

## 7. Classification

- standard full-family character large sieve gives the `x` endpoint: **proved scaling**;
- hypothetical balanced-semiprime true-family-size constant `Q^2/log^2 Q` gives unweighted `x/log^2 x`: **proved conditional scaling**;
- after Route006's `log d` coefficient this becomes `x/log x`: **proved conditional scaling**;
- such a theorem alone proves Goldbach uniformly: **false as a direct consequence**;
- such a theorem may close fixed-small-least-missing-prime regimes with further little-o/constant control: **plausible conditional interface, not yet proved**;
- Goldbach conjecture: **open**.
