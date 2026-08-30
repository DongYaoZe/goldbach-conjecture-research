# Parent Route196 — hostile-certified Irving fixed-positive-power first-high extension

Date: 2026-08-30
Status: **HOSTILE-CERTIFIED LOCAL FIRST-HIGH DELETION. Goldbach OPEN.**

Certification chain:
- G455: positive construction;
- G459: hostile source/interface audit, PASS with wording clarifications;
- G458: blind independent hostile duplicate, PASS.

Frozen result hashes:
- G455 `01ef069247d9be8b2588e5cf4e269a46b707f631f5716ae0f17375199a8b7811`;
- G458 `4641fc342185220192a9b95ed510967e666921627a18e47c84946e61c82bf3b0`;
- G459 `923f7c04ea2237b6ccb76a2d2df201b02b05b72f3a1cf1a0414be2934432714f`.

On a hostile-certified Route179 first-high smooth cell let
\[
P=N^{\alpha+o(1)},\qquad S=N^{\nu+o(1)},
\qquad \alpha>1/2,\quad\nu>0.
\]
Keeping the short prime \(s_1\) inside the averaged composite modulus
\[
q=s_1p_2\asymp SP
\]
and applying Irving Theorem 1.1 to the giant reciprocal prime \(p_1\asymp P\) gives the exact three inequalities
\[
15\alpha+10\nu<8,
\qquad
19\alpha+10\nu<10,
\qquad
34\alpha+21\nu<18.
\]
For \(\alpha>1/2\), the first is redundant. Therefore the hostile-certified open region is
\[
\boxed{19\alpha+10\nu<10,
\qquad34\alpha+21\nu<18,
\qquad\alpha>1/2,\ \nu>0.}
\]
Equivalently
\[
\boxed{
0<\nu<
\begin{cases}
(18-34\alpha)/21,&1/2<\alpha\le30/59,\\[4pt]
(10-19\alpha)/10,&30/59\le\alpha<10/19.
\end{cases}}
\]
The two boundary lines meet at
\[
\left(\frac{30}{59},\frac2{59}\right),
\]
and the closure of the positive-power projection has right endpoint
\[
\alpha=\frac{10}{19}.
\]
Neither the corner nor \((10/19,0)\) is itself a covered theorem point.

The source audit certifies:
- Irving's modulus average allows arbitrary composite moduli and contains \(\max_{(a,q)=1}\) inside the average, so the modulus-dependent Goldbach/CRT numerator is legal;
- because \(S<P\) by a fixed power, \(q=s_1p_2\) has unique physical representation and the semiprime family is a legal subset of Irving's nonnegative full q-sum;
- the q-dependent smooth weight on the reciprocal prime is legal using Irving's proof-level interval/Fourier uniformity plus bounded-variation Abel summation;
- all material frequencies and the Poisson prefactor restore exactly, leaving second-moment bound \(S B_I(SP,P)\) against target \(NS\);
- nonprimitive cases \(s_1\mid h\), \(s_1\mid N'\), and the singleton giant case \(p_2\mid N'\) are all descended/power-small inside the same polygon;
- the principal term remains under Route179 weighted-Möbius BV; no positive-power extrapolation of the Route179 subpower theorem is used.

Thus every compact strict cell in the displayed polygon contributes
\[
O(N^{1-c})+O_A(N(\log N)^{-A})
\]
for some fixed \(c>0\).

This strictly enlarges Route166's fixed-positive-power first-high region and moves the closure's zero-height wall from \(17/33\) to \(10/19\). It is local to this first-high packet and does not cover every positive-power cell, the \(\nu\to0\) mesoscopic bridge, Route119, or Goldbach as a whole.
