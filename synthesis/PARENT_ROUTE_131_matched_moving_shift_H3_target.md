# PARENT_ROUTE_131 — matched-moving-shift H3 target from signed dispersion

Status: **EXACT REDUCTION HOSTILE-CERTIFIED by G308/G329, BUT GENERIC h-DIFFERENCING IS NOW RECLASSIFIED AS A SHORT-INTERVAL-ENERGY REFORMULATION; NO CLOSURE THEOREM YET.** Goldbach remains OPEN.

For the reflected selector face
\[
\mathcal P_R(N)=\sum_y \nu_R(y)\Lambda(N-y),
\]
preserving the exact selector signs through a share-only TT*/square does not create an independent q-family: for every kernel K(y,z),
\[
\sum_{q,m,r,n}c_R(q)\mu(m)c_R(r)\mu(n)K(qm,rn)
=\sum_{y,z}\nu_R(y)\nu_R(z)K(y,z).
\]
Thus cross-q cancellation pushes forward exactly to the physical selector coefficients.

Additive differencing before localization introduces the internal difference variable
\[
h=z-y.
\]
G308/G329 independently verify that the resulting matched-shift correlation is
\[
\boxed{C_h(N)=\sum_y\nu_R(y)\nu_R(y+h)\Lambda(N-y)\Lambda(N-y-h).}
\]
Equivalently with `n=N-y-h`, both the prime pair and reflected selector pair move by the same h at one fixed target N.

A sufficient genuinely new theorem is: for some fixed delta>0 and H=log^K N with K>=4+2delta,
\[
\boxed{\sum_{1\le h<H}|C_h(N)|\ll NH/\log^{2+2\delta}N}
\]
uniformly for every sufficiently large fixed even N. Van der Corput would then give `P_R(N)<<N/log^{1+delta}N`.

This is not supplied by current shifted-prime or Chowla averages: existing theorems can average the prime shift or the Möbius shift separately, whereas here the same h moves both systems diagonally at a fixed reflection N.

There is, however, an exact strategic guardrail. Put `f_N(n)=Lambda(n)nu_R(N-n)` and extend by zero. Then `C_h` is simply the ordinary autocorrelation of `f_N`, and
\[
\sum_{|h|<H}\left(1-\frac{|h|}{H}\right)C_h(N)
=\frac1H\sum_x\left|\sum_{x<n\le x+H}f_N(n)\right|^2.
\]
Therefore generic signed Fejer differencing has not by itself created independent arithmetic cancellation: it is exactly the local L2 energy of the original fixed-N hard sequence. Route131 is thus a valid theorem interface/reformulation, but should not be counted as an averaging breakthrough unless a theorem directly controls these short prime-selector sums. See Route134.

G329 sharpens the diagonal to `C_0<<N log N`, so a signed Fejer premise with `H/log^3 N -> infinity` is sufficient for `o(N/log N)`; this improves G308's coarse logarithmic threshold but does not resolve the short-interval energy. G308 also proves a positive-energy guardrail: after Lambda=mu*log, the k=2 wedge has positive d-energy `>>N/log N`, so ordinary Cauchy/BDH in d cannot reach the target.

Primary result: `outputs/G308/RESULT.md`, SHA256 `b3fad947e28281a82f1f2f8b8860e9d67b00ad945fd191c244dbdf34ee46056a`.
