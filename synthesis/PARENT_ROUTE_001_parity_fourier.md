# Parent route 001 — two precise missing estimates behind Goldbach

Date: 2026-08-28

Status: **open research reduction; not a proof of Goldbach**.

## 1. Pointwise Fourier-model route

Let `r` be a nonnegative rough/Cramér comparison model and `f = Lambda-r`. The exact identity

\[
\Lambda*\Lambda-r*r=f*\Lambda+r*f
\]

shows that a direct uniform Fourier comparison gives

\[
|\Lambda*\Lambda(N)-r*r(N)|
\le \|\widehat f\|_\infty(\|\Lambda\|_2+\|r\|_2).
\]

Since both second moments are of order roughly \(\sqrt{N\log N}\), the naive sufficient pointwise threshold is

\[
\|\widehat{\Lambda-r}\|_\infty=o\!\left(\sqrt{N/\log N}\right).
\]

Current power-saving Cramér-model technology is far above this scale and is designed to permit a power-saving exceptional set. The actionable question is therefore **not** merely to improve the existing exponent slightly, but to replace this crude pointwise norm pairing by a new bilinear/localized mechanism.

Primary current reference: Grimmelt–Teräväinen, *The exceptional set in Goldbach's problem with two Chen primes*, arXiv:2508.16400v2, https://arxiv.org/html/2508.16400v2 .

## 2. Chen-parity route

Suppose `w_N(p)>=0` is supported on prime `p` with `q=N-p>1` and `Omega(q)<=2`. Define

\[
T_w=\sum_p w_N(p),\qquad
L_w=\sum_p w_N(p)\lambda(N-p),
\]

and let `P_w` be the same weighted sum restricted to prime complements. Then exactly

\[
\boxed{P_w=\frac{T_w-L_w}{2}.}
\]

Thus once a Chen-type theorem supplies `T_w>0` quantitatively, Goldbach follows from any uniform strict inequality

\[
L_w\le(1-\delta)T_w
\]

for some fixed positive \(\delta\), or from the stronger cancellation `L_w=o(T_w)`.

This identifies a sharp target: **control Liouville parity on the particular thin additive almost-prime set produced by Chen's method, uniformly in every fixed even N**.

Modern parity-breaking theorems do not automatically give this because many control Liouville on typical `Omega(n)` levels near `log log N`, whereas this target is concentrated on `Omega=1,2` and simultaneously requires `N-q` prime.

Reference for modern parity breaking: Helfgott–Radziwiłł, *Expansion, divisibility and parity*, arXiv:2103.06853, https://arxiv.org/abs/2103.06853 .

## 3. Exact rough-number selector

For `q<N` with no prime factor at most `N^(1/3)`, one has `Omega(q)<=2`; hence on this rough set

\[
1_{q\text{ prime}}=\frac{1-\lambda(q)}2.
\]

This is an exact parity selector, not a heuristic. But ordinary lower-bound linear sieve with distribution level `D~N^(1/2)` has

\[
s=\frac{\log D}{\log N^{1/3}}\approx\frac32<2,
\]

so it cannot by itself prove enough survivors. This is a compact way to see both halves of the obstruction: **roughness control** and **factorization parity**.

## 4. Research decision

For the next rounds, prioritize estimates that attack one of these two genuinely pointwise gaps:

- a bilinear/Fourier estimate controlling the residual convolution at a fixed N far more efficiently than `L-infinity x L1`; or
- a parity-sensitive Liouville estimate on Chen's weighted `p+P2` solution set.

Do not spend substantial effort on ordinary sieve-constant optimization unless it demonstrably introduces new parity information.

Current-status reference: Bhowmik–Grimmelt, *The exceptional set of the Goldbach problem*, arXiv:2607.27282, https://arxiv.org/abs/2607.27282 .
