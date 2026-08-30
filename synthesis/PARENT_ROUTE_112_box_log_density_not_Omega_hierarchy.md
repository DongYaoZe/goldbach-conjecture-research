# Parent Route 112 — box-log density ledger; formal Omega hierarchy is false

Date: 2026-08-30
Status: **hostile-certified no-go / structural density lemma**, from G211 and independently strengthened by G217. Goldbach remains open.

A tempting rule for the raw Route100 physical equation
\[
ab+cd=N
\]
is that a cell with `a` a product of `r` primes and `c` a product of `s` primes should have size
\[
O\!\left(N/\log^{r+s-2}N\right).
\]
This is false uniformly over factor boxes.

## 1. Correct density unit
For a prime interval `I(P)` of fixed multiplicative width,
\[
\sum_{p\in I(P)}\frac1p\asymp\frac1{\log P}.
\]
Therefore a prime slot contributes one `1/log N` only when `P=N^{theta+o(1)}` with fixed `theta>0`. A subpower slot `P=(log N)^K` contributes only `1/loglog N`, and a fixed prime contributes no asymptotic prime-density logarithm.

The first-moment ledger on a long lattice line is therefore
\[
N(\log B)(\log D)
\prod_i\left(\sum_{p\in I(P_i)}\frac1p\right)
\prod_j\left(\sum_{q\in I(Q_j)}\frac1q\right),
\]
up to gcd and target-local factors. Formal `Omega` is not sieve dimension.

## 2. Explicit counterexamples
G211 proves for every sufficiently large even `N` semiprime--semiprime and prime--triple factor boxes with one subpower prime slot of size `(log N)^2` whose positive physical mass is
\[
\gg \frac{N}{\log N\log\log N},
\]
which is much larger than `N/log^2 N`.

Freezing that slot at the prime `2` strengthens both examples to
\[
\gg N/\log N.
\]
Parity merely forces one dense variable even; after dividing by `2`, the long coprime lattice remains.

G217 gives the sharper one-sided obstruction needed by Route100: there is a **negative** total-`Omega=5` anatomy
\[
a\asymp N^{1/4}\text{ prime},\qquad c=30q,\quad q\asymp N^{1/4}\text{ prime},
\]
with total physical mass
\[
\gg N.
\]
The same construction works for every fixed odd total `Omega>=3` after inserting fixed small primes.

## 3. Thin-line obstruction in balanced high-high boxes
Even when every prime factor lies in a positive-power box, a blanket multidimensional Selberg-sieve argument is not automatic. For fixed `a~A,c~C`, the central `(b,d)` line contains only
\[
O\!\left(1+\frac{N(a,c)}{AC}\right)
\]
points. On a symmetric high-high shell `A=C=N^t`, `t>1/2`, this is `O(1)` for coprime coefficients. Thus one cannot multiply independent one-dimensional sieve densities after first forming `a,c`; proving the expected logarithmic scale requires distribution for the underlying multilinear congruence surface.

## 4. Parent consequence
The following inference is forbidden:

> extra prime factors => extra powers of `1/log N` => all sufficiently high fixed-`Omega` cells are negligible.

The safe rule is:

> count actual reciprocal-prime density by factor scale; track gcd/local factors; and preserve signed cross-parity cancellation before absolute values.

This explains why Route100's parity decomposition is structural but not an absolute-mass strategy, and why Routes102/106 must recombine factors rather than truncate by formal `Omega`.

Goldbach remains open.

## G210 compatible positive-power subcase
G210 is compatible with this no-go because it assumes **every** prime factor lies in a fixed positive-power box `N^{theta_i}`. Under that hypothesis it proves a buffer-subset absolute upper hierarchy and, in the first high-high corridor, all cells with total `r+s>=5` are `o(N/log N)`. This must not be extrapolated to arbitrary fixed-`Omega` cells: G211/G217 counterexamples use subpower or fixed small prime factors. Thus the correct parent statement is scale-sensitive: high fixed `Omega` is harmless only when the factor-exponent geometry supplies enough positive-power prime-density logs or another proved buffer.
