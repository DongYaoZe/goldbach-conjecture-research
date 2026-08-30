# Parent Route 028 — balanced parity-layer log scaling: why the semiprime layer is uniquely critical

Date: 2026-08-29

Status: **proved scaling lemma / architecture guide, not a bound for all unbalanced configurations.**

## 1. Balanced squarefree modulus layers

Fix a modulus scale `d~Q` and an even squarefree parity layer

\[
\Omega(d)=j=2r.
\]

In the fully balanced region, all `j` prime factors have scale `Q^{1/j}`.  Prime-number-theorem counting gives a modulus family of order

\[
|\mathcal S_j(Q)|\asymp_j \frac{Q}{(\log Q)^j}
\]

up to fixed constants and the harmless ordering factor `1/j!`.

Each squarefree modulus `d~Q` supports `asymp Q` primitive characters.  Therefore the natural total character-family size is

\[
\boxed{
\frac{Q^2}{(\log Q)^j}.
}
\tag{1}
\]

By Route027 this is also the smallest scale one can hope for from a generic quadratic character large sieve, because of the single-point diagonal test.

## 2. Endpoint convolution scaling

At the Goldbach Type-II endpoint, after a `2+3`-type split (or any split with product length `x`) and normalization by `1/phi(d)`, a true-family-size character large sieve at (1) would give schematically

\[
\frac{x}{(\log x)^j}
\]

for the **unweighted** discrepancy of this fully balanced `j`-prime modulus family.

Route006, however, weights each high divisor by

\[
-\mu(d)\log d.
\]

On `d~Q`, this costs one logarithm.  Thus the optimistic layerwise scale becomes

\[
\boxed{
\frac{x}{(\log x)^{j-1}}.
}
\tag{2}
\]

## 3. Consequence for even parity

For the first dangerous even-parity layers:

\[
\Omega(d)=2:\qquad \frac{x}{\log x},
\]

while

\[
\Omega(d)=4:\qquad \frac{x}{\log^3x},
\]

and every fully balanced even layer `j>=4` is still smaller.

The conservative universal Route006/010 dyadic target is `x/log^2 x`. Hence the fully balanced semiprime layer is the **unique even-parity layer which remains one logarithm too large** under an ideal generic true-family-size quadratic estimate. The fully balanced `Omega>=4` layers have enough prime-density sparsity, at the scaling level, to beat that target.

This matches the classical architecture of Chen's method: the `P_2` branch is the first and logarithmically critical parity layer.

## 4. Important limitation: unbalanced higher-parity layers

The statement above is **not** a proof that every `Omega(d)>=4` contribution is negligible.  An unbalanced four-prime modulus may contain very small factors and a remaining product of two large primes; its family count and analytic treatment are different from the fully balanced box.  Such regions must be handled by one of:

- BV/Type-I after extracting small factors;
- a structured-modulus theorem;
- switching / Buchstab cancellation with neighboring parity layers;
- a separate family-size estimate at the actual factor geometry.

Thus Route028 identifies the fully balanced logarithmic bottleneck, but does not delete all higher-even-parity configurations.

## 5. Research consequence

The remaining one-log problem should be attacked first on the `Omega(d)=2` layer, but a successful Goldbach proof cannot simply discard `Omega>=4`: the Chen/Wu certificate shows higher-factor cells enter with signed coefficients and can be part of the parity-breaking compensation.

The useful target is therefore not “prove an even better generic semiprime large sieve”. Route027 forbids a third generic quadratic log. Instead one needs either:

1. a coefficient-specific pre-Cauchy estimate for the semiprime `tau_2/tau_3` block;
2. Chen/Wu-style switching that trades the critical semiprime layer against analyzable higher-factor configurations;
3. direct cancellation across `Omega(d)` layers in the full Route006 signed aggregate.

## 6. Classification

- fully balanced `j`-prime modulus count `~Q/log^j Q`: **PNT scaling**;
- natural primitive-character family size `~Q^2/log^j Q`: **elementary/PNT scaling**;
- ideal generic LS + Route006 `log d` weight gives `x/log^(j-1) x`: **conditional scaling identity**;
- fully balanced `Omega=2` is the unique even layer missing one log: **proved scaling conclusion**;
- all `Omega>=4` contributions are negligible: **not claimed; false without factor-geometry analysis**;
- Chen/Wu switching closes the remaining Route006 semiprime endpoint: **open**;
- Goldbach conjecture: **open**.
