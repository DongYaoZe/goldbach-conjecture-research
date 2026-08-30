# PARENT ROUTE 163 — certified H4 coprime complementary-modulus collar deletion

Date: 2026-08-30
Status: **HOSTILE-CERTIFIED H4 PARTIAL DELETION. Goldbach OPEN.**

## Statement

Inside the Route127 derivative Type-II pivotal collar, restrict to the coprime sector
\[
(d,q)=1.
\]
Write
\[
g=(d,m),\qquad d=gD,\qquad m=gn.
\]
Then the additive equation in a pivotal representation `q=p^e v h` becomes
\[
Dk+p^eh\,nv=N/g.
\]
In the coprime sector, `D` is coprime to `p^eh\,n` and solvability forces `(D,N/g)=1`; therefore the pivotal collar variable `v` lies in exactly one reduced residue class modulo the **raw complementary modulus** `D`.

Fix `K>0`. For every fixed final saving exponent `A`, there is `C_{A,K}` such that a dyadic pivotal collar block with
\[
\boxed{V\ge \exp(C_{A,K}(\log\log N)^2)}
\]
and
\[
\boxed{D\le(\log V)^K}
\]
contributes
\[
\boxed{O_{A,K}(N(\log N)^{-A})}
\]
pointwise for every sufficiently large fixed adversarial even `N`.

Equivalently, every fixed-power collar `V\ge R^\delta` with `delta>0` is eventually covered. The square-root line `V=\sqrt R` is not an analytic boundary.

A single convenient threshold independent of the requested fixed `A` may be taken as
\[
V_*^{(\epsilon)}=\exp((\log\log N)^{2+\epsilon})
\]
for any fixed `epsilon>0`; the older choice `exp((loglog N)^{5/2})` is safe but nonminimal.

## Analytic input

Murty–Vatwani, *A remark on a conjecture of Chowla* (2018), printed p.114, gives uniformly for `q<=(log x)^K` and all residue classes
\[
\sum_{n\le x\atop n\equiv a(q)}\mu(n)
\ll_K x\exp(-c_K\sqrt{\log x}).
\]
After freezing outer pivotal/divisor variables, the Route127 Type-II gate and physical restrictions become interval cuts in the free `v` variable; `log k` has `O(log N)` total variation, so Abel summation reduces to the cited progression estimate.

The family restoration over `p,e,h,g,D,V` costs only fixed powers of `loglog N`; the p.114 decay beats arbitrary fixed logarithmic powers precisely once `log V` is of order at least `(loglog N)^2` with a constant depending on the requested saving.

## Evidence / promotion gate

- **G374**: original complementary-modulus collar lemma, durable-complete RESULT SHA-256
  `83409b618ca4a55beb9eb448f3ca927f7db42f10364b1919fddafc0e3b5b7af7`.
- **G398**: blind hostile duplicate. It froze a full provisional derivation before reading G374, independently checked Murty–Vatwani pp.114–115 and the exact complementary-modulus algebra, then confirmed the G374 coprime statement. Final RESULT SHA-256
  `4b1f414cbfcf852d96592a04517a869c9e626b2697a99a67fc58984c3d94a721`.

## Scope guardrail

Outside `(d,q)=1`, the raw modulus `D` is generally **not** the correct theorem-facing complementary modulus. Route163 makes no such claim.

G398 derives a stronger reduced-modulus normalization for the noncoprime sector; that extra scope is recorded separately as a candidate pending independent duplication.

Route163 does not close polylogarithmic `V`, the complete H4 short collar, or Goldbach.

**Goldbach remains OPEN.**
