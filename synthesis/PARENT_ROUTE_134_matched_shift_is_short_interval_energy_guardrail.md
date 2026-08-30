# PARENT_ROUTE_134 — matched-shift `h` is exact short-interval energy of the original hard sequence

Status: **PARENT-DERIVED EXACT GUARDRAIL / REASSESSMENT OF ROUTE131.** Goldbach remains OPEN.

Route131 defines
\[
C_h(N)=\sum_y\nu_R(y)\nu_R(y+h)\Lambda(N-y)\Lambda(N-y-h).
\]
Put
\[
f_N(n):=\Lambda(n)\nu_R(N-n)
\]
with zero extension outside `1<=n<N`. After the change `n=N-y-h` (or equivalently reversing the index), Route131's matched-moving-shift object is simply the ordinary autocorrelation
\[
\boxed{C_h(N)=\sum_n f_N(n)f_N(n+h).}
\]
Thus the `h` variable produced by generic additive differencing is not, by itself, a new arithmetic modulus/shift family independent of the original hard sequence.

## Exact Fejer identity
For every integer `H>=1`, zero extension gives
\[
\boxed{
\sum_{|h|<H}\left(1-\frac{|h|}{H}\right)C_h(N)
=
\frac1H\sum_{x\in\mathbb Z}
\left|\sum_{x<n\le x+H} f_N(n)\right|^2.
}
\]
Proof: expand the square on the right. A pair `(n,m)` with `m-n=h` occurs in exactly `H-|h|` length-`H` windows, giving the coefficient `(H-|h|)/H`.

A finite exact checker was run on an arbitrary signed sequence and verified both sides coefficientwise.

## Consequence for the Route131 theorem target
The sufficient Route131 estimate
\[
\sum_{1\le h<H}|C_h(N)|\ll NH/L^{2+2\delta}
\]
is certainly a legal sufficient condition, but it is stronger than controlling the signed Fejer combination. More importantly, the signed Fejer combination itself is exactly a **positive local-energy quantity for the original fixed-target prime-selector sequence**.

Therefore a theorem of the form
\[
\sum_{|h|<H}\left(1-\frac{|h|}{H}\right)C_h(N)
\ll NH/L^{2+2\delta}
\]
is equivalent to the short-interval mean-square statement
\[
\boxed{
\sum_x\left|\sum_{x<n\le x+H}\Lambda(n)\nu_R(N-n)\right|^2
\ll N H^2/L^{2+2\delta}.
}
\]
This does not decouple the prime pair from the reflected selector pair. It asks for strong short-interval cancellation of the same fixed-`N` hard coefficient sequence.

Hence Route131 should be interpreted as a **valid reformulation/interface**, not yet as an arithmetic averaging breakthrough. It becomes genuinely useful only if a current or new theorem directly controls these short sums (or the autocorrelations) while retaining fixed adversarial `N`. Generic van der Corput alone has not manufactured extra arithmetic cancellation.

This guardrail does not prove Route131 impossible; a special theorem for `f_N` could still exist. G329--G332 are the intended independent tests of precisely that possibility.
