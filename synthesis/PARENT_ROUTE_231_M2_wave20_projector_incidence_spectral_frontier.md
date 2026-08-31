# Parent Route231 — M2 Wave20 projector, incidence, and spectral frontier

Date: 2026-08-31
Status: MIXED — one structural theorem certified; several new reductions/candidates
Goldbach: OPEN

## 1. Nonprimitive lift reassembly is now independently certified

G535 was a compliant blind duplicate of G517's exact conductor-lift algebra. Therefore the following structural identity is hostile-certified:

\[
\boxed{
\text{all nonprimitive lifts }s>1
=-\text{ proper primitive-projector correction}.
}
\]

The nonprimitive target has no `m=1` physical face. This must not be broadened into a statement about all conductor lifts: primitive plus nonprimitive lifts reassemble exactly to the original physical reciprocal kernel.

Fixed small lifts are not perturbative. On `q=3p,s=3`, the kernel coefficient tends to magnitude `1/2`, so a fixed `1/phi(s)` factor or low-rank heuristic cannot delete the component.

## 2. G536 literal proper-divisor tail candidate

G536 attacks the proper projector in its divisor variable `m`. On a dyadic block `m~M`, `d~Q/M`, grouping `v=mu` before Cauchy yields coefficient energy

\[
\sum_v|c_M(v)|^2\ll N^{o(1)}\frac{U}{M}.
\]

The resulting multiplicative-large-sieve estimate is

\[
\boxed{
\mathfrak C(M)\ll Q^2H M^{-2}N^{o(1)}
}
\]

for `M<=H polylog`, with an absolute-value handoff for larger `M`. Consequently, for every fixed `A`, there is `B(A)` such that the literal proper-projector tail

\[
\boxed{m>(\log N)^B}
\]

is claimed arbitrary-log negligible.

If this new one-child component lemma survives independent audit, all nonprimitive-lift difficulty would be compressed to the polylogarithmically many small quotients

\[
2\le m\le(\log N)^B.
\]

Fixed `m`, especially `m=3`, remains critical. This is a **candidate reduction**, not yet hostile-certified.

## 3. h-Poisson incidence is now localized to a high-high corner

From the already hostile-certified G493/G515 reduction, G534 obtains a local dyadic bound

\[
\mathfrak E(R,K)\ll PQH RK N^{o(1)}.
\]

Therefore all boxes with

\[
RK\le \frac{L^2}{H N^\eta}
\]

are already below the desired global scale; only the high-high corner

\[
\boxed{RK\gtrsim L^2/H}
\]

requires a new theorem.

The exact compression

\[
u=qk,\qquad v=qr
\]

turns the live incidence into

\[
\boxed{
\mu(d)\mu(d+v)
\,1_{p\mid Nv-u d(d+v)},
}
\]

with `q~P` recoverable as the unique large common prime divisor of `(u,v)` on strict support.

An exhaustive unsigned switch ledger shows that switches in `p`, `q`, or quadratic `d` all saturate the same critical scale; switches in `r` or `k` are worse. The missing `H` must therefore come from genuinely joint signed covariance, not another one-variable divisor switch.

## 4. G537 two-factor spectral coordinate

G537 injectively groups `x=hp_1`. The primitive balanced M2 variance becomes exactly

\[
\boxed{
E_q=rac1{q-1}
\sum_{\chi\ne\chi_0}|A_{q,\chi}|^2|P_{q,\chi}|^2.
}
\]

It also derives the exact centered additive-ratio identity

\[
\boxed{
E_q=rac1q\sum_{a\ne0}X_q(a)Y_q(-a)
-rac{|\sum\alpha|^2|\sum\gamma|^2}{q(q-1)}.
}
\]

This reveals the remaining primitive wall as a **bulk spectral-avoidance / negative covariance problem**, not merely an exceptional-large-value problem.

Applying Vaughan before completion to the remaining prime variable exposes a genuine Type-I component gain. At the critical Type-I face, reciprocal completion has dual length exactly `P`, and Blomer--Pascadi 2026 gives the fixed-`a` saving

\[
\delta_{BP}(\beta)=\frac{7-12\beta}{18}>0
\]

on compact strict M2 substrips. This is a real component improvement, but the pointwise bound remains above the natural prime ratio-spectrum scale; generic restoration of the common additive frequency loses the gain. The rough Type-II corridor remains live.

G537 is a **new one-child structural/component candidate**, not a whole-M2 theorem.

## 5. Current M2 theorem interfaces

The live directions after Wave20 are now sharply separated:

1. **Nonprimitive small proper quotients:** prove arbitrary-log cancellation for `2<=m<=polylog(N)`; G536 would then remove all `s>1` lifts.
2. **Primitive h-Poisson high-high incidence:** beat the signed shifted-Mobius/common-prime-projector incidence in the region `RK\gtrsim L^2/H`.
3. **Primitive spectral avoidance:** prove that the remaining prime-character energy is fixed-power smaller under the probability measure induced by the exact `hp` energy, or equivalently control the common additive ratio frequency jointly.

No current audited theorem closes any of these whole families.

Goldbach remains **OPEN**.
