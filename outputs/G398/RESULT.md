# G398 RESULT — hostile duplicate and strengthening of the H4 complementary-modulus collar deletion

**Status:** **G374 coprime complementary-modulus lemma certified; raw-modulus claim corrected outside the coprime sector; broader reduced-modulus collar deletion derived.** H4 remains open. Goldbach remains **OPEN**.

G398 was run under the blind-duplicate rule. A complete provisional derivation was frozen and SHA-256 hashed before any read of `outputs/G374/RESULT.md` or `TRACE.md`. The frozen provisional file is `PROVISIONAL.md`, SHA-256

`A529AE2DDCB058C728DB28F6EA5BA931B490BBCCCB3F265E16C5173817003677`.

The post-freeze comparison found no failure in G374's stated coprime-sector lemma. It also exposed the exact reason that lemma must be stated with `(d,q)=1`: outside that sector the collar variable is generally **not** in one residue class modulo raw `D=d/(d,m)`. After the forced gcd layers are removed, however, there is a smaller reduced complementary modulus `E`, and the same small-modulus Möbius mechanism survives the full Route127 Type-II projector.

Throughout,
\[
L=\log N,
\qquad
R=\exp((\log\log(3N))^3),
\]
with `N` a fixed adversarial even integer.

---

## 1. Certified starting point

Route127, hostile-certified before G398, leaves
\[
\mathcal T_\partial(N)=
\sum_{q\in\mathcal Q_\partial}c_R(q)\log q
\sum_{\substack{dk+qm=N\\
d/(d,q)>\sqrt{N/q}(\log(N/q))^{-B_\partial}}}
\mu(d)\mu(m)\log k,
\tag{1}
\]
where
\[
R<q\le Q_\partial=N^{o(1)},
\qquad
P^+(q)\le R,
\qquad
\operatorname{rad}(q)>R.
\tag{2}
\]
The derivative has no `q=1` atom.

Route144/G344 gives the exact pivotal representation
\[
\boxed{
\sum_{p\le R}(\log p)
\sum_{e\ge1}
\sum_{R/p<v\le R\atop(v,p)=1}\mu(v)
\sum_{P^+(h)\le R\atop q=p^evh\le Q_\partial}
\sum_{dk+qm=N}^{\rm Route127\ gate}
\mu(d)\mu(m)\log k .
}
\tag{3}
\]
This representation is nonunique, so any absolute argument must pay its full reciprocal family ledger rather than pretending that `(p,e,v,h)` is a unique coordinate.

The primary analytic input used below is Murty--Vatwani, *A remark on a conjecture of Chowla*, J. Ramanujan Math. Soc. 33 (2018):

- printed p.114: for each fixed `K>0`, uniformly for `q<=(log x)^K` and **all** residue classes,
  \[
  \sum_{n\le x\atop n\equiv a\pmod q}\mu(n)
  \ll_K x\exp(-c_K\sqrt{\log x});
  \tag{4}
  \]
- printed p.115, Proposition 3: the all-residue maximal Möbius Bombieri--Vinogradov theorem already used in Route127.

Project PDF SHA-256:
`8C24673584E4BF71975467B39B33B48806A1DCE410510A262D4B81D102E6257E`.

---

## 2. Exact complementary-modulus normalization

Fix one nonzero tuple of (3) and write
\[
A=p^eh,
\qquad
g=(d,m),
\qquad
d=gD,
\qquad\m=gn.
\tag{5}
\]
Since both Möbius coefficients are nonzero, `g,D,n` are squarefree and pairwise coprime, and
\[
\boxed{\mu(d)\mu(m)=\mu(D)\mu(n).}
\tag{6}
\]
The additive equation becomes, necessarily with `g|N`,
\[
Dk+Anv=N_0,
\qquad N_0=N/g.
\tag{7}
\]

### 2.1 Raw `D` is not always the invertible modulus

Put
\[
c=(D,A),
\qquad D=cD_0,
\qquad A=cA_0.
\tag{8}
\]
Because `(D,n)=1`, (7) is solvable only if `c|N_0`. Write
\[
N_1=N_0/c.
\]
Then
\[
D_0k+A_0nv=N_1,
\qquad (D_0,A_0n)=1.
\tag{9}
\]
Set
\[
r=(D_0,N_1),
\qquad D_0=rE,
\qquad N_1=rN_2.
\tag{10}
\]
Equation (9) forces `r|v`. Writing `v=rw` gives
\[
Ek+A_0nw=N_2,
\qquad (E,A_0nN_2)=1.
\tag{11}
\]
Hence `w` lies in exactly one **reduced** residue class modulo
\[
\boxed{
E=
\frac{D/(D,A)}
{\gcd\!\left(D/(D,A),\,N/(g(D,A))\right)}.
}
\tag{12}
\]
Explicitly,
\[
w\equiv N_2(A_0n)^{-1}\pmod E.
\tag{13}
\]

This is the first hostile correction:

\[
\boxed{\text{Outside }(d,q)=1,\ v\text{ is not generally in one class modulo raw }D.}
\]
The theorem-facing complementary modulus is `E`.

### 2.2 Why G374's raw-`D` statement is correct in its stated sector

G374 explicitly works in
\[
(d,q)=1,
\qquad q=Av.
\tag{14}
\]
Then `D|d` is coprime to `A v`; (7) therefore forces `(D,N/g)=1`. Thus
\[
c=r=1,
\qquad E=D.
\]
So the G374 congruence
\[
v\equiv(N/g)(An)^{-1}\pmod D
\tag{15}
\]
is exactly correct **in that coprime sector**.

G398 therefore certifies, rather than refutes, G374 Lemma A as stated.

---

## 3. Exact interaction with the Route127 Type-II gate

The broader noncoprime normalization must still preserve the gate in (1). Define
\[
a=(g,A_0),
\qquad g=aG_0.
\tag{16}
\]
Because `c|D` and `(g,D)=1`, one has `(g,c)=1`; also `(G_0,A_0)=1`.

For a solution of (11), put
\[
s=(G_0,w),
\qquad w=su,
\qquad G=G_0/s.
\tag{17}
\]
The squarefreeness conditions and exactness of the gcd layer give
\[
(u,G_0rp)=1.
\tag{18}
\]
Equation (11) becomes
\[
Ek+A_0nsu=N_2,
\tag{19}
\]
and `u` lies in one reduced residue class modulo `E`.

A direct gcd calculation gives the exact identity
\[
\boxed{
\frac d{(d,q)}=GE,
\qquad q=cA_0rsu.
}
\tag{20}
\]
This identity was independently finite-checked on 79,235 exact tuples.

Therefore the Route127 gate is
\[
GE>
\sqrt{\frac{N}{cA_0rsu}}
\left(\log\frac{N}{cA_0rsu}\right)^{-B_\partial}.
\tag{21}
\]
On `q<=Q_partial=N^{o(1)}`, its right side decreases with `u` for sufficiently large `N`, because the logarithmic derivative is
\[
-\frac12+\frac{B_\partial}{\log(N/q)}<0.
\tag{22}
\]
Thus the Type-II projector becomes only a lower interval endpoint in `u`.

All other inherited restrictions are also interval cuts after the outer variables are frozen:

- pivotal collar `R/p<v<=R`;
- dyadic `v~V`;
- physical slope `R<q<=Q_partial`;
- positivity `k>=1`;
- the Type-II gate (21).

Finally
\[
\log k=
\log\frac{N_2-A_0nsu}{E}
\tag{23}
\]
is monotone on the physical interval and has endpoint size plus total variation `O(L)`. Hence Abel summation costs only one factor `L`.

---

## 4. Coprime finite-prime-deletion Möbius lemma

After (17), the inner arithmetic object is
\[
\sum_{u\in I\atop u\equiv b\pmod E,\ (u,H)=1}\mu(u),
\qquad
H=G_0rp,
\qquad (E,H)=1.
\tag{24}
\]
All primes of `G_0r` divide the fixed target `N`; there is at most the single extra pivotal prime `p<=R`.

Define
\[
\rho_H(t)=1_{P^+(t)\mid\operatorname{rad}(H)}.
\]
Coefficientwise,
\[
\boxed{
\mu(n)1_{(n,H)=1}=(\mu*\rho_H)(n).
}
\tag{25}
\]
Since `(E,H)=1`, each `t` in this convolution is invertible modulo `E`.

For a prefix of length `X`, split the `t`-sum at `sqrt X`.

### 4.1 Small semigroup factor

For `t<=sqrt X`, the inner ordinary Möbius progression has length at least `sqrt X`. If
\[
E\le(\log X)^K,
\]
then (4), with one spare fixed exponent, yields
\[
\ll \frac Xt\exp(-c\sqrt{\log X}).
\tag{26}
\]
The reciprocal semigroup mass is
\[
\sum_{P^+(t)\mid H}\frac1t
=
\prod_{\ell\mid H}(1-1/\ell)^{-1}
\ll \log L.
\tag{27}
\]

### 4.2 Large semigroup factor

For `t>sqrt X`, the trivial progression count is at most `2X/t`. Take
\[
\eta=1/\log(2L).
\]
Rankin gives
\[
\sum_{t>\sqrt X\atop P^+(t)\mid H}\frac1t
\le
X^{-\eta/2}
\prod_{\ell\mid H}(1-\ell^{-1+\eta})^{-1}.
\tag{28}
\]
The primes of `H/p` divide `N`, whose radical has logarithmic budget at most `L`; with this `eta`, the Euler product in (28) is a fixed power of `log L`. The one extra prime `p` changes this only by a harmless constant factor.

Consequently, for each fixed `J,K` there is `C(J,K)` such that if
\[
X\ge\exp(C(J,K)(\log L)^2),
\qquad
E\le(\log X)^K,
\tag{29}
\]
then uniformly in all residue classes and all interval endpoints,
\[
\boxed{
\sum_{u\in I\atop u\equiv b\pmod E,\ (u,H)=1}\mu(u)
\ll_{J,K}X L^{-J}.
}
\tag{30}
\]

This proof uses ordinary Möbius in AP exactly as stated on p.114; the extra coprimality conditions are handled by the exact finite-Euler-factor convolution (25), not by changing to an uncited multiplicative-function theorem.

---

## 5. Restoring all gcd and outer families

On an original dyadic pivotal block `v~V`, the normalized free length is
\[
X\asymp\frac{V}{rs}.
\tag{31}
\]
Split at
\[
rs\le\sqrt V
\qquad\text{and}\qquad
rs>\sqrt V.
\]

### 5.1 Long normalized length

If `rs<=sqrt V`, then `X>=sqrt V`. Thus for fixed `K`,
\[
E\le(\log V)^K
\]
implies `E<=(log X)^{K+1}` for all large `V`. The lemma (30) applies once
\[
\log V\ge C_{J,K}(\log L)^2.
\tag{32}
\]
After Abel summation, the `u`-block is
\[
\ll L X L^{-J}.
\]
Positivity in the original equation gives
\[
n\ll\frac{N}{gAV}.
\tag{33}
\]
Therefore one fixed outer cell contributes
\[
\ll\frac{NL^{1-J}}{gA rs}.
\tag{34}
\]

### 5.2 Compressed normalized length

If `rs>sqrt V`, use the trivial `u`-bound. The same calculation gives
\[
\ll\frac{NL}{gA rs}.
\tag{35}
\]
The weighted `g,r,s` tail has a Rankin Euler product over primes dividing `N`; with the same `eta=1/log(2L)`,
\[
\sum_{g,r,s\atop rs>\sqrt V}\frac1{grs}
\ll
V^{-1/(2\log(2L))}(\log L)^{O(1)}.
\tag{36}
\]
Hence this whole compressed part is arbitrary-log small once
\[
\log V\ge C_A(\log L)^2.
\tag{37}
\]

### 5.3 `c,E,p,e,h,V` families

The forced factor `c=(D,A)` costs at most `tau(A)`. The reduced complementary moduli cost at most `(log V)^K` when
\[
E\le(\log V)^K.
\]
The pivotal/smooth representation satisfies
\[
\sum_{p\le R}(\log p)
\sum_{e\ge1}
\sum_{P^+(h)\le R}
\frac{\tau(p^eh)}{p^eh}
\ll(\log R)^3.
\tag{38}
\]
There are `O(log R)` dyadic `V` blocks. The complete remaining divisor-state ledger contributes only a fixed power of `log L`.

Thus all family restoration costs are
\[
(\log V)^K(\log R)^{O(1)}(\log L)^{O(1)},
\tag{39}
\]
a fixed power of `loglog N`; requesting spare `J` in (30) absorbs them.

---

## 6. Main G398 collar lemma

### Lemma — reduced complementary-modulus deletion

Fix final saving exponent `A>0` and fixed modulus exponent `K>0`. There is a constant `C_{A,K}` such that the exact pivotal Route127 Type-II contribution from dyadic collar blocks satisfying
\[
\boxed{
V\ge
\exp\!\big(C_{A,K}(\log\log N)^2\big)
}
\tag{40}
\]
and
\[
\boxed{
E=
\frac{D/(D,p^eh)}
{\gcd\!\left(D/(D,p^eh),\,N/(g(D,p^eh))\right)}
\le(\log V)^K
}
\tag{41}
\]
is
\[
\boxed{O_{A,K}(N(\log N)^{-A}).}
\tag{42}
\]
The bound is uniform for every sufficiently large fixed adversarial even `N`.

A simpler sufficient condition is
\[
D\le(\log V)^K,
\tag{43}
\]
since `E|D`.

This lemma strictly contains G374's coprime statement: in `(d,q)=1`, one has `E=D`, and (42) gives the same deletion.

### Promotion status

- The **coprime specialization** is independently duplicated by G374 and G398 and is therefore hostile-certified.
- The broader noncoprime `E`-version is new in G398. Its algebra is exact and finite-checked, and the analytic proof is given above, but because it is stronger than the duplicated G374 statement, the parent should treat that extra scope as a new candidate until another independent hostile pass is obtained.

---

## 7. Exact lowest scale supplied by this theorem interface

The square-root collar `sqrt R` is **not** the analytic boundary.

The p.114 error is
\[
\exp(-c\sqrt{\log X}).
\]
To dominate a requested arbitrary power
\[
L^{-A}=\exp(-A\log L),
\]
one needs, at this source interface,
\[
\sqrt{\log X}\gg_A\log L,
\]
i.e.
\[
\boxed{
\log X\gg_A(\log L)^2.
}
\tag{44}
\]
The compressed-gcd Rankin tail imposes the same order of threshold. Therefore the parameter-sensitive lower scale is precisely
\[
\boxed{
V_{A,K}=\exp(C_{A,K}(\log\log N)^2).
}
\tag{45}
\]

Because
\[
\log R=(\log\log N)^3,
\]
this is
\[
V_{A,K}=R^{C_{A,K}/\log\log N}=R^{o(1)}.
\tag{46}
\]
Hence every fixed-power collar
\[
V\ge R^\delta
\qquad(\delta>0\text{ fixed})
\]
is eventually covered, including all such scales strictly below `sqrt R`.

### A threshold independent of the requested saving exponent

If one wants one displayed threshold that eventually works for **every fixed** final `A` without changing a constant, then any fixed `epsilon>0` permits
\[
\boxed{
V_*^{(\epsilon)}=
\exp((\log\log N)^{2+\epsilon}).
}
\tag{47}
\]
G374's convenient choice
\[
\exp((\log\log N)^{5/2})
\]
is the special case `epsilon=1/2`.

A fixed threshold `exp(C(loglog N)^2)` with `C` independent of `A` cannot yield **all** arbitrary powers simultaneously from (4): it beats only those `A` below a constant multiple of `sqrt C`.

---

## 8. Attempted falsification below `sqrt R`

The attempted falsification of any extension below `sqrt R` fails: the small-modulus argument remains stronger far below that line.

The genuine source-facing failure occurs much lower. If
\[
\log V=o((\log\log N)^2),
\tag{48}
\]
then
\[
\exp(-c\sqrt{\log V})
\]
does not beat arbitrary fixed powers of `L^{-1}`. For example `V=(log N)^C` gives only
\[
\exp(-c\sqrt{C\log\log N}),
\]
which is much larger than `L^{-1}=exp(-loglog N)`.

Thus the present mechanism does **not** certify an arbitrary-log H4 deletion all the way to polylogarithmic `V`. This is a theorem-interface obstruction, not a counterexample or lower bound for the actual H4 sum.

---

## 9. G374 comparison

After the blind provisional file was frozen, G374 was read and compared.

### Certified agreement

G374's Lemma A works in the live coprime sector `(d,q)=1`, where `E=D`. Its recurrence for removing `(v,p)=1`, its Abel treatment of `log k`, physical `q` interval cuts, and full `p,e,h,g,D,V` reciprocal ledger are correct. Its threshold
\[
V_*=
\exp((\log\log N)^{5/2})
\]
is a safe universal choice.

Therefore the G374 conclusion
\[
V\ge V_*,
\qquad
D\le(\log V)^J,
\qquad
(d,q)=1
\quad\Longrightarrow\quad
O_A(NL^{-A})
\tag{49}
\]
is **hostile-certified by G398**.

### Scope correction

If the coprimality hypothesis `(d,q)=1` is removed, the raw congruence modulo `D` used in G374 would be false. The correct extension is the normalized modulus `E` in (41). G374 itself does not make the false broader claim, so this is a scope guardrail rather than a refutation of G374.

### Other G374 material

G374 also proves a separate higher-pivotal-prime-power deletion (`e>=2` in the short collar). That result is outside the narrow G398 assignment and is not needed for (42); G398 therefore does not use it as an input to the complementary-modulus certification.

---

## 10. Exact checker

`outputs/G398/CHECKER.py` is stdlib-only. It enumerates exact finite tuples for
\[
20\le N\le120\text{ even},
\]
small `p,e,h,v,d,m`, and verifies:

1. `g=(d,m)`, `D=d/g`, `(D,n)=1`;
2. forced `c|N/g`;
3. forced `r|v` and the reduced residue class modulo `E`;
4. `s=(G0,w)` and all normalized coprimalities;
5. normalized equation (19);
6. exact identity `d/(d,q)=GE`.

Output:

```text
PASS normalized tuples 79235
```

Checker SHA-256:
`DD71EA6BDF2E93DAB2B53D3EE6F8B460A80F7BA8112D2683DE8B5D856D0CCB54`.

This verifies the finite algebra only; the infinite cancellation is the proof from (4), the finite-Euler-factor expansion, Abel summation and Rankin ledgers above.

---

## 11. Final classification

- Route127 starting Type-II aggregate: **inherited / hostile-certified**.
- G344 `R`-rough `d|m`, `v>=sqrt R` deletion: **inherited / proved partial lemma**.
- Claim “after `g=(d,m)`, `v` is always one residue class mod raw `D`”: **REFUTED in general**.
- Same claim under `(d,q)=1`: **PROVED**, and G374's use is correct.
- Exact general theorem-facing complementary modulus `E` in (12): **PROVED EXACTLY**.
- Exact normalized Route127 actual modulus `d/(d,q)=GE`: **PROVED EXACTLY / finite-checked on 79,235 tuples**.
- G374 coprime `D<=(log V)^J` collar deletion below `sqrt R`: **HOSTILE-CERTIFIED by independent G398 derivation**.
- Parameter-sensitive lowest scale from the p.114 theorem: **`V>=exp(C_{A,K}(loglog N)^2)`**.
- One universal convenient scale for all fixed `A`: **any `exp((loglog N)^{2+epsilon})`; G374's `5/2` exponent is valid but nonminimal**.
- Broader noncoprime reduced-`E` lemma (42): **new positive G398 strengthening; internally proved but should receive a further independent hostile pass before parent promotion**.
- Extension below `sqrt R` is impossible: **NO**; the mechanism extends far below it.
- Present mechanism reaches `log V=o((loglog N)^2)` with arbitrary-log-in-N saving: **NO**.
- Full H4 derivative Type-II aggregate: **OPEN**.
- Goldbach conjecture: **OPEN**.
