# G220 RESULT — Route101 negative parity mass audit

Date: 2026-08-30

## Verdict

**CERTIFIED AND STRENGTHENED.** Route101's elementary family is valid pointwise for every sufficiently large even \(N\). In the Route086/100 raw physical coordinate it gives
\[
\boxed{\mathcal H_R^-(N)\gg N},
\qquad
R=\exp((\log\log(3N))^3),
\]
so wholesale deletion of all same-parity/positive cells cannot yield an \(N/\log N\)-sharp lower bound.

This audit does not re-prove Route100's analytic identification of the strict-high-high remainder with the centered minor-arc residual; it certifies the Route101 no-go inside the raw physical sum. The only external analytic input used is the standard prime number theorem.

## Certified construction

Let
\[
M=N/2,\qquad P=N^{1/4},
\]
and choose ordered distinct odd primes
\[
a,q\in[P,2P],\qquad a,q\nmid N.
\]
Put
\[
c=2q,\qquad b=2e,
\]
and solve
\[
\boxed{ae+qd=M}.
\]
For
\[
d\in I_q:=\left[M/(4q),M/(2q)\right]
\]
satisfying \(qd\equiv M\pmod a\), there are
\[
\frac{M}{4aq}+O(1)
\]
such integers \(d\). Uniformly this main is at least \(N^{1/2}/32\), so the count is positive with the claimed order for every sufficiently large even \(N\). Then
\[
e=(M-qd)/a>0,
\]
and
\[
a(2e)+(2q)d=N.
\]
Since \(\mu(a)=-1\) and \(\mu(2q)=+1\), all these tuples have negative sign.

The strict-high-high condition is valid because
\[
R=N^{o(1)}<N^{1/4}=P
\]
eventually.

## Quantifier and exclusion checks

Only at most four primes in \([P,2P]\) can divide \(N\), because the product of five distinct such primes would exceed \(P^5>N\). Their removal is therefore negligible both in cardinality and reciprocal mass.

Under this exclusion the diagonal \(a=q\) has no solutions at all: it would force \(q(e+d)=M\), contradicting \(q\nmid M\). Its reciprocal contribution is negligible independently.

By PNT plus partial summation,
\[
\sum_{\substack{P\le p\le2P\\p\nmid N}}\frac1p
=\left(1+o(1)\right)\frac{\log2}{\log P}
=\left(4\log2+o(1)\right)\frac1{\log N}.
\]

## Strengthened size of the negative family

Let \(T_N\) be the number of tuples in this restricted family. Summing the lattice counts over ordered \(a\ne q\) gives
\[
\boxed{
T_N\sim 2(\log2)^2\frac{N}{(\log N)^2}.
}
\]
Moreover uniformly
\[
\log b=\frac34\log N+O(1),
\qquad
\log d=\frac34\log N+O(1),
\]
so the negative absolute mass of this family alone is
\[
\boxed{
\mathcal F_N^-
=\left(\frac98(\log2)^2+o(1)\right)N.
}
\]
Hence Route101's weaker claim \(\mathcal H_R^-\gg N\) is decisively correct.

## Paired positive tuple and exact cancellation

For every negative tuple
\[
(a,2e,2q,d),
\]
the tuple
\[
\boxed{(a,2e,q,2d)}
\]
is always present and is strict-high-high positive, because
\[
2ae+q(2d)=N,
\qquad
\mu(a)\mu(q)=+1.
\]
The pairing is injective.

The two signed weights cancel exactly as
\[
-\log b\log d+\log b\log(2d)
=\boxed{\log2\,\log b}.
\]
Thus the entire \((\log N)^2\)-scale part cancels pointwise. Summed over this paired family, the signed residual is
\[
\boxed{
\left(\frac32(\log2)^3+o(1)\right)\frac{N}{\log N},
}
\]
positive.

So the family exhibits the mechanism Route101 anticipated: the negative and positive parity masses are individually \(N\)-scale, but moving the fixed factor `2` from the Möbius slot \(c\) into the logarithmic slot \(d\) cancels them down to the critical \(N/\log N\) scale before absolute values are taken.

## Classification

- Route101 pointwise negative family: **proved consequence of standard PNT**.
- \(\mathcal H_R^-\gg N\): **certified**, strengthened to an explicit asymptotic for the restricted family.
- Wholesale same-parity deletion as an \(N/\log N\)-sharp lower-bound strategy: **refuted**.
- Paired \((2q,d)\leftrightarrow(q,2d)\) positive compensation: **proved pointwise**, exact residual quantified above.
- Goldbach conjecture: **open**.

Full derivation: `outputs/G220/TRACE.md`.
