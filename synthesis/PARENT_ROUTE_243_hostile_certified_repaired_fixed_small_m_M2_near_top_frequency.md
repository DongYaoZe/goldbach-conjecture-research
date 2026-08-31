# Parent Route243 — hostile-certified repaired fixed-small-m M2 near-top-frequency localization

Date: 2026-08-31
Status: **HOSTILE-CERTIFIED STRUCTURAL LOCALIZATION AFTER REPAIR. Fixed-small-m M2 remains OPEN. Goldbach OPEN.**

Certification chain: G551 construction + blind G558 PASS + hostile G559 REPAIR/PASS.

Frozen RESULT SHA-256:
- G551 `c90cceecc084ad4452212da6e273d0e92993efdebff8d84606eeff9de6352b22`
- G558 `2ad43398f6e02d9bd68677dc6e42528e69d4acdaed59bf6852b2e5c830f47a2b`
- G559 `df0f251948f6505a2e79127b1f90a808716574b9da612005de7e8b47e6fcc06b`

Fix an admissible squarefree proper quotient \(m_0>1\). On balanced M2 let
\[
Q=N^{1/2},\qquad H=N^{\beta-1/2},\qquad P=N^{\beta/2},\qquad U=P^2=QH,
\]
\[
D=Q/m_0,\qquad K=D/H\asymp Q/H.
\]
After exact h-coprimality expansion, write \(d=cd'\), \(h=ct\). Squarefreeness gives the exact surviving sign
\[
\boxed{\mu(d)\mu(c)=\mu(d')}.
\]
Poisson in the smooth t-variable has amplitude \(H/c\), dual scale \(K=D/H\) independent of c, and exact incidence
\[
\boxed{d'\mid N\mp m_0 k p_1p_2}.
\]
All gcd descendants \(c\ll H\) remain part of the literal theorem family.

For \(|k|\le K_0\), the absolute incidence ledger gives
\[
\boxed{\mathcal C_{m_0}(|k|\le K_0)\ll Q^2H\frac{K_0}{K}(\log N)^C.}
\]
Thus every fixed-power lower-frequency range \(K_0\le K N^{-\eta}\) is fixed-power negligible, and for each requested logarithmic accuracy a sufficiently low polylogarithmic range is arbitrary-log negligible.

The hostile repair is essential: this does **not** localize the survivor to one constant-ratio dyadic block \(k\asymp K\). The correct live region is
\[
\boxed{|k|=K N^{o(1)}}
\]
or, at arbitrary-log accuracy,
\[
\boxed{K(\log N)^{-B(A)}\lesssim |k|\lesssim K(\log N)^{C(A)}}.
\]

Additional repaired mode facts:
- \(k=0\) is exactly absent on every genuine primitive-numerator gcd layer;
- the exact resonance \(N=\pm m_0 k p_1p_2\) is impossible for every admissible fixed \(m_0>1\), since primitive numerator support has \((N,m_0)=1\);
- the principal character after multiplicative detection is not identically zero because it includes \(1_{(k,d')=1}\), but exact Möbius inversion plus Poisson makes its complete contribution \(QH^2N^{o(1)}\), fixed-power below \(Q^2H\);
- the main c=1 character geometry is conductor-square at fixed-power scale, while the c>1 descendants must be restored jointly rather than claimed separately conductor-square.

The prior G551 comparison using the advertised Dong--Robles--Zeindler arXiv:2601.00292 improvement is **withdrawn**: the source carries the recorded missing-\(L^2\) correction already guarded by Route132, so it is not an admissible theorem input. This removal does not weaken the structural localization.

A sufficient successor theorem must control the full near-top collar and all c-layers while retaining \(\mu(d')\) and the two-prime product structure. Fixed \(m_0=3\) remains a hostile witness. The primitive \(m=1\) face is outside this route.

**Goldbach remains OPEN.**
