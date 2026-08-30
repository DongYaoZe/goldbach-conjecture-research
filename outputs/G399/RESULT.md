# G399 RESULT — hostile duplicate certification of the H4 higher pivotal prime-power deletion

## Verdict

**Certified.** Independently of G374, the Route127 pivotal representation sector

\[
\boxed{e\ge2,\qquad v\le R^{1-\delta}}
\]

is arbitrary-log negligible for every fixed `delta>0`. In particular,

\[
\boxed{e\ge2,\qquad v<\sqrt R}
\]

contributes

\[
O_A\!\left(N(\log N)^{-A}\right)
\]

for every fixed `A>0` inside the Route127 Type-II survivor.

The proof survives hostile checks of:

- the nonunique pivotal representation ledger;
- all physical slope restrictions;
- the exact complete-packet identity `mu*log=Lambda`;
- the distinction between a small complete signed packet and a Type-II subset;
- the required `full - Type-I = Type-II` subtraction;
- applicability of Murty--Vatwani's all-residue maximal Möbius Bombieri--Vinogradov theorem to the representation-restricted coefficient;
- the extra `tau(q)` family ledger.

The mechanism stops at `e=1`. Thus the literal short-collar prime-power core may be restricted to

\[
\boxed{e=1,\qquad R/p<v<\sqrt R,\qquad p>\sqrt R,}
\]

with the inherited Route127 Type-II gate and physical `q=pvh` restrictions.

This is a partial H4 deletion, not a proof of Goldbach. **Goldbach remains OPEN.**

## 1. Blind-duplicate protocol

The task explicitly prohibited reading `outputs/G374/RESULT.md` or `TRACE.md` before freezing a provisional derivation.

G399 first read independently:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G399.md`;
- Routes127 and 144;
- G295/G344 source results;
- the primary Murty--Vatwani PDF.

It then wrote and physically froze `PROVISIONAL.md` before opening any G374 result.

Frozen provisional SHA-256:

`bc28993a3e22ce75112e48e5cf3c90ccc6a86add85a23107974218b1d0d81491`.

Only afterward were G374 RESULT/TRACE read. The higher-prime-power proof agreed with the independent provisional derivation; no discrepancy was found.

## 2. Exact starting representation

Route127 leaves

\[
\mathcal T_\partial(N)=
\sum_{q\in\mathcal Q_\partial}c_R(q)\log q
\sum_{\substack{dk+qm=N\\
d/(d,q)>\sqrt{N/q}(\log(N/q))^{-B_\partial}}}
\mu(d)\mu(m)\log k,
\tag{2.1}
\]

where

\[
R<q\le Q_\partial=N^{o(1)},\qquad
P^+(q)\le R,\qquad \operatorname{rad}(q)>R.
\tag{2.2}
\]

The pivotal identity is

\[
c_R\log=\beta_R*h_R,
\qquad
\beta_R=\sum_{p\le R}(\log p)(P_p*\eta_{p,R}),
\tag{2.3}
\]

with

\[
P_p(n)=1_{n=p^e,e\ge1},
\qquad
\eta_{p,R}(v)=\mu(v)1_{R/p<v\le R}1_{(v,p)=1}.
\tag{2.4}
\]

Thus the one exact derivative aggregate has the raw signed representation

\[
\sum_{p,e,v,h}(\log p)\mu(v)
\sum_{\substack{dk+p^evhm=N\\\text{Route127 Type-II gate}}}
\mu(d)\mu(m)\log k,
\tag{2.5}
\]

with `P^+(h)<=R` and physical `q=p^evh<=Q_partial`.

The representation is not unique because `h` may overlap factors already present in `p^e v`. The proof below never assumes uniqueness.

## 3. Higher-prime-power short sector and physical slope audit

Fix `delta>0` and impose

\[
\boxed{e\ge2,\qquad v\le R^{1-\delta}.}
\tag{3.1}
\]

Since the pivotal collar has `R/p<v`,

\[
\boxed{p>R^\delta.}
\tag{3.2}
\]

Every raw representation in this sector automatically satisfies the physical derivative-slope conditions:

\[
q=p^evh>R,
\qquad P^+(q)\le R,
\qquad \operatorname{rad}(q)>R.
\tag{3.3}
\]

Indeed `v` is squarefree and `(p,v)=1`, so `pv|rad(q)` and `pv>R`. The inherited upper truncation `q<=Q_partial` is kept exactly.

## 4. Exact full-minus-Type-I strategy

For one representation `r=(p,e,v,h)`, let

\[
F_r=(\log p)\mu(v)
\sum_{dk+qm=N}\mu(d)\mu(m)\log k
\tag{4.1}
\]

be the complete packet, and let `I_r` be the same packet restricted to Route127's Type-I range

\[
\frac d{(d,q)}\le
\sqrt{N/q}(\log(N/q))^{-B_\partial}.
\tag{4.2}
\]

Then the representation contribution to the Type-II survivor is exactly

\[
\boxed{T_r=F_r-I_r.}
\tag{4.3}
\]

This distinction is essential: the proof does **not** bound a Type-II subset by the absolute value of the full signed packet.

## 5. Complete packet: `mu*log=Lambda`

For fixed `q,m`, set `x=N-qm`. Then

\[
\boxed{
\sum_{dk=x}\mu(d)\log k=(\mu*\log)(x)=\Lambda(x).
}
\tag{5.1}
\]

Therefore

\[
F_r=(\log p)\mu(v)
\sum_{m<N/q}\mu(m)\Lambda(N-qm),
\tag{5.2}
\]

and only after this exact signed reassembly do we use

\[
|F_r|\le (\log p)\frac{NL}{q}
=(\log p)\frac{NL}{p^evh}.
\tag{5.3}
\]

This is a fixed-`N` identity. No average over Goldbach targets is introduced.

## 6. Nonunique representation reciprocal mass

Pay every representation absolutely. Using (3.2),

\[
\begin{aligned}
\mathfrak M_\delta
&:=
\sum_{\substack{p,e,v,h\\e\ge2,\ v\le R^{1-\delta}}}
\frac{(\log p)|\mu(v)|}{p^evh}\\
&\le
\left(\sum_{p>R^\delta}(\log p)\sum_{e\ge2}p^{-e}\right)
\left(\sum_{v\le R^{1-\delta}}\frac{|\mu(v)|}{v}\right)
\left(\sum_{P^+(h)\le R}\frac1h\right).
\end{aligned}
\tag{6.1}
\]

Elementary tails and Mertens products give

\[
\sum_{p>R^\delta}(\log p)\sum_{e\ge2}p^{-e}
\ll_\delta R^{-\delta}\log R,
\tag{6.2}
\]

\[
\sum_{v\le R}\frac{|\mu(v)|}{v}\ll\log R,
\qquad
\sum_{P^+(h)\le R}\frac1h\ll\log R.
\tag{6.3}
\]

Hence

\[
\boxed{
\mathfrak M_\delta\ll_\delta R^{-\delta}(\log R)^3.
}
\tag{6.4}
\]

Combining (5.3) and (6.4),

\[
\boxed{
\sum_r F_r\ll_{A,\delta}N L^{-A}
}
\tag{6.5}
\]

for every fixed `A`, because

\[
R=\exp((\log\log(3N))^3)
\]

and `R^-delta` beats every fixed power of `L^-1`.

## 7. Divisor-weighted ledger for the Type-I packet

Regroup the restricted raw representations by physical slope:

\[
\omega_\delta(q)=
\sum_{p^evh=q\atop e\ge2,\ v\le R^{1-\delta},\ R/p<v\le R,(p,v)=1}
(\log p)\mu(v).
\tag{7.1}
\]

The nonunique representation is again paid by triangle inequality. Since

\[
\tau(p^evh)\le(e+1)\tau(v)\tau(h),
\]

we obtain

\[
\begin{aligned}
\sum_q\frac{|\omega_\delta(q)|\tau(q)}q
&\le
\sum_{p>R^\delta}(\log p)
\sum_{e\ge2}\frac{e+1}{p^e}
\sum_{v\le R^{1-\delta}}\frac{|\mu(v)|\tau(v)}v
\sum_{P^+(h)\le R}\frac{\tau(h)}h.
\end{aligned}
\tag{7.2}
\]

Using

\[
\sum_{e\ge2}\frac{e+1}{p^e}\ll p^{-2},
\quad
\sum_{v\le R}\frac{|\mu(v)|\tau(v)}v\ll(\log R)^2,
\]

and

\[
\sum_{P^+(h)\le R}\frac{\tau(h)}h
=\prod_{\ell\le R}(1-1/\ell)^{-2}\ll(\log R)^2,
\]

we get

\[
\boxed{
\sum_q\frac{|\omega_\delta(q)|\tau(q)}q
\ll_\delta R^{-\delta}(\log R)^5.
}
\tag{7.3}
\]

## 8. Primary Type-I theorem and legal application

Primary source:

M. Ram Murty and Akshaa Vatwani, “A remark on a conjecture of Chowla”, *J. Ramanujan Math. Soc.* 33 (2018), 111--123.

Cached primary PDF SHA-256:

`8c24673584e4bf71975467b39b33b48806a1dce410510a262d4b81d102e6257e`.

**Proposition 3, journal p.115** states that for every fixed `C>0` there exists `B=B(C)>0` such that

\[
\boxed{
\sum_{a\le X^{1/2}/(\log X)^B}
\max_{r\bmod a}\max_{Y\le X}
\left|\sum_{n\le Y\atop n\equiv r(a)}\mu(n)\right|
\ll_C X(\log X)^{-C}.
}
\tag{8.1}
\]

The statement is directly over **all residue classes** and is maximal in the endpoint.

For fixed physical `q`, Route127 writes

\[
g=(d,q),\qquad a=d/g.
\]

If the additive equation is nonempty, the final Möbius variable `m` lies in one residue class modulo the actual modulus

\[
\boxed{a=d/(d,q).}
\tag{8.2}
\]

Abel summation for `log k` costs `O(L)` and splitting by `g|q` costs `tau(q)`. Thus for `X_q=N/q`, the Type-I part satisfies

\[
|I_q|\ll_C
L\tau(q)\frac{X_q}{(\log X_q)^C}.
\tag{8.3}
\]

Since `q<=Q_partial=N^{o(1)}`, `log X_q~L`. Combining (8.3) with (7.3) and requesting spare logarithms gives

\[
\boxed{
\sum_q\omega_\delta(q)I_q
\ll_{A,\delta}N L^{-A}.
}
\tag{8.4}
\]

The theorem's averaging variable is the actual progression modulus `a`, not the Goldbach target `N`. Fixed `N` remains adversarial throughout.

## 9. Certified higher-prime-power deletion

Summing the exact identity (4.3) and combining (6.5) with (8.4) yields

\[
\boxed{
\mathcal T_\partial^{e\ge2,\ v\le R^{1-\delta}}(N)
\ll_{A,\delta}N(\log N)^{-A}
}
\tag{9.1}
\]

for every fixed `A>0`, `delta>0`.

With `delta=1/2`,

\[
\boxed{
\mathcal T_\partial^{e\ge2,\ v<\sqrt R}(N)
\ll_A N(\log N)^{-A}.
}
\tag{9.2}
\]

Thus **all higher pivotal prime powers disappear from the literal short collar**, up to arbitrary-log error.

## 10. Exact remaining `e=1` core

The argument cannot be repeated for `e=1`. Its prime reciprocal factor is

\[
\sum_{p>R^\delta}\frac{\log p}{p},
\]

which has no `R^-c` saving. In the literal short collar the collar condition forces `p>sqrt R`, but the reciprocal mass over `sqrt R<p<=R` remains logarithmic rather than power-small.

Moreover the complete packet after `mu*log=Lambda` is

\[
\sum_m\mu(m)\Lambda(N-qm),
\]

a fixed-target prime--Möbius correlation. The trivial complete-packet estimate does not close it.

Therefore the G399 reduction leaves the short-collar core

\[
\boxed{
e=1,\quad R/p<v<\sqrt R,\quad p>\sqrt R,\quad q=pvh\le Q_\partial,}
\tag{10.1}
\]

with

\[
P^+(h)\le R,\qquad
\frac d{(d,q)}>
\sqrt{N/q}(\log(N/q))^{-B_\partial}.
\tag{10.2}
\]

Route144 separately deletes the long-collar `R`-rough `d|m` diagonal. After the blind freeze, G374 was found to contain an additional independent polylog-complementary-modulus collar deletion, which can further narrow (10.1), but that separate lemma is not needed for the G399 certification.

## 11. Finite exact checker

`CHECKER.py` independently checks the formal algebra. It returned:

```text
OK: mu*log=Lambda formal identity checked for x<= 120
OK: e>=2 short-collar physical restrictions + exact full=Type-I+Type-II checked on 164 (R,N) pairs
raw representation instances traversed: 289
```

The checker uses formal prime-log coefficients, not floating approximations. It validates finite algebra only, not the infinite analytic estimates.

## 12. Hostile comparison result

After the provisional derivation was frozen, G374 was read. Its higher-prime-power lemma independently obtains exactly the same:

\[
R^{-\delta}(\log R)^3
\]

reciprocal mass,

\[
R^{-\delta}(\log R)^5
\]

divisor-weighted mass, exact `mu*log=Lambda` complete-packet reassembly, Murty--Vatwani Type-I deletion, and exact full-minus-Type-I recovery of the Type-II packet.

No discrepancy or missing theorem hypothesis was found.

Therefore G399 is an **independent hostile duplicate certification** of the higher pivotal prime-power short-collar deletion.

## Reusable statement G399-A

**Higher pivotal prime-power deletion.** Let `T_partial(N)` be the Route127 derivative Type-II survivor in the exact pivotal representation. Fix `delta>0`. The contribution of all raw representations satisfying

\[
e\ge2,\qquad v\le R^{1-\delta}
\]

obeys, for every fixed `A>0`,

\[
\boxed{
T_{\partial}^{(e\ge2,\,v\le R^{1-\delta})}(N)
\ll_{A,\delta}N(\log N)^{-A}.
}
\]

In particular the entire `e>=2` short collar `v<sqrt R` is arbitrary-log negligible, so the surviving literal short-collar pivotal exponent may be restricted to `e=1`.

**Status:** `proved_lemma` from exact arithmetic, explicit nonunique representation ledgers, and Murty--Vatwani Proposition 3.

Goldbach remains **OPEN**.
