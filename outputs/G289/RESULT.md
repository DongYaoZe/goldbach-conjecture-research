# G289 RESULT — BV/BDH with convolution coefficients

## Verdict

**NO DIRECT CLOSURE, but a reusable theorem interface is obtained.**

The audited Bombieri–Vinogradov / Barban–Davenport–Halberstam / dispersion theorems are strong enough, quantitatively, for ordinary Vaughan/Heath–Brown multiplicative-convolution pieces. They include classical convolution stability, highly unbalanced convolutions beyond the square-root barrier, uniform-residue Type-II estimates, BDH second moments, and triply well-factorable modulus weights.

However, none of the exact primary-source statements accepts the surviving Route111/117/121 coefficient geometry

\[
\mathcal H(N_0)
 \sim \sum_{a,b}w(a,b;N_0)\,\mu(a)\mu(N_0-ab)\log b
\]

for one fixed even target `N0`. The obstruction is **not simply that `N0` is fixed**: Maynard's Type-II estimates are uniform in the reduced residue class, and Lichtman's Theorem 1.7 explicitly permits residues as large as `x^(1+eps)`, so a Goldbach-sized residue `a=N0` can be legal when `x~N0`.

The actual mismatch is that the second Möbius sign is tied to the affine complement. If one sets `m=N0-ab`, then `m≡N0 (mod b)` but the remaining coefficient becomes

\[
\mu(m)\mu((N_0-m)/b),
\]

which depends on the modulus/slope `b`. The primary theorems require fixed coefficient sequences before the modulus average. Cauchy/BDH does not repair this: it creates off-diagonal two-Möbius correlations. Well-factorability is a property of the **modulus weight** `lambda_q`, not a mechanism for factorizing the quotient-dependent coefficient. The selector-localized `q=1` atom has no modulus averaging source at all.

Therefore the first unsupported object remains the fixed-target affine two-Möbius correlation (or an equivalent `q=1` slice retaining both Möbius signs). **Goldbach remains open.**

## Averaging source

The audited theorems obtain cancellation from the following genuine averages:

| Source | Averaging variable | What is averaged |
|---|---|---|
| Motohashi 1976, Thm. 1 | modulus `q` | maximal AP discrepancy of a fixed arithmetic function; stable under multiplicative convolution |
| Fouvry–Radziwiłł 2018, Cor. 1.1 | dyadic modulus `q~Q` | absolute discrepancies for `alpha_m beta_n` in `mn≡a (mod q)` |
| Wright 2026 | dyadic modulus `q~Q` | same multiplicative-convolution discrepancy with improved unbalanced ranges |
| Maynard 2020, Prop. 5.1–5.3 | factorized moduli (`q,r` or `q1,q2,q3`) | Type-II discrepancies, with strong residue uniformity |
| Maynard 2020, Lemma 10.7 | `q` and all reduced residue classes `b mod q` in `L^2` | BDH second moment for one fixed SW sequence |
| Lichtman 2023, Thm. 1.7 / Prop. 3.1 | modulus `q` with signed triply well-factorable weight `lambda_q` | prime or multiplicative-convolution AP discrepancy |

For the Route111/121 hard slice, neither of the obvious identifications preserves this interface:

1. **Use `b` as modulus.** Then `m=N0-ab` is in the fixed residue `N0 mod b`, but the coefficient `mu((N0-m)/b)` varies with `b`.
2. **Use `ab` as product variable.** Then the other sign is `mu(N0-ab)`, an additive reflection of the product rather than a separated multiplicative coefficient.
3. **Localize to `q=1`.** All modulus averaging disappears, yet this atom already contains the fixed-target two-Möbius core.

Thus the theorem-side averaging variables are real and useful for the ordinary convolution pieces, but they do not supply the missing average for the signed affine core.

## Fixed-N audit

Use `N0` for the fixed Goldbach target and `x` for a theorem's summation/product scale.

### Motohashi

Theorem 1 allows a fixed reduced residue in property `(C)` and does not average a target. Fixed `N0` is therefore not intrinsically forbidden. But the theorem requires fixed arithmetic functions `f,g` satisfying its growth, character-cancellation, and BV properties; the reflected sign cannot be placed in a Dirichlet-convolution slot without becoming target/modulus dependent.

### Fouvry–Radziwiłł

Corollary 1.1 fixes the residue `a`, but in its strongest useful cases requires `|a|<=x/12` (and in one case much smaller). Thus the natural substitution `a=N0` with `x~N0` is already illegal. Independently, `mu(N0-ab)` is not one of the fixed separated coefficient sequences.

### Wright

The 2026 improvement keeps the same basic coefficient geometry. Its improved convolution corollary still requires `|a|<=X/12` in the main cases; its dispersion theorem allows `|a|<=X/3`. Hence `a=N0~X` is not directly admissible, and the reflected-sign mismatch remains.

### Maynard

Proposition 5.1 contains `sup_(a,qr)=1`; therefore a fixed `N0` is completely acceptable as a **reduced residue class**, with no average over `N0`. This is the clearest evidence that “fixed target” alone is not the obstruction.

Lemma 10.7 is likewise uniform over every reduced residue class, but it requires one fixed SW sequence `alpha_n`. After `m=N0-ab`, the coefficient `mu(m)mu((N0-m)/b)` changes with modulus `b`, so the lemma cannot be applied.

### Lichtman

Theorem 1.7 is decisive. In its large-residue form,

\[
\sup_{0<|a|<x^{1+\varepsilon}}
\sum_{q\le x^{\vartheta_1}\atop(a,q)=1}\lambda_q
\left(\pi(x;q,a)-\frac{\pi(x)}{\phi(q)}\right)
\ll_{A,\varepsilon}x(\log x)^{-A},
\]

where

\[
\vartheta_1=\frac{5-\theta}{8}-\varepsilon.
\]

With the Kim–Sarnak input `theta<=7/32`, this gives `vartheta_1=153/256-eps≈0.597-eps`. Thus a Goldbach-sized `a=N0` with `x~N0` is explicitly within the residue uniformity.

So fixed `N0` can be legal. What remains illegal is the modulus/quotient-dependent second Möbius coefficient.

### Primitive versus nonprimitive residues

Every theorem used here is stated for reduced residue classes: `(a,q)=1` or the corresponding factorized-modulus condition. They do not, as stated, furnish a nonprimitive-residue version. Motohashi's p. 274 remark that an imprimitive-character obstacle disappears concerns the proof mechanism, not a change to the final reduced-residue hypothesis.

In applications one may sometimes split by `d=(q,N0)` and treat the resulting divisibility conditions separately, but that is additional work, not part of these theorem statements. This issue cannot be the decisive G289 obstruction because the selector's `q=1` atom is already primitive and already contains the hard fixed-target correlation.

## Quantitative ledger

Let `L=log N0`. The target is an error `o(N0/L)`.

### Ordinary legal convolution blocks

Suppose an exact Vaughan/HB decomposition produces a dyadic term of product scale `X~N0` which genuinely has the form

\[
D(a;q)=
\sum_{m\sim M,n\sim N_s}\alpha_m\beta_n
\left(1_{mn\equiv a(q)}-\frac{1_{(mn,q)=1}}{\phi(q)}\right),
\]

where `alpha,beta` are fixed before the modulus sum, divisor-bounded, and one has the required SW hypothesis.

The primary theorems below give `O_A(X L^{-A})` errors with arbitrary `A` in their legal parameter ranges. Even allowing conservatively

- `O(L^2)` dyadic boxes,
- one extra `O(L)` from a logarithmic coefficient / partial summation,
- `O(L^C0)` from bounded combinatorial divisor coefficients,

the total is

\[
O\bigl(N_0 L^{-A+C_0+3}\bigr).
\]

Choosing `A>C0+4` gives `o(N0/L)`. Hence **the log-saving ledger closes whenever the coefficient interface closes**.

### Motohashi 1976

Classical BV range: property `(C)` uses

\[
q < x^{1/2}(\log x)^{-B},
\]

with maximal `y` and reduced residue. Theorem 1 preserves this property under multiplicative convolution, assuming both factors satisfy the growth / small-conductor / BV hypotheses. Quantitatively sufficient for any already-classical Type-I/II convolution block.

### Fouvry–Radziwiłł 2018, Corollary 1.1, printed p. 3

For `X~M N_s`, divisor-bounded `alpha,beta`, `beta` SW:

- unbalanced case (i):
  `exp((log X)^eps) <= N_s <= Q^(-11/12) X^(17/36-eps)`, `|a|<=X/12`;
- case (ii):
  `N_s<=X^(7/90-eps)`, `Q<=X^(53/105-eps)`, `|a|<=X/12`;
- case (iii):
  `N_s<=X^(101/630-eps)`, same `Q` exponent and very small residue.

For tiny `N_s`, case (i) reaches `Q<=X^(1/2+1/66-O(eps))`.

No smooth-modulus assumption and no exceptional modulus deletion occur in the corollary. The restrictions are on the short SW factor, divisor bounds, and residue magnitude.

### Wright 2026, local source arXiv:2604.25177

Same divisor-bounded / one-SW-factor interface, with improved ranges including

\[
N_s\le Q^{-33/28}X^{17/28-\varepsilon}
\]

in the first case and `Q<=X^(45/89-eps)` in the wider second/third cases. The raw dispersion theorem assumes `M>Q(MN_s)^eps`, `M>N_s>D^10`, and `|a|<=X/3`.

This improves the unbalanced quantitative region but not the fixed-target coefficient interface.

### Maynard 2020, Proposition 5.1, printed p. 8

With `QR=x^(1/2+delta)`, `NM~x`,

\[
x^{6\delta}L^C\le R\le x^{1/10-3\delta}L^{-C},
\]
\[
Qx^{2\delta}L^C\le N\le x^{1/2-3\delta}L^{-C},
\]

and divisor-bounded coefficients with one SW factor, the double modulus average with a supremum over reduced residues is `O_A(xL^{-A})`.

Propositions 5.2 and 5.3 cover further factorized-modulus windows. The paper explicitly notes that Props. 5.1–5.2 do not by themselves handle a fully balanced `N,M~x^(1/2)` convolution; Prop. 5.3 imposes additional residue structure.

The modulus condition is “has conveniently sized factors,” not “smooth modulus.” No exceptional modulus set is removed in these propositions.

### Maynard 2020, Lemma 10.7, printed p. 27

For one SW sequence `alpha_n`, `|alpha_n|<=tau(n)^B`, and

\[
Q<N(\log N)^{-C(A,B)},
\]

\[
\sum_{q\le Q}\tau(q)^B\sum_{b\bmod q\atop(b,q)=1}
\left|\sum_{n\sim N}\alpha_n
\left(1_{n\equiv b(q)}-\frac{1_{(n,q)=1}}{\phi(q)}\right)\right|^2
\ll_{A,B}N^2(\log N)^{-A}.
\]

After a *legal* Cauchy step this would still give arbitrary logarithmic saving. In G289, however, Cauchy produces off-diagonal two-Möbius correlations rather than this one-sequence discrepancy, so the lemma's numerical strength is unavailable.

### Lichtman 2023, Theorem 1.7 p. 4 / Proposition 3.1 p. 9

A modulus weight `lambda_q` is triply well-factorable if for every `Q=Q1Q2Q3` it admits a convolution factorization into 1-bounded sequences supported at the three corresponding levels.

Proposition 3.1 takes `NM~x`,

\[
x^\varepsilon\le N\le x^{1/3+\varepsilon},
\]

one divisor-bounded SW coefficient supported on `P^-(n)>=z0`, and

\[
Q\le x^\vartheta,\qquad
\vartheta=
\min\!\left(
\frac{5-4\theta}{8-6\theta},
\frac{5-\alpha\theta}{8}
\right)-50\varepsilon,
\]

uniformly for `|a|<x^alpha`. It yields `O_A(xL^{-A})` for the signed triply-well-factorable modulus-weighted multiplicative discrepancy.

Theorem 1.7 then gives the prime distribution form, including the `|a|<x^(1+eps)` regime described above.

Again: factorability belongs to `lambda_q`; it does not make `mu((N0-m)/q)` an admissible coefficient.

## Primary-source ledger

| Primary source | Exact result checked | Uniformity / residue | Coefficients / weights | Modulus / length restrictions | G289 use |
|---|---|---|---|---|---|
| Y. Motohashi, *An Induction Principle for the Generalization of Bombieri's Prime Number Theorem*, Proc. Japan Acad. 52 (1976), pp. 273–275 | Theorem 1, p. 273; imprimitive-character proof remark p. 274 | maximal over reduced residue `l`, `q<x^(1/2)L^-B` | fixed arithmetic functions satisfying divisor growth, small-conductor character cancellation, and BV property `(C)` | classical BV | **Positive** convolution closure; **no** reflected target-dependent coefficient |
| É. Fouvry–M. Radziwiłł, arXiv:1811.08672 | Definition 1; Corollary 1.1, printed p. 3 | fixed reduced `a`; main cases require `|a|<=x/12` | divisor-bounded `alpha,beta`; one SW | unbalanced short factor; `Q` up to `x^(1/2+1/66-o(1))` in extreme range | **Positive** unbalanced convolution theorem; **no** `a=N0~x`, no reflected sign |
| J. Maynard, arXiv:2006.08250 | Proposition 5.1 p. 8; Props. 5.2–5.3 p. 9; Lemma 10.7 p. 27 | Prop. 5.1 has supremum over all reduced residues; BDH sums all reduced residues | divisor-bounded coefficients, one SW; BDH one fixed SW sequence | factorized moduli; BDH `Q<N/L^C` | **Positive** fixed-residue and `L^2` interfaces; **no** modulus-dependent quotient coefficient |
| J. D. Lichtman, arXiv:2309.08522 | Defs. 1.3–1.4 p. 3; Theorem 1.7 p. 4; Proposition 3.1 p. 9 | Thm. 1.7 has `|a|<x^(1+eps)` at level `(5-theta)/8-eps` | triply well-factorable **modulus weight**; Prop. 3.1 divisor-bounded coefficients with one SW rough factor | level `153/256-eps` with current `theta<=7/32` in large-residue prime form | **Decisive positive fixed-N audit**; still **no** affine two-Möbius coefficient |
| T. Wright, arXiv:2604.25177 (local primary TeX) | improved unbalanced-convolution corollary and dispersion theorem in source | fixed reduced residue; `|a|<=X/12` in main corollary, `<=X/3` in dispersion theorem | divisor-bounded `alpha,beta`, one SW | improves short-factor exponents and `Q<=X^(45/89-eps)` in wider cases | Better quantitative near-miss; same structural mismatch |

### Source fingerprints used

- Motohashi PDF: `c07db13f6ae4750e8fff4fb7122f2a44374669ca484cafd1151b4b3e370f096c`
- Fouvry–Radziwiłł TeX: `6206814742ed079d75742556d0a214f3e8db97419aa813d4c0cb4e6acb052cb7`
- Maynard source tar: `c7ad67993081a9901ae8c7a6c2d6641afab3b3e645bb1dbf2cdfcb73f0550af0`
- Lichtman source tar: `a9ddb5eb9b402aa9b934dfdf5cf8f347bea64dbd2c82b6dd58299ac144a8425f`
- Wright TeX: `c6a06c2815985f94bb9eafdac9cd02242aced193cf3dd6fa7073bd679db28d7f`

## Reusable statement

> ### G289 multiplicative-convolution BV/dispersion interface
>
> Let `N0` be the fixed Goldbach target. After exact algebra, suppose a dyadic term is literally
> \[
> \sum_{m\sim M,n\sim N_s}\alpha_m\beta_n
> \left(1_{mn\equiv a(q)}-\frac{1_{(mn,q)=1}}{\phi(q)}\right),
> \]
> with `alpha,beta` fixed independently of the modulus/residue, divisor-bounded, and with the required Siegel–Walfisz factor. Then:
>
> 1. Motohashi Theorem 1 may be used to propagate classical BV through genuine Dirichlet convolutions satisfying his hypotheses.
> 2. Maynard Propositions 5.1–5.3 may be used in their exact factorized-modulus/length ranges; Proposition 5.1 permits an arbitrary fixed reduced residue, so fixing `N0` is allowed when it appears only as that residue.
> 3. Fouvry–Radziwiłł Corollary 1.1 and Wright 2026 may be used for highly unbalanced multiplicative convolutions in their exact short-factor and residue ranges.
> 4. Lichtman Proposition 3.1 / Theorem 1.7 may be used with a triply well-factorable modulus weight; its large-residue form allows a Goldbach-sized fixed residue `a=N0` when `x~N0`.
> 5. Their arbitrary log-power savings are enough to survive any fixed/polylogarithmic Vaughan/HB/dyadic bookkeeping and reach `o(N0/log N0)`.
>
> **Do not invoke this interface** if a coefficient has the form `mu(N0-mn)` or `mu((N0-m)/q)`, because that coefficient depends on the affine complement and/or the modulus. Do not replace the signed aggregate by absolute values or Cauchy unless the resulting off-diagonal correlation is itself covered by an exact theorem. Do not claim a modulus-average theorem controls an isolated `q=1` atom.

The current Route111/121 core violates the boldface exclusion. A theorem that would actually close it must supply a genuinely fixed-target two-Möbius/affine-correlation estimate (or an equivalent signed dispersion theorem that keeps both Möbius signs coupled) with enough uniformity to survive the selector and the unbalanced sectors.

## Goldbach OPEN

**The Goldbach conjecture remains OPEN.** G289 proves no new Goldbach theorem. It supplies a precise positive interface for legal multiplicative-convolution BV/BDH/dispersion inputs and a no-go certificate for applying those existing inputs directly to the surviving fixed-target affine two-Möbius obstruction.
