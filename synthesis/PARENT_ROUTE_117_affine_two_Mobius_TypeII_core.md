# Parent Route 117 — certified one-sided transformed Type-I elimination for the Route111 affine two-Möbius residual

Date: 2026-08-30
Status: **HOSTILE-CORRECTED by G238/G242.** Exact reassembly, endpoint removal and the transformed Möbius-BV deletion are certified; the earlier claim that only a balanced square-root Type-II core remains is refuted. Goldbach remains open.

Recall
\[
\mathcal R(N)=
\sum_{2\le b\le N^{1/2}L^{B_0}}(\log b)
\sum_{Q<a<(N-R)/b}\mu(a)\mu(N-ba),
\qquad Q=N^{1/2}L^{-B_0}.
\]

## 1. Exact reassembly and endpoint removal
Define
\[
F_Q(x)=\sum_{a\mid x,\ a>Q}\mu(a)\log(x/a).
\]
Then exactly
\[
\boxed{
\mathcal R(N)=\sum_{x+y=N,\ y>R}F_Q(x)\mu(y).
}
\tag{117.1}
\]
Using `|F_Q(x)|<=tau(x)log x/2` and the divisor summatory formula, for every fixed `A` one may impose
\[
\boxed{x,y>N/L^{A+4}}
\tag{117.2}
\]
with error `O_A(NL^{-A})`.

## 2. Legal Liouville square-divisor reduction
The exact identity
\[
\mu(n)=\sum_{d^2\mid n}\mu(d)\lambda(n/d^2)
\tag{117.3}
\]
reduces the first Möbius sign to a mixed affine `lambda-mu` correlation. The tail `d>L^{A+3}` is `O_A(NL^{-A-1})` under the inherited constraints. This reduction is valid but does not by itself close the residual.

## 3. Exact proper-divisor expansion and maximal Möbius BV
For `a>1`,
\[
\mu(a)=-\sum_{dm=a,\ m\ge2}\mu(d).
\tag{117.4}
\]
Hence exactly
\[
\mathcal R(N)=
-\sum_{b\ge2}(\log b)
\sum_{d\ge1}\mu(d)
\sum_{m\ge2,\ dm>Q,\ bdm<N-R}\mu(N-bdm).
\tag{117.5}
\]
For fixed `(b,d)`, the inner `m` variable lies in a single residue class modulo
\[
q=bd.
\]
The all-residue maximal Möbius-BV theorem therefore removes the complete transformed range
\[
\boxed{bd\le N^{1/2}L^{-B_*(A)}}
\tag{117.6}
\]
with `O_A(NL^{-A-1})` error. G242 supplied a fully legal treatment of the divisor multiplicity `tau(q)`, including the trivial `N/q+1` bound on the exceptional high-divisor-weight moduli.

Thus the strongest certified transformed formula is
\[
\boxed{
\mathcal R(N)=
-\!\!\sum_{\substack{b\ge2,d\ge1,m\ge2\\
dm>Q,\ bd>N^{1/2}L^{-B_*(A)}\\
bdm<N-R}}
(\log b)\mu(d)\mu(N-bdm)
+O_A(NL^{-A-1}),
}
\tag{117.7}
\]
and it remains valid after intersecting with the central condition from (117.2).

## 4. Correction: the survivor is not purely balanced Type II
From `bd>N^{1/2}L^{-B_*}` one only obtains
\[
m<N^{1/2}L^{B_*}.
\]
There is no upper bound forcing `bd` to remain near `sqrt N`, and no lower bound forcing `m` near `sqrt N`. Highly unbalanced slices survive; for example `m=2` is compatible with the exact constraints while `bd` is of order `N` on a central additive share.

Therefore the phrase “the residual is entirely a balanced square-root Type-II core” is withdrawn. What has actually been proved is a **one-sided transformed Type-I deletion**. The remaining problem is still a two-sign fixed-target affine correlation over both balanced and unbalanced post-BV sectors.

## 5. Research implication
Any future theorem must address (117.7) as a whole or exploit further structure in its large-`bd`/small-`m` and near-balanced parts. Treating every original slope `b` independently remains too strong: even `b=2` contains a pointwise two-Möbius fixed-target correlation.

Route118 gives a different, selector-specific two-sign residual for the reflected prime face; the two coordinates should not be conflated. Goldbach remains open.
