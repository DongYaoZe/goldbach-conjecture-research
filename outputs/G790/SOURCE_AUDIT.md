# G790 SOURCE AUDIT — homogeneous prime Kloosterman estimate at arbitrary modulus

Date: 2026-09-01 (+08:00)  
Durable child: `goldbach-g790-260901`

## Positive primary source

M. A. Korolev and M. E. Changa, **New Estimate for Kloosterman Sums with Primes**, *Matematicheskie Zametki* 108:1 (2020), 94–101; English translation *Mathematical Notes* 108:1 (2020), 87–93. DOI: `10.4213/mzm12693` / English DOI `10.1134/S0001434620070081`.

The current full-text PDF was read directly from the MathNet record on 2026-09-01. The MathNet record inspected on that date does not indicate a withdrawal or erratum.

The paper's equation (1.1) is the **homogeneous** prime Kloosterman sum

\[
T_q(X)=\sum_{n\le X\atop(n,q)=1}\Lambda(n)e_q(a\bar n),
\qquad (a,q)=1,
\]

with arbitrary integer modulus `q`.

### Theorem 1 (interface used here)

For fixed

\[
0<\delta<1/100,\qquad 0<\varepsilon\le 1/6,
\]
large enough `q=q(\delta,\varepsilon)`, `(a,q)=1`, and

\[
q^{1/2+\varepsilon}\le X\le q^{3/2},
\]

the published theorem gives

\[
T_q(X)\ll Xq^\delta\Delta,
\]

where, writing

\[
\alpha=\frac{29-5\sqrt{33}}8=0.034648\ldots,
\qquad
\beta_0=\frac{4077+95\sqrt{33}}{7116}=0.649625\ldots,
\]

`Delta` is the printed piecewise factor

\[
\Delta=
\begin{cases}
(Xq^{-1/2})^{-\alpha}, & q^{1/2+\varepsilon}\le X\le q^{\beta_0},\\
(Xq^{-5/8})^{-4/19}, & q^{\beta_0}\le X\le q^{21/26},\\
(Xq^{-1/2})^{-1/8}, & q^{21/26}\le X\le q^{9/10},\\
(Xq^{-3/4})^{-1/3}, & q^{9/10}\le X\le q^{12/13},\\
X^{-1/16}, & q^{12/13}\le X\le q^{3/2}.
\end{cases}
\]

This is exactly the coefficient-free inverse-prime phase needed after the G790 coherent Fourier contraction. In particular, unlike the inhomogeneous `a\bar p+bp` result discussed in related papers, the theorem used here already has `b=0` and applies to an arbitrary composite modulus.

## G790 corollary extracted from Theorem 1

Fix

\[
\varepsilon=1/30,
\qquad
\delta=\alpha/60.
\]

For every

\[
q^{17/30}\le X\le q^{3/2},
\]
all five printed branches imply

\[
\boxed{
T_q(X)\ll Xq^{-\alpha/20}.
}
\]

Indeed the weakest branch is the first one at `X=q^(17/30)`, where

\[
\alpha(17/30-1/2)-\alpha/60
=\alpha/20.
\]

Every later printed branch has a strictly larger saving exponent. `CHECKER.py` contains a diagnostic grid check of this elementary piecewise comparison; the proof is the displayed branchwise inequality, not the finite grid.

## Smooth physical prime weights

The frozen G679/G742 physical tensor uses normalized smooth prime weights, with any inherited legal localizer/tensor variation costing only a fixed logarithmic factor. The theorem is stated for `Lambda(n)`, so G790 uses standard Abel/partial summation on every interval inside a fixed dyadic prime box. Prime powers contribute only `O(P^{1/2} log P)` before normalization and are power-negligible here.

Consequently, if `b(p)` is one inherited fixed-complexity smooth prime weight and

\[
q^{17/30}\le P\le 2P\le q^{3/2},
\]
then uniformly in `(A,q)=1`,

\[
\sum_{p\asymp P\atop(p,q)=1} b(p)e_q(A\bar p)
\ll
\frac{P}{\log P}\,q^{-\alpha/20}L^{O(1)}.
\]

This statement is **not** claimed for an arbitrary coefficient array on the primes. Its legality comes from the physical smooth/tensor class already frozen in G679/G742. This distinction is essential.

## Other sources / non-use

G742 had already directly audited Pascadi 2026 and current complete-Kloosterman bilinear estimates. G790 does not use those theorems positively: once the full additive Fourier vector is contracted coherently, the object becomes a one-dimensional inverse-prime phase and the Korolev–Changa homogeneous prime theorem is the literal match.

The related Changa–Korolev arXiv:1911.12589v2 states that its own version corrected typos/small errors, but G790 does **not** import a positive estimate from that preprint; the positive theorem above is taken from the published 2020 MathNet paper itself.
