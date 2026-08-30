# G257 TRACE — MTW polynomial Möbius theorem versus Route111

Date: 2026-08-30  
Durable child: `goldbach-g257-260830`  
Logical session: `s_dbe86cb071fb29008204ed54`  
Task: source audit of Matthiesen–Teräväinen–Wang (MTW), *Quantitative asymptotics for polynomial patterns in the primes*, Mathematika 72 (2026), e70103, DOI 10.1112/mtk.70103, arXiv:2405.12190, against the Route111 dyadic affine-product core.

## 0. Scope and status discipline

Protocol read: `00_RESEARCH_PROTOCOL.md`. This child writes only under `outputs/G257`. No Lean/lake commands were used. No push was performed. This is a theorem-interface audit, not a proof of Goldbach.

Target dyadic core inherited from Route111/G238:

\[
S_{A,B}(N)=\sum_{\substack{a\asymp A,\ b\asymp B\\ab<N}}
\mu(a)\mu(N-ab)\log b,
\]

with the post-BV condition
\[
A>N^{1/2}(\log N)^{-B_0},\qquad AB\asymp N,
\]
and, after G238/Route117 endpoint removal, one may impose for arbitrary fixed `C`
\[
N(\log N)^{-C}<ab<N-N(\log N)^{-C}
\]
at arbitrary logarithmic cost. Thus both additive shares are still of macroscopic/polylogarithmic size.

Goldbach remains OPEN throughout.

## 1. Sources independently read

### Project sources

- `00_RESEARCH_PROTOCOL.md` — SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.
- `synthesis/PARENT_ROUTE_111_centered_Mobius_BV_square_root_collar.md` — SHA-256 `fd13a3e30755e0222c2b477323a76a60b358bceda04ff275ae018334fa1e85ea`.
- `synthesis/PARENT_ROUTE_117_affine_two_Mobius_TypeII_core.md` — SHA-256 `0327a2ba1c239a9c366b7a7ac6196fef4e1876c20faaa404df8a2d26930dd3ba`.
- `synthesis/PARENT_ROUTE_121_q1_selector_projection_and_centered_core_unification.md` — SHA-256 `821b316fb705ba603c24aab7bad33fd54ee7635d54fbe5ac47df1e783866e871`.
- `outputs/G238/RESULT.md` — SHA-256 `24a3d7aad35ee97132e1902773629f7660e4abf829135c95ecbda2e32f565418`.
- `outputs/G247/RESULT.md` — SHA-256 `a96f7dd1148e511ea4e2890da95126d96042b5a750c84c029ef17bf3060e4c69`.

### MTW primary source

The arXiv source archive was independently downloaded into this child-owned directory:

- `outputs/G257/sources/mtw_2405.12190.tar`
- SHA-256 `49EE006A06881898376E03F111ED1BC708BB25448087A5369CF04F93E25B39E9`.

Extracted `main.tex` SHA-256:

- `1a3a0c5f420634944e309780cc7fd52e4f6c442735013ddd0606cee288887aa1`.

The final published version was also checked bibliographically: Mathematika 72(3), e70103, first published 12 May 2026, DOI 10.1112/mtk.70103. The theorem numbering in the final paper agrees with the source ordering used below: Möbius theorem = Theorem 1.2; one-dimensional/almost-all theorem = Theorem 1.3; generalized von Neumann theorem = Proposition 3.1.

## 2. Exact MTW theorem interfaces relevant here

To avoid collision with the Goldbach target `N`, write `X` for MTW's scale parameter.

### 2.1 Theorem 1.2: fixed univariate polynomial progressions

MTW Theorem 1.2 fixes `k,d` and **fixed polynomials**
\[
P_1,\ldots,P_k\in\mathbb Z[y],\qquad \max_i\deg P_i=d,
\]
with a distinguished index `ell` such that
\[
\deg(P_\ell-P_i)=d\quad(i\ne\ell).
\]
It proves arbitrary-log cancellation for
\[
\frac1{X^{d+1}}
\sum_{n\le X^d}\sum_{m\le X}
\prod_{i=1}^k\mu(n+P_i(m)).
\]

Structural facts that matter for G257:

1. `m` is the **single polynomial variable**. `n` is only a common additive translation.
2. The two averaging variables are independent and have the prescribed anisotropic scale `n <= X^d`, `m <= X`.
3. The `P_i` in the theorem are fixed as `X -> infinity`; the theorem does not state uniformity for coefficients/constants growing at power scale with `X`.
4. Because MTW define `mu` evenly on `Z`, signs of individual arguments are harmless, but this does not change the common-translate geometry.

### 2.2 Theorem 1.3: single averages only after averaging the outer parameter

Theorem 1.3(1) proves, under the same fixed-polynomial hypothesis,
\[
\frac1{X^{d+1}}\sum_{m\le X}
\left|\sum_{n\le X^d}\prod_i\mu(n+P_i(m))\right|
\ll_A (\log X)^{-A},
\]
and
\[
\frac1{X^{d+1}}\sum_{n\le X^d}
\left|\sum_{m\le X}\prod_i\mu(n+P_i(m))\right|
\ll_A (\log X)^{-A}.
\]
Hence it gives strong **almost-all** information about one-dimensional slices, not a uniform bound for every prescribed outer value `n` or `m`. This distinction is fatal for Goldbach, which needs every fixed target `N`.

### 2.3 Proposition 3.1: same common-translate geometry, with only mild coefficient growth

Proposition 3.1 considers
\[
\frac1{X^{d+1}}
\sum_{n\in\mathbb Z,\,m\in[X]}
\theta(m)f_0(n)\prod_{j=1}^k f_j(n+P_j(m)),
\]
where `theta(m)` is an arbitrary 1-bounded one-variable weight and the `f_i` are 1-bounded and supported on `[-C X^d,C X^d]`.

The polynomial hypotheses remain univariate and common-translate. In addition, if `c_k` is the leading coefficient of the top polynomial, all coefficients must be `O_C(|c_k|)`, top-degree leading coefficients are comparable, and
\[
|c_k|\le X^\eta
\]
for sufficiently small `eta=eta(d)`.

Thus Proposition 3.1 does not secretly supply a theorem for arbitrary power-scale `N`-dependent polynomial coefficients. Its extra `theta(m)` is useful for dyadic/one-variable weighting, but it cannot encode a coupled two-variable divisibility or hyperbolic support condition.

### 2.4 MTW explicitly flag the missing multivariate Proposition 3.1

Immediately after Theorem 1.1, MTW remark that Tao–Ziegler's qualitative result also works for multivariate polynomials, and that **if Proposition 3.1 could be extended to multivariate polynomials**, then it seems likely that their Theorem 1.1 could also be extended to them.

So the paper itself explicitly identifies a multivariate generalized-von-Neumann extension as missing. It does not prove that extension.

Important Route111 caveat: even a vector-`m` extension of Proposition 3.1 in the same `n+P_i(\mathbf m)` format would still be an averaged/common-translate theorem. Route111 additionally needs an every-target statement or a theorem directly for multivariate polynomial values with the fixed constant `N` in one form.

## 3. Core algebra: why Route111 is not a published MTW pattern

Let
\[
F_1(a,b)=a,\qquad F_2(a,b)=N-ab.
\]
The two Möbius signs are `mu(F_1) mu(F_2)`.

For an MTW pair, after possibly changing signs because `mu` is even, the two arguments have the form
\[
\varepsilon_1F_1=n+P_1(m),\qquad
\varepsilon_2F_2=n+P_2(m),\qquad \varepsilon_i\in\{\pm1\}.
\]
Therefore
\[
\varepsilon_2F_2-\varepsilon_1F_1=P_2(m)-P_1(m)
\]
must depend on **one variable only**.

For Route111 the only two essentially different sign-combinations are
\[
D_-(a,b)=F_2-F_1=N-a(b+1),
\]
and
\[
D_+(a,b)=F_2+F_1=N-a(b-1).
\]
Both have quadratic homogeneous part `-ab`.

### 3.1 No invertible affine-linear change can work

The quadratic form `-ab` has rank 2. Under an invertible affine-linear change of variables, the rank of the quadratic homogeneous part is preserved by congruence.

If `D_\pm` became a polynomial of a single new coordinate `m`, then because `deg D_\pm=2`, its quadratic homogeneous part would be either zero or a scalar multiple of `m^2`, hence rank at most 1.

Contradiction.

Therefore no invertible affine-linear reparameterization of a positive-dimensional `(a,b)` region can turn the Route111 pair into the published MTW common-translate univariate form.

### 3.2 Strengthening: no polynomial automorphism can work either

Suppose an invertible polynomial change `(a,b) <-> (n,m)` and a one-variable polynomial `R` satisfied
\[
D_\pm(a,b)=R(m(a,b)).
\]
Since `deg D_\pm=2`, degree multiplication leaves only two cases.

- `deg m=1`, `deg R=2`: then the quadratic part is rank at most 1, contradicting rank 2.
- `deg m=2`, `deg R=1`: then `m` is a coordinate polynomial of a polynomial automorphism, so its gradient is nowhere zero (the Jacobian determinant of an automorphism is a nonzero constant). But
\[
\nabla D_- = (-(b+1),-a)
\]
vanishes at `(a,b)=(0,-1)`, while
\[
\nabla D_+ = (1-b,-a)
\]
vanishes at `(0,1)`. Since `R'` is a nonzero constant, `D_\pm=R(m)` would force `nabla D_\pm` nowhere zero, contradiction.

Thus no invertible polynomial coordinate change makes the two arguments an MTW pair.

This is a structural theorem-interface obstruction, not a statement about the numerical size of the correlation.

## 4. The nonlinear near-miss: common translate at the price of a divisor-incidence domain

There is a revealing noninvertible/rational substitution. Put
\[
n=a,\qquad m=N-a(b+1).
\]
Then exactly
\[
N-ab=a+m=n+m,
\]
so the signs become the linear Chowla-looking pair
\[
\mu(n)\mu(n+m).
\]
However the inverse relation is
\[
b=\frac{N-m}{n}-1.
\]
Hence the image is constrained by
\[
n\mid N-m,
\]
plus the dyadic condition on the quotient and the transformed logarithmic weight
\[
\log\left(\frac{N-m}{n}-1\right).
\]
For fixed `n~A`, the allowed `m` form one residue progression modulo `n`, not an interval. The support is an `n`-dependent divisor-incidence set, and the weight depends jointly and non-polynomially on `(n,m)`.

Proposition 3.1 permits a weight `theta(m)` only; it does not permit a factor `1_{n | N-m}` or this joint quotient weight. Thus this substitution does not create a legal MTW application; it simply transfers the original arithmetic difficulty into the domain.

It also gives a useful density diagnosis. In the natural transformed rectangle, the original `AB~N` points occupy only about a `1/A` fraction because `m` is restricted to one class modulo `n~A`. An estimate for the full MTW rectangle cannot be restricted to this sparse arithmetic subset without a new theorem.

## 5. Scale audit

### 5.1 MTW scale

For degree `d`, MTW has
\[
n\text{-length }\asymp X^d,\qquad m\text{-length }\asymp X,
\]
and all polynomial arguments have natural size `O(X^d)` for fixed coefficients.

### 5.2 Balanced Route111 block

Take
\[
A\asymp B\asymp N^{1/2},\qquad X=N^{1/2}.
\]
The two original averaging variables both have length `X`, while the second Möbius argument `N-ab` has size `X^2` on central shares. If one declares `d=1`, the value scale is wrong; if one declares `d=2`, MTW expects an independent common-translation variable of length `X^2`, which Route111 does not possess.

The closest scale match arises after diagonal slicing (Section 7 below): one obtains degree-2 polynomial values in a variable of length `X` at the fixed outer target `N~X^2`. But the fixed target is exactly where Theorem 1.3 supplies only almost-all, not every-target, control; moreover the slice coefficients vary with the slice.

### 5.3 Unbalanced power-scale blocks

Write
\[
A=N^\alpha,\qquad B=N^{1-\alpha},\qquad \alpha>1/2.
\]
Even if one chooses a special exponent for which `A~X^d`, `B~X`, the central reflected value `N-ab` remains of size `N~X^{d+1}`, one power of `X` beyond the standard fixed-coefficient `n+P(m)` value scale. Choosing a different `X` to match the reflected value makes the actual averaging box thin relative to MTW's normalization.

This scale mismatch is secondary to the algebraic no-go above, but it blocks attempts to rescue the theorem by matching only the side lengths.

## 6. Coefficient/constant audit

MTW Theorems 1.2 and 1.3 state results for fixed `P_i`.

This matters in every obvious slicing:

- Fix `b=b_0`: the pair is `mu(a) mu(N-b_0 a)`. Representing it as a one-variable polynomial progression requires a polynomial containing the target `N` and/or slope `b_0`; on Route111 power scales, `b_0` grows with `N`.
- Fix `a=a_0`: one is left with a Möbius progression `mu(N-a_0 b)` with a power-scale slope `a_0`; this is not a fixed polynomial as `N` grows.
- Diagonal slice `a=b+h`: the pair becomes
\[
\mu(m+h)\mu(N-m^2-hm),
\]
with slice parameter `h` generally of scale `X`. Proposition 3.1 has top coefficient `1` for the quadratic polynomial but a linear coefficient `h~X`, violating its bounded-coefficient-comparability hypothesis for fixed `C`; inserting `N` into the polynomial creates an even larger `X^2` constant.

Proposition 3.1 does permit `|c_k| <= X^eta`, but only for the leading coefficient and with all coefficients comparable to it. This does not cover the power-scale slice parameters above.

## 7. Slicing audit

### 7.1 Fixing `b`: fixed-target affine Chowla returns immediately

For one slope,
\[
\sum_{a\sim A}\mu(a)\mu(N-b_0a)
\]
is a pointwise two-Möbius affine correlation at the prescribed target `N`. In particular `b_0=2` reproduces the parity-restricted fixed-target additive two-Möbius obstruction highlighted independently in G238/G247.

Thus estimating slopes separately destroys the only possible cancellation across slopes and asks for a stronger pointwise Chowla-type theorem than MTW supplies.

Theorem 1.3 does not fix this: it makes a one-dimensional inner sum small for **almost all** values of the outer common-translation variable, whereas Goldbach requires the specific prescribed target every time.

### 7.2 Fixing `a`: only one Möbius sign remains, but at a growing slope

For fixed `a_0`, the second sign is
\[
\sum_{b\sim B}\mu(N-a_0b)\log b.
\]
This is a single Möbius progression with large modulus/slope `a_0 > sqrt(N)/polylog`. MTW's main theorem is not uniform in such `N`-dependent power-scale coefficients, and fixing the outer parameter eliminates the two-dimensional average used in their argument.

This is not a Route111 closure mechanism.

### 7.3 Diagonal slicing: the strongest near-miss becomes genuinely bivariate when reassembled

On a balanced block, let
\[
a=m+h,\qquad b=m.
\]
For fixed `h`,
\[
\mu(a)\mu(N-ab)=\mu(m+h)\mu(N-m^2-hm).
\]
This is a one-variable polynomial pair of degrees 1 and 2, and with `m~X=sqrt(N)` the reflected value has the correct degree-2 scale.

But it is still not a published MTW slice:

1. the target `N` enters one polynomial as an `N`-dependent constant (or, if one tries to make `N` the common outer `n`, the first polynomial acquires `-N`);
2. the slice coefficient `h` varies over a power-scale family;
3. Theorem 1.3 gives almost-all outer-parameter control, not the prescribed Goldbach target;
4. to cover the original two-dimensional block, one must sum over `h`, yielding the genuine bivariate polynomial system
\[
Q_1(h,m)=h+m,\qquad Q_2(h,m)=N-mh-m^2,
\]
which is not of the published univariate `n+P_i(m)` form.

This diagonal representation is useful conceptually because it shows exactly what a multivariate quantitative polynomial theorem would need to see.

### 7.4 Other one-dimensional slices

Any parametrization of the two-dimensional dyadic block by one-dimensional curves (fixed difference, fixed ratio class, affine line, etc.) either:

- leaves a fixed-target one-dimensional Möbius correlation on each slice, requiring uniformity over a power-scale family of slice parameters; or
- when the slices are reassembled, produces a polynomial system depending genuinely on two variables.

The published theorem has neither uniform every-target slice control nor a multivariate polynomial-system input.

## 8. Homogenization does not remove the missing averaging dimension

One can homogenize the bilinear form as, for example,
\[
N c^2-ab
\]
and view Route111 at `c=1`. This merely embeds the problem into a higher-dimensional polynomial system and then restricts to a codimension-one slice. MTW do not supply a theorem that allows one to average in `c` and recover the specific slice `c=1`; their one-dimensional theorem again gives only almost-all information in an outer parameter.

Thus homogenization changes notation, not the fixed-target obstruction.

## 9. Domain and localization audit

MTW's basic domain is a product of the `n` and `m` ranges. Proposition 3.1 allows separate localization through `f_0(n)` and `theta(m)`. Therefore ordinary dyadic cutoffs would not be a serious issue **if** Route111's variables already had the required common-translate geometry.

The actual central Route111 domain also has the coupled condition
\[
N/L^C<ab<N-N/L^C,
\]
a hyperbolic truncation inside an anisotropic dyadic rectangle. This is not the stated MTW product domain and cannot be encoded by `f_0(n) theta(m)` before finding a compatible coordinate system.

One could imagine partitioning the hyperbolic boundary into many smaller boxes, but that does not address the fundamental bilinear/common-translate mismatch. Hence domain convexity is a secondary obstruction, not the main one.

For unbalanced blocks, anisotropy is essential: `A/B` may be a power of `N`. An isotropic `[X]^2` multivariate theorem would cover at most the balanced sector. Rescaling integer variables to an isotropic box introduces power-scale coefficients, which the published coefficient-uniformity does not permit.

The logarithmic weight itself is harmless in principle: on a dyadic `b` block, `log b / log N` is bounded and has bounded variation. A future theorem stable under one-variable smooth weights or partial summation can absorb it. The issue is the polynomial/domain geometry, not `log b`.

## 10. Verdict on direct MTW applicability

**No nonempty power-scale portion of the Route111 two-variable core is a direct instance of MTW Theorem 1.2, Theorem 1.3, or Proposition 3.1.**

More precisely:

- no invertible affine change can turn the two Möbius arguments into a common-translate univariate polynomial progression;
- no polynomial automorphism can do so either;
- the natural nonlinear substitution that makes the pair `mu(n)mu(n+m)` creates an `n`-dependent divisibility support and a joint quotient weight outside MTW;
- fixing a variable destroys the two-dimensional averaging and returns a fixed-target/growing-slope problem;
- diagonal slicing exposes a genuine two-variable polynomial system and power-scale slice coefficients;
- Theorem 1.3 is almost-all in the outer parameter, not every-target;
- MTW's main theorems require fixed polynomials, while Proposition 3.1 only permits mild, tightly controlled coefficient growth;
- the coupled hyperbolic/anisotropic Route111 domain is not part of the published theorem interface.

So there is no legal direct theorem invocation that yields a Route111 saving on a positive power-scale block.

## 11. Weakest useful multivariate quantitative extension

The weakest natural theorem that would actually imply the needed Route111 saving can be stated directly at the bivariate polynomial-value level rather than pretending the forms share a common translation.

### Proposed Route111-scale bivariate Möbius theorem

For every fixed `C_0,C,K>0`, uniformly for every sufficiently large integer target `N` and dyadic `A,B` satisfying
\[
A>N^{1/2}(\log N)^{-C_0},\qquad AB\asymp N,
\]
let
\[
\Omega_{A,B,C}(N)=
\left\{(a,b)\in\mathbb Z^2:
A<a\le2A,\ B<b\le2B,
\frac{N}{(\log N)^C}<ab<N-\frac{N}{(\log N)^C}
\right\}.
\]
Then for every one-variable weight `w` with bounded sup norm and bounded variation,
\[
\boxed{
\left|
\sum_{(a,b)\in\Omega_{A,B,C}(N)}
 w(b)\mu\bigl(Q_1(a,b)\bigr)
 \mu\bigl(Q_2(a,b)\bigr)
\right|
\ll_{C_0,C,K} AB(\log N)^{-K},
}
\]
for the fixed-degree bivariate system
\[
Q_1(a,b)=a,\qquad Q_2(a,b)=N-ab,
\]
with the estimate uniform in the translation constant `N` and in the anisotropic box.

This is a quantitative two-variable polynomial Möbius theorem with:

1. a genuine multivariate polynomial system rather than `n+P_i(m)`;
2. every-target uniformity in the constant term `N`;
3. anisotropic boxes `A x B` with `AB~N`;
4. central/hyperbolic localization (or enough smooth-domain uniformity to recover it);
5. arbitrary logarithmic saving.

Taking `w(b)=log b / log N` and one spare logarithm yields the weighted dyadic Route111 block. Summing the `O(log N)` relevant dyadic blocks and requesting a few spare logarithms gives `o(N/log N)` (indeed arbitrary-log saving) for the Route111 residual.

A stronger but more recognizable general theorem would allow any fixed-degree nondegenerate multivariate polynomial system `Q_i(x_1,...,x_r)` with translations/constants up to the natural value scale, over anisotropic convex/smooth domains. Route111 needs only the very special pair above.

### Relation to MTW's stated missing extension

MTW themselves explicitly say that extending Proposition 3.1 to **multivariate polynomials** is a missing ingredient for extending their prime-pattern theorem. This is directly aligned with Route111's need to see the bilinear polynomial `ab` as genuinely multivariate.

However, Route111 needs more than the weakest literal reading of that remark. A theorem that merely replaces `m` by a vector in
\[
n+P_i(\mathbf m)
\]
while still averaging over `n` would not by itself give an every-fixed-`N` bound for `mu(a)mu(N-ab)`. The Route111-sufficient extension must also be uniform in the target translation/constant and must accommodate the anisotropic two-variable domain (or provide an equivalent fixed-target slice theorem).

Thus the MTW remark correctly identifies the multivariate generalized-von-Neumann bottleneck, but the paper does not already contain the fixed-target anisotropic theorem needed here.

## 12. Final classification

- MTW Theorem 1.2 applies directly to Route111 dyadic core: **NO**.
- MTW Theorem 1.3 supplies every-target one-dimensional control: **NO; almost-all outer parameter only**.
- Proposition 3.1 accepts a genuine bilinear polynomial in both averaging variables: **NO**.
- Fixed versus `N`-dependent polynomial coefficients/constants matters: **YES; main theorems are fixed-polynomial, Prop. 3.1 only mildly coefficient-uniform**.
- Separate dyadic weights are the main obstruction: **NO; secondary/mostly harmless**.
- Coupled hyperbolic support and strong anisotropy are covered as stated: **NO**.
- Fixing one slope returns a fixed-target affine two-Möbius correlation: **YES**.
- An invertible affine or polynomial change can convert the core to a common-translate univariate MTW pair: **NO, proved above**.
- A nonlinear substitution can make the signs `mu(n)mu(n+m)`: **YES**, but it introduces the hard support `n | N-m` and a joint quotient weight, so **no MTW application**.
- A genuine multivariate quantitative extension would be relevant: **YES**.
- MTW explicitly identify extension of Proposition 3.1 to multivariate polynomials as missing: **YES**.
- That remark alone already supplies the fixed-target anisotropic Route111 theorem: **NO**.
- Route111 residual closed: **NO**.
- Goldbach conjecture: **OPEN**.
