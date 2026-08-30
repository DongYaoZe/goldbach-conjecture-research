# PARENT_ROUTE_129 — full-selector circle-method L2 floor

Status: **PROVED NO-GO BY G311**. Goldbach remains OPEN.

Let
\[
V_R(\alpha)=\sum_q c_R(q)M_{N/q}(q\alpha).
\]
Exact recombination gives
\[
V_R(\alpha)=\sum_{y<N,\ s_R(y)\le R}\mu(y)e(\alpha y).
\]
Thus all cross-q cancellation is exactly the selector exclusion projector: on retained fibers only the q=1 coefficient remains.

Moreover Parseval with all q-cross terms preserved gives
\[
\boxed{\|V_R\|_2^2=\sum_{y<N}\nu_R(y)^2.}
\]
Since all primes `p>R` are retained, this is `\gg N/log N`. Combining with the already-certified logarithmic major-arc evacuation gives, for every fixed major-arc parameter K,
\[
\boxed{\int_{\mathfrak m_K}|V_R(\alpha)|^2d\alpha\gg N/log N.}
\]
Therefore any circle-method architecture that separates the prime factor and selector factor by ordinary Cauchy and requires a selector minor-arc norm `o(sqrt(N)/log^{3/2}N)` is impossible: the required selector norm is false by a full log factor even after exact q-cross cancellation.

This does not rule out a genuinely joint mixed minor-arc theorem for `A(\alpha)V_R(\alpha)` that never separates the factors.

Primary child: `outputs/G311/RESULT.md`, SHA256 `c5c34fb89c80d0a15765a9ca46a424d359dce764bc4652d84e23ec41bdd54d2a`.
