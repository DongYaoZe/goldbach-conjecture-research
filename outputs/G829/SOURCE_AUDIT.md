# G829 SOURCE AUDIT — prime reciprocal cancellation used on active Fourier modes

Date: 2026-09-01 (+08:00)  
Durable child: `goldbach-g829-260901`

## Positive primary source

M. A. Korolev and M. E. Changa, **New Estimate for Kloosterman Sums with Primes**, *Matematicheskie Zametki* 108:1 (2020), 94–101; English translation *Mathematical Notes* 108:1 (2020), 87–93. DOI `10.4213/mzm12693`; English DOI `10.1134/S0001434620070081`.

The current MathNet record and its full-text primary PDF were re-opened directly on 2026-09-01. The record inspected did not display a withdrawal or erratum notice.

The paper defines the homogeneous prime reciprocal sum

\[
T_q(X)=\sum_{n\le X\atop(n,q)=1}\Lambda(n)e_q(a\bar n),\qquad (a,q)=1,
\]

for an arbitrary integer modulus `q`. Theorem 1 states that for fixed

\[
0<\delta<1/100,\qquad 0<\varepsilon\le1/6,
\]

and

\[
q^{1/2+\varepsilon}\le X\le q^{3/2},
\]

one has

\[
T_q(X)\ll Xq^\delta\Delta,
\]

with the paper's five explicit power-saving branches. In the first branch the exponent is governed by

\[
\alpha_K=\frac{29-5\sqrt{33}}8=0.0346483459\ldots.
\]

As independently specialized in the frozen G790/G794 audit, fixing

\[
\varepsilon=1/30,\qquad \delta=\alpha_K/60
\]

gives the uniform consequence

\[
\boxed{T_q(X)\ll Xq^{-\kappa},\qquad \kappa:=\alpha_K/20,}
\]

throughout

\[
q^{17/30}\le X\le q^{3/2}.
\]

G829 uses this theorem only after the complete primitive-character/Fourier contraction has produced the literal homogeneous phase

\[
e_d(Aa\bar p),\qquad (Aa,d)=1,
\]

with `d` an arbitrary divisor of the odd squarefree active modulus. It is not used for an inhomogeneous phase and not used for an arbitrary adversarial coefficient array.

## Smooth physical prime weights

The frozen G790/G794 interface certifies that, on one legal tensor/localizer cell, the physical `p_1` coefficient is a fixed-complexity smooth one-variable prime weight. Standard Abel summation therefore transfers the published `Lambda` estimate to

\[
\sum_{p\asymp P}b(p)e_d(A\bar p)
\ll \frac{P}{\log P}d^{-\kappa}L^{O(1)}
\]

whenever the whole dyadic support lies in the printed theorem range. Prime powers are fixed-power smaller and are absorbed in the same interface.

## Range used in G829

In M2, `P=Q^beta` with `beta>4/7`, while every divisor used satisfies `d<=x<=Q`. Since

\[
\frac47-\frac{17}{30}=\frac1{210}>0,
\]

the lower theorem condition `P>=d^(17/30)` is uniform. For the upper condition G829 only applies the source estimate to divisors

\[
d\ge D\ge (2P)^{2/3},
\]

so every prefix in the fixed dyadic prime box is `<=d^(3/2)`.

No theorem beyond these printed hypotheses is imported positively.
