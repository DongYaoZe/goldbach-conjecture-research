# G272 RESULT — pretentious / short-interval attack B

Date: 2026-08-30
Status: **NEGATIVE CERTIFICATE / NO LEGAL CLOSURE FOUND.** The audited pretentious and short-interval technology does not control the fixed-target centered obstruction left by Routes111/117/118/121. The first exact obstruction is already the isolated `q=1` two-Möbius slice; the newer almost-all/shift-averaged theorems do not remove it.

Let
\[
L=\log N,\qquad R=\exp((\log\log(3N))^3),
\]
with one fixed sufficiently large even `N` throughout.

## Verdict

The proposed pretentious/short-interval route **fails at theorem interface, not at bookkeeping**.

The inherited exact reductions leave fixed-target affine correlations containing
\[
\sum_a \mu(a)\mu(N-ba)W(a,b)
\tag{272.1}
\]
and, in selector coordinates,
\[
S_q(N)=\sum_{m<N/q}\mu(m)\Lambda(N-qm)
      =\sum_{dk+qm=N}\mu(d)\mu(m)\log k.
\tag{272.2}
\]
Route121 makes `q=1` an isolated selector atom: on a selector-retained additive share, every nonzero correction coefficient with `q>R` vanishes termwise. Hence any estimate stable under an ordinary smooth/dyadic `q` localization contains the fixed-target `q=1` hard slice
\[
T_1(N)=\sum_{dk+m=N\atop d>N^{1/2}L^{-B}}\mu(d)\mu(m)\log k
\tag{272.3}
\]
(up to the already-certified endpoint/Type-I errors). Further localization in `k`, when allowed, contains fixed-target additive two-Möbius correlations such as the `k=2` diagnostic recorded in Route121.

None of the primary theorems audited below is an **unweighted every-target theorem** for (272.1)--(272.3). Their cancellation comes instead from at least one of:

- averaging the short-interval location;
- averaging the additive shift(s);
- logarithmically averaging the main variable;
- averaging a common additive base variable `n` in a polynomial system;
- keeping affine coefficients fixed while the asymptotic parameter grows.

Those averaging variables are absent after fixing the Goldbach target `N`.

A second independent obstruction is that the selector itself is not multiplicative. For large `R`, Bertrand's postulate gives a prime `p` with `R/2<p<R`. Then
\[
\nu_R(2)=\nu_R(p)=-1,
\qquad
s_R(2p)=2p>R,
\qquad
\nu_R(2p)=0,
\]
so `nu_R(2p) != nu_R(2)nu_R(p)`. Thus one cannot apply a one-function pretentious theorem directly to `nu_R(N-p)`; reflection also does not turn it into a multiplicative function. Expanding `nu_R=c_R*mu` restores a genuine Möbius factor only by returning to (272.2), where the fixed-target second sign remains live.

## Averaging source

### 1. Matomaki--Radziwill short intervals

Theorem 1 of Matomaki--Radziwill (Ann. of Math. 183 (2016), pp.1015--1056; theorem on p.1016) compares a multiplicative function's short and long averages for **all but an explicitly bounded exceptional set of starting points `x in [X,2X]`**. It is uniform in the multiplicative function and interval length, but the source of cancellation is an average/exceptional-set statement in the interval location `x`.

For a fixed Goldbach target, the reflected interval location is prescribed by `N` and the other live variables. There is no theorem statement forcing that prescribed location outside the exceptional set. Partitioning (272.1) into short intervals therefore does not convert an almost-all-`x` theorem into an every-`N` estimate.

Their Theorem 2 is an all-interval bilinear theorem, but its geometry is a multiplicative product window `n_1 n_2` near `x`; it is not the additive affine relation `N-ba`.

### 2. Averaged Chowla

Matomaki--Radziwill--Tao, arXiv:1503.05121, Theorem 1.1, PDF p.2, proves a quantitative estimate after summing the **absolute value** of a Chowla correlation over shifts `h_1,...,h_k<=H`. For `k=2`, Theorem 1.2 explicitly leaves an exceptional set of shifts. Hence the averaging source is the shift parameter.

A fixed even `N` supplies one prescribed reflection/translation. A mean estimate over shifts cannot be specialized to that one shift without a new maximal/every-shift theorem.

The July-2026 improvement below remains shift-averaged.

### 3. Tao's logarithmically averaged Elliott theorem

Tao, Forum Math. Pi 4 (2016), Theorem 3, journal PDF pp.5--6, treats bounded multiplicative functions along two affine forms but concludes only a **logarithmically weighted** average. Its affine coefficients are theorem parameters: the nonpretentiousness parameter `A` must be sufficiently large depending on `a_1,a_2,b_1,b_2` and `epsilon`.

To encode a fixed-target reflection one needs a translation of size `N` (or an equivalent coefficient depending on `N`), while in the Route111 residual the dilation `b` may also vary up to about `N^{1/2}` times powers of `L`. The theorem supplies no uniformity allowing these affine parameters to grow with the asymptotic scale.

Even ignoring that coefficient issue, the conclusion has weight `1/n`. Tao explicitly states after Theorem 2, and again in Remark 6 after Corollary 5, that the corresponding unweighted `o(x)` statement is stronger and is not obtained by the logarithmic theorem. Summation by parts goes from a strong unweighted theorem to a logarithmic one, not conversely. Therefore logarithmic Elliott does not yield the required unweighted `o(N/L)` fixed-target estimate.

### 4. Higher short-interval uniformity / polynomial averages

Matomaki--Radziwill--Tao--Teravainen--Ziegler, Ann. of Math. 197 (2023), Theorem 1.10 (arXiv:2007.15644v3, PDF p.10), proves for fixed integer polynomials `P_i` with pairwise nonconstant differences
\[
\mathbb E_{m\in[X^\varepsilon]^r}
\left|\mathbb E_{n\le X}
\lambda(n+P_1(m))\cdots\lambda(n+P_k(m))\right|=o(1).
\tag{272.4}
\]
The common additive base variable `n` is averaged over a macroscopic interval.

There is no legal substitution turning `(a,N-ab)` into (272.4) while preserving fixed `N` and both live variables: setting the common base `n=N` collapses the `n` average to one point; setting `n=a` makes the second form have a coefficient depending on `b` times `n`; setting `n=N-ab` makes `a` a quotient. Thus the theorem's higher uniformity does not furnish the missing fixed-target bivariate estimate.

### 5. Menon 2026: current short-interval improvement

S. Menon, arXiv:2607.15574 (17 July 2026):

- Theorem 1.1, PDF p.2, gives for `q<=(log X)^B` an `L^2` estimate for `chi(n)lambda(n)` after integrating the short-interval starting point `x` over `[X,2X]`; the paper states the Liouville results carry analogously to Möbius.
- Theorem 1.3, PDF p.3, keeps the same `x`-averaged architecture for a general 1-bounded multiplicative function.
- Theorem 1.5, PDF p.3, improves averaged Chowla but still averages absolutely over the shifts `h_2,...,h_k<=H`.

So the newest improvement still has the wrong fixed-target quantifier.

It also has a separate modulus mismatch for the selector correction band. For every fixed `B`,
\[
(\log N)^B=\exp(B\log\log N)
=o\!\left(\exp((\log\log N)^3)\right)=R.
\tag{272.5}
\]
But every nonzero selector correction has `q>R`. Thus the character-twist range `q<=(log X)^B` cannot even reach the nontrivial correction moduli. This does not affect the more basic `q=1` obstruction, which already survives.

## Fixed-N audit

The following possible insertions were tested.

**Directly apply a pretentious theorem to `nu_R(N-p)`: illegal.** `nu_R` is nonmultiplicative, and reflection destroys the input format in any case.

**Expand `nu_R=c_R*mu` and apply a one-factor short-interval theorem to `mu(m)`: insufficient.** The live coefficient `Lambda(N-qm)`, or after convolution the second sign `mu(d)` under `dk+qm=N`, cannot be discarded. A theorem for the unweighted short mean of one Möbius factor does not control the same factor against this arithmetic coefficient.

**Apply a one-factor theorem to `mu(N-ba)` after changing variables:** insufficient. For fixed `b` this gives a progression/reflected interval, but it is weighted by `mu(a)`. The two signs have to be controlled jointly before absolute values.

**Average the shift and specialize afterward:** invalid. Averaged Chowla bounds an average of absolute correlations over shifts, hence proves statements for most shifts; it gives no bound for the one shift dictated by the fixed `N`.

**Use logarithmically averaged Elliott:** invalid for the desired conclusion. Its affine coefficients are fixed theorem parameters and its measure is logarithmic. The Route111/121 target has growing translation `N` and needs an unweighted every-target estimate.

**Use 2023 polynomial/Gowers uniformity:** invalid map. The theorem averages a common additive shift `n`; the Goldbach target fixes precisely the common translation one would need to average.

**Exploit the selector's `q` average:** cannot remove the retained-share `q=1` atom. Route121 proves the correction band vanishes termwise on retained shares, and smooth `q` localization isolates `q=1`.

Thus the fixed-`N` quantifier is fatal at the first exact two-sign residual, not merely at a later endpoint.

## Quantitative ledger

The inherited scales are
\[
R=\exp((\log\log(3N))^3)=N^{o(1)},
\qquad
Q_A=\exp(O_A((\log\log N)^4))=N^{o(1)},
\]
with selector support `q=1` or `R<q<=Q_A`. For such `q`, `X_q=N/q=N^{1-o(1)}`. Route118 already removes the actual-modulus Type-I range
\[
\frac d{(d,q)}\le X_q^{1/2}(\log X_q)^{-B}.
\]
The survivor must be bounded by `o(N/L)` in the fixed target `N`.

For Route111, after the square-root collar, one may schematically take
\[
2\le b\le N^{1/2}L^{B_0},
\qquad
a>N^{1/2}L^{-B_0},
\qquad ab<N,
\]
with weight `log b`.

A one-factor short-interval estimate is useless once the other Möbius sign is made an arbitrary bounded coefficient. On an `a`-block `I` of length `H`, Cauchy/triangle gives only
\[
\left|\sum_{a\in I}\mu(a)\mu(N-ba)\right|
\le H.
\tag{272.6}
\]
Even granting perfect knowledge of the unweighted short mean of either factor does not improve (272.6). Summing the resulting trivial lengths over the outer slopes gives the scale
\[
\sum_{b\le N^{1/2}L^{B_0}}(\log b)\frac Nb
\ll N L^2,
\tag{272.7}
\]
so an early absolute-value step loses far more than the required `o(N/L)` target. The missing saving must therefore be genuinely two-sign and pre-absolute-value.

The current quantitative averaged-Chowla theorem of Menon (Theorem 1.5) has normalized loss
\[
\ll_k \frac{\log\log H}{\log H}
       +\frac{(\log\log X)^2}{\log X}.
\tag{272.8}
\]
For `H,X` of polynomial size in `N`, this is of order at least poly-`loglog N` divided by `L`, and it still holds only after averaging the shifts. It is therefore not an every-target `o(1/L)` input even before accounting for the outer `log b` weight.

Menon's character-twist uniformity `q<=(log X)^B` also misses all nonzero selector corrections by (272.5).

## Primary-source ledger

1. **K. Matomaki and M. Radziwill**, *Multiplicative functions in short intervals*, Annals of Mathematics **183** (2016), 1015--1056, DOI 10.4007/annals.2016.183.3.6. Theorem 1, p.1016: short-vs-long mean for multiplicative `f`, with explicit exceptional set of interval locations `x`; uniform in `h,delta,f`. Theorem 2, p.1016: all-interval bilinear product-window statement. **Used for:** identifying the almost-all-location quantifier and rejecting the product-window geometry for `N-ba`.

2. **K. Matomaki, M. Radziwill, T. Tao**, *An averaged form of Chowla's conjecture*, arXiv:1503.05121. Theorem 1.1, PDF p.2: absolute correlations averaged over shift tuples, quantitative loss `loglog H/log H + (log X)^(-1/3000)`. Theorem 1.2, PDF p.2: explicit exceptional set of shifts in the two-point case. **Used for:** proving that this route supplies most-shift, not prescribed-shift, cancellation.

3. **T. Tao**, *The logarithmically averaged Chowla and Elliott conjectures for two-point correlations*, Forum of Mathematics, Pi **4** (2016), e8, DOI 10.1017/fmp.2016.6. Theorem 2, journal PDF p.3: logarithmically averaged two-point Chowla for fixed affine coefficients. Theorem 3, pp.5--6: nonasymptotic logarithmic Elliott for bounded multiplicative functions, with parameter `A` depending on the affine coefficients. Corollary 5 / Remark 6, pp.6--7: logarithmic asymptotic form and explicit contrast with the stronger unweighted corrected Elliott conjecture. **Used for:** fixed-coefficient and logarithmic-measure no-go.

4. **K. Matomaki, M. Radziwill, T. Tao, J. Teravainen, T. Ziegler**, *Higher uniformity of bounded multiplicative functions in short intervals on average*, Annals of Mathematics **197** (2023), 739--857; arXiv:2007.15644v3. Theorem 1.10, PDF p.10: polynomial Liouville averages with multivariate polynomial parameter but a macroscopic common additive average `n<=X`, fixed polynomial system. **Used for:** rejecting the attempted fixed-target bivariate polynomial substitution.

5. **S. Menon**, *Improved bounds for multiplicative functions in almost all short intervals*, arXiv:2607.15574, 17 July 2026. Theorem 1.1, PDF p.2: `x`-averaged `L^2` short-interval bound for `chi lambda`, `q<=(log X)^B`; Theorem 1.3, p.3: general 1-bounded multiplicative function, still `x`-averaged; Theorem 1.5, p.3: improved Chowla estimate averaged over shifts. **Used for:** checking the newest available MR-method improvement and recording both the fixed-target and selector-modulus mismatch.

No theorem above was treated as uniform in parameters beyond what its primary statement provides.

## Reusable statement

### Fixed-target pretentious/short-interval no-go lemma for the centered selector core

Let a proof reduce the centered Goldbach error, after already-certified endpoint and Type-I deletions, to an aggregate containing the Route121 isolated selector atom
\[
\mathcal T_1(N)
=\sum_{dk+m=N\atop d>D(N)}\mu(d)\mu(m)\log k,
\qquad D(N)=N^{1/2}(\log N)^{-O(1)},
\]
for every sufficiently large fixed even `N`.

Then the following inputs, separately or in combination, do **not** by themselves imply `mathcal T_1(N)=o(N/log N)` for every such `N`:

1. one-variable multiplicative-function estimates valid for almost all short-interval locations;
2. Chowla estimates averaged over additive shifts;
3. logarithmically averaged two-point Elliott/Chowla estimates with affine coefficients fixed as the asymptotic parameter grows;
4. short-interval Gowers/polynomial-uniformity estimates whose theorem statement averages a common additive base variable;
5. selector-`q` cancellation that is uniform under ordinary localization, because the support gap isolates `q=1`.

Reason: after fixing `N`, none of (1)--(4) supplies an averaging variable that ranges over the prescribed translation in `mathcal T_1(N)`, while (5) cannot cancel the atom on selector-retained shares. Taking absolute values to force a one-variable theorem into the two-sign sum yields only the trivial block bound (272.6), quantitatively incompatible with `o(N/log N)`.

Therefore a successful continuation needs a **new every-target, unweighted, two-sign theorem** for a fixed affine/reflected Möbius correlation (or a new exact algebraic recombination that removes that core before localization). Merely strengthening almost-all short-interval decay without changing the quantifiers does not address the obstruction.

## Goldbach

**OPEN.** This child certifies a theorem-interface no-go for the assigned pretentious/short-interval attack; it does not prove or disprove Goldbach's conjecture.
