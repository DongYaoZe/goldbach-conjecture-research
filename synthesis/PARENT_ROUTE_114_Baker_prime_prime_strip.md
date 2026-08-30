# Parent Route 114 — Baker complete-modulus average opens a prime-prime strip beyond 17/33

Date: 2026-08-30
Status: **parent independently source-verified positive theorem attachment**, discovered by G206. It controls only the complete prime-prime **off-zero / centered Poisson discrepancy**; the local zero/principal term is retained under Route093. Goldbach remains open.

Consider one smooth fixed-share prime-prime Route086 cell
\[
pb+qd=N,
\qquad p,q\asymp P=N^t\text{ prime},
\qquad b,d\asymp D=N^{1-t},
\qquad t>1/2.
\]
For `p!=q`, Poisson in `d` modulo `p` gives
\[
d\equiv N\bar q\pmod p,
\]
and the nonzero-frequency part has the form
\[
E_{pp}^{\ne0}
\ll \frac{D}{P}
\sum_{0<|h|\ll HN^\varepsilon}
\sum_{p\asymp P}^{\rm prime}
\left|\sum_{q\asymp P}^{\rm prime}
W_{p,h}(q/P)e_p(Nh\bar q)\right|\log^{O(1)}N,
\qquad H=P/D=N^{2t-1}.
\tag{114.1}
\]
The smooth weights have uniformly bounded normalized total variation up to fixed logarithms. The diagonal `p=q` and `(Nh,p)>1` contribute only `O(1)` exceptional large primes dividing the fixed target and are power-negligible.

## 1. Baker's theorem
Roger C. Baker, *Kloosterman sums with prime variable*, Acta Arith. 156 (2012), Theorem 2, defines
\[
S_q(a;x)=\sum_{x<r\le2x\atop r\ {m prime},\ (r,q)=1}e_q(a\bar r)
\]
and proves
\[
\boxed{
\sum_{q\sim Q}\max_{(a,q)=1}|S_q(a;x)|
\ll
\left(Q^{11/10}x^{4/5}+Qx^{11/12}\right)Q^\varepsilon
}
\tag{114.2}
\]
for
\[
Q^{1/2}\le x\le2Q.
\]
Its proof, equation (3.1), establishes the same estimate for the interval sum `S_q(a;x,beta)` with `0<beta<=1`, so partial summation permits fixed smooth dyadic prime weights with only polylogarithmic cost.

The critical point missed in G207/G208/G209 is that (114.2) already averages the **complete outer modulus family**. We may therefore restrict that outer family to prime `p` without restoration loss. The maximum over `a` makes the estimate uniform for `a=Nh` separately for every admissible `h`.

## 2. Route086 substitution
Apply (114.2) with
\[
Q=x=P,
\qquad a=Nh.
\]
Then
\[
\sum_{p\asymp P}^{\rm prime}
\left|\sum_{q\asymp P}^{\rm prime}
W_{p,h}(q/P)e_p(Nh\bar q)\right|
\ll
\left(P^{19/10}+P^{23/12}\right)P^\varepsilon\log^{O(1)}N.
\tag{114.3}
\]
The second term dominates. Since
\[
\frac DP H=1,
\]
restoring all Poisson frequencies gives
\[
\boxed{
E_{pp}^{\ne0}\ll P^{23/12+o(1)}=N^{(23/12)t+o(1)}.
}
\tag{114.4}
\]
Therefore, for every fixed
\[
\boxed{\frac{17}{33}<t<\frac{12}{23}},
\tag{114.5}
\]
we have a fixed power saving and hence
\[
E_{pp}^{\ne0}=o(N/\log N).
\]
The width is exactly
\[
\frac{12}{23}-\frac{17}{33}=\frac5{759}>0.
\]
At `t=12/23`, the term `P^(23/12)` reaches `N`; the theorem's epsilon/polylog losses prevent the required endpoint little-o.

## 3. Scope and reconciliation
This theorem does **not** say the physical prime-prime cell is small. Its `h=0` local main is genuinely `N`-scale after the two physical logarithmic weights. Route093 requires that main to remain attached to its arithmetic anatomy until all zero/principal terms of a complete smooth Möbius shell are recombined.

Thus:
- G206's post-BC strip is **accepted**;
- G207/G208/G209 remain useful descriptions of the reciprocal geometry and of Bettin-Chandee's deficit, but their statement “no audited current theorem gives any post-BC prime-prime interval” is **withdrawn**;
- above `12/23`, Baker's `Qx^(11/12)` term is the first mismatch among the interfaces audited here;
- under the later Route100 one-sided raw architecture the prime-prime physical sign is favorable anyway, so Route114 is mainly a theorem-map improvement rather than the current one-sided bottleneck.

## 4. Primary-source audit
Parent independently checked the publisher PDF for Baker Theorem 2 and the interval version in the proof. Local G206 source hash:
`2B1B0690E08489B077BB632FEF2D6EA777EBE6684DC02EFE5D6AF9E67127CBDA`.

Goldbach remains open.
