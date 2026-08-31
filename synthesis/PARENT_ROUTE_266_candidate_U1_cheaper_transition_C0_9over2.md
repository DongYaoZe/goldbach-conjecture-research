# PARENT_ROUTE_266 — candidate cheaper U1 transition normalization, C0=9/2

Status: **HIGH-VALUE ONE-CHILD CANDIDATE; SOURCE/BLIND DUPLICATES REQUIRED. Goldbach OPEN.**

Input: G598. Parent directly checked the quoted BDT definition/theorem \(M(n,z)=\sum_{d|n,d\le z}\mu(d)\), \(\sum_{n\le x}M(n,z)^2\ll x\), the grouped Vaughan identity, and the displayed exponent arithmetic; the whole packet is not yet hostile-certified.

G598 replaces two overpayments in G583:

1. only the arithmetic scales \(a\sim A\), \(m\sim M\) are globally dyadically restored; a two-term additive-share partition chooses Poisson in the long \(b\) or \(f\) variable, reducing the dyadic cost from \(L^4\) to \(L^2\);
2. for the grouped Vaughan coefficient
\[
B(n)=\sum_{d\ell k=n\atop d\le U,\ell\le V}\mu(d)\Lambda(\ell)
=\sum_{\ell|n,\ell\le V}\Lambda(\ell)M(n/\ell,U),
\]
BDT's uniform mean square gives
\[
\boxed{\|B\|_2\ll P^{1/2}L},
\]
not \(P^{1/2}L^{5/2}\).

The resulting candidate ledger is
\[
\boxed{
\mathcal T_{\rm trans}^{\rm central}(Z)
\ll NZ^{-1/4}L^{9/2}+N^{1-c_\beta}}
\]
and, for exactly \(J\) prescribed macroscopic prime windows,
\[
\boxed{
\mathcal T_J^{\rm central}(Z)
\ll_J NZ^{-1/4}L^{7/2-J}+N^{1-c_\beta}}.
\]
Thus the proposed prescribed-window threshold is \(J=5\) (whereas \(J=4\) is insufficient in this ledger). For one fixed \((A,M)\) cell the proposed exponents are \(C_{0,cell}=5/2\), \(J_{min,cell}=3\).

The key audit questions are whether the two-dyad/additive-share reorganization is fully compatible with every Irving/Fouvry--Shparlinski theorem-facing interval and whether all physical localizer/numerator-gcd restorations truly remain outside the grouped BDT cancellation.
