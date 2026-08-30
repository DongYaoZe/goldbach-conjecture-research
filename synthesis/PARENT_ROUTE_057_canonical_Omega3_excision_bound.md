# Parent Route 057 — polylog-balanced canonical Omega=3 root core is excisable at negligible global-margin cost

Date: 2026-08-29

Status: **[candidate proved lemma from Route056 + standard two-linear-form upper sieve; independent G91/G92 audits pending]**.

## 1. Statement

Let

\[
\alpha=\frac{\sqrt N}{(\log N)^L}
\]

with fixed sufficiently large `L`.  Let `B_3^{bal}(N)` be any finite union of the **polylog-balanced** canonical squarefree three-prime factor boxes

\[
m=p_1p_2p_3,
\qquad p_1<p_2<p_3,
\]

with

\[
p_1,p_2=N^{1/4}(\log N)^{O_L(1)},
\qquad
p_3=N^{1/2}(\log N)^{O_L(1)},
\]

with each displayed `N^{theta}(log N)^{O_L(1)}` condition interpreted literally (not a fixed-width exponent strip), and subject to

\[
p_1p_2>\alpha,\qquad p_3>\alpha,\qquad m<N,
\]

and the exact Route006 ordering/product/moving-endpoint conditions.

Then the low-divisor price of excising this sector satisfies

\[
\boxed{
S_{1,B_3^{bal}}(N)
\ll_L
\frac{N(\log\log N)^{C_L}}{\log^2N}
+N^{1/2+o(1)},
}
\tag{1}
\]

for some fixed `C_L`.  In particular

\[
\boxed{S_{1,B_3^{bal}}(N)=o(N/\log N).}
\tag{2}
\]

This statement deliberately covers only the polylog-balanced quarter–quarter–half **core**. It does not cover Wu's full canonical P1 strip in which `p1=N^u` ranges over a fixed exponent interval `g<=u<=1/4`; G89 notes that aggregating that wider strip can restore one full logarithm and raise the excision price to the global `N/log N` scale.\n\nTogether with Route056's exact pointwise identity

\[
S_{1,B}+S_{2,B}=0
\]

for any selected squarefree composite complement sector, the whole canonical `Omega=3` root sector may therefore be deleted from the Route006 decomposition at negligible cost relative to the Route008 global positive reserve `>>N/log N`.

## 2. Exact low-side weight

For

\[
m=p_1p_2p_3
\]

in the canonical mutual-root geometry, the divisors at or below `alpha` are `1,p1,p2` (up to strict-boundary boxes, which may be split separately), whereas `p1p2,p3,p1p3,p2p3,m` are above `alpha`.  Hence

\[
W_{\rm low}(m)
=-\sum_{d\mid m,\ d\le\alpha}\mu(d)\log d
=\log p_1+\log p_2
=\log(p_1p_2).
\tag{3}
\]

Thus

\[
S_{1,B}
=
\sum_{p_1p_2p_3\in B}
\log(p_1p_2)\,\Lambda(N-p_1p_2p_3).
\tag{4}
\]

The proper-prime part is nonnegative.  Prime-power and nonprimitive contamination are treated below.

## 3. One fixed multiplicative factor box

Fix ratio-2 boxes

\[
p_i\in[P_i,2P_i),
\]

inside the canonical polylog root shell, and put

\[
A=p_1p_2.
\]

For fixed `A`, the variable `t=p3` lies in an interval `J_A` of length at most `O(P_3)` after the exact product cutoff.  On the proper-prime coprime sector `(A,N)=1`, the two required prime forms are

\[
t,\qquad N-At.
\]

For the sieve polynomial

\[
F_A(t)=t(N-At),
\]

the local root counts are

\[
\rho(2)=1,
\]

and for odd primes `ell`,

\[
\rho(\ell)=
\begin{cases}
2,&\ell\nmid AN,\\
1,&\ell\mid AN.
\end{cases}
\]

Therefore a standard dimension-two Selberg/Brun upper sieve gives

\[
\#\{t\in J_A:t\in\mathbb P,\ N-At\in\mathbb P\}
\ll
\mathfrak S(A,N)\frac{P_3}{(\log P_3)^2},
\tag{5}
\]

where

\[
\mathfrak S(A,N)
=2C_2\prod_{\ell\mid AN,\ \ell>2}
\frac{\ell-1}{\ell-2}.
\tag{6}
\]

This is exactly the local factor computed independently in G78/G80/G81.

Restoring the Route056 low-side weight gives one factor

\[
\log A\asymp\log N,
\]

and restoring `Lambda(N-At)` gives a second factor `<<log N`.  Equivalently, one may compare directly with G80's low-complement high weight `log p3`, since throughout a canonical root box

\[
\frac{\log A}{\log p_3}=1+O_L(\log\log N/\log N).
\tag{7}
\]

Summing the two free quarter primes contributes

\[
\#\{p_1\sim P_1\}\#\{p_2\sim P_2\}
\ll \frac{P_1P_2}{\log P_1\log P_2}.
\]

Since

\[
P_1P_2P_3\ll N,
\]

we obtain for one fixed box

\[
S_{1,B}(\text{box})
\ll
\sup_{A\text{ in box}}\mathfrak S(A,N)
\frac{N}{\log^2N}.
\tag{8}
\]

## 4. Uniform local-factor growth

The two prime factors of `A` themselves satisfy

\[
\prod_{p\mid A}\frac{p-1}{p-2}=1+o(1)
\]

because they are quarter-size.  The remaining growth comes from primes dividing `N`:

\[
\prod_{\ell\mid N,\ \ell>2}\frac{\ell-1}{\ell-2}.
\]

This product is maximized, under the divisor-product budget, by an initial segment of the primes.  Mertens therefore gives the standard bound

\[
\boxed{
\prod_{\ell\mid N,\ \ell>2}\frac{\ell-1}{\ell-2}
\ll \log\log N.
}
\tag{9}
\]

Hence

\[
\sup_A\mathfrak S(A,N)\ll\log\log N.
\tag{10}
\]

Using the cruder `O(log N)` bound here would lose the desired `o(N/log N)` conclusion; the Mertens/divisor-budget refinement is essential.

## 5. Number of factor boxes

Each canonical factor lies within a fixed polylogarithmic multiplicative neighborhood of its nominal root scale.  A ratio-2 partition therefore uses only

\[
O_L(\log\log N)
\]

boxes per independent factor scale.  Even the crude three-variable count is

\[
O_L((\log\log N)^3).
\tag{11}
\]

The exact product cutoff only removes points and introduces no additional loss.  Combining (8), (10), and (11),

\[
S_{1,B_3^{root}}^{\rm proper\ prime}
\ll_L
\frac{N(\log\log N)^4}{\log^2N}.
\tag{12}
\]

The exponent `4` is not optimized and is irrelevant; any fixed power of `loglog` is `o(log N)`.

## 6. Prime powers and nonprimitive sectors

G80/G81 give a power-negligible bound, which can be rederived directly.

If

\[
N-Ap_3=\ell^e,\qquad e\ge2,
\]

then `ell<=sqrt N` and

\[
\ell^e\equiv N\pmod A.
\]

For squarefree `A=p1p2`, this congruence has at most `e^2` unit roots modulo `A`.  Since

\[
A\ge \frac{\sqrt N}{(\log N)^{O_L(1)}},
\]

the interval `ell<=sqrt N` contains only polylogarithmically many representatives per root.  Summing over `e` and the quarter-prime pair leaves total contribution

\[
N^{1/2+o(1)}.
\tag{13}
\]

If `(A,N)>1`, one of the quarter primes divides `N`; nonzero `Lambda(N-Ap3)` then forces the reflected value into the corresponding large-prime power degeneration.  There are only `N^{o(1)}` such factor/exponent possibilities and this sector is again `N^{1/2+o(1)}` after the logarithmic weights.

Thus (1) follows.

## 7. Reinsertion into the Goldbach margin

Route008 gives an absolute `c>0` such that

\[
\mathfrak S(N)(1-\mathcal A(N))N
\ge c\frac N{\log N}
\]

for all sufficiently large even `N`; Route010 identifies the sharp extremal leading constant `e^gamma` on primorial-like targets.

By (2), deleting `B_3^{root}` from both `S1` and `S2` costs

\[
o(N/\log N),
\]

so the surviving low-side positive reserve remains

\[
(c+o(1))\frac N{\log N}>0.
\]

Therefore a proof based on the Route006 global margin loses no asymptotic positivity by excising the entire **polylog-balanced core** `B_3^{bal}`. Extending this to the full Wu canonical P1 strip requires a sharp global constant comparison, not merely the little-o argument above.

Importantly, this excision must be done **before** Route010's one-bad-dyadic-block pigeonhole.  It is a modification of the global decomposition, not a claim that the original G80 block is `o(N/log^2N)`.

## 8. Consequence and remaining scope

The G80 low-complement obstruction in the polylog-balanced core is real at the `N/log^2N` scale, but that core is too sparse to consume the `N/log N` global reserve. Hence this core need not be controlled internally: it can be canceled exactly across the low/high divisor split and removed. The wider fixed-exponent canonical strip remains a constant-budget problem.

What remains to determine is whether every current root-endpoint **composite complement** survivor admits the same treatment at `o(N/log N)` low-side price.  The four-prime canonical physical sector is already individually `o(N/log^2N)` by G57/Route035.  The stable F4 obstruction, however, arises in a prime-side Heath--Brown decomposition and must not be conflated with a literal fixed-`Omega(m)` complement sector without an exact variable map.

Goldbach remains open.
