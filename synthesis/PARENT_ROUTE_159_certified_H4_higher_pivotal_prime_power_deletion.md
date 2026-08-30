# PARENT ROUTE 159 — certified H4 higher pivotal prime-power short-collar deletion

Date: 2026-08-30
Status: **HOSTILE-CERTIFIED H4 PARTIAL DELETION. Goldbach OPEN.**

## Statement

Inside the Route127 derivative Type-II survivor, use the exact pivotal representation
\[
c_R\log=\beta_R*h_R,
\qquad
\beta_R=\sum_{p\le R}(\log p)(P_p*\eta_{p,R}),
\]
where a raw representation has
\[
q=p^evh,
\qquad e\ge1,
\qquad R/p<v\le R,
\qquad(v,p)=1,
\qquad P^+(h)\le R.
\]

Fix any `delta>0`. The complete contribution of all raw representations satisfying
\[
\boxed{e\ge2,\qquad v\le R^{1-\delta}}
\]
is arbitrary-log negligible:
\[
\boxed{
\mathcal T_{\partial}^{(e\ge2,\ v\le R^{1-\delta})}(N)
\ll_{A,\delta}N(\log N)^{-A}
}
\]
for every fixed `A>0`, pointwise in the adversarial even target `N`.

In particular, taking `delta=1/2`, the entire literal short-collar higher-prime-power sector
\[
\boxed{e\ge2,\qquad v<\sqrt R}
\]
is deleted with arbitrary logarithmic saving.

Therefore the remaining literal Route127 short collar may be restricted to
\[
\boxed{e=1,\qquad R/p<v<\sqrt R,\qquad p>\sqrt R,}
\]
together with the inherited physical `q=pvh` and Type-II restrictions.

## Proof architecture

For one raw representation `r=(p,e,v,h)`, split the Route127 Type-II packet exactly as
\[
T_r=F_r-I_r,
\]
where `F_r` is the complete `(d,k,m)` packet and `I_r` is its Type-I portion. This exact `full - Type-I` identity is essential; a signed Type-II subset is not bounded by the absolute value of the full packet.

### Complete packet
Using
\[
\sum_{dk=x}\mu(d)\log k=(\mu*\log)(x)=\Lambda(x),
\]
the complete packet becomes
\[
F_r=(\log p)\mu(v)
\sum_{m<N/q}\mu(m)\Lambda(N-qm).
\]
Only after this exact signed reassembly is the trivial bound used.

For `e>=2` and `v<=R^{1-delta}`, the collar condition `R/p<v` forces `p>R^delta`. Paying all nonunique pivotal representations absolutely gives reciprocal mass
\[
\sum_r\frac{(\log p)|\mu(v)|}{p^evh}
\ll_\delta R^{-\delta}(\log R)^3.
\]
Since
\[
R=\exp((\log\log(3N))^3),
\]
this beats every fixed logarithmic power.

### Type-I packet
After regrouping by the physical slope `q`, the representation coefficient satisfies the divisor-weighted estimate
\[
\sum_q\frac{|\omega_\delta(q)|\tau(q)}q
\ll_\delta R^{-\delta}(\log R)^5.
\]

Murty–Vatwani, *A remark on a conjecture of Chowla*, J. Ramanujan Math. Soc. 33 (2018), Proposition 3, gives an all-residue maximal Möbius Bombieri–Vinogradov theorem up to
\[
a\le X^{1/2}(\log X)^{-B}.
\]
In the Route127 Type-I packet the actual progression modulus is
\[
a=d/(d,q),
\]
exactly the Type-I variable. Abel summation for `log k` and the `g|(d,q)` ledger cost only logarithmic/divisor factors already absorbed above. Hence the Type-I aggregate is also arbitrary-log negligible.

Combining complete and Type-I bounds through `T_r=F_r-I_r` proves the deletion.

## Why the argument stops at `e=1`

For `e=1`, the prime reciprocal mass is only logarithmic:
\[
\sum_{p>R^\delta}\frac{\log p}{p},
\]
so the crucial `R^{-delta}` saving disappears. The complete packet remains the fixed-target prime–Möbius correlation
\[
\sum_m\mu(m)\Lambda(N-qm),
\]
which is not controlled by the same trivial argument.

Thus the certified H4 short-collar residual is genuinely an **e=1 pivotal-prime core**.

## Evidence / promotion gate

- **G374**: original independent H4 derivation, now durable-complete; RESULT SHA-256
  `83409b618ca4a55beb9eb448f3ca927f7db42f10364b1919fddafc0e3b5b7af7`.
  Its archival read-only/hash-sidecar gate was incomplete, so parent promotion does not rely on archival metadata alone.
- **G399**: blind hostile duplicate; froze its provisional derivation before reading G374, independently checked Route127 arithmetic and the primary Murty–Vatwani proposition, and reproduced the same `R^{-delta}(log R)^3` / `R^{-delta}(log R)^5` ledgers and exact `full-Type-I` recovery.
  Frozen RESULT SHA-256:
  `da27511eeed40aded9834fe76b139ad9e62d335d75c3a6c52219e7f25c300d9b`.

The G399 line is a complete independent source-level certification of the mathematical lemma; G374 supplies the original candidate and matching independent derivation.

## Scope guardrail

Route159 deletes only the higher pivotal prime-power portion of the Route127 H4 Type-II short collar.

It does not delete:
- the `e=1` short-collar core;
- every complementary-modulus collar (G398 is auditing the separate G374 candidate there);
- the entire H4 exterior;
- Goldbach.

**Goldbach remains OPEN.**
