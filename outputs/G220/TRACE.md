# G220 TRACE — hostile audit of Route101 N-scale negative parity mass

Date: 2026-08-30

Task: independently verify/refute the Route101 family
\[
a,q\asymp N^{1/4}\text{ prime},\qquad c=2q,\qquad b=2e,\qquad ae+qd=N/2,
\]
including pointwise-in-every-even-\(N\) quantifiers, primes dividing \(N\), lattice-point count, logarithmic weights, strict \(a,c>R\), diagonal removal, reciprocal-prime mass, the claim \(\mathcal H_R^-\gg N\), and the paired positive tuple \((c,d)=(q,2d)\).

## 0. Read ledger and scope

Read independently before calculation:

- `00_RESEARCH_PROTOCOL.md`.
- `synthesis/PARENT_ROUTE_086_symmetric_two_Mobius_coupled_minor_coordinate.md`.
- `synthesis/PARENT_ROUTE_100_low_boundary_union_physical_parity_candidate.md`.
- `synthesis/PARENT_ROUTE_101_negative_parity_mass_no_go.md`.

Route086 defines the physical sum
\[
T_N=\sum_{ab+cd=N}\mu(a)\mu(c)\log b\,G_N(d),
\qquad G_N(1)=\mathfrak S(N),\quad G_N(d)=\log d\ (d>1).
\]
Route100 defines the strict-high-high negative absolute mass
\[
\mathcal H_R^-:=\sum_{\substack{ab+cd=N\\a,c>R\\\mu(a)\mu(c)=-1}}
\log b\,G_N(d),
\qquad R=\exp((\log\log(3N))^3).
\]
This audit does **not** re-audit Route100's analytic identity `(100.38)`; it audits the Route101 elementary subfamily inside the raw physical coordinate. The subfamily lower bound itself does not need `(100.38)`.

External input used: the standard prime number theorem, plus partial summation to obtain the reciprocal-prime mass in one dyadic interval. No stronger analytic number theory is needed.

## 1. Parameter set and strict high-high condition

Let
\[
M=N/2,\qquad P=N^{1/4},
\]
and define
\[
\mathcal P_N:=\{p\in[P,2P]:p\text{ is an odd prime and }p\nmid N\}.
\]
Since
\[
\log R=(\log\log(3N))^3=o(\log N),
\]
we have \(R=N^{o(1)}\), hence for every sufficiently large \(N\),
\[
R<P=N^{1/4}.
\]
Therefore if \(a,q\in\mathcal P_N\), then
\[
a>R,\qquad c=2q>R.
\]
This is pointwise for all sufficiently large even \(N\); no averaging over targets is used. The threshold is ineffective/not optimized here, but asymptotic existence is elementary from \((\log\log N)^3=o(\log N)\).

For \(q\) odd,
\[
\mu(a)=-1,\qquad \mu(2q)=+1,
\]
so
\[
\mu(a)\mu(2q)=-1.
\]
Thus every nonzero tuple constructed below belongs to the negative-parity mass.

## 2. Excluding primes dividing N is harmless — in fact only O(1) are lost

Route101 says that primes dividing \(N\) are excluded. In the dyadic interval \([P,2P]\) this costs at most four distinct primes: if \(k\) distinct primes \(p_j\ge P=N^{1/4}\) all divide \(N\), then
\[
P^k\le \prod_{j=1}^k p_j\le N,
\]
so \(k\le4\).

Hence the discarded reciprocal mass is at most
\[
\frac4P=o\!\left(\frac1{\log P}\right),
\]
and the discarded cardinality is \(O(1)\). This is stronger than the parent note's generic `O(log N)` statement and makes the pointwise quantifier clean.

The exclusion is not actually needed for the off-diagonal congruence argument, but it makes the diagonal especially simple, as below.

## 3. Diagonal a=q

For the construction we take \(a\ne q\). If \(a=q\in\mathcal P_N\), the reduced equation would be
\[
q(e+d)=M.
\]
Because \(q\nmid N\) and \(q\) is odd, \(q\nmid M=N/2\). Therefore the diagonal has **no solutions at all** after the stated exclusion.

For reciprocal-mass bookkeeping one may equivalently remove the diagonal term
\[
\sum_{p\in\mathcal P_N}\frac1{p^2}
\le \frac1P\sum_{p\in\mathcal P_N}\frac1p
=o\!\left(\frac1{(\log P)^2}\right).
\]
So diagonal removal is not merely negligible; on the actual lattice it is vacuous under \(p\nmid N\).

## 4. Exact reduction and residue-class lattice points

Fix ordered distinct \(a,q\in\mathcal P_N\), put \(c=2q\), and consider
\[
ab+2qd=N.
\]
Since \(a\) is odd and \(N-2qd\) is even, any integral \(b\) solving the equation is even. Write \(b=2e\). Then the equation is exactly
\[
\boxed{ae+qd=M.}
\tag{G220.1}
\]

Choose the central interval
\[
I_q=\left[\frac{M}{4q},\frac{M}{2q}\right].
\]
Because \((a,q)=1\), the congruence
\[
qd\equiv M\pmod a
\]
selects exactly one residue class modulo \(a\). For any interval of length \(L_q=M/(4q)\), the number of integers in one residue class modulo \(a\) is
\[
\frac{L_q}{a}+O(1)
=\frac{M}{4aq}+O(1),
\tag{G220.2}
\]
with an absolute, target-independent \(O(1)\).

Uniformly for \(a,q\le2P\),
\[
\frac{M}{4aq}
\ge \frac{N/2}{4(2P)(2P)}
=\frac1{32}N^{1/2}.
\]
Therefore the additive \(O(1)\) error is negligible uniformly, and each ordered prime pair has \(\gg N/(aq)\) admissible \(d\)'s for every sufficiently large even \(N\).

For every such \(d\), define
\[
e=\frac{M-qd}{a}.
\]
Since \(qd\in[M/4,M/2]\),
\[
\frac{M}{2a}\le e\le\frac{3M}{4a}.
\]
Thus \(e\) is a positive integer and, with \(b=2e\),
\[
a(2e)+(2q)d=2(ae+qd)=2M=N.
\]
No hidden coprimality condition involving \(d\) is required.

## 5. Central size and logarithmic weights

Using \(P\le a,q\le2P\),
\[
\frac{N^{3/4}}8\le e\le \frac{3N^{3/4}}8,
\]
up to harmless endpoint constants, so
\[
b=2e=N^{3/4}\cdot\Theta(1).
\]
Likewise
\[
\frac{N^{3/4}}{16}\le d\le\frac{N^{3/4}}4.
\]
Hence uniformly over the whole family,
\[
\log b=\frac34\log N+O(1),
\qquad
\log d=\frac34\log N+O(1).
\tag{G220.3}
\]
In particular \(d>1\), so there is no `d=1` singular-series atom and
\[
G_N(d)=\log d.
\]
The unsigned weight of each negative tuple is therefore
\[
\log b\log d
=\frac9{16}(\log N)^2+O(\log N),
\tag{G220.4}
\]
uniformly.

## 6. Reciprocal-prime mass and total number of tuples

By the prime number theorem and partial summation,
\[
\sum_{P\le p\le2P}\frac1p
\sim \frac{\log2}{\log P}.
\]
Deleting the at most four primes dividing \(N\) changes this by \(O(P^{-1})\), hence pointwise in \(N\),
\[
S_N:=\sum_{p\in\mathcal P_N}\frac1p
=\left(1+o(1)\right)\frac{\log2}{\log P}
=\left(4\log2+o(1)\right)\frac1{\log N}.
\tag{G220.5}
\]
Also
\[
\sum_{p\in\mathcal P_N}\frac1{p^2}=o((\log P)^{-2}).
\]

Let \(T_N\) denote the number of constructed negative tuples. Summing `(G220.2)` over ordered \(a\ne q\) gives
\[
\begin{aligned}
T_N
&=\frac M4\sum_{a\ne q\in\mathcal P_N}\frac1{aq}
+O(|\mathcal P_N|^2)\\
&=\frac N8\left(S_N^2-\sum_{p\in\mathcal P_N}\frac1{p^2}\right)
+O\!\left(\frac{P^2}{(\log P)^2}\right).
\end{aligned}
\]
The error is \(O(N^{1/2}/(\log N)^2)\), negligible against the main \(N/(\log N)^2\). Consequently
\[
\boxed{
T_N\sim 2(\log2)^2\frac{N}{(\log N)^2}.
}
\tag{G220.6}
\]
This strengthens the mere lower-bound count used in Route101.

## 7. Negative mass: valid, with an explicit asymptotic for this subfamily

Let \(\mathcal F_N^-\) be the contribution to \(\mathcal H_R^-\) from only this family. From `(G220.4)` and `(G220.6)`,
\[
\begin{aligned}
\mathcal F_N^-
&=\left(\frac9{16}(\log N)^2+O(\log N)\right)T_N\\
&=\left(\frac98(\log2)^2+o(1)\right)N.
\end{aligned}
\tag{G220.7}
\]
Thus
\[
\boxed{
\mathcal H_R^-(N)\ge \mathcal F_N^-\sim \frac98(\log2)^2N,
}
\]
in particular
\[
\boxed{\mathcal H_R^-(N)\gg N}
\]
for **every sufficiently large even \(N\)**. No target averaging is present.

The asymptotic constant is for this deliberately restricted interval family only; it is not asserted to describe the full \(\mathcal H_R^-\).

## 8. Consequence for wholesale same-parity deletion

Route100's sign split is
\[
\mathcal H_R=\mathcal H_R^+-\mathcal H_R^-.
\]
If all positive/same-parity cells are discarded, the only unconditional lower bound remaining is
\[
\mathcal H_R\ge-\mathcal H_R^-.
\]
But the actual nonnegative quantity \(\mathcal H_R^-\) is already \(\gg N\). Therefore it is impossible to prove the previously hoped-for estimate
\[
\mathcal H_R^-\ll N/\log N,
\]
or any upper bound with constant \((e^\gamma-\delta)N/\log N\). The lower bound obtained after wholesale positive deletion is intrinsically too lossy by a full factor of \(\log N\).

So Route101's strategic no-go is valid: positive and negative parity cells must be recombined/cancelled before absolute values are taken.

## 9. The paired positive tuple (c,d)=(q,2d) is always present

For every constructed negative tuple
\[
(a,b,c,d)=(a,2e,2q,d),
\]
define
\[
(a,b,c',d')=(a,2e,q,2d).
\]
Then
\[
ab+c'd'=2ae+q(2d)=2(ae+qd)=N.
\]
Moreover \(a,q>R\) and
\[
\mu(a)\mu(q)=(-1)(-1)=+1,
\]
so this is a strict-high-high **positive** tuple. Since \(d>1\), also \(d'=2d>1\) and
\[
G_N(d')=\log(2d).
\]
The map is injective: the image determines \(a,q,b\) and then \(d=d'/2\).

Thus the paired positive tuple is present for every single negative lattice point, with no exception caused by parity, divisibility by \(N\), or a `d=1` atom.

## 10. Exact pairwise cancellation and its aggregate scale

The signed weights of the two paired tuples are
\[
W_-=-\log b\log d,
\qquad
W_+=+\log b\log(2d).
\]
Therefore the cancellation is exactly
\[
\boxed{
W_-+W_+=\log2\,\log b.
}
\tag{G220.8}
\]
The full \((\log N)^2\)-scale term cancels **pointwise**, leaving only one logarithm.

Summing this exact residual over the family and using `(G220.3)` and `(G220.6)`,
\[
\begin{aligned}
\mathcal C_N
&:=\sum_{\text{paired family}}(W_-+W_+)\\
&=\log2\left(\frac34\log N+O(1)\right)T_N\\
&=\boxed{
\left(\frac32(\log2)^3+o(1)\right)\frac{N}{\log N}.
}
\tag{G220.9}
\end{aligned}
\]
So the explicit negative family and its simple factor-2-shift positive partner have:

- negative absolute mass \(\asymp N\);
- positive paired absolute mass \(\asymp N\);
- exact signed residual \(\asymp N/\log N\), positive.

This is stronger structural information than Route101 recorded. It directly exhibits the factor-moving mechanism Route101 says is necessary: moving the fixed prime `2` from the Möbius slot \(c\) to the dense logarithmic slot \(d\) cancels the N-scale mass before absolute values.

There may be additional \(c,d\)-factorizations of the same product, so `(G220.8)` is a two-term partial recombination, not a claim that these are the only terms in the full \(c,d\) convolution.

## 11. Hostile verdict

All requested checks survive.

1. Pointwise quantifier: valid for every sufficiently large even \(N\), not merely on average.
2. Excluding primes dividing \(N\): harmless; only at most four primes in the chosen dyadic interval can divide \(N\).
3. Diagonal: under this exclusion, \(a=q\) has no solutions; reciprocal diagonal mass is negligible anyway.
4. Lattice count: one residue class modulo \(a\), with \(M/(4aq)+O(1)\) points; main is uniformly \(\gg N^{1/2}\) per prime pair.
5. Weights: both \(b,d\asymp N^{3/4}\), so each negative weight is \((9/16+o(1))(\log N)^2\).
6. Strict high-high: \(R=N^{o(1)}<N^{1/4}\) eventually.
7. Reciprocal-prime mass: PNT gives \(\sum_{p\in[P,2P],p\nmid N}1/p\sim \log2/\log P\).
8. Negative mass: Route101 is correct; in fact this subfamily alone satisfies `(G220.7)`.
9. Same-parity wholesale deletion: decisively refuted as an \(N/\log N\)-sharp lower-bound strategy.
10. Paired positive tuple: always present and injectively paired; exact cancellation is `(G220.8)`, with aggregate residual `(G220.9)` of critical \(N/\log N\) scale.

Classification: **proved consequence of the standard PNT; Route101 elementary no-go certified and strengthened. Goldbach remains open.**
