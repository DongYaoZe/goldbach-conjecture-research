# G399 PROVISIONAL — blind derivation before reading G374

Date: 2026-08-30
Durable child: `goldbach-g399-260830`
Logical session: `s_92cce60b2c5903ce0655b139`

**Isolation:** this provisional derivation was completed before reading `outputs/G374/RESULT.md` or `TRACE.md`.

## Provisional verdict

For every fixed `delta>0`, the Route127 pivotal representation sector

\[
e\ge2,\qquad v\le R^{1-\delta}
\]

is arbitrary-log negligible inside the Route127 Type-II survivor. In particular, the entire higher-prime-power short collar

\[
e\ge2,\qquad v<\sqrt R
\]

is `O_A(N(log N)^(-A))` for every fixed `A>0`.

The proof is an exact **full packet minus Type-I packet** argument. It does not estimate the Type-II subset by the absolute value of the full packet.

The short-collar `e=1` sector is not deleted by this mechanism. Its reciprocal mass has no fixed power of `R` saving, and after `mu*log=Lambda` reassembly the complete packet is a fixed-target prime--Mobius correlation rather than an absolute small term.

Goldbach remains OPEN.

## 1. Exact representation sector

Route127/295 gives the one derivative aggregate in pivotal coordinates

\[
\sum_{p\le R}(\log p)\sum_{e\ge1}
\sum_{R/p<v\le R\atop(v,p)=1}\mu(v)
\sum_{P^+(h)\le R\atop q=p^evh\le Q_\partial}
\sum_{dk+qm=N}^{\rm Route127\ survivor}
\mu(d)\mu(m)\log k.
\]

Fix `delta>0` and restrict the representation variables by

\[
e\ge2,\qquad v\le R^{1-\delta}.
\tag{P1}
\]

The collar inequality `R/p<v` implies

\[
p>R/v\ge R^\delta.
\tag{P2}
\]

Every representation in (P1) automatically has the physical derivative-slope restrictions:

- `q>R`, since `q>=p^e v>=pv>R`;
- `P^+(q)<=R`;
- `rad(q)>R`, because `v` is squarefree, `(p,v)=1`, and `rad(q)>=pv>R`;
- the inherited physical truncation `q<=Q_partial` is kept throughout.

The pivotal representation is nonunique because `h` may share primes with `p^e v`; no uniqueness is assumed below.

## 2. Exact full-minus-Type-I decomposition

For one representation `r=(p,e,v,h)` with physical slope `q=p^evh`, write

\[
F_r=(\log p)\mu(v)
\sum_{dk+qm=N}\mu(d)\mu(m)\log k,
\]

and let `I_r` be the same sum restricted to Route127's Type-I condition

\[
\frac d{(d,q)}\le
\frac{(N/q)^{1/2}}{(\log(N/q))^{B_\partial}}.
\]

Then the representation contribution to the Route127 survivor is exactly

\[
T_r=F_r-I_r.
\tag{P3}
\]

Therefore it is enough to show that the sum of all `F_r` in (P1) and the sum of all `I_r` in (P1) are each arbitrary-log negligible.

## 3. Complete packet: exact `mu*log=Lambda` reassembly

For fixed `q,m`, put `x=N-qm`. Then

\[
\sum_{dk=x}\mu(d)\log k=(\mu*\log)(x)=\Lambda(x),
\tag{P4}
\]

including `x=1`, where both sides vanish. Hence

\[
F_r=(\log p)\mu(v)
\sum_{m<N/q}\mu(m)\Lambda(N-qm).
\tag{P5}
\]

No target average occurs. For the complete packet only, after this exact reassembly one may take absolute values:

\[
|F_r|\le (\log p)\frac{NL}{q}
=(\log p)\frac{NL}{p^evh}.
\tag{P6}
\]

Summing over the nonunique representation family and dropping restrictions only enlarges the upper bound:

\[
\sum_{r\in(P1)}|F_r|
\le NL\,\mathfrak M_\delta,
\]

where

\[
\mathfrak M_\delta
\le
\left(\sum_{p>R^\delta}\log p\sum_{e\ge2}p^{-e}\right)
\left(\sum_{v\le R^{1-\delta}}\frac{|\mu(v)|}{v}\right)
\left(\sum_{P^+(h)\le R}\frac1h\right).
\tag{P7}
\]

Elementary bounds give

\[
\sum_{e\ge2}p^{-e}\ll p^{-2},
\qquad
\sum_{n>X}\frac{\log n}{n^2}\ll\frac{\log X+1}{X},
\]

so

\[
\sum_{p>R^\delta}\frac{\log p}{p^2}
\ll_\delta R^{-\delta}\log R.
\tag{P8}
\]

Also

\[
\sum_{v\le R}\frac{|\mu(v)|}{v}\ll\log R,
\qquad
\sum_{P^+(h)\le R}\frac1h
=\prod_{\ell\le R}(1-1/\ell)^{-1}\ll\log R.
\tag{P9}
\]

Thus

\[
\boxed{\mathfrak M_\delta\ll_\delta R^{-\delta}(\log R)^3.}
\tag{P10}
\]

Since

\[
R=\exp((\log\log(3N))^3),
\]

for every fixed `A` and fixed `delta>0`,

\[
L\,R^{-\delta}(\log R)^3\ll_{A,\delta}L^{-A}.
\]

Therefore

\[
\boxed{
\sum_{r\in(P1)}F_r\ll_{A,\delta}NL^{-A}.
}
\tag{P11}
\]

The estimate pays every representation separately, so nonuniqueness is fully accounted for.

## 4. Restricted Type-I packet: theorem-facing coefficient ledger

Regroup the representation restriction (P1) by physical slope `q`:

\[
a_\delta(q):=
\sum_{p^evh=q\atop e\ge2,\ v\le R^{1-\delta},\ R/p<v\le R,(p,v)=1}
(\log p)\mu(v).
\tag{P12}
\]

Then the restricted Type-I packet is

\[
\sum_{q\le Q_\partial}a_\delta(q) I_q,
\tag{P13}
\]

where `I_q` is the same actual-modulus Type-I inner sum as in Route127.

The proof of Route127's Type-I theorem only requires an outer coefficient ledger of the form

\[
\sum_q\frac{|a_\delta(q)|\tau(q)}q.
\]

By the triangle inequality over representations and `tau(abc)<=tau(a)tau(b)tau(c)`,

\[
\begin{aligned}
\sum_q\frac{|a_\delta(q)|\tau(q)}q
&\le
\sum_{p>R^\delta}(\log p)
\sum_{e\ge2}\frac{e+1}{p^e}
\sum_{v\le R^{1-\delta}}\frac{|\mu(v)|\tau(v)}v
\sum_{P^+(h)\le R}\frac{\tau(h)}h.
\end{aligned}
\tag{P14}
\]

Now

\[
\sum_{e\ge2}\frac{e+1}{p^e}\ll p^{-2},
\]

\[
\sum_{v\le R}\frac{|\mu(v)|\tau(v)}v\ll(\log R)^2,
\]

and

\[
\sum_{P^+(h)\le R}\frac{\tau(h)}h
=\prod_{\ell\le R}(1-1/\ell)^{-2}\ll(\log R)^2.
\]

Hence

\[
\boxed{
\sum_q\frac{|a_\delta(q)|\tau(q)}q
\ll_\delta R^{-\delta}(\log R)^5.
}
\tag{P15}
\]

This is stronger than the polylogarithmic ledger needed by Route127.

## 5. Applicability of the all-residue maximal Mobius BV theorem

Murty--Vatwani, *A remark on a conjecture of Chowla*, J. Ramanujan Math. Soc. 33 (2018), Proposition 3, printed p.115, states that for every fixed `C>0` there exists `B=B(C)` such that

\[
\sum_{a\le X^{1/2}/(\log X)^B}
\max_{r\pmod a}\max_{Y\le X}
\left|\sum_{n\le Y\atop n\equiv r\pmod a}\mu(n)\right|
\ll_C X(\log X)^{-C}.
\tag{P16}
\]

The primary PDF was read directly before this provisional note. The theorem is over all residue classes and is maximal in the endpoint.

For fixed physical `q`, Route127 writes `g=(d,q)`, `a=d/g`. If nonempty, the final Mobius variable `m` lies in one residue class modulo the **actual modulus**

\[
a=\frac d{(d,q)}.
\]

Abel summation for `log k` costs one factor `L`; splitting by `g|q` costs at most `tau(q)`. Therefore, exactly as in the certified Route127 proof, for `X_q=N/q`,

\[
|I_q|\ll_C
L\tau(q)\frac{X_q}{(\log X_q)^C}
\tag{P17}
\]

through the Type-I range. Since `q<=Q_partial=N^{o(1)}`, `log X_q~L`. Using (P15),

\[
\begin{aligned}
\left|\sum_q a_\delta(q)I_q\right|
&\ll_C
\frac{NL}{L^C}
\sum_q\frac{|a_\delta(q)|\tau(q)}q\\
&\ll_{C,\delta}
N L^{1-C}R^{-\delta}(\log R)^5.
\end{aligned}
\]

Choosing `C` with fixed spare powers yields

\[
\boxed{
\sum_q a_\delta(q)I_q\ll_{A,\delta}NL^{-A}.
}
\tag{P18}
\]

No ordinary localization in physical `q` is used as a theorem claim; `q` is only the exact outer variable already present in the aggregate, and the BV averaging variable is the actual modulus `a=d/(d,q)`.

## 6. Provisional higher-prime-power deletion

Combining exact identity (P3) with (P11) and (P18),

\[
\boxed{
\sum_{r:\ e\ge2,\ v\le R^{1-\delta}} T_r
\ll_{A,\delta}N(\log N)^{-A}
}
\tag{P19}
\]

for every fixed `A>0`, `delta>0`.

Taking `delta=1/2` gives the whole higher-prime-power short collar

\[
\boxed{
e\ge2,\quad v<\sqrt R
\quad\Longrightarrow\quad
O_A(NL^{-A}).
}
\tag{P20}
\]

This conclusion is representation-level and already pays the exact nonunique representation family.

## 7. Why `e=1` does not follow

For `e=1`, the prime reciprocal factor becomes

\[
\sum_{p>R^\delta}\frac{\log p}{p},
\]

which has no `R^{-c}` saving; on the literal short collar `v<sqrt R`, `p>sqrt R` but the interval `sqrt R<p<=R` still has logarithmic reciprocal mass.

After (P4), the complete packet is

\[
\sum_m\mu(m)\Lambda(N-qm),
\]

a fixed-target prime--Mobius correlation. The trivial absolute estimate is only `O(NL/q)`, and the representation mass no longer makes the total arbitrary-log small. Subtracting the already-negligible Type-I packet therefore does not control the `e=1` Type-II remainder.

Thus the first short-collar core left by this mechanism is exactly

\[
\boxed{
e=1,\qquad R/p<v<\sqrt R,\qquad p>\sqrt R,\qquad q=pvh\le Q_\partial,}
\]
with the inherited Route127 Type-II condition

\[
\frac d{(d,q)}>
\sqrt{N/q}(\log(N/q))^{-B_\partial}.
\]

Route144 separately deletes the `R`-rough `d|m`, `v>=sqrt R` long-collar diagonal for all `e`; it does not delete this `e=1` short-collar core, nor all long-collar complements.

## Provisional status

- higher prime powers with `v<=R^(1-delta)`: `proved_lemma` from exact arithmetic + primary Murty--Vatwani BV;
- literal higher-prime-power short collar `e>=2, v<sqrt R`: arbitrary-log negligible;
- `e=1` short collar: OPEN;
- long-collar non-Route144 complement: OPEN;
- Goldbach: OPEN.
