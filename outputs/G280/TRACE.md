# G280 TRACE — bivariate polynomial/Gowers formulation

Date: 2026-08-30
Durable child: `goldbach-g280-260830`
Logical session: `s_3914ab5ed3bdeba99dbe0ad8`
Role: research

## Scope discipline

- Read `tasks/G280.md` and `00_RESEARCH_PROTOCOL.md` first.
- Read only parent synthesis relevant to the assigned attack: Routes 111, 117, 118, 121, 122.
- For theorem verification, read primary-source LaTeX copies under `outputs/G257/sources/mtw/` and `outputs/G258/sources/kkl/`, plus the primary/public paper pages for MRTTZ/MTW/KKL. I did **not** read any sibling `RESULT.md` or `TRACE.md`.
- No Lean/lake command was run. No push was performed.
- The project protocol normally asks for a shared `audit/ACTIVITY.jsonl` append, but the child packet's stricter instruction says **only write under `outputs/G280`**. Therefore this TRACE is the child-local activity record and no shared audit file was edited.

## Parent obstruction reconstructed

Route111 leaves, after the maximal Möbius-BV collar,

\[
\mathcal R(N)=
\sum_{2\le b\le N^{1/2}L^{B_0}}(\log b)
\sum_{Q<a<(N-R)/b}\mu(a)\mu(N-ba),
\qquad
Q=N^{1/2}L^{-B_0},\quad L=\log N.
\]

Routes117/121 show that this is genuinely a fixed-target two-sign obstruction and that highly unbalanced sectors survive. Route122 records the common-shift mismatch for existing polynomial-Möbius theorems.

The natural fixed-fiber polynomial map is

\[
\Phi_N(a,b)=(a,N-ab).
\]

Thus the hard kernel is the pullback of `mu \otimes mu` to one fixed fiber of the bilinear surface `ab+y=N`.

## A fixed-target norm interface

For finite intervals `I_A,I_B`, define

\[
F_N(a,b):=\mu(N-ab)\,1_{N-ab>R}
\]

(on any exact additional support one can include the corresponding indicator in `F_N`). Define the normalized cut norm

\[
\|F_N\|_{\rm cut(I_A,I_B)}
:=\sup_{|\alpha|,|\beta|\le1}
\left|\mathbb E_{a\in I_A,b\in I_B}
\alpha(a)\beta(b)F_N(a,b)\right|.
\]

Define the rectangular box norm by

\[
\|F_N\|_{\square(I_A,I_B)}^4
:=\mathbb E_{a,a'\in I_A\atop b,b'\in I_B}
F_N(a,b)\overline{F_N(a,b')}
\overline{F_N(a',b)}F_N(a',b').
\]

Two applications of Cauchy-Schwarz, first in `a` and then in `(b,b')`, give the exact generalized-von-Neumann inequality

\[
\|F_N\|_{\rm cut}\le \|F_N\|_{\square}.
\]

This Cauchy use is legal for G280: it does not replace the original signed aggregate by termwise absolute values and introduces no factor depending on `A` or `B` after normalization.

Taking

\[
\alpha(a)=\mu(a)1_{a>Q},\qquad
\beta(b)=\frac{\log b}{L},
\]

with the dyadic support absorbed as needed, gives for a rectangle of side lengths `A,B`

\[
\left|\sum_{a\in I_A,b\in I_B}
\mu(a)\mu(N-ab)\log b\right|
\le L\,AB\,\|F_N\|_{\rm cut}
\le L\,AB\,\|F_N\|_{\square}.
\]

A crude full dyadic decomposition uses `O(L^2)` rectangles and every relevant rectangle has `AB\ll N`. Hence a uniform bound

\[
\|F_N\|_{\rm cut}=o(L^{-4})
\]

(or the stronger box-norm version) suffices for the parent target `o(N/L)`. Arbitrary-log decay is therefore far more than enough. On a hyperbola-adapted decomposition with only `O(L)` central boxes the needed exponent can be weakened, but the `L^{-4}` interface is robust and avoids optimizing bookkeeping.

The cut norm is the weakest natural interface stable under arbitrary separate 1-bounded weights in `a` and `b`. The box norm is a standard stronger sufficient surrogate for which PET/Gowers technology might plausibly be sought.

## What the box norm asks arithmetically

Expanding the fourth power gives

\[
\|F_N\|_{\square}^4
=\mathbb E_{a,a',b,b'}
\mu(N-ab)\mu(N-ab')\mu(N-a'b)\mu(N-a'b')
\times (\text{support indicators}).
\]

Thus even the first rectangular box norm is a four-Möbius polynomial pattern on an anisotropic four-parameter box, with the target `N` frozen. This is the first exact arithmetic obstruction produced by the coordinate change.

## Primary-source checks

### MRTTZ (Annals 2023)

K. Matomäki, M. Radziwiłł, T. Tao, J. Teräväinen, T. Ziegler, *Higher uniformity of bounded multiplicative functions in short intervals on average*, Ann. of Math. (2) 197 (2023), 739–857, arXiv:2007.15644.

Theorem 1.10 has multivariate polynomial parameter `m in [X^epsilon]^r`, fixed integer polynomials `P_i`, pairwise nonconstant differences, and `epsilon<1/d`, but still concludes an average of the form

\[
\mathbb E_m\left|\mathbb E_{n\le X}\prod_i\lambda(n+P_i(m))\right|=o(1).
\]

The common additive shift `n` is macroscopically averaged. The theorem is not an every-fixed-`n` statement. In addition, for degree-two polynomials its parameter box is at scale at most `X^{epsilon}` with `epsilon<1/2`; a hard sector with `AB\asymp N` has `max(A,B)\ge N^{1/2}`, so with `X\asymp N` the anisotropic parameter scales do not fit even before the fixed-target issue is addressed.

### Matthiesen–Teräväinen–Wang (Mathematika 2026)

L. Matthiesen, J. Teräväinen, M. Wang, *Quantitative asymptotics for polynomial patterns in the primes*, Mathematika 72 (2026), DOI 10.1112/mtk.70103, arXiv:2405.12190.

- Theorem 1.2: arbitrary-log cancellation for Möbius along one-parameter polynomial progressions `n+P_j(m)` after averaging both the common shift `n` and the scalar polynomial parameter `m`.
- Theorem 1.3(1): corresponding one-dimensional/almost-all forms; still averaged over the other variable, not every fixed common shift.
- Proposition 3.1: quantitative generalized von Neumann theorem for **one scalar polynomial parameter** `m`; functions are 1-bounded, supported at the common-shift scale, an arbitrary 1-bounded parameter weight `theta(m)` is allowed, polynomial coefficient losses are explicit/polynomial, and the conclusion is controlled by an ordinary additive `U^s` norm of one shifted function. The left side still contains the common average over `n`.
- Proposition 4.1: for fixed `k` and every `A>0`, `||mu||_{U^k[N]} \ll_A (\log N)^{-A}`.
- The paper explicitly remarks that Tao–Ziegler's result works for multivariate polynomials and that extending Proposition 3.1 to multivariate polynomials would be needed for the corresponding quantitative prime theorem.

None of these statements removes the common-shift average. Allowing `theta(m)=mu(m)` therefore does not rescue the substitution `n=N`: Proposition 3.1 averages `n`; it cannot be evaluated at one prescribed `N`.

### Kravitz–Kuca–Leng (Adv. Math. 2026)

N. Kravitz, B. Kuca, J. Leng, *Quantitative concatenation for polynomial box norms*, Advances in Mathematics 489 (2026), 110820, DOI 10.1016/j.aim.2026.110820, arXiv:2407.08636.

- Theorem 1.1 (simplified): for `p_j(z) in Z^D[z]` with a **single scalar polynomial parameter `z`**, a large counting operator
  `sum_{x in Z^D} E_z f_0(x) product_j f_j(x+p_j(z))`
  forces a large box norm in the expected directions, with polynomial losses.
- Theorem 1.6/general coefficient-growing version in the source: same common-base translation architecture with controlled coefficient size `V` and parameter length `K` satisfying `C delta^{-C} <= K <= T(N/V)^{1/d}`.

The word “multidimensional” refers to the ambient base variable `x in Z^D` and vector-valued polynomial shifts. The theorem-facing polynomial parameter remains scalar. Most importantly, every shift is additive and independent of `x`. The shear `(a,N-ab)` cannot be represented as `x+p_j(z)` while keeping `N` fixed: the displacement `-ab` depends multiplicatively on the base coordinate `a`.

KKL therefore supplies a powerful combinatorial box-control theorem but no number-theoretic estimate for the pullback function `(a,b) -> mu(N-ab)`.

## Composition audit: KKL + known Möbius Gowers uniformity

The attempted composition breaks at a precise domain/interface mismatch:

1. MTW Proposition 4.1 makes the one-dimensional arithmetic function `mu(n)` small in ordinary additive `U^s` norms.
2. G280 needs the two-dimensional fixed-fiber pullback `F_N(a,b)=mu(N-ab)` small in a rectangular cut/box norm.
3. KKL controls box norms of functions that already live on the ambient additive space of a common-base polynomial progression; it does not prove a transference inequality from `||mu||_{U^s(Z)}` to `||mu(N-ab)||_{square(Z^2)}`.
4. No audited theorem provides such a nonlinear pullback/transference estimate uniformly in fixed `N` and anisotropic `A,B`.

Therefore the cited concatenation machinery plus known Möbius Gowers uniformity proves **no nonempty fixed-target hard exponent region** by itself. This is structural, not a failure of logarithmic strength. Regions below the Route111 square-root collar are already removed by Möbius-BV, not by this pipeline. At the opposite extreme, freezing `b=2` yields a fixed-target two-Möbius affine correlation, confirming that shrinking one side does not automatically create a Gowers theorem.

## Status

The coordinate change yields a useful theorem interface and a negative certificate, not a Goldbach proof. The exact missing bridge is fixed-target anisotropic cut/box uniformity for the bilinear pullback of Möbius.

## Finalization

- Frozen RESULT SHA-256: 5efbb9b1216bf52a429a9761883071f925714768add4dc0c2045ad31a44a098
- Final owned directory contains only RESULT.md and TRACE.md.
- git diff --check -- outputs/G280 reported no whitespace errors.
- No further edits to RESULT.md after the hash boundary.
