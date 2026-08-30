# Parent Route 056 — exact composite-sector excision principle

Date: 2026-08-29

Status: **[new exact algebraic principle + candidate application to canonical Omega=3 root sector; requires hostile audit]**.

## 1. Exact pointwise cancellation for composite complements

For every integer `m>1`,

\[
-\sum_{d\mid m}\mu(d)\log d=\Lambda(m).
\tag{1}
\]

In Route006, after squarefree bookkeeping, the low/high hyperbola split is exactly a partition of the divisors of `m=N-n` at `d<=alpha` and `d>alpha`.  Therefore for every squarefree composite `m`,

\[
\Lambda(m)=0,
\]
and hence the complete physical contribution of that fixed complement to `S1+S2` is exactly zero:

\[
\boxed{W_{\rm low}(m)+W_{\rm high}(m)=0,}
\tag{2}
\]
where
\[
W_{\rm low}(m):=-\sum_{d\mid m,\ d\le\alpha}\mu(d)\log d,
\qquad
W_{\rm high}(m):=-\sum_{d\mid m,\ d>\alpha}\mu(d)\log d.
\]

This identity is pointwise in `m`; it preserves the reflected prime weight `Lambda(N-m)` and does not invoke any distribution theorem.

## 2. Sector-excision lemma

Let `B_N` be **any** set of squarefree composite complements `m<N`, allowed to depend on `N`, factor geometry, ordering, and the cutoff `alpha`.  Define

\[
S_i^{B}:=\sum_{m\in B_N}\Lambda(N-m)W_i(m),\qquad i=1,2.
\]

Then by (2),

\[
\boxed{S_1^{B}+S_2^{B}=0.}
\tag{3}
\]

Consequently the exact Route006 decomposition may be rewritten as

\[
\widetilde r(N)
= S_1^{\neg B}+S_2^{\neg B}+\text{(the same negligible prime-power bookkeeping)},
\tag{4}
\]

with **no need to estimate the high-divisor piece on `B` at all**.

This is not the globally circular recombination criticized in Route049: only a selected composite sector is deleted, while prime complements are untouched and the rest of the Route006 low-divisor main term remains available.

The analytic price is instead to show that the removed low-divisor positive/main contribution `S1^B` is small compared with the proven Route008/010 positivity margin.

## 3. Canonical Omega=3 root sector

Take `B=B_3^{root}` consisting of squarefree

\[
m=p_1p_2p_3,\qquad p_1<p_2<p_3,
\]
inside the canonical root geometry

\[
p_1,p_2=N^{1/4+o(1)},\qquad p_3=N^{1/2+o(1)},
\]
with
\[
p_1p_2>\alpha,\qquad p_3>\alpha,
\qquad \alpha=\frac{\sqrt N}{(\log N)^L}.
\]

The low divisors are `1,p1,p2`, so

\[
W_{\rm low}(m)=\log p_1+\log p_2=\log(p_1p_2),
\tag{5}
\]
while Route053/G80 gives

\[
W_{\rm high}(m)=-\log(p_1p_2).
\tag{6}
\]

Equivalently, the mutual-high reciprocal pair contributes
\(
\log(p_3/(p_1p_2))
\)
and the low-complement high divisors contribute `-log p3`, whose sum is (6).

Thus the entire canonical Omega=3 physical sector vanishes pointwise after low/high recombination.

## 4. Size of the low-side price

The removed low-side mass is nonnegative on the proper-prime reflected part:

\[
S_{1,B}
=\sum_{m=p_1p_2p_3\in B}
\Lambda(N-m)\log(p_1p_2).
\tag{7}
\]

Fix `A=p1 p2`.  Then `p3` and `N-Ap3` are two primitive linear forms (outside the negligible gcd/prime-power sectors already audited in G80/G81).  A standard dimension-two Selberg/Brun upper sieve gives, for each admissible factor box, the critical scale

\[
S_{1,B}(\text{box})\ll
\frac{N}{\log^2N}\,\mathfrak C_{A,N}
\tag{8}
\]
with the usual local product.  The exact local-factor and number-of-box losses must be controlled uniformly; this route does **not** yet assert a global numerical constant.

However the required comparison is now with the **global** Route008 margin

\[
\mathfrak S(N)(1-\mathcal A(N))N\gg \frac{N}{\log N},
\tag{9}
\]
not with one dyadic Route010 block of size `N/log^2N`.

Therefore it would suffice to prove the much weaker sector-price estimate

\[
\boxed{S_{1,B_3^{root}}=o(N/\log N).}
\tag{10}
\]

Any bound of the form

\[
S_{1,B_3^{root}}
\ll \frac{N}{\log^2N}(\log\log N)^C
\tag{11}
\]
for fixed `C` is already enough.

This is qualitatively different from G80's obstruction: G80 proves that `S_{1,B}` (equivalently the opposite high piece) can genuinely be of order `N/log^2N` for infinitely many even targets.  That does **not** refute (10); indeed `N/log^2N=o(N/log N)`.

## 5. Why this could remove the current Omega=3 bottleneck

Route053's reciprocal pairing reduced the mutual-high derivative but transported it to the low-complement high terms, producing a sign-definite `N/log^2N` scale object.  Trying to show that object is `o(N/log^2N)` is false/overstrong (Route054).

Sector excision changes the target: instead of estimating that negative high piece, delete the entire composite physical sector using (3), paying only its positive low-side mass against the much larger global positivity reserve.

If (10) is established uniformly, then the complete canonical Omega=3 root sector may be removed **before** any dyadic bad-block argument.  The Route010 dyadic witness is then formed only from the surviving complement sectors.

## 6. Critical audit questions

1. Does deleting `B` from `S1` invalidate the evaluation of the remaining `S1` main term in a way not captured by subtracting `S1^B`?  Algebraically no; analytically one needs a one-sided upper bound for `S1^B`.
2. Can the canonical root sector be covered by only `(loglog N)^{O(1)}` multiplicative factor boxes, or can the partition loss reach a power of `log N`?  Use smooth/polylog ratio boxes rather than unit dyadic boxes if needed.
3. Can the local factor in the two-linear-form sieve be averaged over `A=p1p2` and compared to the parent singular series uniformly enough to prove (10)?
4. Are the prime-power and `(A,N)>1` sectors still power-negligible after this one-sided upper bound? G80/G81 say yes, but recheck.
5. More ambitiously, characterize the largest analytically bad composite set `B` whose low-side price is `o(N/log N)`.  If all current root-endpoint survivors can be so excised, the parity obstruction moves to denser composite sectors or prime complements.

## 7. Current conclusion

The exact sector-excision principle (3) is proved algebraically.  Its canonical Omega=3 application reduces the previous false/critical target

\[
L_{low}=o(N/\log^2N)
\]

to the substantially weaker and plausibly standard upper-bound target

\[
S_{1,B_3^{root}}=o(N/\log N).
\]

This is a potentially material simplification and should be attacked before further attempts to prove cancellation inside the isolated G80 low-complement remainder.

Goldbach remains open.
