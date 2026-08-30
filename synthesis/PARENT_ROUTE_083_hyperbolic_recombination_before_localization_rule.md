# Parent Route 083 — full-hyperbola recombination must precede rough-parity localization

Date: 2026-08-29

Status: **proved theorem-design rule from G146 + G150; no Goldbach closure.**

## 1. The two apparently conflicting facts

At the promoted subpower cutoff
\[
\alpha_0=\exp((\log\log(3N))^3),
\]
G146 and G150 establish two facts which must be kept together.

For a fixed least prime `p` and a fixed-depth rough cutoff `X=p^u`,
\[
H_p(X):=\sum_{c\le X\atop P^-(c)>p}\frac{\mu(c)}c
\to \rho_D(u)>0
\]
for every fixed finite `u`. In particular, an individual `c` band or a finite collection of fixed-depth bands has a genuine nonzero signed major main.

But when the **complete hyperbolic `c,d` range** is recombined first, the prime-divisor condition `d>p` gives the large endpoint
\[
X\asymp Y/p^2,
\qquad Y=pcd\asymp N,
\]
so `log X asy log N`; G150 then proves
\[
H_p(X)=O_A((\log N)^{-A})
\]
for every fixed `A`.

There is no contradiction. The saving is a cancellation accumulated across an unbounded rough depth
\[
\frac{\log X}{\log p}\to\infty.
\]

## 2. Exact same-frequency warning

The prime-divisor peel
\[
\mu(r)=-\frac1{\log r}\sum_{cd=r}\mu(c)\Lambda(d)
\]
has, on squarefree support,
\[
-\mu(c)\frac{\log d}{\log r}
=\mu(r)\frac{\log d}{\log r}.
\]
Thus all peel representations of one fixed physical frequency `r` have the same original `mu(r)` sign. For any selected set `U` of `c` values the recombined coefficient is
\[
\mu(r)W_U(r),\qquad 0\le W_U(r)\le1.
\]
Enlarging `U` does not create pointwise or Parseval cancellation.

The G150 saving is instead a cancellation of the **major average across different rough integers** after the complete hyperbolic range is restored.

## 3. c=1 is part of the cancellation

The zero-free rough harmonic identity is
\[
\sum_{c\le X\atop P^-(c)>p}\frac{\mu(c)}c,
\]
with the convention that `c=1` is included. Analytically, the zero of `1/zeta(1+s)` cancels the Perron `1/s` pole only for this complete normalization.

If `c=1` is removed, the coefficient becomes
\[
H_p(X)-1,
\]
which tends to `-1` rather than zero. Hence the quotient-prime endpoint `c=1` cannot be separated, estimated independently, and then omitted before applying the subpower major cancellation.

This is especially important because `c=1` is exactly one of the adverse Route070/078 layers when viewed sectorwise.

## 4. The exact denominator does not justify early localization

At major-main level, set
\[
Y=pcd.
\]
Then
\[
\frac1{\log(cd)}=\frac1{\log(Y/p)},
\]
which is independent of `c`. Therefore there is no analytic need to Mellin-localize `c` before the rough harmonic sum is taken. The correct order is:

1. retain the exact least-prime selector and the full `c,d` hyperbola;
2. pass to the product coordinate `Y=pcd`;
3. keep `c=1`;
4. sum the complete rough harmonic coefficient up to the endpoint forced by `d>p`;
5. only after this cancellation may one split the remaining minor/error object.

Any decomposition that first takes absolute values, Cauchy, or independent estimates on fixed-depth `c` bands forfeits the proven zero-free cancellation.

## 5. Relation to Route080

Route080 gives a parallel rule on the physical cutoff side:
\[
P(N^{1/3})-P(\alpha_0)=O_A(N/\log^A N)
\]
only for the **whole physical packet**. It does not imply semiprime-, Omega-, least-prime-, or boundary-sector invariance.

Thus both currently proved large cancellations have the same architecture:

- Route080: recombine all physical sectors before changing hyperbola cutoff;
- Route081/G150: recombine the complete rough `c,d` hyperbola before invoking subpower Möbius cancellation.

This is now a hard design constraint, not a stylistic preference.

## 6. Consequence for future theorem statements

A candidate pre-Cauchy theorem should not be stated cellwise unless the cells are known to preserve these cancellations. The safest theorem-facing object is a product-shell / whole-hyperbola signed block in which:

- the canonical least prime `p` remains exposed;
- `c=1` and all rough `c` depths up to `d>p` remain together;
- the physical `W_high` and multiple-small-prime boundary complements needed by Route080 remain available for final recombination;
- explicit major/diagonal terms are subtracted only after their cross-sector cancellation is computed.

The remaining problem is therefore not “estimate every adverse parity cell sharply”. Such a program is known to be false or quantitatively impossible from Routes075–076. It is to estimate a coarse signed block **after** all cancellations that require large hyperbolic support have occurred.

Goldbach remains open.
