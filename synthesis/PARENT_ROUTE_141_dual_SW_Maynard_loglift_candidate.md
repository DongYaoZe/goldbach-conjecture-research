# PARENT_ROUTE_141 — dual Siegel–Walfisz orientation in the pre-Poisson Maynard log-lift

Date: 2026-08-30
Status: **PARENT PROVED COEFFICIENT LEMMA + THEOREM-MAPPING CANDIDATE; not yet independently hostile-certified. Goldbach OPEN.**

Route138 applies Maynard's Zhang Type-II proposition to
\[
\sum_{ab+mf=N}\mu(a)\kappa(m)\frac{\log b\log f}{\log(mf)}W,
\qquad \kappa=\mu*\mu,
\]
using the smooth `f`-sequence as the Siegel–Walfisz factor. Maynard's primary Proposition `prpstn:Zhang` is asymmetric only in the hypothesis that the coefficient on its variable `n~N_0` satisfy the SW condition; the other coefficient is merely divisor-bounded. The congruence itself depends only on the product `nm`.

## Lemma: kappa=mu*mu is Siegel–Walfisz in Maynard's exact sense
Maynard defines SW by requiring, for every `d,q>=1`, `(a,q)=1`, and every fixed `A`,
\[
\sum_{n\sim X\atop n\equiv a(q),(n,d)=1}\alpha_n-
\frac1{\phi(q)}\sum_{n\sim X\atop(n,dq)=1}\alpha_n
\ll_A X\tau(d)^{O(1)}(\log X)^{-A}.
\]
The same source explicitly states that `mu(n)` satisfies this condition.

For `kappa=mu*mu`, split the hyperbola `uv\asymp X` into `u<=v` and `v<u`. In the first half `u<=sqrt(2X)`. For fixed `u` with `(u,dq)=1`, the congruence `uv=a (mod q)` is the single reduced class `v=a \bar u (mod q)`, while `(uv,d)=1` is equivalent to `(v,d)=1`. The inner `mu(v)` interval has length/scale `asymp X/u` and `log(X/u)asymp log X`; applying the SW estimate for `mu` with a spare `A+3` logarithmic powers gives
\[
\ll_A \frac{X/u}{(\log X)^{A+3}}\tau(d)^{O(1)}.
\]
Summing over `u<=sqrt(2X)` loses only `O(log X)`. The swapped half is identical and the diagonal `u=v` costs `O(X^{1/2+o(1)})`. Hence
\[
\boxed{\kappa=\mu*\mu\text{ satisfies Maynard's SW condition}.}
\]
Also `|\kappa(n)|<=\tau(n)`. For the dual theorem orientation one must include the Mellin twist, not only plain `kappa`. Choose the standard smooth Mellin separation with a **polylogarithmic** frequency cutoff `|t|<=L^C` (rapid decay after a fixed number of integrations by parts gives an arbitrary-log tail). In the hyperbola proof above, the inner sequence becomes `mu(v)(v/V)^{it}`. Abel summation against the maximal/dyadic SW estimate for `mu` costs `O(1+|t|)<=L^C`, absorbed by requesting spare logarithmic powers; the outer factor `(u/U)^{it}` has modulus one. Hence uniformly for every such Mellin mode,
\[
\boxed{\kappa(n)(n/M)^{it}\text{ satisfies Maynard SW}.}
\]
Thus `kappa` is an admissible SW-side coefficient after the same legal smooth separation, not merely in its untwisted form.

## Dual Maynard polygons
Write
\[
A=N^\alpha,\qquad M=N^\beta,\qquad F=N^{1-\beta}.
\]
The Route097/138 elimination for a SW factor of exponent `gamma` is
\[
22\alpha-5\gamma<9,\qquad 12\alpha+5\gamma<9
\]
with fixed positive margin and the same factorable reduced-modulus hypothesis.

### Orientation F (Route138)
Take the smooth `f` side as SW, `gamma=1-beta`:
\[
\boxed{22\alpha+5\beta<14,\qquad 12\alpha-5\beta<4.}
\]

### Orientation M (new dual orientation)
Take `kappa(m)` as the SW side, `gamma=beta`, and the separated smooth `f` weight as the arbitrary divisor-bounded side:
\[
\boxed{22\alpha-5\beta<9,\qquad 12\alpha+5\beta<9.}
\]

Thus the legal factorable-modulus discrepancy region is at least the **union** of these two fixed-margin polygons.

At `alpha=1/2` both orientations give exactly
\[
\boxed{2/5<\beta<3/5},
\]
so this duality does **not** extend the first square-root Route138 wall. For `1/2<alpha<9/17`, however, the two orientations give different wings and their union is strictly larger than either alone (except where they overlap). Each individual polygon becomes empty at `alpha=9/17`; at that endpoint their limiting beta values are respectively `8/17` and `9/17`.

## Scope guardrail
This remains a theorem only for the Maynard-factorable **reduced modulus discrepancy**. It does not delete a partial principal term, does not cover the nonfactorable modulus complement, and does not by itself extend the complete Route135 box. G347--G350 are the active hostile/source/anatomy audits for Route138 and should be used to certify or reject the theorem mapping before this dual polygon is promoted.

Primary source: `outputs/G127/sources/maynard_III/Uniform.tex`, definition `eq:SiegelWalfisz` and Proposition `prpstn:Zhang`.

Goldbach remains OPEN.


