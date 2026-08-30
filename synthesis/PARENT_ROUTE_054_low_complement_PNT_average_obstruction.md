# Parent Route 054 — provisional resolution of the G80/G81 low-complement conflict

Date: 2026-08-29

Status: **[verified by parent rederivation and independent hostile audit G82; second redundant audit G83 pending]**.

## 1. Exact low-complement object

Route053/G70 legally pairs the mutual-high complementary divisors in the canonical squarefree three-prime complement

\[
m=p_1p_2p_3,\qquad p_1<p_2<p_3,
\]
with \(p_1,p_2=N^{1/4+o(1)}\), \(p_3=N^{1/2+o(1)}\).  The remaining high divisors with low complementary moduli \(k=1,p_1,p_2\) have combined physical coefficient

\[
\log(p_1p_2p_3)-\log(p_2p_3)-\log(p_1p_3)=-\log p_3.
\]

Thus the isolated physical remainder is

\[
L_{\rm low}(N)
=-\sum_{\rm canonical}\log p_3\,\Lambda(N-p_1p_2p_3),
\]
with the inherited ordering, squarefree, moving-endpoint, root-band and coprimality restrictions.

G80 and G81 define the same schematic arithmetic function.  Their disagreement is logical rather than notational: G81 argues that a fixed arbitrary target would need a parity-sensitive lower bound, while G80 varies the target and averages over it.

## 2. Varying-target PNT construction

Let \(X\to\infty\) and take primes independently in fixed-ratio intervals

\[
I_1=[0.60X^{1/4},0.61X^{1/4}],\quad
I_2=[0.70X^{1/4},0.71X^{1/4}],
\]
\[
I_3=[0.45X^{1/2},0.46X^{1/2}],\quad
I_q=[1.00X,1.01X].
\]

For every prime quadruple define

\[
N=p_1p_2p_3+q.
\]

Then

\[
0.189X\le m=p_1p_2p_3\le0.199226X,
\qquad
1.189X\le N\le1.209226X.
\]

For sufficiently large \(X\), all four primes are odd so \(N\) is even; the first two intervals are disjoint and ordered; \(m\) is squarefree; \(q>m\), hence \((m,N)=1\); and \(N-m=q\) is a genuine proper prime.  Moreover

\[
p_1p_2\in[0.42,0.4331]X^{1/2},\qquad
p_3\in[0.45,0.46]X^{1/2},
\]
so both exceed \(\alpha(N)=\sqrt N/(\log N)^L\) for every fixed \(L\) eventually.  Therefore every selected quadruple is an admissible contribution to the Route053 low-complement canonical remainder.

Each contributes

\[
-(\log p_3)(\log q)
\]
to \(L_{\rm low}(N)\).

## 3. Average size

The PNT in fixed-ratio intervals gives

\[
\#(I_1\cap\mathbb P)=(0.04+o(1))\frac{X^{1/4}}{\log X},
\]
\[
\#(I_2\cap\mathbb P)=(0.04+o(1))\frac{X^{1/4}}{\log X},
\]
while Chebyshev/PNT weighted sums give

\[
\sum_{p_3\in I_3}\log p_3=(0.01+o(1))X^{1/2},
\]
\[
\sum_{q\in I_q}\log q=(0.01+o(1))X.
\]

Hence

\[
\sum_{\substack{1.189X\le N\le1.209226X\\N\ \mathrm{even}}}
(-L_{\rm low}(N))
\ge(1.6\times10^{-7}+o(1))\frac{X^2}{\log^2X}.
\]

The target interval contains at most \((0.010113+o(1))X\) even integers.  Therefore at least one even \(N\) satisfies

\[
-L_{\rm low}(N)
\ge(1.58\times10^{-5}+o(1))\frac{X}{\log^2X}.
\]

Since \(N\asymp X\), this yields an absolute \(c>0\) and infinitely many even targets such that

\[
\boxed{L_{\rm low}(N)\le-c\frac{N}{\log^2N}.}
\]

Taking, for example, a geometrically separated sequence of \(X\)'s makes the chosen targets distinct.

## 4. Logical consequence

This refutes the unconditional uniform statement

\[
L_{\rm low}(N)=o(N/\log^2N)\qquad(N\to\infty,\ N\ \mathrm{even}).
\]

It does **not** prove such a lower bound for an arbitrary fixed target, and in particular does not prove it on the hypothetical subsequence of Goldbach counterexamples.  Therefore the parent strategy may still use counterexample-specific support information or cancellation with other Route006 sectors.

The G81 sentence saying the little-o statement is “not mathematically refuted” appears to overlook this varying-target averaging argument.  The fixed-target parity obstacle does not prevent refuting a uniform all-target little-o statement by averaging over targets.

## 5. Strategic update

The isolated low-complement remainder should no longer be targeted for a uniform little-o estimate.  Viable continuations are:

1. cross-sector signed cancellation before absolute values;
2. a counterexample-specific one-sided constant using Routes010/014 support restrictions;
3. a transpose/global reciprocal decomposition that keeps the mutual-high log-ratio gain while coupling the low remainder to another physical sector.

G82 independently reconstructed the exact Route053 object, all support/moving-endpoint/U7/coprimality conditions, the PNT reindexing and the infinitude step, and verified the obstruction. G83 remains as a second redundant audit. The result is therefore promoted from provisional to verified, subject only to ordinary future correction if G83 finds a new defect.

Goldbach conjecture remains open.
