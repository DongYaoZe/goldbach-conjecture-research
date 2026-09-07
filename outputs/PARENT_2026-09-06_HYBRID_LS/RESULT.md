# U8 — Direct hybrid large-sieve bound for the centered giant-prime packet

日期：2026-09-06。状态：**proved partial bound from exact character expansion and the standard multiplicative large sieve**. It recovers a half-material factor but does not close the (N)-line.

## 1. Grouping by the residual residue class

For \(q=r\pi\), \(r\asymp R=H^2\), \(\pi\asymp G=Q/R\), the CRT factorization of the centered packet is
\[
 e_q(Nh\bar n)\big|_{\pi\text{-centered}}
 =e_r(Nh\bar\pi\bar n)
 \left(e_\pi(Nh\bar r\bar n)+\frac1{\pi-1}\right).
\]
Partition the giant primes by \(s=\pi\pmod r\). Since \((r,\pi)=1\), the residual phase
\[
 c_{r,s,h}(n):=\Lambda(n)1_{(n,r)=1}e_r(Nh\bar s\bar n)
\]
is independent of the particular \(\pi\) in the class.

Using U7, for \(a=Nh\bar r\pmod\pi\),
\[
 e_\pi(a\bar n)+\frac1{\pi-1}
 =\frac1{\pi-1}\sum_{\chi\ne\chi_0}
 \overline\chi(a)\tau_\pi(\chi)\chi(n).
\]
Thus, for fixed \(r,s\), the centered contribution has the exact form
\[
 T_{r,s}=\frac1H\sum_{\substack{\pi\asymp G\\\pi\equiv s\ (r)}}
 \sum_{h\ne0}a_{r\pi,h}\frac1{\pi-1}
 \sum_{\chi\ne\chi_0}\overline\chi(Nh\bar r)\tau_\pi(\chi)
 A_{\pi,h,s}(\chi),
\]
where
\[
 A_{\pi,h,s}(\chi)=\sum_{n\sim P}c_{r,s,h}(n)\chi(n).
\]
The (a_{r\pi,h}) remain arbitrary bounded physical atom coefficients; no coefficient factorization is assumed.

## 2. Cauchy and the two input norms

For prime \(\pi\), every nonprincipal character is primitive and
\(|\tau_\pi(\chi)|^2=\pi\). Therefore
\[
 \sum_{\chi\ne\chi_0}\frac{|\tau_\pi(\chi)|^2}{(\pi-1)^2}\ll1.
\]
The bounded-atom envelope gives
\[
 \sum_{\substack{\pi\asymp G\\\pi\equiv s\ (r)}}\sum_h |a_{r\pi,h}|^2
 \ll H(G/r)N^{o(1)},
\tag{U8.1}
\]
using \(R<G\) throughout the strict strip.

For each fixed \(h\), the sequence \(c_{r,s,h}(n)\) is independent of \(\pi\). The multiplicative large sieve over prime moduli, with the residue-class restriction only decreasing the sum, gives
\[
 \sum_{\substack{\pi\asymp G\\\pi\equiv s\ (r)}}
 \sum_{\chi\ne\chi_0}|A_{\pi,h,s}(\chi)|^2
 \ll (P+G^2)P N^{o(1)}.
\tag{U8.2}
\]
Summing (U8.2) over \(h\), applying Cauchy to the exact expression for \(T_{r,s}\), and paying the factor (H^{-1}), yields
\[
 |T_{r,s}|
 \ll \left(\frac{G(P+G^2)P}{r}\right)^{1/2}N^{o(1)}.
\tag{U8.3}
\]

## 3. Summing residuals and residue classes

There are (O(r)) admissible residue classes \(s\pmod r). Summing (U8.3) over \(s\) and then \(r\asymp R) gives
\[
 |T_{\rm cent}|
 \ll R^{3/2}\bigl(G(P+G^2)P\bigr)^{1/2}N^{o(1)}.
\tag{U8.4}
\]
At \(9/16<\beta<7/12\),
\[
 P=N^\beta<G^2=N^{3-4\beta},
\]
so
\[
 |T_{\rm cent}|
 \ll R^{3/2}G^{3/2}P^{1/2}N^{o(1)}
 =N^{3/4+\beta/2+o(1)}
 =NH^{1/2+o(1)}.
\tag{U8.5}
\]
The principal giant-prime sector remains bounded by Route447's (N^{3\beta-1+o(1)}), which is smaller on the strip.

## 4. Exact gap to closure

The desired U1 estimate is (T\ll N H^{-\theta}N^{o(1)}) for some fixed \(\theta>0\); even the neutral line requires (T\ll N^{1-o(1)}). Bound (U8.5) is larger by (H^{1/2}). The loss is exactly the dual (G^2) term in (U8.2). A conductor-sensitive improvement replacing (G^2) by (G^2H^{-1-\delta}), or an equivalent signed cross-class estimate, would close the remaining half-material gap.

This is a genuine partial advance: it proves the centered giant-prime packet is (NH^{1/2+o(1)}) under the stated atom input, while preserving all fixed-target and physical masks. It does not prove the required additional saving, and binary Goldbach remains OPEN.

## 5. Minimal sparse-modulus successor

The calculation identifies a concrete sufficient replacement for (U8.2). If one could prove, uniformly for the fixed sequence (c_{r,s,h}),
\[
 \sum_{\substack{\pi\asymp G\\\pi\equiv s\pmod r}}
 \sum_{\chi\ne\chi_0}
 \left|\sum_{n\sim P}c_{r,s,h}(n)\chi(n)\right|^2
 \ll (P+G^2/r)P N^{o(1)},
\tag{U8.6}
\]
then the same Cauchy calculation gives
\[
 |T_{\rm cent}|
 \ll R^{3/2}\bigl(GP(P+G^2/R)\bigr)^{1/2}N^{o(1)}.
\tag{U8.7}
\]
The dominant term changes at (P=G^2/R), equivalently (eta=4/7). Consequently the exponent of (N) in (U8.7) is
\[
 E(\beta)=
 \begin{cases}
 \frac54-\frac\beta2,&9/16<\beta\le4/7,\\[2mm]
 3\beta-\frac34,&4/7\le\beta<7/12.
 \end{cases}
\tag{U8.8}
\]
Both branches are strictly below (1) on the open strip, and the second branch tends to (1) only at (eta=7/12). Thus (U8.6) is sufficient for a fixed power saving on every compact subinterval of the strict strip. It is not imported or claimed proved; arbitrary (q)-dependent atom coefficients mean that summing residue classes (s) with cancellation still requires a new theorem.