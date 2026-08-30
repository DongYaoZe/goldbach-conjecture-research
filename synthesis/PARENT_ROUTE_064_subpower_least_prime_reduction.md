# Parent Route 064 — audited subpower least-prime reduction

Date: 2026-08-29

Status: **proved structural reduction; analytic closure open.** This route combines the G106-verified subpower coefficient infrastructure with G99/G100's exact least-prime face decomposition. It does not prove Goldbach.

Take
\[
\alpha=\exp((\log\log N)^3).
\]
By Route061 + G106, the low-divisor coefficient sums and the corresponding Huang–Li/Goldston–Yıldırım coefficient completions retain `O_A(log^{-A} N)` errors; the same cutoff is therefore admissible for the repaired triangular architecture whenever the remaining tails are treated with the corresponding subpower bookkeeping.

On the physical squarefree-composite high-divisor sector, partition canonically by
\[
p=P^-(m)\le\alpha,\qquad m=pr,\qquad P^-(r)>p.
\]
The rough sector `P^-(m)>alpha` has zero high coefficient exactly.

For every divisor `u|r`, pair the two faces
\[
(d,k)=(pu,v),\qquad (d,k)=(u,pv),\qquad uv=r.
\]
G99 proves their exact coefficient is
\[
\mu(u)B_p(u),
\]
where
\[
B_p(u)=
\begin{cases}
0,&u\le \alpha/p,\\
\log(pu),&\alpha/p<u\le\alpha,\\
\log p,&u>\alpha.
\end{cases}
\]
Thus every derivative-sized `log u` disappears from the physical bulk. Only the transition strip `alpha/p<u<=alpha` and the short coefficient `log p` remain.

After squarefree expansion, with `t=gc`, `g|u`, `(c,pu)=1`, the exact prime progression modulus is
\[
q=pugc^2=[pu,t^2].
\]
Therefore the short factor `p` lies simultaneously in the coefficient and in the modulus, but these are coupled rather than independent savings.

On the fully mutual-high face `u,v>alpha`, reciprocal four-face symmetrization gives
\[
(\mu(u)+\mu(v))\log p
=\mu(u)(1+\mu(r))\log p.
\]
Hence odd `Omega(r)` cancels exactly. The surviving physical obstruction is reduced to:

1. the transition strip `alpha/p<u<=alpha`, whose base modulus is subpower and hence far inside BV before rough/squarefree quotient expansion;
2. the even-parity mutual-high bulk `u,v>alpha`, coefficient `+/-2 log p`;
3. the low-complement boundary where one reciprocal factor is `<=alpha`, coefficient `log p` but with a long factor still inside the exact modulus.

G100 finds no currently audited theorem closing (2) or (3). The key interface obstruction is the simultaneous requirement of a growing Goldbach residue, coupled Möbius/factorable modulus weights, the least-prime rough/squarefree quotient selector, and face cancellation before centered absolute values.

The central next theorem target is therefore no longer a generic root-semiprime distribution theorem. It is a large-shift rough Möbius-prime estimate of the schematic form
\[
\sum_{p\le\alpha}\sum_u \mu(u)\log p
\sum_v \rho_{p,u}(v)\Lambda(N-puv),
\]
with `P^-(uv)>p`, squarefree support, and the original whole Route006 mean retained.

Important centered warning: physical least-prime cancellation is not itself a centered-sector cancellation. A legitimate analytic proof must pair the physical faces before absolute values and compare the resulting physical packet against the original unfiltered Route006 mean.

Goldbach remains open.
