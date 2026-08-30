# G409 RESULT — exact H4 residual integrator after Routes159/163 and conditional Route164

Date: 2026-08-30
Durable child: `goldbach-g409-260830`
Logical session: `s_f2b044b100046d8559424351`

## Verdict

**POSITIVE integrator / NO H4 closure.** The current Route127 derivative Type-II survivor can be put into a genuinely disjoint residual map. The main new integration conclusions are:

1. **The literal short collar is rigorously reduced to `e=1`.** After Route159,
   \[
   v<\sqrt R
   \quad\Longrightarrow\quad
   e=1,
   \qquad
   R/p<v<\sqrt R,
   \qquad
   p>\sqrt R,
   \]
   up to arbitrary-logarithmic error.
2. **Route163 removes the certified coprime small-complementary-modulus part far below `sqrt R`.** For each fixed saving exponent `J` and modulus exponent `K`, if
   \[
   V\ge V_{J,K}:=\exp(C_{J,K}(\log\log N)^2)
   \]
   and `(d,q)=1`, then the block is deleted whenever the raw complementary modulus
   \[
   D=d/(d,m)
   \]
   satisfies `D<=(log V)^K`.
3. **Route144's old long rough-diagonal sector is now set-theoretically subsumed by Route163.** If `P^-(d)>R`, `d|m`, and `V>=sqrt R`, then `(d,q)=1` and `D=1`, so Route163 deletes exactly that sector as a special case. Route144 remains an independent mechanism/provenance check, but it contributes no extra residual atom after Route163 is installed.
4. **Outside the coprime sector the theorem-facing collar modulus is not `D`.** G398's exact normalization gives a reduced complementary modulus `E` and the exact identity
   \[
   \boxed{\frac d{(d,q)}=GE.}
   \]
   G409 independently finite-checked this algebra on `32,291` exact tuples with zero failures. No new analytic/family-count flaw was found in G398's reduced-`E` argument.
5. **Nevertheless Route164 remains CANDIDATE in the certified map.** G409 was not a blind duplicate—it read G398 as an assigned source—and G408 was still open with no `RESULT.md` at the end of this audit. Therefore the broader noncoprime small-`E` deletion is recorded only as a conditional overlay, not promoted.

The smallest clean **literal short-collar** residual is therefore:

### Certified only (Routes159 + 163)
For every fixed `J,K`, a surviving short block has
\[
\boxed{
 e=1,\quad p>\sqrt R,\quad R/p<v<\sqrt R,
}
\]
and either

- `(d,q)>1` (the whole noncoprime layer is still certified-live), or
- `(d,q)=1` and
  \[
  \boxed{V<V_{J,K}\quad\text{or}\quad D>(\log V)^K.}
  \]

### Conditional on Route164/G398
The same short residual collapses to the uniform all-gcd statement
\[
\boxed{
 e=1,\quad p>\sqrt R,\quad R/p<v<\sqrt R,
 \quad
 V<V_{J,K}\ \text{or}\ E>(\log V)^K.
}
\]

This is the most useful current H4 target. It consists of an **ultra-short collar** and a **large reduced-complementary-modulus collar**. Neither is presently deleted.

Goldbach remains **OPEN**.

---

## 1. Certified Route127 starting packet

Write
\[
L:=\log N,
\qquad
R:=\exp((\log\log(3N))^3).
\]

Route127 gives
\[
\mathcal B_1(N)
=
\mathcal T_\partial(N)+O_J(NL^{-J}),
\]
where
\[
\mathcal T_\partial(N)=
\sum_{q\in\mathcal Q_\partial}c_R(q)\log q
\sum_{\substack{dk+qm=N\\
 d/(d,q)>Y_q}}
\mu(d)\mu(m)\log k,
\tag{1.1}
\]
with
\[
Y_q:=\sqrt{N/q}(\log(N/q))^{-B_\partial},
\]
\[
R<q\le Q_\partial,
\qquad
Q_\partial=\exp(O((\log\log N)^4))=N^{o(1)},
\]
\[
P^+(q)\le R,
\qquad
\operatorname{rad}(q)>R.
\]
The derivative has no `q=1` atom.

The exact pivotal representation is
\[
\boxed{
q=p^evh,
\qquad e\ge1,
\qquad R/p<v\le R,
\qquad (v,p)=1,
\qquad \mu(v)\ne0,
\qquad P^+(h)\le R,
}
\tag{1.2}
\]
with raw coefficient `(log p)mu(v)`. Thus the representation-level Type-II packet is
\[
\sum_{p,e,v,h}(\log p)\mu(v)
\sum_{\substack{dk+p^evhm=N\\d/(d,p^evh)>Y_{p^evh}}}
\mu(d)\mu(m)\log k.
\tag{1.3}
\]

The pivotal representation is nonunique. Every deletion below is either an inherited theorem on an explicitly defined representation sector or pays an explicit absolute representation ledger. No uniqueness is assumed.

---

## 2. Exact general gcd normalization

Set
\[
A:=p^eh.
\]
For one nonzero tuple, define
\[
g=(d,m),
\qquad d=gD,
\qquad m=gn.
\tag{2.1}
\]
Since `mu(d)mu(m)!=0`, `g,D,n` are squarefree and pairwise coprime. The equation becomes
\[
Dk+Anv=N_0,
\qquad N_0=N/g,
\tag{2.2}
\]
so `g|N`.

Now remove every forced gcd in the complementary modulus. Put
\[
c=(D,A),
\qquad D=cD_0,
\qquad A=cA_0.
\tag{2.3}
\]
Solvability forces `c|N_0`; let `N_1=N_0/c`. Then
\[
D_0k+A_0nv=N_1,
\qquad (D_0,A_0n)=1.
\tag{2.4}
\]
Next set
\[
r=(D_0,N_1),
\qquad D_0=rE,
\qquad N_1=rN_2.
\tag{2.5}
\]
Equation (2.4) forces `r|v`; write
\[
v=rw.
\]
Then
\[
Ek+A_0nw=N_2,
\qquad (E,A_0nN_2)=1.
\tag{2.6}
\]
Thus the exact theorem-facing complementary modulus is
\[
\boxed{
E=
\frac{D/(D,A)}
{\gcd(D/(D,A),N/(g(D,A)))}.
}
\tag{2.7}
\]

There is one further gcd because the Route127 actual modulus sees the part of `g` not already swallowed by the physical slope. Define
\[
a=(g,A_0),
\qquad g=aG_0,
\tag{2.8}
\]
\[
s=(G_0,w),
\qquad w=su,
\qquad G=G_0/s.
\tag{2.9}
\]
Then
\[
q=Av=cA_0rsu,
\tag{2.10}
\]
and direct gcd calculation gives
\[
\boxed{
M_{\rm act}:=\frac d{(d,q)}=GE.
}
\tag{2.11}
\]
The normalized free collar variable `u` has dyadic length
\[
\boxed{X\asymp V/(rs).}
\tag{2.12}
\]
It lies in one reduced residue class modulo `E` in
\[
Ek+A_0nsu=N_2.
\tag{2.13}
\]
The Route127 gate is simply
\[
GE>Y_q.
\tag{2.14}
\]
Because `q=N^{o(1)}`, the right-hand side decreases with `u` for large `N`, so after outer variables are frozen the Type-II projector is an interval lower endpoint in `u`, not an irregular arithmetic selector.

### Coprime specialization

If `(d,q)=1`, then
\[
a=c=r=s=1,
\qquad E=D,
\qquad G=g,
\]
so
\[
\boxed{E=D=d/(d,m),\qquad M_{\rm act}=gD=d.}
\tag{2.15}
\]
This distinction matters: Route163 uses the **complementary progression modulus `D`**, whereas Route127's original actual modulus is the generally much larger `d=gD`.

### Independent finite audit

`outputs/G409/checker.py` exhaustively checked small exact solutions and verified:

- every forced divisibility `g|N`, `c|N/g`, `r|v`;
- the normalized equation (2.13);
- reducedness modulo `E`;
- `E=D` in `(d,q)=1`;
- the exact identity `d/(d,q)=GE`.

Output:

```text
normalized tuples checked 32291
short 11256 long 21035 coprime 15227 noncoprime 17064
normalization failures 0
Route144 tuples 6225 subset failures 0
PASS: G398/Route164 exact normalization and Route144 subset Route163 algebra verified
```

This is a finite algebra check only, not an infinite analytic proof.

---

## 3. Disjoint deletion order

To avoid double counting, fix a final saving exponent `J`, a modulus exponent `K`, and (when using the full Route159 strength) a fixed `delta in (0,1)`. Start with the exact pivotal survivor (1.3) and apply the following deletions in this order.

### D1 — Route159 higher pivotal prime powers

Route159 hostile-certifies
\[
\boxed{
e\ge2,\qquad v\le R^{1-\delta}
}
\quad\Longrightarrow\quad
O_{J,\delta}(NL^{-J}).
\tag{3.1}
\]
In particular choosing `delta=1/2` removes **every** `e>=2` representation in the literal short collar `v<sqrt R`.

This deletion uses exact `full - Type-I` reassembly plus the reciprocal sparsity
\[
\sum\frac{(\log p)|\mu(v)|}{p^evh}
\ll_\delta R^{-\delta}(\log R)^3,
\tag{3.2}
\]
\[
\sum\frac{(\log p)|\mu(v)|\tau(p^evh)}{p^evh}
\ll_\delta R^{-\delta}(\log R)^5.
\tag{3.3}
\]
The power `R^{-delta}` comes from `e>=2`. It disappears at `e=1`.

### D2 — Route163 coprime complementary-modulus blocks

Let
\[
V_{J,K}:=\exp(C_{J,K}(\log\log N)^2).
\tag{3.4}
\]
Route163 hostile-certifies
\[
\boxed{
(d,q)=1,
\qquad
V\ge V_{J,K},
\qquad
D\le(\log V)^K
}
\quad\Longrightarrow\quad
O_{J,K}(NL^{-J}).
\tag{3.5}
\]
Since `E=D` in this sector, (3.5) is exactly a small theorem-facing complementary-modulus deletion.

A convenient threshold independent of the requested fixed `J` is, for any fixed `epsilon>0`,
\[
V_*^{(\epsilon)}:=\exp((\log\log N)^{2+\epsilon}).
\tag{3.6}
\]
For example
\[
V_*:=\exp((\log\log N)^{5/2})
\tag{3.7}
\]
works eventually for every fixed `J,K`, and
\[
V_*\ll\sqrt R.
\]

### D3 — Route144 long rough diagonal: overlap only

Route144's sector is
\[
P^-(d)>R,
\qquad d\mid m,
\qquad V\ge\sqrt R.
\tag{3.8}
\]
Because every prime of `q` is at most `R`, (3.8) implies `(d,q)=1`. Also `d|m` gives `g=d` and hence
\[
D=1.
\]
Therefore (3.8) satisfies Route163 with `D=1` and `V>=sqrt R>>V_{J,K}`. Thus
\[
\boxed{\text{Route144 deleted set}\subset\text{Route163 deleted set}.}
\tag{3.9}
\]
G409's finite checker verified this inclusion on all `6,225` Route144 diagnostic tuples it encountered.

For a disjoint current map, Route144 is therefore recorded as provenance/independent mechanism but does not receive a separate deletion atom after D2.

---

## 4. Exact certified survivor map after Routes159 + 163

Fix `J,K` and fixed `delta>0`.

### 4.1 Literal short collar `V<sqrt R`

Route159 forces
\[
\boxed{e=1.}
\tag{4.1}
\]
The pivotal inequality `R/p<v` then gives
\[
\boxed{p>\sqrt R.}
\tag{4.2}
\]
So every certified short survivor has
\[
q=pvh,
\qquad
R/p<v<\sqrt R,
\qquad
p>\sqrt R,
\tag{4.3}
\]
plus the physical q restrictions and actual-modulus gate `d/(d,q)>Y_q`.

Now split by the genuine gcd layer.

#### C-short: `(d,q)=1`

Here `E=D`. Route163 deletes the block unless
\[
\boxed{
V<V_{J,K}
\quad\text{or}\quad
D>(\log V)^K.
}
\tag{4.4}
\]

#### NC-short: `(d,q)>1`

No certified theorem after Route163 uses the reduced modulus `E`. Therefore, **in the certified map the entire noncoprime `e=1` short layer remains**, including small `E`.

Combining the two gives the certified short residual stated in the Verdict.

### 4.2 Long collar `V>=sqrt R`

For sufficiently large `N`, `V>=sqrt R` automatically implies `V>=V_{J,K}`.

- In the coprime sector, Route163 therefore leaves only
  \[
  \boxed{D>(\log V)^K.}
  \tag{4.5}
  \]
- In the noncoprime sector, all complementary-modulus sizes remain certified-live.
- Route159 additionally removes all `e>=2` blocks with
  \[
  V\le R^{1-\delta}.
  \tag{4.6}
  \]
  Hence, for any chosen fixed `delta`, a long-collar higher-prime-power survivor must lie in the top strip
  \[
  \boxed{e\ge2,\qquad V>R^{1-\delta}.}
  \tag{4.7}
  \]
  The `e=1` long collar is not removed by Route159.

Thus the certified long residual consists of:

1. `e=1`, coprime with large `D`, or arbitrary noncoprime gcd layer;
2. `e>=2` only in the top `R^{1-delta}<V<=R` strip, again with coprime large `D` or arbitrary noncoprime layer.

Statement (4.7) is parameterized: Route159 holds for every fixed `delta`, but one may not silently intersect infinitely many `delta`-dependent estimates and claim a uniform theorem at `V=R^{1-o(1)}`.

---

## 5. Conditional Route164 overlay

G398 derives the general reduced modulus (2.7) and proves internally that, for fixed `J,K`,
\[
\boxed{
V\ge V_{J,K},
\qquad
E\le(\log V)^K
}
\quad\Longrightarrow\quad
O_{J,K}(NL^{-J})
\tag{5.1}
\]
without assuming `(d,q)=1`.

G409's audit found the following pieces sound:

1. the exact forced gcd normalization (2.1)--(2.11);
2. the reduced residue class modulo `E`;
3. the identity `M_act=GE`;
4. the fact that every inherited gate becomes an interval cut in `u`;
5. the coprimality deletion identity
   \[
   \mu(n)1_{(n,H)=1}=(\mu*\rho_H)(n),
   \tag{5.2}
   \]
   with `rho_H` supported on the semigroup generated by primes of `H`;
6. the long/compressed split in the normalized length `X=V/(rs)`;
7. the family ledger after preserving reciprocal weights.

### 5.1 Why the apparent `tau(A)` cost is harmless

A potentially dangerous-looking step is the number of possibilities for
\[
c=(D,A),\qquad A=p^eh.
\]
Pointwise `tau(A)` is not uniformly polylogarithmic. The correct ledger does not use a pointwise `tau(A)<=L^C` claim. Instead `tau(A)` remains inside the reciprocal `A`-sum:
\[
\sum_{p\le R}(\log p)
\sum_{e\ge1}
\sum_{P^+(h)\le R}
\frac{\tau(p^eh)}{p^eh}
\ll (\log R)^3.
\tag{5.3}
\]
This follows from
\[
\sum_{e\ge1}\frac{e+1}{p^e}\ll p^{-1},
\qquad
\prod_{\ell\le R}(1-1/\ell)^{-2}\ll(\log R)^2.
\]
Thus no hidden `N^{o(1)}` divisor multiplicity has to be absorbed by a fixed logarithmic saving.

### 5.2 Long normalized length

If `rs<=sqrt V`, then
\[
X=V/(rs)\ge\sqrt V.
\]
Murty--Vatwani journal p.114 gives, for every fixed modulus exponent and all residue classes,
\[
\sum_{n\le x\atop n\equiv b(q)}\mu(n)
\ll x\exp(-c\sqrt{\log x})
\qquad(q\le(\log x)^K).
\tag{5.4}
\]
Thus `E<=(log V)^K` remains within a fixed power of `log X`, and (5.4) beats `L^{-J}` once
\[
\log V\gg_{J,K}(\log L)^2.
\tag{5.5}
\]

### 5.3 Very compressed normalized length

If
\[
rs>\sqrt V,
\]
the direct `u` length may be too short for (5.4). G398 instead keeps the reciprocal target-divisor weights and uses a Rankin tail:
\[
\sum_{rs>\sqrt V}\frac1{rs}
\ll
V^{-1/(2\log(2L))}(\log L)^{O(1)}.
\tag{5.6}
\]
At the same threshold (5.5), this is also `L^{-J}` after choosing the constant large enough.

Therefore **if Route164 is valid, no separate very-compressed-`X` residual survives above `V_{J,K}`**. Compression only becomes live again below that threshold.

### 5.4 Status

This audit found no first fatal point in Route164/G398. However G409 is not an independent blind duplicate, and at the end of the run G408 had

- durable status `open`,
- no `outputs/G408/RESULT.md`.

Hence (5.1) remains **candidate / conditional** for parent integration.

---

## 6. Smallest conditional residual after Route164

If a future independent audit promotes Route164, the gcd distinction disappears from the residual description.

### 6.1 Short collar

For fixed `J,K`, every surviving literal short block is exactly of the form
\[
\boxed{
 e=1,
 \quad p>\sqrt R,
 \quad R/p<v<\sqrt R,
 \quad M_{\rm act}=GE>Y_q,
}
\tag{6.1}
\]
and satisfies
\[
\boxed{
V<V_{J,K}
\quad\text{or}\quad
E>(\log V)^K.
}
\tag{6.2}
\]

Using the one-threshold-for-all-fixed-savings choice
\[
V_*^{(\epsilon)}=\exp((\log\log N)^{2+\epsilon}),
\]
this becomes the two-piece core

- **U (ultra-short):**
  \[
  R/p<v<V_*^{(\epsilon)},
  \qquad e=1;
  \tag{6.3}
  \]
- **E-large (populated or sparse):**
  \[
  V_*^{(\epsilon)}\le V<\sqrt R,
  \qquad e=1,
  \qquad E>(\log V)^K.
  \tag{6.4}
  \]

The ultra-short condition sharpens the pivot location to
\[
\boxed{p>R/V_*^{(\epsilon)}=R^{1-o(1)}.}
\tag{6.5}
\]
So the bottom collar is a near-top pivotal-prime packet, but its `e=1` reciprocal mass is still only logarithmically small—not power-small.

### 6.2 Long collar

Since `sqrt R>>V_{J,K}`, conditional Route164 forces every long survivor to have
\[
\boxed{E>(\log V)^K.}
\tag{6.6}
\]
In addition Route159 leaves `e>=2` only in `V>R^{1-delta}` for each chosen fixed `delta`. Thus the long conditional residual is:

- `e=1`, `V>=sqrt R`, large `E`;
- `e>=2`, `V>R^{1-delta}`, large `E`.

Route144 contributes no separate atom because its `E=D=1` rough diagonal is already removed.

---

## 7. Reciprocal and divisor mass ledger

The residual map is only useful if the outer families can be restored without `N^{o(1)}` losses that swamp logarithmic savings. The relevant ledgers are as follows.

### 7.1 Raw pivotal family

Ignoring restrictions only enlarges the reciprocal mass:
\[
\begin{aligned}
&\sum_{p\le R}(\log p)
\sum_{e\ge1}\frac1{p^e}
\sum_{v\le R}\frac{|\mu(v)|}{v}
\sum_{P^+(h)\le R}\frac1h\\
&\hspace{3cm}\ll (\log R)^3.
\end{aligned}
\tag{7.1}
\]
The divisor-weighted version required by Route127-type restoration is
\[
\boxed{
\sum\frac{(\log p)|\mu(v)|\tau(p^evh)}{p^evh}
\ll(\log R)^5.
}
\tag{7.2}
\]
Since
\[
\log R=(\log\log N)^3,
\]
these are fixed powers of `loglog N`.

### 7.2 Target-divisor gcd layers

Every nonempty tuple has `g|N`; the further `c,r,s,G` layers are forced divisors of the target-side gcd structure. Reciprocal restoration uses Euler products, e.g.
\[
\sum_{g\mid N}\frac1g
\le\prod_{\ell\mid N}(1+1/\ell)
\ll\log\log(3N).
\tag{7.3}
\]
With finitely many such split layers the total is
\[
(\log\log N)^{O(1)},
\tag{7.4}
\]
provided reciprocal weights are preserved. There is no need to pay `tau(N)` absolutely.

### 7.3 Small complementary moduli

If
\[
E\le(\log V)^K
\]
(or `D` in the certified coprime specialization), then even a crude count contributes at most
\[
(\log V)^K
\le(\log R)^K
=(\log\log N)^{3K}.
\tag{7.5}
\]
Again this is only a fixed poly-`loglog` cost.

### 7.4 Dyadic collar scales

There are
\[
O(\log R)=O((\log\log N)^3)
\tag{7.6}
\]
dyadic `V` blocks.

### 7.5 Why `e=1` does not inherit Route159 sparsity

In the literal short collar `R/p<v<sqrt R`, one has `p>sqrt R`, but
\[
\sum_{\sqrt R<p\le R}\frac{\log p}{p}
\]
is of logarithmic size, not `R^{-c}`. In the ultra-short range `v<V_*`, the collar forces `p>R/V_*`; the prime reciprocal interval shrinks to a poly-`loglog` mass, but still supplies no fixed negative power of `R`.

Hence the trivial complete-packet bound cannot reproduce Route159 for `e=1`.

---

## 8. Residual split by progression population

The conditional large-`E` residual can be sharpened using the normalized free length
\[
X=V/(rs).
\]

### P1 — populated large-`E` progression

If
\[
(\log V)^K<E\le X,
\tag{8.1}
\]
there are potentially many `u` values in the reduced progression modulo `E`. A theorem extending the p.114 exponential Möbius cancellation from polylogarithmic moduli to this larger `E` range—pointwise or in a compatible weighted average—would directly attack this sector.

A standard Bombieri--Vinogradov estimate measured only by powers of `log V` is not enough: `V` is subpower in `N`, so for fixed `C`
\[
(\log V)^{-C}
\]
cannot pay the inherited `L=log N` and yield arbitrary fixed powers of `L^{-1}`. The required gain must be comparable to
\[
\exp(-c\sqrt{\log V})
\]
with a substantially larger modulus range, or must exploit another `N`-scale variable jointly.

### P2 — progression-sparse / very-compressed sector

If
\[
E>X,
\tag{8.2}
\]
a residue class modulo `E` contains at most one normalized collar point. There is no `u`-average left to exploit. Likewise below `V_{J,K}` the Rankin compressed-tail gain in (5.6) is too weak to beat arbitrary powers of `L`.

This sector therefore requires cancellation across outer variables (`E`, target gcd layers, `p,h,n`, or the original `d,m` signs); no theorem on one frozen Möbius progression can close it.

---

## 9. Weakest useful new theorem interfaces

There are three natural theorem targets, ordered from local to global.

### T1 — larger-`E` Möbius progressions with `N`-strength saving

For the populated sector (8.1), prove a bound for
\[
\sum_{\substack{u\in I\\u\equiv b(E)\\(u,H)=1}}
\mu(u)\log k(u)
\]
uniformly or in the exact weighted `E`-family, for moduli substantially beyond `(log V)^K`, with enough saving to beat powers of `log N`, not merely powers of `log V`.

This is the weakest local continuation of Route163/164.

### T2 — joint theorem for sparse/compressed normalized collars

When `E>X`, the collar progression is empty or singleton. A successful estimate must retain and exploit at least one outer sign/family rather than freezing everything before the `u`-sum. A weighted large-sieve/dispersion theorem in `(E,n,p,h)` with the exact fixed-target residue would suffice; a one-dimensional Möbius-AP theorem cannot.

### T3 — fixed-target `e=1` complete-packet theorem

The clean one-shot target is obtained by completing the `d,k` convolution **before** imposing any `d,m`-dependent `E` sector. For an `e=1` pivotal representation coefficient `omega(q)` one has exactly
\[
\sum_{dk=N-qm}\mu(d)\log k=\Lambda(N-qm),
\]
so the complete packet is
\[
\boxed{
\sum_q\omega(q)
\sum_{m<N/q}\mu(m)\Lambda(N-qm).
}
\tag{9.1}
\]
For the ultra-short sector one may take `omega=omega_U` coming from the exact raw family
\[
q=pvh,
\qquad R/p<v<V_*^{(\epsilon)},
\]
with coefficient `(log p)mu(v)` and the exact `h` convolution.

A theorem giving
\[
\boxed{
\sum_q\omega_U(q)
\sum_{m<N/q}\mu(m)\Lambda(N-qm)
\ll_J NL^{-J}
}
\tag{9.2}
\]
would delete the ultra-short Type-II packet after subtracting its already-controlled Route127 Type-I part. This is strictly weaker than controlling every individual fixed `q` prime--Möbius correlation; it only asks for the exact signed pivotal aggregate.

It is also the natural target when the progression-sparse large-`E` geometry offers no local `v/u` averaging.

---

## 10. Sectorwise completion guardrail

One must **not** infer full H4 closure from the identity
\[
\mu*\log=\Lambda
\]
inside an arbitrarily selected residual sector.

Route159 is legal because its selection
\[
e\ge2,\qquad v\le R^{1-\delta}
\]
depends only on the raw pivotal representation variables. It defines a physical-`q` coefficient `omega_delta(q)`, and for that same coefficient
\[
\text{Type-II}=\text{complete packet}-\text{Type-I}
\]
is an exact signed identity.

By contrast, the large-`E` condition depends on `d,m` through
\[
g=(d,m),\quad D=d/g,\quad E=E(D,A,N/g).
\]
Completing `d,k` destroys that selection. There is no identity saying that a large-`E` sector alone reassembles to a `Lambda` packet. Any use of (9.1) must therefore be on a selection stable under the `d,k` completion (such as the whole `e=1` ultra-short representation family), or else be accompanied by a new exact decomposition proving stability.

This is the main logical guardrail against a false H4 closure.

---

## 11. Primary-source audit

### M. Ram Murty and Akshaa Vatwani, *A remark on a conjecture of Chowla*, J. Ramanujan Math. Soc. 33 (2018), 111--123

Workspace primary PDF:
`literature/murty_vatwani_chowla.pdf`

SHA-256:
`8c24673584e4bf71975467b39b33b48806a1dce410510a262d4b81d102e6257e`

G409 independently rendered and visually inspected the relevant pages under
`outputs/G409/sources/rendered/`.

- **Journal p.114:** for every fixed modulus exponent, uniformly for `q<=(log x)^A` and **all** residue classes,
  \[
  \sum_{n\le x\atop n\equiv a(q)}\mu(n)
  =O(x\exp(-c\sqrt{\log x})),
  \]
  with `c>0` independent of the individual modulus in that range.
- **Journal p.115, Proposition 3:** for each final exponent there exists `B` such that
  \[
  \sum_{q\le x^{1/2}/(\log x)^B}
  \max_{a\bmod q}\max_{y\le x}
  \left|\sum_{n\le y\atop n\equiv a(q)}\mu(n)\right|
  \ll x(\log x)^{-A}.
  \]

The p.114 result is exactly the source of the `(loglog N)^2` threshold in Routes163/164. Proposition 3 is the all-residue maximal Möbius BV used by Route127/Route159 for the Type-I packet. Applying Proposition 3 only at the collar scale `x=V` would yield saving in powers of `log V`, which is too weak for the ultra-short H4 bookkeeping in powers of `log N`.

---

## 12. Reusable statements

### Proposition G409.A — certified literal short-collar normal form

For every fixed `J,K`, modulo `O_{J,K}(NL^{-J})`, the Route127 pivotal Type-II packet restricted to `v<sqrt R` is supported on
\[
e=1,
\qquad
p>\sqrt R,
\qquad
R/p<v<\sqrt R.
\]
Within `(d,q)=1`, it may further be restricted to
\[
V<V_{J,K}
\quad\text{or}\quad
D>(\log V)^K.
\]
No analogous small-complementary-modulus deletion is currently certified for `(d,q)>1`.

### Proposition G409.B — conditional reduced-`E` short-collar normal form

Assume Route164/G398 is independently certified. Then for every fixed `J,K`, the entire literal short-collar residual, with no gcd restriction, is supported on
\[
e=1,
\qquad p>\sqrt R,
\qquad R/p<v<\sqrt R,
\]
and
\[
V<V_{J,K}
\quad\text{or}\quad
E>(\log V)^K,
\]
where `E` is (2.7) and the Route127 actual modulus is `GE`.

### Proposition G409.C — Route144 overlap

The Route144 sector
\[
P^-(d)>R,\quad d|m,\quad V\ge\sqrt R
\]
is a subset of the hostile-certified Route163 sector with `(d,q)=1` and `D=1`. It should not be counted as a separate surviving or separately restored family in current H4 maps.

---

## 13. Final status

**Certified H4 residual:** the short collar is an `e=1` core with an unresolved whole noncoprime layer plus coprime ultra-short/large-`D` pieces; the long collar retains coprime large-`D`, all noncoprime layers, and only a top strip of higher prime powers after Route159.

**Conditional Route164 residual:** all gcd layers unify under the exact modulus `E`; the short core becomes precisely `e=1` plus `V<V_{J,K}` or `E>(log V)^K`, while the long core is large-`E` (with higher prime powers restricted to the Route159 top collar).

**Most valuable next theorem:** either (i) a large-`E` Möbius-progression estimate with saving measured strongly enough in `N`, or (ii) the exact fixed-target signed `e=1` complete-packet bound (9.2). In progression-sparse `E>X` cells, a joint theorem is unavoidable.

**Goldbach remains OPEN.**
