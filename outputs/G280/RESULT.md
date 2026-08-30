# G280 RESULT — fixed-target bivariate polynomial/Gowers coordinate change

Date: 2026-08-30
Status: **negative certificate / theorem near-miss with a positive norm-reduction lemma**

## Verdict

**Negative certificate, with a reusable positive lemma.**

The parent core admits a clean genuinely bivariate fixed-target formulation, and a rectangular cut/box-uniformity theorem would be sufficient with only polylogarithmic loss. However, the currently audited polynomial-Möbius/Gowers/concatenation theorems do **not** prove that fixed-target uniformity on any nonempty hard power-scale region.

The obstruction is not lack of logarithmic saving. It is a theorem-interface mismatch:

\[
\boxed{
\text{known }U^s\text{-uniformity of }\mu(n)
\quad\not\xRightarrow[\text{published bridge}]{}\quad
\text{fixed-}N\text{ box uniformity of }(a,b)\mapsto\mu(N-ab).
}
\]

Kravitz–Kuca–Leng (KKL) supplies quantitative box-norm control for additive common-base polynomial progression operators, but it does not supply this nonlinear pullback bridge. Matomäki–Radziwiłł–Tao–Teräväinen–Ziegler (MRTTZ) and Matthiesen–Teräväinen–Wang (MTW) retain a macroscopic common additive shift average; fixing that shift to the Goldbach target is not licensed.

Thus **no nonempty region of the Route111/122 hard core is closed by “existing concatenation + known Möbius Gowers uniformity” alone**. Regions already below the square-root Möbius-BV collar are a different, already-certified input and do not count as progress from this attack.

## Averaging source

For the actual Goldbach target, the available averaging variables are exactly the bivariate variables `a,b` in

\[
\mathcal C(N)=\sum_{a,b}\mu(a)\mu(N-ab)\log b\,W_N(a,b),
\]

where `W_N` records the Route111 residual restrictions (and, after dyadic localization, a rectangle plus harmless boundary indicators).

The target `N` itself is **not averaged**.

The genuinely bivariate polynomial map is

\[
\boxed{\Phi_N(a,b)=(a,N-ab).}
\]

Equivalently, the sum lives on the fixed polynomial fiber

\[
\boxed{ab+y=N}
\]

with weights `mu(a)mu(y)log b`. This is the useful coordinate change: the problem is not a standard common-shift polynomial progression but a single fixed fiber of a bilinear surface.

Published MRTTZ/MTW results obtain cancellation by averaging an additional common additive shift `n`. KKL averages a common ambient base point `x`. Neither averaging source exists in the fixed-Goldbach-fiber problem.

## Fixed-N audit

### 1. Fixed-target cut/box reduction

Let `I_A,I_B` be finite dyadic intervals and define the exact fixed-target pullback

\[
F_N(a,b):=\mu(N-ab)\,1_{N-ab>R},
\]

with any additional nonrectangular residual support inserted into `F_N` when required.

Define

\[
\|F_N\|_{\mathrm{cut}(I_A,I_B)}
:=\sup_{|\alpha|,|\beta|\le1}
\left|
\mathbb E_{a\in I_A,b\in I_B}
\alpha(a)\beta(b)F_N(a,b)
\right|
\]

and

\[
\|F_N\|_{\square(I_A,I_B)}^4
:=
\mathbb E_{a,a'\in I_A\atop b,b'\in I_B}
F_N(a,b)\overline{F_N(a,b')}
\overline{F_N(a',b)}F_N(a',b').
\]

Two Cauchy–Schwarz applications give

\[
\boxed{\|F_N\|_{\rm cut}\le \|F_N\|_{\square}.}
\tag{G280.1}
\]

This use of Cauchy–Schwarz has **no volume loss** after normalization and does not replace the original signed sum by termwise absolute values.

Taking

\[
\alpha(a)=\mu(a)1_{a>Q},\qquad
\beta(b)=\frac{\log b}{L},\qquad L=\log N,
\]

gives the fixed-target rectangle estimate

\[
\boxed{
\left|
\sum_{a\in I_A,b\in I_B}
\mu(a)\mu(N-ab)\log b\,W_N(a,b)
\right|
\le L\,|I_A||I_B|\,\|F_{N,W}\|_{\rm cut}
\le L\,|I_A||I_B|\,\|F_{N,W}\|_{\square},
}
\tag{G280.2}
\]

where `F_{N,W}` includes the exact 1-bounded support factor.

This survives fixing `N` because it uses only the actual `a,b` averages.

### 2. What the first box norm becomes

Ignoring only notation for support cutoffs,

\[
\boxed{
\|F_N\|_{\square}^4
=
\mathbb E_{a,a',b,b'}
\mu(N-ab)\mu(N-ab')
\mu(N-a'b)\mu(N-a'b').
}
\tag{G280.3}
\]

So the first standard box-uniformity surrogate is already a four-Möbius fixed-target polynomial pattern on an anisotropic four-parameter box.

This is the first exact obstruction. There is no independent common shift left to average.

### 3. Why the existing common-shift theorems do not specialize

MRTTZ Theorem 1.10 averages

\[
\mathbb E_{\mathbf m}
\left|
\mathbb E_{n\le X}
\prod_i\lambda(n+P_i(\mathbf m))
\right|.
\]

The `n`-average is essential in the statement. Replacing it by the single value `n=N` is not a consequence. Moreover, for degree `2` the theorem takes the multivariate parameter box inside `[X^\varepsilon]^r` with `\varepsilon<1/2`. In a hard sector `AB\asymp N`, at least one of `A,B` is `\ge N^{1/2}`, so with the natural `X\asymp N` the hard anisotropic box also misses the parameter-size range.

MTW Theorem 1.2 and Proposition 3.1 retain the same common-shift architecture `n+P_j(m)`. Proposition 3.1 allows a 1-bounded parameter weight `theta(m)` and polynomial coefficient losses, but its polynomial parameter is scalar and its `n` variable is still averaged. Setting `theta(m)=mu(m)` does not make `n=N` legal.

KKL does not fix this. Its theorem-facing operator is

\[
\sum_{x\in\mathbb Z^D}\mathbb E_z
f_0(x)\prod_j f_j(x+p_j(z)),
\]

with `p_j(z)` vector-valued but with a scalar polynomial parameter `z`. The displacement is additive and independent of the base point `x`. The shear `N-ab` has displacement depending multiplicatively on `a`; it is not an `x+p(z)` translation system preserving fixed `N`.

Hence fixed `N` remains fatal to this published chain.

## Quantitative ledger

Let

\[
R=\exp((\log\log(3N))^3),\qquad
Q=N^{1/2}L^{-B_0},\qquad L=\log N.
\]

Route111 leaves

\[
2\le b\le N^{1/2}L^{B_0},
\qquad
Q<a<(N-R)/b.
\]

For a dyadic rectangle with side lengths `A,B`:

- `A \gtrsim N^{1/2}L^{-B_0}` in the original surviving `a` variable;
- `B \lesssim N^{1/2}L^{B_0}`;
- on nonempty pieces `AB\ll N`, and the central hard pieces have `AB\asymp N` up to inherited polylogarithmic slack;
- the coefficient/weight norms used in (G280.2) are `|mu(a)|<=1` and `log b/L<=1`;
- the number of crude two-variable dyadic boxes is `O(L^2)`;
- each box contributes at most
  \[
  L\,AB\,\delta_N\ll NL\delta_N
  \]
  if its fixed-target cut norm is at most `delta_N`;
- summing the crude `O(L^2)` decomposition gives
  \[
  O(NL^3\delta_N).
  \]

Therefore the robust sufficient threshold is

\[
\boxed{
\sup_{\text{relevant }I_A,I_B}
\|F_{N,W}\|_{\rm cut}
=o(L^{-4}).
}
\tag{G280.4}
\]

By (G280.1), the stronger statement

\[
\boxed{
\sup_{\text{relevant }I_A,I_B}
\|F_{N,W}\|_{\square}
=o(L^{-4})
}
\tag{G280.5}
\]

also suffices. Any arbitrary-log saving `\ll_C L^{-C}` in either norm is comfortably sufficient.

The target is precisely

\[
\boxed{o(N/L).}
\]

No modulus occurs in the proposed box interface itself. The inherited Möbius-BV collar has modulus threshold `Q=N^{1/2}L^{-B_0}` and is already handled by Route111; G280 does not re-prove it.

### Existing theorem strength versus needed strength

MTW Proposition 4.1 supplies arbitrary-log decay

\[
\|\mu\|_{U^s[M]}\ll_C(\log M)^{-C}
\]

for every fixed `s,C`. Thus **if** there were a fixed-complexity transference inequality

\[
\|\mu(N-ab)\|_{\square(I_A,I_B)}
\le \operatorname{polylog}(N)^C
\|\mu\|_{U^s[CN]}^c+o(L^{-K}),
\]

uniform in the relevant anisotropic rectangles and fixed `N`, the logarithmic ledger would close: the arbitrary power in Proposition 4.1 could absorb every fixed polynomial/logarithmic loss.

The missing object is exactly this transference/generalized-von-Neumann statement. No audited source proves it.

## Primary-source ledger

### A. Matomäki–Radziwiłł–Tao–Teräväinen–Ziegler

**Source.** K. Matomäki, M. Radziwiłł, T. Tao, J. Teräväinen, T. Ziegler, *Higher uniformity of bounded multiplicative functions in short intervals on average*, Ann. of Math. (2) **197** (2023), 739–857; arXiv:2007.15644.

**Used statement.** Theorem 1.10.

**Exact relevant hypotheses/conclusion.** Fixed integers `k,r`, fixed integer polynomials `P_i` in `r` variables with pairwise nonconstant differences, degree bounded by `d`; fixed `0<epsilon<1/d`; parameter average over `[X^epsilon]^r`; common additive shift average over `n<=X`; conclusion is qualitative `o(1)` for the average over parameters of the absolute common-shift correlation. The displayed theorem is stated for Liouville; the paper/MTW discussion records the corresponding Möbius polynomial-correlation scope.

**Uniformity audit.** It is not an every-fixed-shift theorem. Polynomial coefficients are fixed in the theorem statement. The parameter box is short relative to the common-shift scale. Primitive/nonprimitive residue classes are not part of this theorem.

**G280 use.** Near-miss/no-go only.

### B. Matthiesen–Teräväinen–Wang

**Source.** L. Matthiesen, J. Teräväinen, M. Wang, *Quantitative asymptotics for polynomial patterns in the primes*, Mathematika **72** (2026), DOI 10.1112/mtk.70103; arXiv:2405.12190.

**Used statements.** Theorem 1.2; Theorem 1.3(1); Proposition 3.1; Proposition 4.1.

**Theorem 1.2.** Fixed one-variable integer polynomials `P_i`, maximal degree `d`, with one `P_ell` satisfying `deg(P_ell-P_i)=d` for every `i!=ell`; averages `mu(n+P_1(m))...mu(n+P_k(m))` over `n<=M^d` and `m<=M`; arbitrary power-log saving.

**Theorem 1.3(1).** Gives average absolute one-dimensional correlations in either variable, hence almost-all statements after Markov, not every fixed common shift.

**Proposition 3.1.** One scalar polynomial parameter `m`; common base `n`; 1-bounded `f_i` on the common-shift interval; an arbitrary 1-bounded parameter weight `theta(m)` is allowed; coefficient hypotheses include polynomial-size control (`|c_k|<=M^eta` with `eta` small depending on degree); output is controlled by an ordinary additive `U^s` norm with a polynomial coefficient loss.

**Proposition 4.1.** For fixed `s` and every power `C`, `||mu||_{U^s[M]} <<_C (log M)^(-C)`.

**Uniformity audit.** Strong enough in logarithmic decay, but wrong geometry: one parameter/common-shift average. No residue-class primitiveness issue is involved. Parameters may have controlled growing coefficients in Proposition 3.1, but that does not remove the common-shift average.

**G280 use.** Supplies the arithmetic `U^s(mu)` input and demonstrates exactly where the missing fixed-fiber bridge would have to connect.

### C. Kravitz–Kuca–Leng

**Source.** N. Kravitz, B. Kuca, J. Leng, *Quantitative concatenation for polynomial box norms*, Advances in Mathematics **489** (2026), article 110820, DOI 10.1016/j.aim.2026.110820; arXiv:2407.08636.

**Used statements.** Theorem 1.1 (simplified box-norm control) and the general coefficient-growing theorem (Theorem 1.6 in the version audited from the primary source).

**Exact relevant architecture.** `p_j(z) in Z^D[z]`; the ambient base point `x in Z^D` is averaged; the polynomial parameter `z` is scalar; the functions are 1-bounded and supported on `[M]^D`; largeness of the additive common-base counting operator forces largeness of a bounded-degree box norm in directions determined by leading coefficients and pairwise differences. The general theorem allows coefficient size `V` and parameter length `K` with `C delta^{-C} <= K <= T(M/V)^{1/d}`. Losses are polynomial in the quantitative parameters.

**Uniformity audit.** Multidimensional ambient space yes; multivariate theorem-facing polynomial parameter no. More decisively, shifts are `x+p_j(z)` and cannot encode the multiplicative shear `N-ab` with fixed `N`. No residue-class hypothesis is relevant.

**G280 use.** Supplies combinatorial concatenation technology but no arithmetic estimate for `F_N(a,b)=mu(N-ab)`.

## Reusable statement

### Lemma G280-A — fixed-fiber cut/box generalized von Neumann

Let `I,J` be finite intervals and let `F:I×J->C` be 1-bounded. Then for all 1-bounded `alpha:I->C`, `beta:J->C`,

\[
\boxed{
\left|\mathbb E_{a\in I,b\in J}\alpha(a)\beta(b)F(a,b)\right|
\le \|F\|_{\square(I,J)}.
}
\]

**Proof.** Cauchy–Schwarz in `a` gives

\[
|T|^2
\le
\mathbb E_{a}\left|\mathbb E_b\beta(b)F(a,b)\right|^2.
\]

Expanding, then applying Cauchy–Schwarz to the `(b,b')` average, gives

\[
|T|^4
\le
\mathbb E_{b,b'}
\left|\mathbb E_aF(a,b)\overline{F(a,b')}\right|^2
=\|F\|_{\square}^4.
\]

This is exact and incurs no `|I|` or `|J|` loss after normalization. `□`

### Corollary G280-B — sufficient fixed-target uniformity for the parent core

For the Route111 fixed target `N`, let

\[
F_{N,W}(a,b)=\mu(N-ab)W_N(a,b)
\]

on every dyadic residual rectangle, with `|W_N|<=1` containing the exact support/boundary localization. If uniformly

\[
\boxed{
\|F_{N,W}\|_{\rm cut}=o((\log N)^{-4})
}
\]

(or, sufficiently, the same bound for `||.||_square`), then the entire Route111 residual is `o(N/log N)` under the crude `O((log N)^2)` dyadic ledger.

### No-go G280-C — published concatenation/Gowers chain has no fixed-target hard region

Using only MRTTZ Theorem 1.10, MTW Theorem 1.2/Theorem 1.3(1)/Propositions 3.1 and 4.1, and KKL Theorem 1.1/general coefficient-growing box-control theorem, one cannot instantiate the published conclusions to obtain Corollary G280-B on any nonempty power-scale region of the fixed-target hard core `AB\asymp N`.

The first unproved interface is

\[
\boxed{
\text{fixed-}N\text{ nonlinear pullback uniformity:}
\quad
\mu(n)\text{ additive }U^s
\Longrightarrow
\mu(N-ab)\text{ anisotropic cut/box uniformity}.
}
\]

This is a theorem-interface no-go, not a lower bound asserting that the desired norm is large. A genuinely new fixed-fiber theorem could still make the route viable.

The diagnostic boundary remains severe: the `b=1` slice vanishes because `log 1=0`, but already fixed `b=2` is a fixed-target two-Möbius affine correlation of Chowla type, for which the audited results provide no every-target saving.

## Goldbach

**OPEN.** G280 does not close the centered core and does not claim a proof of binary Goldbach.
