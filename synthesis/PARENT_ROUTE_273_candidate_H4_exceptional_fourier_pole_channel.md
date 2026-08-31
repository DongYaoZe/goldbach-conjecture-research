# PARENT_ROUTE_273 — candidate H4 exceptional multiplicative-Fourier / double-pole channel

Status: **NEW ONE-CHILD STRUCTURAL CANDIDATE; EXCEPTIONAL BRANCH STILL OPEN. Goldbach OPEN.**

Input: G596 after the exact Route261 primitive collapse.

Let \(\chi\) be the possible unique primitive real exceptional character of conductor \(q_0\), zero \(\beta_0\). For the primitive ratio projector,
\[
\sum_M \frac{\chi(M)\mathcal P_1^{(\tau)}(M)}{M^s}
=-\frac{L'(s-i\tau,\chi)}{L(s+i\tau,\chi)}.
\]
The exceptional denominator zero contributes a pole at \(s=\beta_0-i\tau\) with residue
\[
\boxed{\mathfrak c_\chi(\tau)=-\frac{L'(\beta_0-2i\tau,\chi)}{L'(\beta_0,\chi)}}.
\]
At \(\tau=0\), this is \(-1\): the exceptional mode is not part of the ordinary principal density removed in Route250.

For \((a,c)=1\), define the same-character multiplicative Fourier coefficient
\[
\kappa(a,c;q_0)=\frac1{\phi(q_0)}\sum_{r\in(\mathbb Z/q_0\mathbb Z)^\times}\chi(r)\chi(c-ar).
\]
G596 derives odd-prime local factors implying
\[
(a,r_{\rm odd})>1\Longrightarrow \kappa=0,
\qquad
|\kappa|\le \phi(r_{\rm odd})^{-1}
\]
otherwise, where \(r_{\rm odd}=q_{\rm odd}/(q_{\rm odd},c)\). On full alignment \(q_0\mid c\),
\[
\kappa=\chi(-a),\qquad |\kappa|=1.
\]
Thus many exceptional-channel faces vanish exactly, but the fully aligned face is maximally coherent.

On that aligned face the outer sequence at \(\tau=0\) is \(\mu(n)\chi(n)\), whose Dirichlet series \(1/L(s,\chi)\) has the **same exceptional pole**. Hence the outer Möbius sign cannot be assumed to cancel the exceptional main. G596 writes an explicit double-residue functional; its physical outer \(u,g\) sum remains the honest successor theorem.

This result is kept candidate until blind and primary-source audits independently verify the pole normalization, local character factors, \(2\)-adic conductor cases and physical restoration.
