# U12 — Why the BDH lift through residual characters is neutral

日期：2026-09-06。状态：**audited neutral route; no closure**.

For fixed (r,s,h), expand the residual unit phase
\[
 w_{r,B}(n)=1_{(n,r)=1}e_r(B\bar n)
 =\sum_{\psi\pmod r}\alpha_\psi\psi(n),
\qquad \sum_\psi|\alpha_\psi|^2=1.
\]
Then the (pi)-centered packet becomes a combination of character sums
\[
 A_{\pi}(\chi,\psi)=\sum_{n\sim P}\Lambda(n)(\chi\psi)(n),
\]
where (chi\nechi_0pmodpi) and (chipsi) is a nonprincipal character modulo (q=rpi).

A Barban–Davenport–Halberstam variance theorem is naturally normalized by (1/\varphi(q)) when written in character coordinates. However the centered Gauss coefficients obey
\[
 \sum_{\chi\ne\chi_0}\left|\frac{\tau_\pi(\chi)}{\pi-1}\right|^2\asymp1
]
for each (pi). Thus Cauchy restores the unweighted character second moment; the (1/pi) coefficient factor is exactly canceled by the (pi) characters.

At modulus (q=rpiasymp Q), the unweighted prime-character second moment is on the (Pq) scale. There are (G/r) primes (piequiv spmod r), so the lifted family has total size
\[
 \ll (G/r)P(rG)=PG^2,
\tag{U12.1}
\]
which is exactly the old (G^2P) term in U8.2. After the atom Cauchy step, this returns (NH^{1/2+o(1)}), not a power saving.

Therefore the residual-character lift is an exact reformulation, but ordinary BDH or its twisted fixed-(r) variants do not supply the missing saving. A successful theorem must exploit the Gauss phases before Cauchy, or retain signed cross-(pi) aggregation; a variance theorem with the standard (1/\varphi(q)) normalization is insufficient.

The positive source-facing conclusion is only this normalization audit. No BDH theorem is imported as a proof of Goldbach, and the binary conjecture remains OPEN.
