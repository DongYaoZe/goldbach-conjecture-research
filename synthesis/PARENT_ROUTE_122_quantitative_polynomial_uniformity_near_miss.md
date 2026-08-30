# Parent Route 122 — quantitative polynomial Möbius uniformity is a close near-miss, but the fixed-target bivariate core is outside the published common-shift interface

Date: 2026-08-30
Status: **parent source-map / theorem-interface candidate, pending G257/G258 independent source audits.** Goldbach remains open.

The centered master core contains dyadic pieces of the form
\[
\mathcal C_{A,B}(N)
=\sum_{a\asymp A}\sum_{b\asymp B}
\mu(a)\mu(N-ab)W(a,b),
\qquad AB\asymp N,
\tag{122.1}
\]
with `A` at or above the square-root collar and fixed target `N`.

## 1. Existing qualitative polynomial-Möbius theorem
Matomäki--Radziwiłł--Tao--Teräväinen--Ziegler (Annals 2023, Theorem 1.10) allow genuinely multivariate polynomial parameters `m in [x^epsilon]^r`: for fixed integer polynomials `P_i(m_1,...,m_r)` with pairwise nonconstant differences,
\[
\mathbb E_m
\left|
\mathbb E_{n\le x}
\lambda(n+P_1(m))\cdots\lambda(n+P_k(m))
\right|=o(1).
\tag{122.2}
\]
This is multivariate in the polynomial parameter, but it retains one indispensable **common additive shift variable `n`** which is averaged over a macroscopic interval.

## 2. 2026 quantitative upgrade
Matthiesen--Teräväinen--Wang, Mathematika 72 (2026), prove arbitrary-log quantitative estimates for the same polynomial-progression architecture. Their quantitative generalized von Neumann Proposition 3.1 controls averages
\[
\sum_{n,m}\theta(m)f_0(n)\prod_j f_j(n+P_j(m))
\tag{122.3}
\]
for one polynomial parameter variable in the published proposition, with coefficient losses polynomially controlled; the Möbius theorem then uses quantitative Gowers uniformity to obtain arbitrary powers of logarithm.

The paper explicitly notes that Tao--Ziegler's qualitative prime theorem works for multivariate polynomial parameters, but that a quantitative multivariate version would require extending Proposition 3.1 to multivariate polynomials.

## 3. Why Route111 does not map to the published common-shift theorem
The pair in (122.1) is
\[
P_1(a,b)=a,
\qquad
P_2(a,b)=N-ab.
\tag{122.4}
\]
There is no legal substitution expressing both as
\[
n+Q_1(m),\qquad n+Q_2(m)
\]
with `Q_i` independent of `n`, while preserving the fixed target `N` and both averaging dimensions `a,b`.

- Taking `n=a` makes the second form `N-bn`, whose coefficient of `n` depends on `b` rather than having the form `n+Q(b)`.
- Taking `n=N-ab` makes `a` a quotient depending jointly on `n,b`.
- Taking `n=N` turns `N-ab` into `n-ab`, but the first Möbius factor `mu(a)` then lies in the parameter weight; more importantly the theorem would need to average `n=N` over a macroscopic interval. Its average/almost-all-in-`n` conclusion cannot be specialized to every fixed Goldbach target.
- Freezing `b` returns the pointwise one-variable affine two-Möbius correlation, including the fixed `b=2` Chowla-type diagnostic.

Thus neither the 2023 qualitative theorem nor the 2026 arbitrary-log theorem directly estimates (122.1) for every fixed `N`.

## 4. Multidimensional box-norm technology now exists, but the arithmetic bridge is missing
Kravitz--Kuca--Leng, Advances in Mathematics 489 (2026), prove quantitative PET/concatenation estimates for general multidimensional polynomial progressions with the expected box-norm directions and polynomial parameter losses. This removes one major combinatorial obstacle that would arise in a truly multivariate generalized von Neumann argument.

However their theorem is a **box-norm control theorem for polynomial counting operators**, not by itself a Möbius correlation theorem for the bivariate polynomial-value system (122.4). A successful Route111 application still needs a theorem connecting the resulting anisotropic multidimensional box norms to quantitative Möbius uniformity, uniformly in the growing target/translation `N` and in dyadic scales `A,B` with `AB~N`.

## 5. Minimal quantitative interface suggested by the new literature
A theorem sufficient for the centered core would be a fixed-target bivariate generalized von Neumann estimate of the schematic form
\[
\boxed{
\left|
\frac1{AB}
\sum_{a\asymp A,b\asymp B}
F_1(a)F_2(N-ab)W(a,b)
\right|
\le
\operatorname{polylog}(N)^C
\min_i \|F_i\|_{\mathcal U(A,B,N)}^c
+L^{-A_0},
}
\tag{122.5}
\]
where the controlling norm `mathcal U` is one for which the known quantitative Gowers/nilsequence uniformity of Möbius supplies arbitrary-log decay, uniformly for the anisotropic square-root-scale boxes.

The desired theorem need not handle arbitrary multivariate polynomial systems; it only needs the bilinear polynomial pair `(a,N-ab)`. Determining its exact PET/box-norm complexity and whether Kravitz--Kuca--Leng plus existing Möbius Gowers estimates already imply a nonempty exponent region is delegated to G258.

Route122 is a near-miss map, not a claimed estimate. Goldbach remains open.
