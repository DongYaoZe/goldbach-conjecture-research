# G257 RESULT — MTW polynomial Möbius theorem does not directly cover Route111

Date: 2026-08-30  
Durable child: `goldbach-g257-260830`  
Logical session: `s_dbe86cb071fb29008204ed54`

## Verdict

**Negative direct-application audit.** Matthiesen–Teräväinen–Wang (MTW), *Quantitative asymptotics for polynomial patterns in the primes*, Mathematika 72 (2026), e70103, Theorems 1.2/1.3 and Proposition 3.1 do **not** give a legal estimate for any nonempty power-scale part of the Route111 dyadic core

\[
S_{A,B}(N)=
\sum_{\substack{a\asymp A,\ b\asymp B\\ab<N}}
\mu(a)\mu(N-ab)\log b,
\qquad
A>N^{1/2}(\log N)^{-B_0},\quad AB\asymp N.
\]

This remains true on the central shares retained after G238/Route117 endpoint removal. The obstruction is structural, not merely a missing technical cutoff: MTW's polynomial variable is one-dimensional and appears only through a **common translate** `n+P_i(m)`, whereas Route111 contains the genuinely bilinear two-variable form `N-ab` at a prescribed target `N`.

Goldbach remains **OPEN**.

## 1. What MTW actually prove

Write `X` for MTW's scale parameter.

### Theorem 1.2

For fixed `k,d` and **fixed univariate** polynomials
\[
P_1,\dots,P_k\in\mathbb Z[y],
\]
MTW prove arbitrary-log cancellation for
\[
\frac1{X^{d+1}}
\sum_{n\le X^d}\sum_{m\le X}
\prod_i\mu(n+P_i(m)),
\]
under their top-degree separation condition.

Thus:

- `n` and `m` are independent averaging variables;
- `m` is the only polynomial variable;
- `n` enters every nontrivial factor with the same coefficient `+1`;
- the scale is `n <= X^d`, `m <= X`;
- the theorem is stated for fixed `P_i`, not power-scale `N`-dependent slopes/constants.

### Theorem 1.3

Theorem 1.3 gives strong one-dimensional estimates only **after averaging the outer parameter in absolute value**. It yields almost-all `n` or almost-all `m` conclusions, not a bound for every prescribed fixed target. That is insufficient for binary Goldbach, where every even `N` matters.

### Proposition 3.1

The generalized von Neumann input still has the form
\[
\sum_{n,m}\theta(m)f_0(n)\prod_j f_j(n+P_j(m)).
\]
It allows an arbitrary 1-bounded weight `theta(m)`, but not a joint `(n,m)` arithmetic support. Its coefficients have only mild controlled growth: all coefficients are comparable to a top leading coefficient `c_k`, with `|c_k| <= X^eta` for small `eta`.

So Proposition 3.1 does not secretly cover a power-scale slope or a genuinely bivariate polynomial such as `N-ab`.

## 2. Rigorous common-translate obstruction

Let
\[
F_1(a,b)=a,\qquad F_2(a,b)=N-ab.
\]
Because MTW define `mu` evenly, signs may be changed. If a change of variables put the two signs into MTW form, then for some signs `epsilon_i` one would have
\[
\epsilon_1F_1=n+P_1(m),\qquad
\epsilon_2F_2=n+P_2(m).
\]
Hence
\[
\epsilon_2F_2-\epsilon_1F_1
\]
must depend on the single variable `m` alone.

Up to an overall sign, the two possibilities are
\[
D_-(a,b)=N-a(b+1),
\qquad
D_+(a,b)=N-a(b-1).
\]
Both have quadratic homogeneous part `-ab`, a rank-2 quadratic form.

### No invertible affine change

Under an invertible affine-linear coordinate change, quadratic rank is preserved. A degree-2 polynomial depending on only one new coordinate has quadratic rank at most 1. Therefore neither `D_-` nor `D_+` can become `P_2(m)-P_1(m)` after an invertible affine change.

### No polynomial automorphism either

Suppose more generally that an invertible polynomial coordinate change had
\[
D_\pm=R(m).
\]
Since `deg D_\pm=2`, either:

1. `m` is linear and `R` quadratic, again forcing quadratic rank at most 1; or
2. `m` has degree 2 and `R` is linear.

In case 2, a coordinate polynomial of a polynomial automorphism has nowhere-vanishing gradient, but
\[
\nabla D_-=(-(b+1),-a)
\]
vanishes at `(0,-1)`, and
\[
\nabla D_+=(1-b,-a)
\]
vanishes at `(0,1)`.

Contradiction. Hence no polynomial automorphism converts Route111 into a published MTW common-translate pattern.

## 3. The nonlinear near-miss only transfers the obstruction into the domain

There is an exact substitution
\[
n=a,\qquad m=N-a(b+1),
\]
for which
\[
N-ab=n+m,
\]
so the signs become
\[
\mu(n)\mu(n+m).
\]

But the inverse relation is
\[
b=\frac{N-m}{n}-1,
\]
so the image is restricted by
\[
n\mid N-m,
\]
together with dyadic quotient constraints, and the weight becomes
\[
\log\left(\frac{N-m}{n}-1\right).
\]

This is an `n`-dependent divisor-incidence subset with a joint `(n,m)` weight. Proposition 3.1 only permits a one-variable weight `theta(m)` and a product-type averaging domain. The substitution therefore does **not** create an MTW application; it merely moves the arithmetic difficulty from the arguments into the support.

## 4. Slicing does not rescue the theorem

### Fixing `b`

One obtains
\[
\sum_{a\sim A}\mu(a)\mu(N-ba),
\]
a fixed-target affine two-Möbius correlation. The `b=2` slice is exactly of the hard pointwise type already isolated by G238/G247. Treating slopes separately therefore asks for a stronger fixed-target Chowla theorem, not something supplied by MTW.

### Fixing `a`

One obtains a single Möbius progression
\[
\sum_{b\sim B}\mu(N-ab)\log b
\]
with a power-scale `N`-dependent slope `a`. MTW's fixed-polynomial theorem does not give uniformity in such slopes, and the two-dimensional averaging has been destroyed.

### Diagonal slicing

On a balanced block let
\[
a=m+h,\qquad b=m.
\]
Then
\[
\mu(a)\mu(N-ab)
=
\mu(m+h)\mu(N-m^2-hm).
\]
For `m,h ~ X=sqrt(N)` this has the correct degree-2 value scale, so it is the closest MTW-looking reformulation. But it still fails the published hypotheses:

- the target `N` is an `N`-dependent constant in one polynomial (or becomes a bad `-N` constant in the other if one tries to use `N` as the common translate);
- the slice coefficient `h` is power-scale and varies across the block;
- Proposition 3.1 requires coefficients comparable to the leading coefficient and does not allow `h~X` when the quadratic leading coefficient is `1`;
- reassembling the slices gives the genuinely bivariate system
\[
Q_1(h,m)=h+m,\qquad
Q_2(h,m)=N-hm-m^2,
\]
which is outside the univariate `n+P_i(m)` theorem.

Theorem 1.3 does not fix the prescribed-target problem because its one-dimensional conclusions are almost-all in the outer parameter.

## 5. Scale and domain mismatches

MTW's degree-`d` geometry is
\[
n\text{-length }X^d,\qquad m\text{-length }X,\qquad n+P_i(m)=O(X^d)
\]
for fixed coefficients.

For the balanced Route111 block `A,B~sqrt(N)`, both actual averaging variables have length `X=sqrt(N)`, while the reflected value `N-ab` is of size `X^2` on central shares. Declaring `d=1` gets the variable lengths but the wrong value scale; declaring `d=2` gets the value scale but introduces an independent `X^2` common-translation variable that Route111 does not have. The diagonal slice matches the degree-2 scale only by fixing the Goldbach target, exactly where MTW are not pointwise.

For unbalanced blocks `A=N^alpha`, `B=N^{1-alpha}`, `alpha>1/2`, the anisotropy is power-scale. Rescaling to an isotropic box creates power-scale coefficients, again outside the published coefficient uniformity.

The central Route111 condition
\[
N/L^C<ab<N-N/L^C
\]
is also a coupled hyperbolic restriction, not the product domain in Proposition 3.1. This is secondary to the algebraic obstruction, but it is another hypothesis that a future theorem must handle.

The factor `log b` is not the issue: on a dyadic block it is a harmless bounded-variation weight after normalization by `log N`.

## 6. Weakest multivariate extension that would suffice

A Route111-sufficient quantitative extension can be stated only for the exact bivariate pair needed here.

For every fixed `C_0,C,K>0`, uniformly for every sufficiently large target `N` and dyadic `A,B` with
\[
A>N^{1/2}(\log N)^{-C_0},\qquad AB\asymp N,
\]
define
\[
\Omega_{A,B,C}(N)=
\left\{(a,b):
A<a\le2A,
\ B<b\le2B,
\frac{N}{(\log N)^C}<ab<N-\frac{N}{(\log N)^C}
\right\}.
\]
A theorem of the form
\[
\boxed{
\left|
\sum_{(a,b)\in\Omega_{A,B,C}(N)}
 w(b)\mu(a)\mu(N-ab)
\right|
\ll_{C_0,C,K} AB(\log N)^{-K}
}
\]
for bounded-variation `w`, uniformly in the fixed target `N` and in the anisotropic box, would close the Route111 dyadic core after taking `w(b)=log b/log N`, a few spare logarithms, and summing the `O(log N)` dyadic blocks.

Conceptually this is a **quantitative multivariate polynomial Möbius theorem** for
\[
Q_1(a,b)=a,
\qquad
Q_2(a,b)=N-ab,
\]
with:

1. genuine two-variable polynomial dependence;
2. every-target uniformity in the translation/constant `N`;
3. anisotropic domains `A x B`, `AB~N`;
4. sufficient smooth/hyperbolic localization;
5. arbitrary logarithmic saving.

This is weaker than demanding separate fixed-`b` Chowla estimates because it preserves cancellation across both averaging variables.

## 7. Does MTW themselves identify the missing extension?

**Yes, but only partially relative to Route111.** In the remarks after Theorem 1.1, MTW explicitly state that Tao–Ziegler also works for multivariate polynomials and that, if **Proposition 3.1 could be extended to multivariate polynomials**, it seems likely that their Theorem 1.1 could be extended likewise.

That is a direct acknowledgment that their present generalized von Neumann theorem is univariate in the polynomial variable.

However, Route111 needs more than merely replacing `m` by a vector while retaining an averaged common translate `n+P_i(\mathbf m)`. It needs either a direct fixed-target bivariate polynomial-values estimate or an equivalent extension uniform enough to recover the prescribed constant `N` and the anisotropic central domain. MTW do not state such a theorem.

## Final classification

- Direct application of MTW Theorem 1.2 to a positive power-scale Route111 block: **NO**.
- Direct application of Theorem 1.3 to every fixed Goldbach target: **NO**; it is almost-all in the outer parameter.
- Proposition 3.1 handles `N-ab` as a genuine polynomial in both averaging variables: **NO**.
- Fixed `P_i` versus `N`-dependent slopes/constants is a real obstruction: **YES**.
- Invertible affine change of variables fixes the common-translate mismatch: **NO, rigorously ruled out**.
- Polynomial automorphism fixes it: **NO, rigorously ruled out**.
- Nonlinear substitution can make the pair `mu(n)mu(n+m)`: **YES**, but only with the hard support `n | N-m`; no MTW theorem applies.
- Fixing one variable avoids the problem: **NO**; it returns fixed-target/growing-slope Chowla-type difficulty.
- A quantitative genuinely multivariate extension is the relevant missing direction: **YES**.
- MTW explicitly mention a missing multivariate extension of Proposition 3.1: **YES**.
- Their paper already proves the fixed-target anisotropic extension Route111 needs: **NO**.
- Route111 closed: **NO**.
- Goldbach conjecture: **OPEN**.

Primary-source provenance and all attempted transformations are recorded in `outputs/G257/TRACE.md`. The independently downloaded arXiv source archive has SHA-256 `49EE006A06881898376E03F111ED1BC708BB25448087A5369CF04F93E25B39E9`.
