# G330 RESULT — no current matched-moving-shift theorem; exact fixed-reflection interface

**Status:** source-audited negative theorem map with two exact structural lemmas. Among the requested primary-literature families audited through 2026-08-30, no published theorem was found that controls the Route131 matched-moving-shift family at the needed fixed-`N` scale. The closest results separately achieve the polylogarithmic shift scale, the correct `L^1` parameter norm, or genuine same-`h` prime motion, but none simultaneously has the fixed reflection, two selector signs, two von-Mangoldt factors, and every-fixed-`N` quantifier. Goldbach remains **OPEN**.

Let

\[
C_h(N):=
\sum_y
\nu_R(y)\nu_R(y+h)
\Lambda(N-y)\Lambda(N-y-h),
\qquad
\nu_R(n)=\mu(n)1_{s_R(n)\le R}.
\tag{330.1}
\]

Route131 seeks, for some fixed `eta>0` and useful polylogarithmic/small-power `H`, a bound of the shape

\[
\boxed{
\sum_{1\le h<H}|C_h(N)|
\ll \frac{NH}{(\log N)^{2+\eta}}
}
\tag{330.2}
\]

uniformly for every sufficiently large fixed even `N` (Route131 uses the slightly more specific exponent `2+2 delta`).

## 1. Reusable exact interface lemma: L1 in h means arbitrary h signs

For every finite real family `C_h`,

\[
\boxed{
\sum_h|C_h|
=\max_{\varepsilon_h\in\{-1,1\}}\sum_h\varepsilon_h C_h
=\sup_{|\xi_h|\le1}\left|\sum_h\xi_h C_h\right|.
}
\tag{330.3}
\]

Thus the exact linearized theorem sufficient for Route131 is

\[
\boxed{
\sup_{|\xi_h|\le1}
\left|
\sum_{h<H}\xi_h
\sum_y
\nu_R(y)\nu_R(y+h)
\Lambda(N-y)\Lambda(N-y-h)
\right|
\ll \frac{NH}{(\log N)^{2+\eta}}.
}
\tag{330.4}
\]

A result for one fixed weight in `h`—even a natural Fejér or triangular weight—is strictly weaker and cannot be converted to (330.2) formally. `CHECKER.py` exhaustively verifies (330.3) on a finite exact test family.

## 2. Reusable exact geometry lemma: the fixed reflection is degenerate

The four affine forms in `(y,h)` are

\[
y,\qquad y+h,\qquad N-y,\qquad N-y-h.
\tag{330.5}
\]

Their nonconstant direction vectors are

\[
(1,0),\qquad(1,1),\qquad(-1,0),\qquad(-1,-1),
\tag{330.6}
\]

so

\[
\boxed{(-1,0)=-(1,0),\qquad(-1,-1)=-(1,1).}
\tag{330.7}
\]

Hence the target fails every theorem hypothesis requiring pairwise rationally independent nonconstant parts / the usual nondegenerate finite-complexity linear-form system. This failure is invariant under invertible affine reparameterization because directions transform linearly. The checker verifies the determinant-zero pairs after every invertible integer 2x2 transformation with entries in `[-2,2]`.

Equivalently, putting `n=N-y-h` gives

\[
C_h(N)=\sum_n
\Lambda(n)\Lambda(n+h)
\nu_R(N-n)\nu_R(N-n-h),
\tag{330.8}
\]

so the prime pair has long-base direction `+n` while the selector pair has direction `-n`. This is not a common-base polynomial progression `n+P_i(h)`.

A second exact hypothesis mismatch is that `nu_R` is not multiplicative. For example at `R=10`,

\[
\nu_{10}(5)=\nu_{10}(7)=-1,
\qquad
\nu_{10}(35)=0.
\tag{330.9}
\]

Thus “arbitrary nonpretentious multiplicative function” extensions cannot accept `nu_R` directly.

## 3. Closest primary theorem: Lichtman–Teräväinen 2022

J. D. Lichtman and J. Teräväinen,
**On the Hardy–Littlewood–Chowla conjecture on average**, Forum Math. Sigma 10 (2022), e57, DOI `10.1017/fms.2022.54`, arXiv:2111.08912v3.

**Theorem 1.2, PDF/article p.2.** For fixed distinct shifts `h_2,...,h_k,a_1,...,a_l`, it averages only `h_1` and, when

\[
(\log X)^{l+\varepsilon}\le H\le\exp((\log X)^a),
\]

proves

\[
\sum_{h_1\le H}
\left|
\sum_{n\le X}
\prod_{i=1}^{k}\mu(n+h_i)
\prod_{j=1}^{l}\Lambda(n+a_j)
\right|
\ll
HX\frac{\log\log H}{\log H}.
\tag{330.10}
\]

The theorem also has a quantitative almost-all version in the polylogarithmic range.

**Why it does not couple (330.1):** every prime shift `a_j` is fixed while `h_1` moves. The theorem does not permit `a_j=h_1`; its moving parameter therefore cannot move the prime pair and selector pair simultaneously. Moreover `nu_R` is not directly an allowed multiplicative input. Finally, for `H=(log N)^K`, the gain `loglog H/log H` is only of iterated-log size and is far weaker than the fixed `log^{-2-eta}N` saving in (330.2).

**Verdict:** closest polylog-`H` mixed result; **not applicable**.

## 4. Best theorem with the correct parameter-L1 architecture: MRTTZ 2023

K. Matomäki, M. Radziwiłł, T. Tao, J. Teräväinen, T. Ziegler,
**Higher uniformity of bounded multiplicative functions in short intervals on average**, Ann. of Math. (2) 197 (2023), 739–857, DOI `10.4007/annals.2023.197.2.3`, arXiv:2007.15644v3.

**Theorem 1.10, PDF p.10.** For fixed polynomial shifts `P_i(m)` with pairwise nonconstant differences,

\[
\mathbb E_{\mathbf m\in[X^\varepsilon]^r}
\left|
\mathbb E_{n\le X}
\prod_i\lambda(n+P_i(\mathbf m))
\right|=o(1).
\tag{330.11}
\]

**Theorem 1.12, PDF p.11.** The mixed form allows one Liouville factor and several von-Mangoldt factors in the same common-base polynomial progression:

\[
\mathbb E_{\mathbf m\in[X^\varepsilon]^r}
\left|
\mathbb E_{n\le X}
\lambda(n+P_1(\mathbf m))
\prod_{i=2}^{k}\Lambda(n+P_i(\mathbf m))
\right|=o(1).
\tag{330.12}
\]

This is genuinely close because the absolute value is *inside* the parameter average; the proof can linearize it using bounded parameter coefficients, matching the norm demanded by (330.3).

**Exact mismatch:** one Liouville sign rather than a selector pair; common long-base coefficient `+1` in every `n+P_i(m)` rather than the `+,+,-,-` reflected directions (330.6); parameter size `X^epsilon`, not polylog; qualitative `o(1)`, not the required log-power saving.

**Verdict:** closest audited result to the correct `h`-norm; **fixed-reflection geometry is outside the theorem**.

## 5. A genuine same-h mixed theorem exists, but only for one fixed h-weight

K. Matomäki, M. Radziwiłł, T. Tao,
**Fourier uniformity of bounded multiplicative functions in short intervals on average**, Invent. Math. 220 (2020), arXiv:1812.01224.

**Corollary 1.3, PDF p.4** gives, for `H=X^theta` with fixed arbitrarily small `theta>0`, a cancellation result of the form

\[
\sum_{|h|\le H}
\left(1-\frac{|h|}{H}\right)
\sum_{n\le X}\lambda(n)\Lambda(n+h)\Lambda(n+2h)
=o(HX).
\tag{330.13}
\]

Here the same `h` truly moves the prime forms, so this rules out the overly broad statement that “no mixed same-h theorem exists.” But (330.13) has one Liouville sign, common-base geometry, fixed-power `H`, and only one prescribed Fejér coefficient sequence in `h`. By (330.3), it is not an `L^1_h` theorem.

**Verdict:** genuine same-`h` coupling, but not the Route131 norm or geometry.

## 6. Pure shifted-pair theorems cannot be multiplied together

### Pure Chowla

K. Matomäki, M. Radziwiłł, T. Tao,
**An averaged form of Chowla's conjecture**, Algebra & Number Theory 9 (2015), 2167–2196, arXiv:1503.05121v3.

**Theorem 1.1, PDF p.2** gives

\[
\sum_{h_1,\dots,h_k\le H}
\left|\sum_{n\le X}\prod_i\lambda(n+h_i)\right|
\ll_k
\left(\frac{\log\log H}{\log H}+\log^{-1/3000}X\right)H^kX
\tag{330.14}
\]

for `10<=H<=X`.

### Pure prime pair

K. Matomäki, M. Radziwiłł, T. Tao,
**Correlations of the von Mangoldt and higher divisor functions I. Long shift ranges**, Proc. Lond. Math. Soc. 118 (2019), 284–350, DOI `10.1112/plms.12181`, arXiv:1707.01315v3.

**Theorem 1.3, PDF p.8** gives the two-prime Hardy–Littlewood asymptotic for almost all shifts when

\[
H\ge X^{8/33+\varepsilon},
\tag{330.15}
\]

with logarithmically small exceptional set and logarithmic error. Its Goldbach analogue is also an almost-all-target result rather than an every-fixed-target result.

Neither theorem controls the covariance

\[
\sum_y
[\Lambda(N-y)\Lambda(N-y-h)]
[\nu_R(y)\nu_R(y+h)].
\]

Separate estimates for the two brackets do not estimate their product. Applying coefficient-blind Cauchy/BDH at this stage discards the selector signs and is exactly the Route126 positive-quadraticization failure mode.

**Verdict:** no legal coupling by multiplication of the two literature results.

## 7. Dispersion averages a modulus, not the matched shift

É. Fouvry and M. Radziwiłł,
**Level of distribution of unbalanced convolutions**, Ann. Sci. Éc. Norm. Supér. 55 (2022), 537–568, DOI `10.24033/asens.2501`, arXiv:1811.08672.

**Corollary 1.1** takes divisor-bounded `alpha_m,beta_n`, with `beta` Siegel–Walfisz, and controls the modulus average

\[
\sum_{Q\le q\le2Q,(q,a)=1}
\left|
\sum_{x<mn\le2x\atop mn\equiv a(q)}\alpha_m\beta_n
-rac1{\varphi(q)}
\sum_{x<mn\le2x\atop(mn,q)=1}\alpha_m\beta_n
\right|
\ll_A x\log^{-A}x.
\tag{330.16}
\]

Its exact three published range alternatives include

\[
N\le Q^{-11/12}x^{17/36-\varepsilon},
\]

or `N<=x^{7/90-epsilon}, Q<=x^{53/105-epsilon}`, or `N<=x^{101/630-epsilon}, Q<=x^{53/105-epsilon}`, all with the stated lower smooth-length cutoff `exp((log x)^epsilon)` and explicit residue-size conditions.

The averaged variable is the **multiplicative modulus `q`**; the additive residue `a` is fixed. It is not an additive-shift average and cannot be relabelled as `h` without changing the problem.

**Verdict:** no direct matched-moving-shift interface.

## 8. Current 2026 Gowers/prime-pattern progress still misses the reflection

Two current primary sources were checked.

1. L. Matthiesen, J. Teräväinen, M. Wang, **Quantitative asymptotics for polynomial patterns in the primes**, Mathematika 72 (2026), e70103, DOI `10.1112/mtk.70103`. It provides arbitrary logarithmic quantitative control in common-base polynomial-pattern architectures. This shows that the obstacle is not merely lack of a quantitative `log^{-A}` upgrade: the fixed reflected directions (330.6) remain outside the architecture.
2. K. Matomäki, M. Radziwiłł, X. Shao, T. Tao, J. Teräväinen, **Higher uniformity of arithmetic functions in short intervals II. Almost all intervals**, Invent. Math. 244 (2026), 967–1091, DOI `10.1007/s00222-026-01408-6`. **Theorem 1.5, journal p.977** proves prime-tuple asymptotics for a proportion `1-o(1)` of shifts in `X^{1/3+epsilon}<=H<=X^{1-epsilon}`. It is a pure prime result and does not carry the selector pair.

Matthiesen's earlier **Linear correlations of multiplicative functions** (Proc. Lond. Math. Soc. 2020, DOI `10.1112/plms.12309`, Theorem 2.4 setup) also cannot be invoked: its affine forms require pairwise linearly independent nonconstant parts, directly contradicted by (330.7), and `nu_R` is not multiplicative.

## 9. Sharp theorem frontier

The requested literature mining therefore freezes the following exact missing theorem rather than a vague “current methods seem weak” statement.

> **Matched fixed-reflection H3 theorem target.** For some fixed `eta>0` and `H` in a polylogarithmic or useful small-power range, prove uniformly for every sufficiently large fixed even `N` that, for every complex coefficient sequence `|xi_h|<=1`,
> \[
> \left|
> \sum_{h<H}\xi_h
> \sum_y
> \nu_R(y)\nu_R(y+h)
> \Lambda(N-y)\Lambda(N-y-h)
> \right|
> \ll \frac{NH}{(\log N)^{2+\eta}}.
> \tag{330.17}
> \]

This theorem must handle the proportional fixed-reflection form pairs directly, or transform them into a genuinely new averaging family while keeping `N` fixed. It need not be stable under ordinary `q`, `k`, or slope localization; demanding such stability risks re-exposing the Route121/126 hard atom and would be stronger than the H3 aggregate actually requires.

### Classification

- exact `L^1_h`/bounded-coefficient duality (330.3): **PROVED LEMMA**;
- proportional fixed-reflection direction obstruction (330.7), invariant under invertible affine reparameterization: **PROVED LEMMA**;
- `nu_R` is multiplicative: **FALSE**; exact witness (330.9);
- Lichtman–Teräväinen 2022 directly handles same `h` moving prime and selector pairs: **NO**; prime shifts are fixed;
- MRTTZ 2023 supplies the correct parameter-`L^1` norm: **YES**, but only in common-base/nonreflected geometry and with one Liouville twist;
- MRT 2020 proves some genuine same-`h` mixed prime/Liouville cancellation: **YES**, but only a fixed Fejér `h`-average and common-base geometry;
- separate pure prime-pair + pure Chowla averaged-shift theorems can be multiplied to estimate (330.1): **NO**;
- Fouvry–Radziwiłł dispersion averages the needed `h`: **NO**, it averages moduli;
- audited literature through 2026-08-30 proves (330.17): **NO RESULT FOUND**;
- (330.17) is impossible: **NOT CLAIMED**;
- Goldbach conjecture: **OPEN**.

A detailed source-by-source theorem/range ledger is preserved in `TRACE.md`; exact structural checks are in `CHECKER.py`.