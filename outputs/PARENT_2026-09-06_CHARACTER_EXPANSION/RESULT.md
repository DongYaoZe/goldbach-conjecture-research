# U7 — Exact nonprincipal-character form of the giant-prime-centered packet

日期：2026-09-06。状态：**proved algebraic reformulation from CRT and finite character orthogonality**.

Let \(\pi\) be one active giant prime and \(a\not\equiv0\pmod\pi\). On \(\mathbb F_\pi^\times\), put
\[
 f_a(n)=e_\pi(a\bar n).
\]
Multiplicative Fourier inversion gives
\[
 f_a(n)=\frac1{\pi-1}
 \sum_{\chi\pmod\pi}\overline\chi(a)\tau(\chi)\chi(n),
\qquad
 \tau(\chi)=\sum_{y\ne0}\chi(y)e_\pi(y).
\tag{U7.1}
\]
For the principal character \(\chi_0\), \(\tau(\chi_0)=-1\). Hence the exact centered local factor is
\[
 k_\pi(a;n):=e_\pi(a\bar n)+\frac1{\pi-1}
 =\frac1{\pi-1}
 \sum_{\substack{\chi\pmod\pi\\\chi\ne\chi_0}}
 \overline\chi(a)\tau(\chi)\chi(n).
\tag{U7.2}
\]
No estimate and no averaging in the target are used here.

For a physical modulus \(q=r\pi\), the centered reciprocal-prime packet therefore has the exact form
\[
 \sum_{P<n\le2P}\Lambda(n)e_r(b\bar n)k_\pi(a;n)
 =\frac1{\pi-1}
 \sum_{\chi\ne\chi_0}\overline\chi(a)\tau(\chi)
 \sum_{P<n\le2P}\Lambda(n)\chi(n)e_r(b\bar n),
\tag{U7.3}
\]
with the original unit conditions retained. The inner sum is a hybrid reciprocal-prime sum: a nonprincipal multiplicative character modulo \(\pi\) coupled to the residual reciprocal phase modulo \(r\).

## Exact remaining theorem target

After U4, the still-open generic covariance can equivalently be attacked through (U7.3), with both giant primes carrying nonprincipal characters. A sufficient fixed-target theorem would be a power-saving aggregate bound for the signed physical packet
\[
 \frac1H\sum_{r\asymp R}\sum_{\pi\asymp G}\sum_{h\ne0}
 a_{r\pi,h}\frac1{\pi-1}
 \sum_{\chi\ne\chi_0}\overline\chi(a_{r,\pi,h})\tau(\chi)
 \sum_{n\sim P}\Lambda(n)\chi(n)e_r(b_{r,\pi,h}\bar n),
\tag{U7.4}
\]
and its two-sided analogue, with a bound \(\ll N H^{-\theta}N^{o(1)}\) for some fixed \(\theta>0\). This formulation preserves the physical signs and the one-count chronology.

## Why standard large sieve is neutral

If one further expands the residual additive factor into multiplicative characters modulo \(r\) (on squarefree residual cells), the packet becomes a character sum modulo \(q=r\pi\), with the \(\pi\)-principal characters deleted. The Gauss factors contribute the usual net normalization \(q^{-1/2}\). Applying the ordinary multiplicative large sieve at conductor range \(q\asymp Q\) gives the neutral scale \(N^{1+o(1)}\) after the \(H^{-1}\) atom normalization; deleting the principal \(\pi\)-sector removes only a proportion \(O(1/G)\) of the character family and gives no fixed power saving. Thus (U7.4) is genuinely stronger than a routine large-sieve estimate.

The exact expansion (U7.1)–(U7.3) is proved here. The conductor-sensitive power saving in (U7.4) remains **OPEN**; binary Goldbach remains OPEN.
