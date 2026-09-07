# U4 — All frequencies divisible by at least one giant prime are harmless

日期：2026-09-06。状态：**proved_lemma from the U1 effective-conductor packet**.

## Statement

For a distinct-giant packet, write
\[
 C=C_r\pi_1\pi_2,
\qquad (C_r,\pi_1\pi_2)=1,
\]
and use the completed kernel
\[
 \frac1C\sum_{t\bmod C}K_C(A_*,t)\widehat\Lambda_C(t).
\]
Let \(\mathcal E_i\) be the sub-sum with \(\pi_i\mid t\). Then
\[
 |\mathcal E_i|\ll \frac{P N^{o(1)}}{\pi_i}.
\tag{U4.1}
\]
Consequently the union \(\mathcal E_1+\mathcal E_2\), which contains every frequency divisible by at least one giant prime, is harmless after packet summation.

## Proof of the packet estimate

CRT factorization gives
\[
K_C(A_*,t)=K_{C_r}(A_r,t_r)K_{\pi_1}(A_1,t_1)K_{\pi_2}(A_2,t_2).
\]
If \(\pi_i\mid t\), then \(t_i=0\), and because \(A_i\not\equiv0\pmod{\pi_i}\),
\[
K_{\pi_i}(A_i,0)=\sum_{x\in\mathbf F_{\pi_i}^{\times}}
 e_{\pi_i}(A_i\bar x)=-1.
\]
Now sum over all remaining CRT frequency coordinates. Finite Fourier orthogonality collapses the corresponding unit variables against the original prime transform. What remains is a single incomplete von Mangoldt sum with a phase modulo \(C/\pi_i\), together with the scalar factor \(-1/\pi_i\). Therefore its absolute value is bounded by the total prime weight \(P N^{o(1)}\), proving (U4.1). The original unit mask is retained; no residue class is added.

For \(\pi_1\mid t\) and \(\pi_2\mid t\), the same argument gives the stronger factor \(1/(\pi_1\pi_2)\), in agreement with U3.

## Packet summation

The atom bound gives
\[
 \sum_{h\ne0}|a_{q,h}|\ll M_NH.
\]
There are \(O(R^2)\) residual pairs \((r_1,r_2)\). For \(\mathcal E_1\), summing the factor \(1/\pi_1\) over \(\pi_1\asymp G\) costs \(O(1)\), while the unrestricted second giant prime contributes \(O(G)\). Thus
\[
 |\mathcal C_{\ne}^{(\exists\,\pi\mid t)}|
 \ll P N^{o(1)}H^2R^2G
 =P H^6G N^{o(1)}.
\tag{U4.2}
\]
The second choice of giant contributes the same amount.

Since
\[
 H=N^{\beta-1/2},\qquad G=N^{3/2-2\beta},
\]
we have
\[
 \frac{PH^6G}{PN}=N^{4\beta-5/2}.
\]
For every fixed compact subinterval of \((9/16,7/12)\), this is at most \(N^{-1/6-\delta}\) for some \(\delta>0\). Hence the entire frequency union \(\pi_1\mid t\) or \(\pi_2\mid t\) has a fixed power saving relative to the required covariance scale.

## Exact remaining target

After U4, only
\[
 (t,\pi_1\pi_2)=1
\]
remains in every distinct-giant packet. Both giant-prime Kloosterman factors are then genuinely nonprincipal. This is a strict reduction of the open covariance, not a proof of the remaining aggregate estimate.
