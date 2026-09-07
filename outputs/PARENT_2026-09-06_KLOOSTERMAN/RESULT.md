# U2 — Kloosterman completion and removal of the zero additive frequency

日期：2026-09-06。状态：**proved_lemma from the stated U1 atom inputs**. This note does not prove the remaining nonzero-frequency covariance and does not prove binary Goldbach.

## 1. Starting point

Use the distinct-giant quadratic form from Route447, equation (14). Write an ordered packet index as
\[
 \lambda=(r_1,\pi_1,h_1;r_2,\pi_2,h_2),\qquad q_i=r_i\pi_i,
\]
with \(r_i\asymp R:=H^2\), \(\pi_i\asymp G:=Q/R\), \(\pi_1\ne\pi_2\), and active conditions \(\pi_i\nmid Nh_i\). Put
\[
 \ell=[q_1,q_2]=L_r\pi_1\pi_2,\quad
 A=N\Delta,
\]
where \(L_r=[r_1,r_2]\) and \(\Delta\) is Route447 (16). The exact centering argument gives
\[
 (A,\ell)=(A,L_r),\qquad
 C:=\ell/(A,\ell)\quad\text{and}\quad \pi_1\pi_2\mid C.
\]
The coefficient product is \(b_\lambda=a_{q_1,h_1}\overline{a_{q_2,h_2}}\), with
\[
 |a_{q,h}|\le M_N(1+|h|/H)^{-s},\quad s>2,
\]
so \(\sum_{h\ne0}|a_{q,h}|\ll M_NH\).

## 2. Exact prime/prime-power reduction

For \(n\) with \((n,\ell)=1\),
\[
 e_\ell(A\bar n)=e_C(A_*\bar n),\qquad A_*:=A/(A,\ell),\quad (A_*,C)=1.
\]
Since \(r_i\ll H^2\) and \(\beta<7/12\),
\[
 (A,\ell)\le L_r\ll H^4\ll P
\]
for sufficiently large \(N\). Thus on the prime part of \(\Lambda(n)\) the extra condition \((n,(A,\ell))=1\) is automatic. Prime powers contribute
\[
 \sum_{\substack{P<n\le 2P\\ n=p^j,\ j\ge2}}\Lambda(n)\ll P^{1/2}(\log P)^2,
\]
which is smaller than the prime mass by a fixed power. Consequently, for the main prime part, completion may be performed modulo \(C\), with the unit condition \((n,C)=1\); the prime-power remainder can be bounded by the same argument with \(P\) replaced by \(P^{1/2}(\log P)^2\).

## 3. Exact Kloosterman completion

For each packet define
\[
 K_C(A_*,t)=\sum_{x\bmod C\\(x,C)=1}
 e_C(A_*\bar x-tx),
\]
and
\[
 \widehat\Lambda_C(t)=\sum_{P<n\le2P\\(n,C)=1}\Lambda(n)e_C(tn).
\]
Finite Fourier inversion gives the exact identity
\[
 \sum_{P<n\le2P\\(n,\ell)=1}\Lambda(n)e_\ell(A\bar n)
 =\frac1C\sum_{t\bmod C}K_C(A_*,t)\widehat\Lambda_C(t)
 +O(P^{1/2}(\log P)^2).
\tag{U2.1}
\]
The error is the prime-power contribution just isolated. No averaging in \(N\) or replacement of the physical coefficient is used.

## 4. Zero-frequency lemma

At \(t=0\),
\[
 K_C(A_*,0)=c_C(A_*).
\]
Because \((A_*,C)=1\), \(|c_C(A_*)|=|\mu(C)|\le1\). Hence the zero-frequency part of one packet is bounded by
\[
 \ll (P+P^{1/2}(\log P)^2)/C.
\]
The exact effective-conductor divisibility \(\pi_1\pi_2\mid C\) gives
\[
 C^{-1}\le(\pi_1\pi_2)^{-1}.
\]
Summing the coefficient products absolutely, using \(\sum_h|a_{q,h}|\ll M_NH\), gives
\[
 |\mathcal C_{\ne}^{(0)}|
 \ll P N^{o(1)}H^2
 \sum_{r_1,r_2\asymp R}
 \sum_{\pi_1\asymp G}\sum_{\pi_2\asymp G\\\pi_1\ne\pi_2}
 \frac1{\pi_1\pi_2}.
\]
The dyadic prime reciprocal sums are \(O(1)\), while there are \(O(R^2)\) residual pairs. Therefore
\[
 \boxed{|\mathcal C_{\ne}^{(0)}|\ll P H^2R^2N^{o(1)}=PH^6N^{o(1)}.}
\tag{U2.2}
\]
The prime-power part is smaller by \(P^{-1/2+o(1)}\). This estimate deliberately does not use cancellation in \(r_1,r_2\), so it is robust under all retained physical masks.

## 5. It is below the required threshold

Route447 asks for, for some fixed \(\theta>0\),
\[
 |\mathcal C_{\ne}|\ll PN H^{-2\theta}N^{o(1)}.
\]
For the zero frequency, (U2.2) has ratio
\[
 \frac{PH^6}{PN}=\frac{H^6}{N}=N^{6\beta-4}.
\]
On every compact \(\beta\)-subinterval of \((9/16,7/12)\), \(6\beta-4< -1/2\) at the upper endpoint and is even smaller below. Thus the zero frequency has a fixed power saving. In particular, one may choose any fixed \(0<\theta<1/4\) after shrinking the compact interval slightly; the exact choice is immaterial because the remaining nonzero frequencies still dominate the proof obligation.

## 6. Remaining theorem target

After removing \(t=0\), the unresolved term is exactly
\[
 \mathcal C_{\ne}^{(\neq0)}
 =\sum_\lambda b_\lambda\frac1{C_\lambda}
 \sum_{0\ne t\bmod C_\lambda}
 K_{C_\lambda}(A_{*,\lambda},t)\widehat\Lambda_{C_\lambda}(t),
\]
with \(C_\lambda\ge\pi_1\pi_2\) and both giant-prime local components nonprincipal. Individual Weil bounds are insufficient after absolute summation; the needed result is an aggregate, fixed-target spectral estimate preserving the signs of \(b_\lambda\). This note proves the exact normal form and removes one entire frequency sector, but makes no claim that the nonzero-frequency estimate is known.

More explicitly, grouping the remaining frequencies by \(d=(t,C)\), the standard Weil inequality only gives
\[
 |K_C(A_*,t)|\ll \tau(C)\sqrt{dC}.
\]
Thus the absolute-value reduction asks for control of the divisor-stratified prime transforms
\[
 E_C(d)=\sum_{\substack{t\bmod C\\(t,C)=d\\t\ne0}}
 |\widehat\Lambda_C(t)|
\]
with the aggregate weight \(\sqrt{d/C}\). The large-\(d\) strata are precisely low-denominator additive phases; no fixed-target estimate for their prime transforms is present in the declared U1 inputs. This identifies why the individual Weil bound does not silently finish the proof.

## 7. Status and dependency boundary

- (U2.1) is finite Fourier inversion plus the exact U1 conductor reduction.
- (U2.2) uses only the bounded Poisson atom, the dyadic sizes, prime reciprocal summation, and the standard prime-power mass bound.
- The argument is fixed-target and retains the original \((n,\ell)=1\) condition on the prime contribution.
- No external theorem is imported as a proof of the remaining covariance. Binary Goldbach remains **OPEN**.
