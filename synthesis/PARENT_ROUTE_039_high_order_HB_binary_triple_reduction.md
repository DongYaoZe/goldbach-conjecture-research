# Parent Route 039 — high-order Heath--Brown removes j=2 and j=3; four quarter-scale factors remain

Date: 2026-08-29

Status: **[parent candidate reduction; j=2 mapping essentially proved, j=3 uses Maynard Triple and awaits hostile audit; four-quarter-factor obstruction survives]**.

## 1. Motivation

G58 found a genuine separate-cell obstruction in the order-5 Heath--Brown decomposition, represented by
\[
m_1,m_2\asymp x^{1/5},\qquad n_1,n_2\asymp x^{3/10}.
\]
This route observes that the obstruction depends on the freely chosen Heath--Brown order.  The identity is valid for every fixed integer `K>=1`, with
\[
m_i\le 2x^{1/K}.
\]
Choosing `K` larger makes the product of the Möbius variables small enough for existing uniform divisor-function theorems.

We deliberately apply the full Heath--Brown identity to `Lambda` **without first imposing the Lichtman roughness restriction**.  This is legitimate algebraically and lets us use Maynard's smooth/unrestricted divisor-function propositions directly.  Prime-power side terms are treated separately as usual.

## 2. j=1 is elementary Type I

A j=1 term is
\[
\sum_{m_1\le 2x^{1/K}}\mu(m_1)
\sum_{n_1\asymp x/m_1}(\log n_1)\Delta(m_1n_1;q,a).
\]
For fixed `m_1`, the `n_1`-interval has length at least
\[
x^{1-1/K+o(1)}.
\]
For root-adjacent `q=x^{1/2+o(1)}`, this is much longer than `q x^epsilon` for every fixed `K>=3` and small fixed epsilon.  Direct integer progression counting plus partial summation gives arbitrary logarithmic saving after summing the divisor-bounded `m_1` coefficient.

## 3. j=2: choose K>=9 and use the binary divisor theorem

Write
\[
m=m_1m_2,\qquad M\le x^{2/K+o(1)},
\]
and keep `n_1,n_2` as the two divisor variables.  For each fixed `m`, the congruence becomes
\[
n_1n_2\equiv a\bar m\pmod q
\]
when `(m,q)=1`; the non-coprime sector is local/negligible and can be separated exactly as in the preceding routes.

Maynard's uniform binary-divisor estimate (`Uniform.tex`, `lmm:DoubleDivisor`) gives an individual-modulus asymptotic uniformly for
\[
q\le X^{2/3-\epsilon},\qquad X\asymp x/M.
\]
The error is `O_A(X/(q log^A X))`.  Summing over `m~M` with the divisor-bounded convolution coefficient of `mu(m_1)mu(m_2)` costs only fixed logarithms.

At the root,
\[
Q=x^{1/2+o(1)},
\]
so the zero-order condition is
\[
\frac12<\frac23\left(1-\frac2K\right).
\]
This is strict iff `K>8`.  For `K=9`,
\[
\frac23(1-2/9)=\frac{14}{27}=\frac12+\frac1{54}.
\]
Thus every j=2 dyadic cell has a fixed exponent margin.  If one `n_i` is tiny, the same conclusion is even easier by absorbing it into the residual and summing the other long integer variable first.  The HB `log n_1` is handled by partial summation or absorbed into the residual coefficient when appropriate.

Hence the G58 order-5 cell `(1/5,1/5,3/10,3/10)` is a decomposition artifact:
\[
\boxed{K\ge9\quad\Longrightarrow\quad\text{all j=2 cells are covered at }Q=x^{1/2+o(1)}.}
\tag{J2}
\]

## 4. j=3: Maynard's uniform ternary-divisor proposition

Combine the three Möbius variables into
\[
m=m_1m_2m_3,\qquad M\le x^{3/K+o(1)},
\]
and leave the three dyadic `n_1,n_2,n_3` variables separate.  Their HB logarithm can be incorporated into a smooth dyadic weight at fixed logarithmic cost.

Maynard, *Primes in arithmetic progressions to large moduli III: Uniform residue classes*, Proposition `prpstn:Triple`, states for
\[
QR=x^{1/2+\delta},\qquad MN_1N_2N_3\asymp x
\]
that the complete uniform-residue discrepancy has arbitrary logarithmic saving provided
\[
M<\min\left(
\frac{R}{x^{4\delta}\log^C x},
\frac{Q^{1/2}}{x^{2\delta}\log^C x}
\right).
\tag{T}
\]
It permits an arbitrary divisor-bounded residual coefficient `alpha_m` and takes a supremum over `(a,qr)=1`.

For the balanced semiprime box,
\[
Q\asymp R\asymp x^{1/4},\qquad \delta=o(1),
\]
condition (T) is dominated by
\[
M<x^{1/8-o(1)}.
\]
Thus
\[
\frac3K<\frac18
\]
is sufficient.  Any fixed `K>24` gives a power margin; e.g. `K=26` gives
\[
3/26<1/8.
\]
The modulus sum in `Triple` is stronger than needed: the balanced prime-pair subset can be discarded from the absolute sum, and a bounded/polylog modulus weight can be normalized at logarithmic cost.

Therefore, subject only to the routine smoothing/coprimality bookkeeping,
\[
\boxed{K>24\quad\Longrightarrow\quad\text{all j=3 cells fit Maynard Triple.}}
\tag{J3-cand}
\]
This is the part assigned to hostile audit G61.

## 5. j=4: the stable four-quarter-factor obstruction

For j=4 the Möbius residual can be made tiny by increasing K, but this does not remove a cell with
\[
n_1,n_2,n_3,n_4\asymp x^{1/4},\qquad m_1\cdots m_4=x^{o(1)}.
\tag{Q4}
\]
No choice of two distinguished divisor variables makes the remaining residual `<x^{1/4}` with fixed margin; grouping into two halves gives the balanced Type-II scale `x^{1/2}:x^{1/2}`.

Maynard's own uniform-residue paper explicitly identifies this same obstruction: after Type II and Triple, the remaining hard terms include “convolutions of 4 terms each of length `x^{1/4+O(delta)}`”, and the paper says these cannot be handled in the fully uniform setting.  His Zhang-type workaround uses stronger factorization/residue structure; a literal balanced semiprime modulus has only two prime factors and does not meet the convenient three-factor architecture used to remove the four-factor term.

For `Q_1=Q_2=x^{1/4}`, Maynard's near-half Type-II proposition has the modulus-size condition
\[
Q_1^7Q_2^{12}<x^{4-10\epsilon},
\]
but the left side is `x^(19/4)`, so it fails badly.

Hence high-order HB does **not** erase the parity boundary; it relocates it to the structurally stable cell (Q4).

## 6. Relation to Route035

Route035/G57 already proves that the canonical sub-sector in which the four quarter-scale effective factors are themselves primes is absolutely negligible:
\[
P_{\mathrm{can},\Omega=4}=o(x/\log^2x)
\]
by a two-dimensional upper sieve on the last prime/reflected-prime pair.

Therefore the surviving four-quarter-factor obstruction is narrower:

> at least one of the quarter-scale factors must carry nontrivial rough/composite structure, or the cell must arise through a coefficient convolution not reducible to the canonical four-prime count.

This is the next analytic target.

## 7. Current classification

- arbitrary fixed Heath--Brown order K and cutoff `m_i<=2x^(1/K)`: **primary-source identity**;
- j=1 Type-I reduction: **standard / proved**;
- j=2 root coverage for K>=9 by the binary divisor theorem: **parent proved mapping, awaiting G61 hostile recheck**;
- j=3 root coverage for K>24 by Maynard Triple: **candidate theorem transfer, awaiting G61**;
- four `x^(1/4)` long factors disappear for large K: **refuted**;
- Maynard fully uniform machinery already controls the four-quarter-factor cell for balanced semiprime moduli: **refuted by his stated obstruction and size inequalities**;
- canonical four-prime sub-sector: **deleted by Route035/G57**;
- noncanonical composite/sieve four-quarter-factor sector: **open**;
- Goldbach conjecture: **open**.
