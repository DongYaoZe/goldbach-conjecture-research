# G399 TRACE — blind hostile duplicate of the H4 higher pivotal prime-power deletion

Date: 2026-08-30
Durable child: `goldbach-g399-260830`
Logical session: `s_92cce60b2c5903ce0655b139`
Status: independent hostile duplicate; Goldbach remains OPEN.

## 0. Protocol and blind isolation

Read before substantive work:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G399.md`;
- `synthesis/PARENT_ROUTE_127_derivative_actual_modulus_TypeI_deletion_candidate.md`;
- `synthesis/PARENT_ROUTE_144_derivative_pivotal_collar_partial_deletion.md`;
- source children `outputs/G295/{RESULT,TRACE}.md` and `outputs/G344/{RESULT,TRACE}.md`;
- primary Murty--Vatwani PDF `literature/murty_vatwani_chowla.pdf` directly.

The task forbids reading G374 before freezing a provisional derivation. I obeyed this literally. `outputs/G399/PROVISIONAL.md` was written, SHA-256 hashed, and set read-only before any G374 file was opened.

Frozen provisional SHA-256:

`bc28993a3e22ce75112e48e5cf3c90ccc6a86add85a23107974218b1d0d81491`.

Only after that freeze did I read `outputs/G374/RESULT.md` and `TRACE.md` for hostile comparison. Its higher-prime-power proof matches the independent provisional derivation in theorem shape, reciprocal ledgers, full-minus-Type-I decomposition, and remaining `e=1` core. No contradiction was found.

No Lean/lake and no push.

## 1. Certified starting point

Route127 leaves

\[
\mathcal T_\partial(N)=
\sum_{q\in\mathcal Q_\partial}c_R(q)\log q
\sum_{\substack{dk+qm=N\\
d/(d,q)>\sqrt{N/q}(\log(N/q))^{-B_\partial}}}
\mu(d)\mu(m)\log k,
\]

where

\[
R<q\le Q_\partial=N^{o(1)},\qquad
P^+(q)\le R,\qquad \operatorname{rad}(q)>R.
\]

The pivotal representation is exact:

\[
c_R\log=\beta_R*h_R,
\qquad
\beta_R=\sum_{p\le R}(\log p)(P_p*\eta_{p,R}),
\]

with

\[
P_p(n)=1_{n=p^e,e\ge1},
\qquad
\eta_{p,R}(v)=\mu(v)1_{R/p<v\le R}1_{(v,p)=1}.
\]

Thus the Route127 survivor may be expanded exactly as a signed representation family

\[
\sum_{p,e,v,h}(\log p)\mu(v)
\sum_{\substack{dk+p^evhm=N\\\text{Route127 Type-II gate}}}
\mu(d)\mu(m)\log k,
\]

with `P^+(h)<=R` and physical `q=p^evh<=Q_partial`.

This parametrization is nonunique because `h` may overlap primes already present in `p^e v`; any representation-level deletion must pay that nonuniqueness explicitly.

## 2. Blind target sector and automatic physical restrictions

Fix a constant `delta>0` and restrict raw representations by

\[
\boxed{e\ge2,\qquad v\le R^{1-\delta}.}
\tag{2.1}
\]

The collar condition `R/p<v` forces

\[
\boxed{p>R^\delta.}
\tag{2.2}
\]

For every such representation:

- `q=p^evh>R` because already `pv>R`;
- `P^+(q)<=R` because `p<=R`, `v<=R`, and `h` is R-smooth;
- `rad(q)>R` because `v` is squarefree, `(p,v)=1`, and `pv|rad(q)`;
- the inherited physical truncation `q<=Q_partial` is retained exactly.

Thus the representation restriction does not manufacture slopes outside Route127's physical support.

## 3. Exact full-minus-Type-I identity

For a raw representation `r=(p,e,v,h)` with physical slope `q=p^evh`, define its complete packet

\[
F_r=(\log p)\mu(v)
\sum_{dk+qm=N}\mu(d)\mu(m)\log k,
\]

and its Type-I part

\[
I_r=(\log p)\mu(v)
\sum_{\substack{dk+qm=N\\
d/(d,q)\le \sqrt{N/q}(\log(N/q))^{-B_\partial}}}
\mu(d)\mu(m)\log k.
\]

Then, term by term in the raw representation expansion,

\[
\boxed{T_r=F_r-I_r}
\tag{3.1}
\]

is exactly the Route127 Type-II contribution. The proof below estimates the signed complete packet and the Type-I packet separately. It never claims that the absolute value of a Type-II subset is bounded by the absolute value of the full signed packet.

## 4. Complete packet: exact `mu*log=Lambda` reassembly

For fixed `q,m`, put `x=N-qm`. Then

\[
\boxed{
\sum_{dk=x}\mu(d)\log k=(\mu*\log)(x)=\Lambda(x).
}
\tag{4.1}
\]

This follows from `log=1*Lambda` and `mu*1=epsilon`; it also holds at `x=1`, where both sides vanish.

Hence

\[
F_r=(\log p)\mu(v)
\sum_{m<N/q}\mu(m)\Lambda(N-qm),
\]

and only now may one use the trivial complete-packet bound

\[
|F_r|\le (\log p)\frac{NL}{q}
=(\log p)\frac{NL}{p^evh}.
\tag{4.2}
\]

## 5. Exact nonunique representation reciprocal mass

Pay every raw representation separately. Dropping only restrictions that decrease an upper bound gives

\[
\sum_{r\text{ satisfying }(2.1)}|F_r|
\le NL\,\mathfrak M_\delta,
\]

where

\[
\mathfrak M_\delta
\le
\left(\sum_{p>R^\delta}(\log p)\sum_{e\ge2}p^{-e}\right)
\left(\sum_{v\le R^{1-\delta}}\frac{|\mu(v)|}{v}\right)
\left(\sum_{P^+(h)\le R}\frac1h\right).
\tag{5.1}
\]

The elementary estimates

\[
\sum_{e\ge2}p^{-e}\ll p^{-2},
\qquad
\sum_{n>X}\frac{\log n}{n^2}\ll\frac{\log X+1}{X},
\]

and Mertens/harmonic bounds imply

\[
\boxed{
\mathfrak M_\delta\ll_\delta R^{-\delta}(\log R)^3.
}
\tag{5.2}
\]

Since `R=exp((loglog(3N))^3)`, this beats every fixed power of `L=log N`. Therefore

\[
\boxed{
\sum_r F_r\ll_{A,\delta}NL^{-A}.
}
\tag{5.3}
\]

This already pays the full nonunique `p,e,v,h` representation family; no hidden uniqueness assumption is used.

## 6. Type-I packet and the divisor-weighted representation ledger

Regroup the same representation restriction by physical slope:

\[
\omega_\delta(q):=
\sum_{p^evh=q\atop e\ge2,\ v\le R^{1-\delta},\ R/p<v\le R,(p,v)=1}
(\log p)\mu(v),
\tag{6.1}
\]

with all inherited physical `q` restrictions retained.

The Route127 proof for an arbitrary outer coefficient needs the ledger

\[
\sum_q\frac{|\omega_\delta(q)|\tau(q)}q.
\]

Using `tau(abc)<=tau(a)tau(b)tau(c)` and paying raw representations,

\[
\begin{aligned}
\sum_q\frac{|\omega_\delta(q)|\tau(q)}q
&\le
\sum_{p>R^\delta}(\log p)
\sum_{e\ge2}\frac{e+1}{p^e}
\sum_{v\le R^{1-\delta}}\frac{|\mu(v)|\tau(v)}v
\sum_{P^+(h)\le R}\frac{\tau(h)}h.
\end{aligned}
\]

Now

\[
\sum_{e\ge2}\frac{e+1}{p^e}\ll p^{-2},
\quad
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
\sum_q\frac{|\omega_\delta(q)|\tau(q)}q
\ll_\delta R^{-\delta}(\log R)^5.
}
\tag{6.2}
\]

## 7. Primary Möbius-BV theorem and Type-I application

Primary source read directly:

M. Ram Murty and Akshaa Vatwani, *A remark on a conjecture of Chowla*, J. Ramanujan Math. Soc. 33 (2018), 111--123. Cached PDF SHA-256:

`8c24673584e4bf71975467b39b33b48806a1dce410510a262d4b81d102e6257e`.

**Proposition 3, journal p.115**: for every fixed `C>0` there exists `B=B(C)>0` such that

\[
\sum_{a\le X^{1/2}/(\log X)^B}
\max_{r\bmod a}\max_{Y\le X}
\left|\sum_{n\le Y\atop n\equiv r(a)}\mu(n)\right|
\ll_C X(\log X)^{-C}.
\tag{7.1}
\]

Important interface facts checked from the primary PDF:

- averaging variable: progression modulus `a`;
- all residue classes, not only reduced residues;
- maximal in the endpoint;
- coefficient exactly ordinary `mu`.

For fixed physical `q`, Route127 writes `g=(d,q)`, `a=d/g`. The final Möbius variable `m` lies in one residue class modulo the actual modulus

\[
\boxed{a=d/(d,q).}
\]

Abel summation for `log k` costs one `L`; splitting `g|q` costs at most `tau(q)`. Thus for `X_q=N/q`, through the Type-I range,

\[
|I_q|\ll_C
L\tau(q)\frac{X_q}{(\log X_q)^C}.
\tag{7.2}
\]

Because `q<=Q_partial=N^{o(1)}`, `log X_q~L`. Combining (7.2) with (6.2),

\[
\boxed{
\sum_q\omega_\delta(q)I_q
\ll_{A,\delta}NL^{-A}.
}
\tag{7.3}
\]

This is exactly the previously certified Route127 Type-I mechanism rerun with the new representation-restricted outer coefficient. Its theorem-facing hypotheses remain legal.

## 8. Higher-prime-power deletion

Summing the exact identity `Type-II = full - Type-I` and combining (5.3), (7.3) yields, for every fixed `A>0` and `delta>0`,

\[
\boxed{
\mathcal T_\partial^{e\ge2,\ v\le R^{1-\delta}}(N)
\ll_{A,\delta}N(\log N)^{-A}.
}
\tag{8.1}
\]

Taking `delta=1/2` gives

\[
\boxed{
\text{all Route127 Type-II representations with }e\ge2,\ v<\sqrt R
\text{ are arbitrary-log negligible.}
}
\tag{8.2}
\]

This is the G399 independently certified statement.

## 9. What remains at `e=1`

For `e=1`, the reciprocal prime factor is only `1/p`. The analogous mass contains

\[
\sum_{p>R^\delta}\frac{\log p}{p},
\]

which has no fixed power saving in `R`; in the literal short collar, `p>sqrt R` but the interval `sqrt R<p<=R` still has logarithmic reciprocal mass.

After the exact complete-packet reassembly, one meets

\[
\sum_m\mu(m)\Lambda(N-qm),
\]

a fixed-target prime--Möbius correlation. The trivial bound and the raw representation mass do not make the total arbitrary-log small. Thus the full-minus-Type-I mechanism stops at

\[
\boxed{
e=1,\quad R/p<v<\sqrt R,\quad p>\sqrt R,\quad q=pvh\le Q_\partial,}
\tag{9.1}
\]

with the inherited Type-II gate

\[
\frac d{(d,q)}>
\sqrt{N/q}(\log(N/q))^{-B_\partial}.
\tag{9.2}
\]

Route144 separately deletes the `R`-rough `d|m`, `v>=sqrt R` long-collar diagonal for all `e`; it does not by itself delete (9.1).

After the provisional freeze, comparison with G374 showed an additional independent collar deletion in `v>=V_*` for polylogarithmic complementary modulus. That extra G374 result can further sharpen the surviving `e=1` core, but it is not part of G399's independent higher-prime-power proof.

## 10. Independent finite checker

`CHECKER.py` performs exact formal-log checks without floating logarithms.

It verifies:

1. `mu*log=Lambda` coefficientwise for every `x<=120`;
2. automatic physical restrictions `q>R`, `P^+(q)<=R`, `rad(q)>R` for enumerated `e>=2`, `v<sqrt R` representations;
3. exact `full = Type-I + Type-II` under the diagnostic `B=0` split `a^2q<=N`;
4. full packet equals the `Lambda`-reassembled packet in the formal basis `(log p)(log ell)`.

Run output:

```text
OK: mu*log=Lambda formal identity checked for x<= 120
OK: e>=2 short-collar physical restrictions + exact full=Type-I+Type-II checked on 164 (R,N) pairs
raw representation instances traversed: 289
```

This checker validates finite algebra only; the infinite reciprocal/BV estimates are analytic.

## 11. Hostile comparison with G374

G374 was read only after the provisional hash/read-only freeze. Its higher-prime-power lemma independently states the same:

- `p>R^delta` from the collar;
- reciprocal mass `R^-delta (log R)^3`;
- divisor-weighted mass `R^-delta (log R)^5`;
- exact complete `mu*log=Lambda` reassembly;
- Type-I deletion by Murty--Vatwani Proposition 3;
- exact subtraction to recover the Type-II sector;
- `delta=1/2` removes all `e>=2` short-collar representations;
- the short-collar prime-power core is `e=1`.

No hostile discrepancy was found. G399 therefore serves as an independent duplicate certification of this part of G374.

## 12. Classification

- exact full-minus-Type-I representation decomposition: `proved_lemma`;
- automatic physical-q restrictions for the sector: `proved_lemma`;
- reciprocal mass (5.2): `proved_lemma`;
- divisor-weighted ledger (6.2): `proved_lemma`;
- Type-I estimate: `literature` (Murty--Vatwani Prop. 3) + proved Route127 reduction;
- all `e>=2`, `v<=R^(1-delta)` Type-II representations negligible: `proved_lemma`;
- all `e>=2` short-collar representations negligible: `proved_lemma`;
- `e=1` short-collar core: `open`;
- Goldbach: `open`.

Goldbach remains **OPEN**.

## 13. Final freeze and scope record

After full RESULT readback and checker rerun:

- Blind provisional remained frozen/read-only at SHA-256 `bc28993a3e22ce75112e48e5cf3c90ccc6a86add85a23107974218b1d0d81491` before and after G374 comparison.
- `RESULT.md` was frozen read-only and was not modified afterward.
- Frozen RESULT SHA-256: `da27511eeed40aded9834fe76b139ad9e62d335d75c3a6c52219e7f25c300d9b`.
- `RESULT.sha256` stores the same digest.
- Pre-write scoped status for `outputs/G399` was empty and the directory was absent.
- Pre-freeze `git diff --check -- outputs/G399` passed.
- Final intended child-owned file set: `CHECKER.py`, `CHECKER.txt`, `PROVISIONAL.md`, `PROVISIONAL.sha256`, `RESULT.md`, `RESULT.sha256`, `TRACE.md`.
- All Goldbach-workspace mutations by this child targeted `outputs/G399`; required LWS bind/completion bookkeeping is in the separate LWS repository/state.
- No Lean/lake and no push were used.

The frozen RESULT is ready for durable completion reference `sha256:da27511eeed40aded9834fe76b139ad9e62d335d75c3a6c52219e7f25c300d9b`.

### Final audit note

The first combined PowerShell final-check command failed before producing hashes because `Get-FileHash` raised a transient `System.OutOfMemoryException`. It made no file changes. I immediately re-ran the hash/scope verification with an independent Python SHA-256 implementation: both frozen hashes matched their sidecars exactly and the seven-file G399 set was exact. A separate `attrib` check confirmed both `RESULT.md` and `PROVISIONAL.md` carry the read-only flag, and separate `git diff --check` / scoped `git status` checks passed. This tool exception does not affect the frozen artifacts or mathematical result.
