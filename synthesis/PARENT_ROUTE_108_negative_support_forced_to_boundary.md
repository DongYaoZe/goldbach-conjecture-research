# Parent Route 108 — negative support is forced to the threshold boundary, except for an explicit centered small-radical class

Date: 2026-08-30
Status: **exact one-sided structural lemma; analytic estimation open.**

Routes102/105/106 show that the strict-high divisor coefficient
\[
Q_R(n)=\sum_{\substack{c\mid n\\c>R}}\mu(c)\log(n/c)
      =-\sum_{\substack{m\mid n\\m>1}}M_R(m)\Lambda(n/m)
\tag{108.1}
\]
has two qualitatively different sources: an `R`-rough part and a threshold-crossing small-radical part.

Define
\[
s_R(n):=\prod_{\substack{p\mid n\\p\le R}}p.
\tag{108.2}
\]
Route108 observes that this yields a useful **one-sided sign localization**, even though the full coefficient has both signs by Route104.

---

## 1. If the small radical is complete, Q_R is nonpositive

Assume
\[
s_R(n)\le R.
\tag{108.3}
\]
For every divisor `m|n`, one has `s_R(m)|s_R(n)`, hence `s_R(m)<=R`. By Route105,
\[
M_R(m)=
\begin{cases}
1,&s_R(m)=1,\\
0,&1<s_R(m)\le R.
\end{cases}
\tag{108.4}
\]
Therefore (108.1) becomes
\[
\boxed{
Q_R(n)=
-\sum_{\substack{m\mid n\\m>1\\P^-(m)>R}}
\Lambda(n/m)\le0.
}
\tag{108.5}
\]
Consequently
\[
\boxed{Q_R(n)>0\Longrightarrow s_R(n)>R.}
\tag{108.6}
\]
Positive `Q_R` is forced onto the exact threshold-crossing support of Route105.

This does not contradict Route104's positive family: its small radical is `2p>R`.

---

## 2. Explicit formula on the nonboundary support

Write uniquely
\[
n=a u,
\tag{108.7}
\]
where all prime factors of `a` are `<=R` (with their full exponents) and `u` is `R`-rough. Under `s_R(n)<=R`, (108.5) gives an exact trichotomy.

### No small prime: a=1
Then `n=u` is R-rough and
\[
\boxed{Q_R(n)=\Lambda(n)-\log n\le0.}
\tag{108.8}
\]
This includes `Q_R(p)=0` for a prime `p>R`, `Q_R(p^e)=-(e-1)log p`, and `Q_R(n)=-log n` for an R-rough non-prime-power composite.

### Exactly one distinct small prime
If
\[
a=\ell^e,
\qquad \ell\le R,
\qquad u>1,
\tag{108.9}
\]
then the only rough divisor `m>1` for which `n/m` can be a prime power is `m=u`, and
\[
\boxed{Q_R(n)=-\log\ell.}
\tag{108.10}
\]
If `u=1`, then no nontrivial rough divisor occurs and `Q_R(n)=0`.

### At least two distinct small primes
If `a` contains at least two distinct primes, `n/m` contains those two primes for every rough divisor `m`, so every von-Mangoldt term in (108.5) vanishes:
\[
\boxed{Q_R(n)=0.}
\tag{108.11}
\]

Thus the entire nonboundary support has an explicit deterministic coefficient.

---

## 3. Ordinary strict-high-high negative mass needs a boundary side

The ordinary packet is
\[
\mathcal H_R^{(0)}(N)
=\sum_{x+y=N}Q_R(x)Q_R(y).
\tag{108.12}
\]
If both
\[
s_R(x)\le R,
\qquad s_R(y)\le R,
\]
then by (108.5) both coefficients are nonpositive, hence
\[
Q_R(x)Q_R(y)\ge0.
\]
Therefore
\[
\boxed{
Q_R(x)Q_R(y)<0
\Longrightarrow
s_R(x)>R\ \text{or}\ s_R(y)>R.
}
\tag{108.13}
\]
This is an exact one-sided reduction: the **negative part** of the ordinary high-high packet is supported on pairs with at least one threshold-crossing small radical.

This is strictly stronger for a lower-bound strategy than G226's global statement that `M_R` has large second moment. The rough/nonboundary support can be large in `L^2`, but its ordinary pair contribution is nonnegative and need not be bounded from above.

The theorem-facing ordinary task may therefore focus on mixed boundary/nonboundary and boundary/boundary pairs while discarding nonboundary/nonboundary pairs in a lower bound.

---

## 4. Centered coefficient: exact exceptional sign class

Route102 uses
\[
Q_R^G(y)=Q_R(y)+\mathfrak S(N)\mu(y)1_{y>R}.
\tag{108.14}
\]
Even when `s_R(y)<=R`, the centered atom can make `Q_R^G(y)` positive. The trichotomy above makes this explicit.

For `y>R` with `s_R(y)<=R`:

1. If `mu(y)=0`, then `Q_R^G(y)=Q_R(y)<=0`.
2. If `mu(y)=-1`, then `Q_R^G(y)<0`.
3. Only `mu(y)=+1` can create a positive centered coefficient.

Because `mu(y)=+1` forces `y` squarefree, the small part `a` in (108.7) is squarefree.

### R-rough squarefree case
If `a=1` and `mu(y)=+1`, then `y` has at least two prime factors `>R`, so
\[
Q_R^G(y)=-\log y+\mathfrak S(N).
\tag{108.15}
\]
Using the standard bound `mathfrak S(N)<<loglog(3N)` from Route100 and `log y>=2log R=2(loglog(3N))^3`, one has for sufficiently large `N`
\[
\boxed{Q_R^G(y)<0.}
\tag{108.16}
\]
Thus the fully rough branch remains safe.

### Exactly one distinct small prime
If `a=ell`, `ell<=R`, and `u>1`, then
\[
Q_R^G(y)=-\log\ell+\mathfrak S(N)\mu(y).
\tag{108.17}
\]
For `mu(y)=+1`, this is positive exactly when
\[
\boxed{\log\ell<\mathfrak S(N).}
\tag{108.18}
\]
Hence the exceptional small prime lies below
\[
\ell<\exp(\mathfrak S(N))=(\log N)^{O(1)}
\tag{108.19}
\]
using `mathfrak S(N)<<loglog N`.

### At least two distinct small primes with complete radical
If the squarefree small part `a` has at least two primes and `a=s_R(y)<=R`, then `Q_R(y)=0`. Hence
\[
\boxed{Q_R^G(y)=\mathfrak S(N)\mu(y).}
\tag{108.20}
\]
The positive subcase is exactly `mu(y)=+1`.

Therefore, away from threshold crossings, the only possible positive centered coefficient is an explicit squarefree small-radical parity class:

- one small prime `ell<exp(mathfrak S(N))` with the total squarefree parity even; or
- at least two distinct small primes with product `<=R` and total squarefree parity even.

This is precisely the residual class assigned to G232.

---

## 5. Consequence for the full strict-high-high lower-bound problem

The full asymmetric packet is
\[
\mathcal H_R(N)=\sum_{x+y=N}Q_R(x)Q_R^G(y).
\tag{108.21}
\]
For a term to be negative, one of the following must occur:

1. **ordinary threshold boundary:** `s_R(x)>R` or `s_R(y)>R`, so a sign-changing Route105/106 boundary coefficient is present;
2. **centered complete-small-radical exception:** `s_R(x)<=R`, `s_R(y)<=R`, `Q_R(x)<0`, and `Q_R^G(y)>0`, forcing the explicit squarefree class of Section 4.

Thus
\[
\boxed{
\text{negative support of }\mathcal H_R
\subset
\{s_R(x)>R\text{ or }s_R(y)>R\}
\cup \mathcal C_R^{\rm cent},
}
\tag{108.22}
\]
where `C_R^cent` is the explicit nonboundary centered class above.

This is a genuine narrowing of the one-sided theorem target. It does **not** prove that either remaining class has small total negative mass.

---

## 6. Relation to active children

- G230 targets the ordinary threshold-boundary part, especially macroscopic giant-prime times subpower crossings.
- G231 audits the reciprocal small-radical structure and what truncations are legitimate.
- G232 targets the centered complete-small-radical parity exception together with the centered threshold boundary.
- Route107 warns that completing these pieces separately all the way to smooth packets returns the original `r_Lambda` and `C_mu` obstructions.

The opportunity, if any, is therefore one-sided: prove that the **negative-support subclasses** in (108.22) are too small or cancel before the Route107 completion step.

Goldbach remains **OPEN**.
