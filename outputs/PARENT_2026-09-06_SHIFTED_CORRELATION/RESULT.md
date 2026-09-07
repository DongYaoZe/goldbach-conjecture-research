# U9 — Exact second-moment form behind the sparse-modulus target

日期：2026-09-06。状态：**proved structural reduction; the shifted-prime estimate remains open**.

Fix (rasymp R), a residue class (spmod r), and a giant prime (piequiv spmod r). For the U8 sequence
\[
 c_{r,s,h}(n)=\Lambda(n)1_{(n,r)=1}e_r(B_{r,s,h}\bar n),
\]
character orthogonality modulo the prime (pi) gives, before removing the principal character,
\[
 \sum_{\chi\pmod\pi}
 \left|\sum_{n\sim P}c_{r,s,h}(n)\chi(n)\right|^2
 =(pi-1)
 \sum_{\substack{n_1,n_2\sim P\\n_1\equiv n_2\pmod\pi\\(n_1n_2,\pi)=1}}
 c_{r,s,h}(n_1)\overline{c_{r,s,h}(n_2)}.
\tag{U9.1}
\]
The nonprincipal-character second moment is obtained by subtracting the principal square; no local giant-prime assumption is hidden in (U9.1).

Since (P<G^2), a nonzero difference (n_1-n_2) has at most one prime divisor in the dyadic interval (piasymp G). Writing
\[
 n_1-n_2=k\pi,qquad 0<|k|<P/G<G,
\]
the off-diagonal part of (U9.1), remembering the prefactor (pi-1)asymp G, after summing (pi equiv s mod r), consists of correlations of the form
\[
 \sum_{\substack{\pi\asymp G\\\pi\equiv s\pmod r}}(\pi-1)
 \sum_{m\asymp P}
 \Lambda(m+k\pi)\Lambda(m)
 e_r\!\left(B_{r,s,h}\bigl(\overline{m+k\pi}-\bar m\bigr)\right),
\tag{U9.2}
\]
with the original unit masks. Modulo (r), because (piequiv spmod r),
\[
 \overline{m+k\pi}-\bar m
 \equiv -k s\,\overline{m(m+k\pi)}\pmod r.
\tag{U9.3}
\]
Thus the missing (G^2/r) sparse-modulus improvement is not a formal spacing issue: it requires cancellation in fixed-target two-prime correlations with shifts (kpi) and a residual reciprocal phase. Taking absolute values in (U9.2) discards exactly the cancellation that is needed.

The diagonal (k=0) is compatible with the (P(P+G^2/r)) target. The nonzero (k) family is the new obstruction. No current declared input proves a uniform bound for (U9.2) with the required power saving; this is a precise successor theorem, not a claim of closure.


