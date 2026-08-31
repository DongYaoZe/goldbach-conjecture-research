# G576 RESULT — hostile audit of G563 factor-size and nonunit-overlap deletions

Date: 2026-08-31  
Durable child: `goldbach-g576-260831`  
Logical session: `s_1b66014658d677fd7a29f612`

## Verdict

\[
\boxed{\textbf{PASS WITH REQUIRED REPAIRS / STRUCTURAL STRENGTHENING}}
\]

G563's two principal component conclusions survive hostile audit:

1. on every compact strict M1 cell, both physical prime factors of the true semiprime coefficient are larger than the full `K^2` short-box area by fixed powers;
2. the nonunit layer `(q_j,L_{j,k})>1` is target-forced and lies below the natural affine mean-square diagonal on every fixed-power M1 cell.

However, two repairs are required before these statements should be promoted literally.

### Repair A — the factor-size proof must use the full M1 polytope

G563 derives its bounds on the special hostile face

\[
\sigma_1=3\beta-\frac32-\varepsilon.
\]

That is not the whole M1 three-prime polytope.  Recomputing the actual polytope independently gives the same endpoint constants, but now uniformly:

\[
\boxed{
\inf_{\overline{\mathcal P}_{M1}}\log_N(P/K^2)=\frac16,
\qquad
\inf_{\overline{\mathcal P}_{M1}}\log_N(T_1/K^2)=\frac1{12}.
}
\tag{576.1}
\]

Therefore on every compact strict cell

\[
\boxed{
P/K^2\ge N^{1/6+\eta_P},
\qquad
T_1/K^2\ge N^{1/12+\eta_T}
}
\tag{576.2}
\]

for fixed cell-dependent `eta_P,eta_T>0`.

### Repair B — literal "at most one j" needs a target-forced column split

For fixed `j`, the form is

\[
L_{j,k}=B_j+q_jk.
\]

On the unit face `(q_j,L_{j,k})=1`, if a prime factor `ell|L_{j,k}`, then `(ell,q_j)=1`; hence `k` lies in one residue class modulo `ell`. Since `ell>K`, there is at most one physical `k`. This row statement is correct.

For fixed `k`, however,

\[
L_{j,k}=C_k+r_kj,
\]

so unique `j` requires `ell\nmid r_k`, not merely a condition involving `a` and `q_j`. If `ell|r_k` and `ell|L_{j,k}`, the determinant forces

\[
\boxed{\ell\mid N.}
\tag{576.3}
\]

Then an entire `j`-column can carry `ell`. This is a genuine counterexample to the unqualified one-`j` wording. But it does not reopen a long generic progression: on the primitive face `(a,r)=1`, for each fixed target prime `ell`, there is at most one physical `k` with `ell|r_k`; on gcd fibers the same statement holds after the correct reduced-coordinate split. Thus the sparse modular-incidence conclusion survives after explicitly separating this target-forced exceptional column.

With those repairs, the nonunit overlap deletion can also be restored through all gcd fibers using G560's exact rectangle geometry. No external analytic theorem is needed for this hostile certification.

The scalar Möbius-BDH discussion remains only context. G576 does not use it to prove any deletion and does not certify a new BDH theorem.

The full high-R affine mean square remains open. M1 remains open. **Goldbach remains OPEN.**

---

## 1. Exact M1 polytope

Use the certified M1 anatomy

\[
u=p t_1t_2,
\qquad
Q=N^{1/2},
\qquad
P=N^\tau,
\qquad
T_i=N^{\sigma_i},
\]

with

\[
\frac47<\beta<\frac7{12},
\qquad
m_-:=2-3\beta<\tau<m_+:=4\beta-2,
\tag{576.4}
\]

\[
0<\sigma_2\le\sigma_1\le a_*:=3\beta-\frac32,
\qquad
\tau+\sigma_1+\sigma_2=\beta.
\tag{576.5}
\]

The occupancy parameter is

\[
K=\frac{PT_1}{Q},
\qquad
\kappa:=\log_NK=\tau+\sigma_1-\frac12.
\tag{576.6}
\]

For the fixed-power high-R problem one works on compact cells with `kappa>0` by a fixed margin; the endpoint calculations below do not need that extra assumption.

---

## 2. Full-polytope factor-size computation

Directly from (576.6),

\[
\log_N(P/K^2)
=\tau-2\kappa
=1-\tau-2\sigma_1,
\tag{576.7}
\]

and

\[
\log_N(T_1/K^2)
=\sigma_1-2\kappa
=1-2\tau-\sigma_1.
\tag{576.8}
\]

These are linear forms on the full hostile polytope, so the extrema occur on its closure vertices. A more useful exact margin identity avoids any black-box optimization.

Since

\[
a_*=3\beta-\frac32,
\qquad m_+=4\beta-2,
\]
one has identically

\[
\boxed{
1-\tau-2\sigma_1
=
\frac16
+10\left(\frac7{12}-\beta\right)
+(m_+-\tau)
+2(a_*-\sigma_1).
}
\tag{576.9}
\]

Likewise

\[
\boxed{
1-2\tau-\sigma_1
=
\frac1{12}
+11\left(\frac7{12}-\beta\right)
+2(m_+-\tau)
+(a_*-\sigma_1).
}
\tag{576.10}
\]

Every correction term on the right is nonnegative on the closed polytope and is strictly positive in the appropriate combination on every compact strict cell. Hence (576.1)--(576.2) follow immediately.

The simultaneous hostile closure point is

\[
\boxed{
\beta=\frac7{12},
\quad \tau=\frac13,
\quad \sigma_1=\frac14,
\quad \sigma_2=0,
\quad \kappa=\frac1{12}.
}
\tag{576.11}
\]

At this point the two exponents are exactly `1/6` and `1/12`.

`checker.py` independently enumerates the exact rational closure vertices and confirms these minima.

### Useful equivalent identities

At the determinant scale

\[
A:=Q/K,
\]

and because `K=PT_1/Q`, one has exactly

\[
\boxed{
\frac AP=\frac{T_1}{K^2},
\qquad
\frac A{T_1}=\frac P{K^2}.
}
\tag{576.12}
\]

Thus both physical prime factors are also strictly smaller than `A` by fixed powers on compact strict cells. This is useful below when counting `a` divisible by a target prime: the term `A/ell` is genuinely polynomially large, so a hidden `+1` endpoint does not spoil the estimate.

Finally `kappa<1/12` implies

\[
\boxed{
A/K=Q/K^2>N^{1/3+\eta_A}
}
\tag{576.13}
\]

on every compact strict cell.

---

## 3. One-prime opening: exact row statement

On the primitive high-R affine grid,

\[
q_j=q_0+aj,
\qquad
r_k=c+ak,
\qquad
L_{j,k}=B_0+q_0k+cj+ajk.
\tag{576.14}
\]

Equivalently,

\[
L_{j,k}=B_j+q_jk=C_k+r_kj.
\tag{576.15}
\]

Suppose `ell` is one of the two physical prime factors of `L_{j,k}`.

Fix `(a,c,j,ell)`. On the unit face

\[
(q_j,L_{j,k})=1,
\]

we have `(ell,q_j)=1`, so

\[
B_j+q_jk\equiv0\pmod\ell
\]

selects one residue class of `k mod ell`. By (576.2),

\[
\ell>K^2N^{\eta}>K.
\]

Therefore:

\[
\boxed{
\text{for fixed }(a,c,j,\ell),\text{ there is at most one physical }k.
}
\tag{576.16}
\]

This validates G563's row-wise sparsity and applies equally whether `ell` is the `P`-prime or the `T_1`-prime.

---

## 4. Literal column statement requires repair

For fixed `(a,c,k,ell)`, the relevant congruence is instead

\[
C_k+r_kj\equiv0\pmod\ell.
\tag{576.17}
\]

If

\[
\ell\nmid r_k,
\]

there is one residue class modulo `ell`, and since `ell>K`, at most one physical `j`.

But if

\[
\ell\mid r_k,
\]

there need not be uniqueness. If also `ell|L_{j,k}`, then from

\[
aL_{j,k}-q_jr_k=N
\]

we obtain

\[
\boxed{\ell\mid N.}
\tag{576.18}
\]

An entire column can then carry the factor `ell`.

### Exact finite witness

Take

\[
a=3,\qquad r=11,\qquad N=22,\qquad q_0=1,\qquad b_0=11.
\]

Then

\[
3(b_0+jr)-(q_0+3j)r=22
\]

for every `j`. With `ell=11` and a box of length `K=3`,

\[
\ell=11>K^2=9,
\]

but

\[
11\mid b_0+jr
\]

for every `j`, while for example `q_0=1` and `q_2=7` are not divisible by 11. Thus the literal implication

> `ell>K^2` therefore fixing `k,ell` leaves at most one `j`

is false.

This finite witness is diagnostic algebra, not a counterexample to any Goldbach theorem.

### Why the repair is still sparse

On the primitive face `(a,r)=1`, write

\[
r_k=c+ak,\qquad(c,a)=1.
\]

For a fixed target prime `ell`:

- if `ell|a`, then `ell\nmid c`, hence `ell\nmid r_k` for every `k`;
- if `ell\nmid a`, then `ell|r_k` selects one residue class of `k mod ell`, hence at most one physical `k` because `ell>K`.

Therefore:

\[
\boxed{
\text{the only possible full-}j\text{ exceptional column is target-forced and there is at most one such }k\text{ per }(a,c,\ell).
}
\tag{576.19}
\]

So the correct one-prime-opening conclusion is not "one point in every row and column". It is:

> every ordinary row/column is a one-incidence fiber; the only multi-`j` column is an explicitly target-forced `ell|N` column, of which there are only `O(1)` target-prime choices and at most one `k` per choice.

This is enough to preserve G563's structural conclusion that opening one prime does not reveal a long generic prime arithmetic progression.

---

## 5. Nonunit overlap is exactly target-forced

Now consider the actual component

\[
(q_j,L_{j,k})>1.
\]

Let `ell` be a common prime. Because

\[
L_{j,k}=p t_1
\]

on the true semiprime coefficient, `ell` is one of the two physical prime factors. The determinant gives immediately

\[
\boxed{
ell\mid q_j,\ \ell\mid L_{j,k}\quad\Longrightarrow\quad \ell\mid N.}
\tag{576.20}
\]

No averaging over `N` is used. This is a pointwise divisibility consequence for the fixed adversarial target.

Every such `ell` lies in a fixed-positive-power prime window. Consequently the fixed integer `N` has only `O(1)` possible such prime divisors: if all are at least `N^c`, their number is at most `1/c`.

---

## 6. Primitive `(a,r)=1` overlap mean square

At the hostile top `R\asymp Q`, the outer `(a,c,k)` family has size

\[
\asymp AR,
\]

and the `j`-length is `K`. The ordinary diagonal scale is

\[
\boxed{D_1\asymp ARK.}
\tag{576.21}
\]

Fix one target prime `ell` from (576.20).

### 6.1 `ell\nmid a`

Then

\[
q_0+aj\equiv0\pmod\ell
\]

selects one residue of `j mod ell`. Since `ell>K`, each outer state contains at most one overlap `j`. Therefore

\[
\boxed{
\mathcal M_{\rm ov}^{(\ell\nmid a)}
\ll AR N^{o(1)}.
}
\tag{576.22}
\]

This lies below the diagonal by a factor `K`.

### 6.2 `ell\mid a`

The number of `a\asymp A` divisible by `ell` is

\[
\ll A/\ell.
\]

The `+1` issue is harmless because (576.12) gives `A/ell` a fixed positive power for either physical prime window.

Paying the entire inner `j`-sum trivially gives

\[
\mathcal M_{\rm ov}^{(\ell\mid a)}
\ll
\frac A\ell\,R K^2 N^{o(1)}.
\tag{576.23}
\]

By (576.2),

\[
\ell/K^2\ge N^{1/12+\eta}
\]

in the worst prime window, so

\[
\boxed{
\mathcal M_{\rm ov}^{(\ell\mid a)}
\ll AR N^{-\eta'}.
}
\tag{576.24}
\]

for some fixed `eta'>0` on the compact cell.

After the `O(1)` target-prime choices,

\[
\boxed{
\mathcal M_{(q,L)>1,e=1}
\ll AR N^{o(1)}.
}
\tag{576.25}
\]

Thus G563's primitive mean-square scale is correct.

On a fixed-power `K=N^{\kappa+o(1)}` cell with `kappa>0`, (576.25) is a fixed-power saving relative to `ARK`. If `K` is merely subpower, it remains below diagonal by `1/K` but that is not automatically an `N^{-eta}` saving. This scope distinction should be retained explicitly.

---

## 7. Restore every gcd fiber

G563 explicitly left `(a,r)>1` as inherited descent bookkeeping. G576 performs the hostile restoration using the independently certified G560 geometry.

Let

\[
e=(a,r),
\qquad a=ea_0,
\qquad r=er_0,
\qquad N=eN_0,
\qquad(a_0,r_0)=1.
\tag{576.26}
\]

Solvability forces `e|N`, and the reduced determinant is

\[
a_0L-qr_0=N_0.
\tag{576.27}
\]

At `R\asymp Q`, G560 gives:

\[
\boxed{
\#\text{outer states}\asymp AR/e^2,
\qquad
J_e\asymp Ke,
\qquad
K_{R,e}\asymp K.
}
\tag{576.28}
\]

Hence the layer diagonal and trivial second moment are

\[
\boxed{
D_e\asymp \frac{ARK}{e},
\qquad
T_e\asymp ARK^2.
}
\tag{576.29}
\]

The common-prime implication (576.20) remains exact before or after descent. In reduced coordinates, if `ell|q,L` then in fact `ell|N_0` whenever `ell` is coprime to the removed factor in the obvious way; the weaker global conclusion `ell|N` is enough for counting.

### Correct split after descent

The progression step is now `a_0`, not the physical `a=e a_0`. Therefore the correct degeneracy split is

\[
\boxed{\ell\mid a_0\quad\text{versus}\quad \ell\nmid a_0,}
\tag{576.30}
\]

not literally `ell|a` versus `ell\nmid a`. If `ell|e` but `ell\nmid a_0`, the `q`-progression still moves invertibly modulo `ell`.

This is another bookkeeping repair needed for whole-family promotion.

---

## 8. Small gcd layers: overlap is below the layer diagonal

Fix a compact strict cell. From (576.2) choose `d>0` such that

\[
\min(P,T_1)\ge K^2N^d.
\tag{576.31}
\]

From (576.13) choose `g>0` such that

\[
A/K\ge N^g.
\tag{576.32}
\]

Choose a fixed

\[
0<\theta<\min(d/4,g/4).
\tag{576.33}
\]

Consider `e<=N^theta`. Then every physical overlap prime satisfies

\[
\ell>K e
\]

with fixed margin.

### 8.1 `ell\nmid a_0`

There is at most one `j` in the length `Ke` progression. Hence

\[
\boxed{
\mathcal M_{e,\rm ov}^{(\ell\nmid a_0)}
\ll \frac{AR}{e^2}N^{o(1)}.
}
\tag{576.34}
\]

Relative to (576.29),

\[
\frac{\mathcal M_{e,\rm ov}^{(\ell\nmid a_0)}}{D_e}
\ll\frac1{Ke}N^{o(1)}.
\tag{576.35}
\]

Thus it is below the diagonal on every layer, and is fixed-power below it on a fixed-power `K` cell.

### 8.2 `ell\mid a_0`

The number of reduced `a_0\asymp A/e` divisible by `ell` is

\[
\ll A/(e\ell)+1.
\]

Paying all `Ke` inner `j` values gives

\[
\begin{aligned}
\mathcal M_{e,\rm ov}^{(\ell\mid a_0)}
&\ll
\left(\frac{A}{e\ell}+1\right)
\frac Ae\,K\,(Ke)^2N^{o(1)}\\
&\ll
\boxed{
\frac{ARK^2}{\ell}+AK^3e
}
N^{o(1)}.
\end{aligned}
\tag{576.36}
\]

Divide by `D_e=ARK/e`. The two ratios are

\[
\frac{eK}{\ell}
\le N^{\theta-d+o(1)},
\tag{576.37}
\]

and

\[
\frac{Ke^2}{A}
=\frac{e^2}{A/K}
\le N^{2\theta-g+o(1)}.
\tag{576.38}
\]

Both are fixed-power small by (576.33).

Therefore every small critical gcd layer has its nonunit overlap strictly below its own diagonal.

---

## 9. Large gcd layers need no overlap theorem

For

\[
e>N^\theta,
\]

Route244/G560 already gives the complete physical layer an explicit factor

\[
1/e\le N^{-\theta}.
\]

Thus the **whole gcd layer** is deterministically fixed-power subcritical before any affine mean-square theorem is invoked.

It would be logically backwards to insist on proving a separate uniform overlap mean-square bound on a layer already deleted in its entirety.

Combining Sections 8 and 9 restores the nonunit-overlap reduction through the full gcd family without hiding a polynomial restoration cost.

---

## 10. Target-forced column exception on gcd layers

The column repair from Section 4 also descends exactly.

Write

\[
r_0=c_0+a_0k,
\qquad(c_0,a_0)=1.
\]

For an opened prime `ell`:

- if `ell\nmid r_0`, fixing `k,ell` gives at most one `j` modulo `ell` once `ell>Ke` on the small-e layers;
- if `ell|r_0` and `ell|L`, then the reduced determinant forces the corresponding target divisibility; globally `ell|N`;
- if `ell|a_0`, then `(c_0,a_0)=1` prevents `ell|r_0`;
- if `ell\nmid a_0`, the condition `ell|r_0` selects at most one physical `k` because `ell>K`.

So the corrected sparse-column statement is uniform across the entire hard small-gcd family.

---

## 11. What is and is not deleted

The audit does **not** silently remove neighboring arithmetic layers.

- `Delta=0` remains the ordinary affine mean-square diagonal.
- `(q,L)>1` is the target-forced component certified above.
- proper prime powers of `q` vanish because `mu(q)=0` there.
- the internal semiprime collision `p=t_1` is **not** deleted merely by this argument; it remains in the unit coefficient unless it also shares a prime with `q`.
- target-divisor columns `ell|r_k,N` created when opening one prime are not the same as `(q,L)>1`; they are a separate sparse exception to the literal one-`j` statement.
- large gcd layers are deleted as complete physical components by `1/e`, not by pretending their affine moment is the primitive one.
- fixed adversarial `N` is preserved throughout; all appearances of target divisors are pointwise consequences of the determinant.

---

## 12. Scalar Möbius BDH status

G576 does not use scalar Möbius BDH as a proof input.

G563's contextual conclusion remains the appropriate one: replacing the semiprime coefficient by a scalar exposes a standard Möbius progression variance, but the checked classical/modern inputs discussed there do not supply the fixed `K^{-delta}` strength needed for the full high-R affine problem. Whether that contextual theorem comparison can be sharpened is irrelevant to the factor-size and nonunit component certification here.

Accordingly no external BDH theorem is re-promoted by G576, and no literature-dependent analytic estimate enters the positive proof above.

---

## 13. Exact checker

`outputs/G576/checker.py` verifies:

- exact rational vertices of the closed M1 polytope;
- the global infima `1/6` and `1/12`;
- the compact-cell identities (576.9)--(576.10);
- `A/P=T_1/K^2` and `A/T_1=P/K^2`;
- a literal finite counter-witness to unqualified one-`j` uniqueness;
- the unit-face one-`k` statement;
- G560's fixed-`e` outer/diagonal/trivial count algebra;
- target forcing of every common `q`--`L` prime.

Current preserved output:

```text
full M1 polytope vertices: 4
inf log_N(P/K^2)=1/6: PASS
inf log_N(T1/K^2)=1/12: PASS
exact compact-cell margin identities: PASS
A/P=T1/K^2 and A/T1=P/K^2: PASS
literal one-j claim needs target-forced r-overlap split: REPAIR WITNESS PASS
row one-k unit-face claim: PASS
gcd e-layer outer/diagonal/trivial count algebra: PASS
common q-L prime is target-forced on every gcd fiber: PASS
```

Finite computation is used only to validate exact algebra/bookkeeping; it is not proof of an infinite analytic estimate.

---

## 14. Source ledger

Project inputs used:

- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3`;
- `tasks/G576.md`, SHA-256 `8F7C6074F8CD2EA0A77597675967DB2A9FBEC97495132D129DB29AAD2C9EC666`;
- Route244, SHA-256 `02BCCFC0D6D082E06C55A4E7AD0DEBE6159D787E2C27CC91BC4F44001C4FE6D1`;
- Route162, used only to make the whole M1 polytope explicit, SHA-256 `F59E827CE58928B8C8F1CD55132967BEEEED5D185DB73386BAACCD4CC1757A5D`;
- G513 RESULT, SHA-256 `C7EE4DB874A8F0065CB7AFB6451ED00255FAF8E5DA09D8602E2ECF405BB41065`;
- G549 RESULT, SHA-256 `4F2038A59BC0C364CAC8F5D8AC2AF47FF9CC9D3B3F44A5E0B0D83FF6092A4DB3`;
- G560 RESULT, SHA-256 `0328C4CE3030C1B6D6717D94553CA39A7745D7C96142E6FEF66DA15BB93194E9`;
- G563 task, SHA-256 `FB5570F9B99616F8750543BFBEF322030F67F1582D08FD6F549BA372510C53A4`;
- G563 RESULT, SHA-256 `584A9B3E454E69F7D3DEFA759B10C93EE956BCBA56C5F4DC1D016CA558A6BD36`;
- G563 TRACE, SHA-256 `57B5113656DA09D3E42AEBE9BE8ABE9072AF6E8FF5C2D4897ECD4D1FA8B0C0BF`.

No external theorem is used positively in the G576 proof. The statements certified here are algebraic/exponent/counting consequences of the hostile-certified project geometry.

---

## 15. Final classification

| Claim | G576 verdict |
|---|---|
| `P/K^2 >= N^(1/6+eta)` | **PASS**, but replace G563 one-face proof by full-polytope proof |
| `T1/K^2 >= N^(1/12+eta)` | **PASS**, same repair |
| either opened prime is larger than K-box area | **PASS** |
| fixed `j`, opened prime gives at most one `k` on unit face | **PASS** |
| fixed `k`, opened prime always gives at most one `j` | **REPAIR** — false when `ell|r_k`; split target-forced column |
| target-forced column is sparse | **PASS** — `ell|N`, at most one exceptional `k` per `(a,c,ell)` |
| common prime of `q_j` and `L_jk` divides N | **PASS / exact** |
| primitive nonunit mean square | **PASS**, `<< AR N^o` |
| primitive nonunit scale below diagonal | **PASS**, factor `1/K` |
| fixed-power negligibility on fixed-power K cells | **PASS** |
| same `N^{-eta}` statement on subpower K collar | **NOT CLAIMED** |
| gcd fibers restored | **PASS WITH REPAIR** using reduced split `ell|a0`/`ell∤a0`; large e deleted whole |
| scalar Möbius BDH | **CONTEXT ONLY / NOT A PROOF INPUT** |
| full high-R affine `ARK^(2-delta)` theorem | **OPEN** |
| M1 | **OPEN** |
| Goldbach | **OPEN** |

## Parent-facing promotion statement

A source-safe promotion is:

> On every compact fixed-power strict-M1 high-R cell, the true semiprime factors satisfy `P/K^2 >= N^(1/6+eta_P)` and `T1/K^2 >= N^(1/12+eta_T)` uniformly over the full hostile polytope. Opening one factor therefore produces a sparse `K x K` incidence: unit rows have at most one hit, unit columns have at most one hit except for explicitly separated target-forced columns `ell|r_k,N`, of which there is at most one `k` per target prime. The component `(q_j,L_jk)>1` is target-forced and has mean square below the appropriate diagonal on every hard small-gcd layer; large gcd layers are already deterministically subcritical. Hence the hard analytic successor may be restricted to the genuine unit face after these component deletions. No fixed-K-power estimate for the remaining centered weighted affine mean square is proved.

**Goldbach remains OPEN.**
