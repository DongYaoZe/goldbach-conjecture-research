# Parent Route 111 — centered Route102 square-root Möbius-BV collar removal

Date: 2026-08-30
Status: **proved parent reduction using the already-audited maximal Möbius Bombieri–Vinogradov theorem; residual affine two-Möbius correlation open.**

Let
\[
R=\exp((\log\log(3N))^3),\qquad L=\log N,
\]
and recall the centered Route102 term
\[
\mathcal E_R(N)
:=\sum_{\substack{x+y=N\\y>R}}Q_R(x)\mu(y),
\qquad
Q_R=\mu_{>R}*\log.
\tag{111.1}
\]
The actual Route086 strict-high packet contains `\mathfrak S(N)\mathcal E_R(N)`; the factor `\mathfrak S(N)\ll\log\log(3N)` is harmless after taking one spare logarithm.

G232 observed that the centered term can be attacked directly in the original high-divisor coordinate, before any Buchstab stopping or Route105/106 boundary localization. Expanding `Q_R` coefficientwise gives the exact identity
\[
\boxed{
\mathcal E_R(N)
=\sum_{a>R}\mu(a)
  \sum_{\substack{b\ge1\\ab<N-R}}
  (\log b)\mu(N-ab).
}
\tag{111.2}
\]
The `b=1` terms vanish because `\log1=0`.

---

## 1. Maximal Möbius-BV input

The project has independently audited Murty–Vatwani, Proposition 3 (citing Siebert–Wolke): for every fixed `A>0` there is `B=B(A)` such that
\[
\boxed{
\sum_{q\le X^{1/2}/(\log X)^B}
\max_{r\pmod q}\max_{Y\le X}
\left|\sum_{\substack{n\le Y\\n\equiv r\pmod q}}\mu(n)\right|
\ll_A \frac{X}{(\log X)^A}.
}
\tag{111.3}
\]
Crucially, the theorem maximizes over **all** residue classes; no reduced-residue hypothesis is needed here.

Fix a desired final exponent `A` and choose `B=B(A+10)` in (111.3). Put
\[
Q_{\rm BV}:=N^{1/2}L^{-B}.
\tag{111.4}
\]

---

## 2. Fixed-a Abel summation

For fixed `a`, substitute
\[
n=N-ab.
\]
Then `n\equiv N\pmod a`, `R<n\le N-a`, and
\[
\log b=\log\frac{N-n}{a}.
\]
Define
\[
B_a(t):=\sum_{\substack{n\le t\\n\equiv N\pmod a}}\mu(n).
\]
On the interval relevant to (111.2), the weight
\[
w_a(n):=\log\frac{N-n}{a}
\]
has endpoint size and total variation `O(L)`. Abel summation therefore gives uniformly in `a`
\[
\boxed{
\left|
\sum_{\substack{b\ge1\\ab<N-R}}
(\log b)\mu(N-ab)
\right|
\ll L\max_{t\le N}|B_a(t)|.
}
\tag{111.5}
\]
No prime or quotient condition remains.

---

## 3. The whole high-divisor collar up to the square root is negligible

Take absolute values only after the fixed-`a` Abel step. Since `|\mu(a)|\le1`, summing (111.5) over
\[
R<a\le Q_{\rm BV}
\]
and applying (111.3) with `X=N` yields
\[
\boxed{
\mathcal E_R^{R<a\le Q_{\rm BV}}(N)
\ll_A \frac{N}{L^A}.
}
\tag{111.6}
\]
After restoring `\mathfrak S(N)`, one requests one additional spare power of `L`, so the same arbitrary-log conclusion holds for the actual centered Route086 contribution.

This is a genuine fixed-target estimate. It is substantially stronger than merely knowing one-variable Fourier cancellation of a stopped rough-Möbius sequence: **every original high Möbius divisor from the subpower cutoff `R` all the way to the classical square-root BV level is removed at once.**

No `R`, `R^2`, or stopping-family cardinality loss occurs.

---

## 4. Exact residual after the collar is removed

For the remaining range `a>Q_{\rm BV}`, the product condition in (111.2) forces
\[
b<N/a<N/Q_{\rm BV}=N^{1/2}L^B.
\]
Swapping the finite sums gives
\[
\boxed{
\mathcal E_R^{a>Q_{\rm BV}}(N)
=
\sum_{2\le b\le N^{1/2}L^B}
(\log b)
\sum_{\substack{Q_{\rm BV}<a<(N-R)/b}}
\mu(a)\mu(N-ba).
}
\tag{111.7}
\]
(The harmless exact integer endpoints may be written with floors; `b=1` vanishes.)

Thus the surviving centered obstruction is an explicit pointwise affine **two-Möbius correlation**. It is no longer an aggregation problem over individual Buchstab stopping cells.

A sufficient new theorem is, schematically,
\[
\sum_{2\le b\le N^{1/2}L^B}(\log b)
\sum_{Q_{\rm BV}<a<(N-R)/b}
\mu(a)\mu(N-ba)
=o(N/L),
\tag{111.8}
\]
or preferably an arbitrary-log bound, uniformly for every sufficiently large even `N`.

The currently audited Murty–Vatwani theorem controls one Möbius progression at a time; it does not estimate the doubly oscillating affine form (111.7). Early Cauchy/absolute values would erase precisely the two-Möbius cancellation one now needs.

---

## 5. Correction to an earlier centered stopping subcase

G232 also found an explicit correction to G221's early anatomy statement. If squarefree `y>R` has increasing primes `p_1<\cdots<p_k` and `c_*=p_1\cdots p_j` is the unique first product exceeding `R`, then it is **false** that `p_j>R` forces `j=1`.

Example:
\[
R=10,\qquad y=22=2\cdot11,
\qquad c_*=22,\quad p_j=11>R,\quad j=2.
\]
The valid unique-stopping identity in Route106 remains unchanged:
\[
c_*>R,\quad c_*/p_j\le R,
\qquad
\mu(y)=(-1)^j\mu(y/c_*),
\qquad
P^-(y/c_*)>p_j.
\]
Route106 has been patched with this guardrail.

G232's sharper exact dichotomy is
\[
\boxed{
p_j\le R\iff s_R(y)>R,
\qquad p_j>R\iff s_R(y)\le R.}
\tag{111.9}
\]
The pure `R`-rough case is only the subcase `s_R(y)=1`.

This correction does not affect (111.2)--(111.7), which do not use the stopping decomposition.

---

## 6. Relation to Routes109 and 110

Route109 packages the complete-small-radical centered Möbius selector into a single signed convolution and removes a false `R^2` aggregation barrier at the one-variable Fourier level. Route110 gives an independently audited reciprocal large-small-radical tail when the fixed-N summation genuinely supplies `1/m`.

Route111 is stronger in a different direction: for the **original centered high divisor `a`**, it removes the entire interval
\[
R<a\le N^{1/2}L^{-B}
\]
without any small-radical decomposition at all.

The variables in Routes109/110 and the Route106 crossing divisor must still not be identified termwise.

---

## 7. Classification

- exact expansion (111.2): **PROVED**;
- fixed-`a` Abel estimate (111.5): **PROVED**;
- centered collar `R<a\le N^{1/2}L^{-B}` arbitrary-log negligible: **PROVED from audited maximal Möbius-BV**;
- nonprimitive residues cause a problem here: **NO**, because (111.3) maximizes over all residue classes;
- residual reduction to affine two-Möbius form (111.7): **EXACT**;
- current cited machinery proves (111.8): **NO**;
- earlier implication `p_j>R=>j=1`: **REFUTED**;
- Goldbach conjecture: **OPEN**.
