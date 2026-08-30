# PARENT_ROUTE_137 — matched-shift common-selector-gcd truncation after differencing

Status: **PROVED STRUCTURAL LEMMA FROM G331; H3 REMAINS OPEN.** Goldbach remains OPEN.

Start from the hostile-certified Route131 matched autocorrelation
\[
C_h(N)=\sum_y\nu_R(y)\nu_R(y+h)\Lambda(N-y)\Lambda(N-y-h),
\]
and open the Route109 selector only **after** the additive difference `h` has been created:
\[
\nu_R=b_R*a_R,\qquad
b_R(s)=\mu(s)1_{s\le R},\qquad
a_R(u)=\mu(u)1_{P^-(u)>R}.
\]
Then exactly
\[
C_h(N)=\sum_{s,t\le R}\mu(s)\mu(t)
\sum_{tv-su=h}a_R(u)a_R(v)
\Lambda(N-su)\Lambda(N-tv).
\]
For every nonzero term write
\[
g=(s,t),\qquad s=ga,\qquad t=gb,\qquad h=g\ell.
\]
Hence
\[
\boxed{g\mid h.}
\]
Because `s,t` are squarefree, `g,a,b` are squarefree and pairwise coprime, and the reduced equation is
\[
\boxed{bv-au=\ell.}
\]
For `0<h<R`, roughness further forces
\[
(ab,\ell)=1,\qquad (u,v)=1,\qquad (u,b)=(v,a)=1.
\]
The common Möbius sign cancels exactly:
\[
\mu(ga)\mu(gb)=\mu(a)\mu(b).
\]

Define the exact moving cell
\[
T_{g,a,b,\ell}(N)
=
\sum_{b\mid au+\ell}
\mu(u)\mu((au+\ell)/b)
1_{P^-(u(au+\ell)/b)>R}
\Lambda(N-gau)\Lambda(N-gau-g\ell),
\]
with the inherited positivity/support conditions. Then
\[
C_h(N)=
\sum_{g\mid h}
\sum_{ga,gb\le R}^{*}\mu(a)\mu(b)
T_{g,a,b,h/g}(N),
\]
where `*` denotes the exact pairwise-coprime and `(ab,h/g)=1` restrictions.

## Arbitrary-log common-gcd truncation
Let
\[
H=(\log N)^K,\qquad G=(\log N)^{A+3},\qquad K>A+4.
\]
Since `g|h`, every live common gcd automatically satisfies `g<H`. G331 proves by direct counting, retaining the signed family until this subfamily is isolated, that
\[
\boxed{
\sum_{1\le h<H}|C_h^{g>G}(N)|
\ll_A \frac{NH}{(\log N)^A}.
}
\]
Indeed for fixed `(g,a,b,ell)` the reduced congruence puts `u` in one residue class modulo `b`, with `O(N/(gab)+1)` possibilities, and summing the reciprocal `g,a,b` geometry gives
\[
NH(\log N)^2(\log R)^2/G.
\]
Thus the Route131 theorem target may be restricted, with arbitrary logarithmic loss, to
\[
\boxed{g\le(\log N)^{A+3}.}
\]
This is a genuine structural gain created only after differencing; it is not available by ordinary selector localization before the `h` variable exists.

## First surviving atom
The truncation does not solve the matched family. The cell
\[
g=1,\qquad a=b=1
\]
contains
\[
\boxed{
\sum_u\mu(u)\mu(u+\ell)
1_{P^-(u(u+\ell))>R}
\Lambda(N-u)\Lambda(N-u-\ell),
}
\]
a fixed-`N`, same-`ell` rough-Chowla/prime-pair correlation. Current shifted-prime, prime-pair, and Chowla average theorems do not control the same moving shift in both systems with the fixed reflection retained.

Accordingly, Route137 narrows the matched-shift theorem interface to a polylogarithmic common-selector-gcd family, but does not close Route131. Combined with Route134, it should be interpreted as a structural refinement of the short-interval-energy reformulation, not as a proof of new cancellation.

Primary project source: `outputs/G331/RESULT.md`, SHA256 `2c9a7327acd148f58602d5885ea792e1f52f6cdee04c757a7281b3537dace2bf`.

Goldbach remains OPEN.
