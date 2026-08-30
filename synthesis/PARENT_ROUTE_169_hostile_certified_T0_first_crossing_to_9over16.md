# PARENT_ROUTE_169 — hostile-certified T0 first-crossing deletion through beta < 9/16

Date: 2026-08-30
Status: **HOSTILE-CERTIFIED primitive-squarefree H5 component theorem. Goldbach OPEN.**

This route promotes the G395 random-permutation first-crossing selector after two independent blind reconstructions, G400 and G401.

## 1. Exact selector
For squarefree
\[
u=\prod p_i,
\]
choose a uniformly random permutation of its prime factors and stop at the first prefix `d` whose product exceeds a fixed threshold `Y`; put `e=u/d`. For `s=omega(d)`,
\[
\lambda_Y(d,e)
=\frac{c_Y(d)}{s\binom{s+\omega(e)}s},
\qquad
c_Y(d)=\#\{p\mid d:d/p\le Y<d\}.
\]
These rational weights form an exact deterministic partition of unity. After fixing `s`, the coefficient separates into a `d`-only factor and an `e`-only factor; on squarefree support `kappa(u)=kappa(d)kappa(e)`. G401 also gives the equivalent Beta-integral separabilization.

## 2. Symmetric threshold and theorem range
On the Route162 primitive-squarefree T0 core put
\[
a=3\beta-\frac32,
\qquad P^+(u)\le N^{a+o(1)}.
\]
Choose
\[
\boxed{Y=N^{3/4-\beta}}.
\]
Every first-crossing factor pair satisfies
\[
N^{3/4-\beta-o(1)}<d,e
\le N^{2\beta-3/4+o(1)}.
\]
Split the dyadic factor cells at exponent `beta/2` and use the two asymmetric Fouvry--Shparlinski Lemma-2.4 orientations. The complete nonzero root obeys
\[
\boxed{\mathcal T_{T0}(N)\ll N^{\beta+7/16+o(1)}}.
\]
Hence the strict fixed-margin range is
\[
\boxed{\frac{10}{19}<\beta<\frac9{16}}.
\]
The raw margin is `9/16-beta`.

All exact Route125 smooth-weight, coprimality, frequency, fixed-target, and Route156 numerator-descent ledgers survive; G400 and G401 reconstructed them independently.

## 3. Sharpness for the current bilinear architecture
At
\[
\beta=\frac9{16}
\]
the selected factor interval lands exactly on the strict FS theorem boundaries. More strongly, for every fixed `beta>9/16`, T0 contains squarefree fibers with three nearly equal primes of exponent `beta/3`; every proper nontrivial divisor has exponent approximately `beta/3` or `2beta/3`, while
\[
\beta/3<a,
\qquad 2\beta/3>b:=3/2-2\beta.
\]
Thus such fibers contain **no divisor in the current Route153 bilinear FS good interval**. No different first-crossing threshold or divisor-selector using only the existing Route153 bilinear interfaces can cover all T0 beyond `9/16`.

A freeze-one-factor application of the currently certified FS estimates is already supercritical at the wall. Crossing `9/16` therefore requires genuinely new multilinear arithmetic input, not further threshold optimization.

## 4. Consequence
In the first post-BC strip
\[
10/19<\beta<15/28,
\]
Route162 had T0 as the only primitive-squarefree no-good survivor. Route169 therefore closes that entire primitive-squarefree no-good root strip, modulo fixed theorem-boundary collars and the separately handled zero/principal interfaces.

For `beta>15/28`, T0 itself remains deleted through `beta<9/16`, but U1/M1/M2 and other Route162 survivor shapes remain separate.

## 5. Provenance
- G395 RESULT SHA-256: `b51a3733cf3378deb25146d4c83c887c5a719a577f6caeecb18919fe4ebfb719`.
- G400 blind hostile RESULT SHA-256: `b28be4998b92fb8d04302a1b46179d9ed70c33ddea3cee9210adc43c138e5758`.
- G401 blind maximality RESULT SHA-256: `76e30b888a5add986d902d2d603d47289a0c3f1a62cbc614e40a1e3d12e66a16`.

**Goldbach remains OPEN.**
