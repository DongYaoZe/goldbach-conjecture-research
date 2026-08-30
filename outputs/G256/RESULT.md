# G256 RESULT — no-loop certificate for Route117 × Route118 cross-coordinate attacks

Date: 2026-08-30  
Durable child: `goldbach-g256-260830`  
Logical session: `s_d1b843dd6f71a1001ac36f10`

## Verdict

**No genuinely new cross-coordinate deletion follows from simply combining Route117 and Route118.** There is one legal hybrid splice: apply Route117's transformed Type-I deletion to the isolated `q=1` atom of Route118, and leave Route118's `q>R` correction band in its own certified coordinates. This gives a formally narrower theorem-facing representation, but it is exactly the already-known Route117 gain on `q=1`; it is **not** a new selector-derived reduction and it does not produce a smaller residual in the original common support with unchanged signs/endpoints.

Every naive stronger claim falls into one of two loops:

1. complementary-divisor reassembly returns the reflected prime--Möbius face `Lambda ⊕ mu`, and adding the selector correction returns `Lambda ⊕ nu_R`;
2. trying to intersect Route117's transformed cutoff with Route118's `q>R` actual-modulus cutoff changes coordinates in a noncommuting way and requires a new gcd-sensitive estimate not supplied by either existing Möbius-BV argument.

Thus the current centered obstruction remains a fixed-target two-sign affine/prime-selector face. **Goldbach remains OPEN.**

---

## 1. Exact map: Route118 `q=1` is Route111

Route118 expands
\[
S_q(N)=\sum_{dk+qm=N}\mu(d)\mu(m)\log k.
\]
At `q=1`,
\[
S_1(N)=\sum_{dk+m=N}\mu(d)\mu(m)\log k.
\tag{1}
\]
After the q=1 Möbius-BV Type-I deletion, its hard part is
\[
T_1(N)=
\sum_{dk+m=N\atop d>D_1}\mu(d)\mu(m)\log k,
\qquad
D_1=N^{1/2}L^{-B_1}.
\tag{2}
\]
Route111's residual is
\[
\mathcal R_Q(N)=
\sum_{b\ge2}(\log b)
\sum_{Q<a<(N-R)/b}\mu(a)\mu(N-ab),
\qquad
Q=N^{1/2}L^{-B_0}.
\tag{3}
\]
The exact variable identification is
\[
\boxed{d=a,\qquad k=b,\qquad m=y=N-ab.}
\tag{4}
\]
`k=1`/`b=1` has zero logarithmic weight. The only discrepancies are:

- the fixed logarithmic BV exponents `B_0,B_1`, which may be aligned by choosing a common larger exponent;
- Route111's inherited `m=y>R` endpoint, whose complementary `m<=R` contribution is subpower and negligible at every fixed logarithmic scale.

Therefore Route111 and the hard `q=1` Route118 slice are the same theorem-scale object, not two independent obstructions.

---

## 2. Complementary divisor identity gives an exact loop

Let
\[
F_Q(x):=\sum_{a\mid x\atop a>Q}\mu(a)\log(x/a).
\]
Since
\[
\Lambda(x)=\sum_{a\mid x}\mu(a)\log(x/a),
\]
we have exactly
\[
\boxed{
F_Q(x)=\Lambda(x)-
\sum_{a\mid x\atop a\le Q}\mu(a)\log(x/a).
}
\tag{5}
\]
Hence
\[
\sum_{x+y=N}F_Q(x)\mu(y)
=
\sum_{x+y=N}\Lambda(x)\mu(y)
-
\sum_{a\le Q}\mu(a)
\sum_{ab+y=N}(\log b)\mu(y).
\tag{6}
\]
The second term is precisely a one-Möbius progression range with modulus `a<=Q`; the source-checked Murty--Vatwani Proposition 3 (Siebert--Wolke) is maximal over endpoints and **all** residue classes, so this is the already-certified arbitrary-log-small collar.

Thus
\[
\boxed{
\mathcal R_Q(N)
=(\Lambda\oplus\mu)(N)+O_A(NL^{-A})
}
\tag{7}
\]
(up to the harmless endpoint alignment).

So the proposed “easy complementary divisor” does not expose a second easy half. It simply converts the high-divisor centered residual back into the reflected prime--Möbius face `S_1`.

Applying the selector projection afterward gives
\[
(\Lambda\oplus\nu_R)(N)
=\sum_q c_R(q)S_q(N),
\tag{8}
\]
which is exactly Route118. This is a closed algebraic loop, not a gain.

---

## 3. Route117's deletion is not an original-cell support restriction

On the q=1 hard slice, write `a=rs` and use, for `a>1`,
\[
\mu(a)=-\sum_{rs=a\atop s\ge2}\mu(r).
\tag{9}
\]
Then
\[
T_1(N)=
-\sum_{rs>Q\atop rsk+m=N}
\mu(r)\mu(m)\log k,
\qquad s\ge2.
\tag{10}
\]
Route117 applies maximal Möbius-BV after fixing `(r,k)` and varying `s`, deleting
\[
rk\le H,
\qquad H=N^{1/2}L^{-B_*},
\tag{11}
\]
while retaining the inherited `rs>Q` and physical additive endpoint. Thus its certified survivor is
\[
\boxed{
T_{1,117}(N)=
-\sum_{rs>Q,\ rk>H\atop rsk+m=N}
\mu(r)\mu(m)\log k
}
\tag{12}
\]
plus arbitrary-log error.

However, for one original cell `(a,k,m)`, the surviving Route117 coefficient is
\[
C_H(a,k):=
-\sum_{r\mid a\atop a/r\ge2,\ rk>H}\mu(r).
\tag{13}
\]
This is generally **not** `mu(a)` times a `0/1` indicator. Indeed, splitting low/high transformed representations gives exactly
\[
C_H(a,k)
-
\sum_{r\mid a\atop a/r\ge2,\ rk\le H}\mu(r)
=\mu(a).
\tag{14}
\]
For a finite algebraic example, at `H=10`, `(a,k)=(30,2)` has
\[
\mu(30)=-1,
\qquad C_{10}(30,2)=-3.
\]
So the transformed survivor cannot be pulled back to a same-sign subset of original `(a,k,m)` cells.

This is the exact reason one may not say “Route118 leaves these original cells and Route117 deletes another subset of the same cells.” Route117 deletes **representations of the coefficient** after a Möbius divisor expansion.

---

## 4. Selector projection: what is exact and what it cannot cancel

Route118 has
\[
\nu_R=c_R*\mu,
\qquad
c_R(q)=1_{P^+(q)\le R}
\sum_{s\mid q\atop s\le R}\mu(s).
\tag{15}
\]
Thus
\[
c_R(1)=1,
\qquad c_R(q)=0\ (2\le q\le R),
\tag{16}
\]
and every nonzero correction coefficient obeys
\[
q>R,\qquad P^+(q)\le R,\qquad \operatorname{rad}(q)>R.
\tag{17}
\]
For a fixed additive share `y`,
\[
\boxed{
\sum_{q\mid y}c_R(q)\mu(y/q)=\nu_R(y).
}
\tag{18}
\]
Consequently:

- if `s_R(y)<=R`, no nonzero `q>1` correction can divide `y`; the q=1 term is exactly isolated;
- if `s_R(y)>R`, the full q>R band cancels q=1 coefficientwise before analytic deletion.

Hence the q>R band is the exclusion projector for selector-disallowed shares. It gives no same-share cancellation against q=1 on the hard retained support.

This does not rule out global cancellation across different shares, but it forbids treating the selector band as a free local cancellation resource for Route117's q=1 survivor.

---

## 5. The algebraic transformations commute; the analytic deletions do not

Before imposing any Type-I cutoff, one may expand both Möbius coordinates. Since they act on independent variables, the two exact identities commute:

\[
\mu(d)
\longrightarrow
-\sum_{rs=d,\ s\ge2}\mu(r),
\qquad
\nu_R(y)
\longrightarrow
\sum_{qm=y}c_R(q)\mu(m).
\]
This gives the common exact five-variable expression
\[
\boxed{
-\sum_{r,s,k,q,m\atop rsk+qm=N}
 c_R(q)\mu(r)\mu(m)\log k,
\qquad s\ge2.
}
\tag{19}
\]
So there is no algebraic contradiction in putting Routes117 and 118 in one coordinate system.

The problem is analytic truncation.

Route118's direct Möbius-BV modulus is
\[
A:=\frac d{(d,q)}.
\]
After `d=rs`,
\[
\boxed{A=\frac{rs}{(rs,q)}.}
\tag{20}
\]
A Route117-style transformed progression, fixing `(q,r,k)` and varying `s`, has natural modulus
\[
\boxed{B=\frac{rk}{(rk,q)}.}
\tag{21}
\]
To delete the B-small range **inside** the already-retained Route118 sector one would need to estimate the B-small sum subject to
\[
\frac{rs}{(rs,q)}>D_q.
\tag{22}
\]
For `q>1`, (22) is not generally an interval in `s`; it jumps with `(s,q)`. For example, with the selector-supported toy value `R=5,q=6,c_R(6)=-1`, `r=1`, and threshold `D=2`, the quantity `s/(s,6)` alternately falls below and above the threshold as `s` varies. The single-interval progression argument used by Route117 at q=1 is therefore unavailable verbatim.

Splitting all gcd classes might conceivably lead to a new proof, but that is **new work**: it introduces additional congruence/divisor structure and is not a consequence of either existing Type-I theorem.

Equally importantly, two signed estimates
\[
\text{“A-small is small”},\qquad
\text{“B-small is small”}
\]
do not imply that their union is small. One must control the overlap or prove the second estimate after conditioning on A-large. Existing Routes117/118 do not do this for q>R.

Therefore the two analytic projectors do not currently commute.

---

## 6. The only genuinely compatible pair of deletions

There is one valid sequential intersection, already contained in Route117:

1. on q=1, remove the original divisor collar `a=rs<=Q` by the Route111/Route118 Möbius-BV theorem;
2. in the inherited `rs>Q` residual, expand `mu(rs)` and remove the transformed range `rk<=H` by Route117.

The resulting q=1 survivor is exactly (12). No signs or physical endpoints are changed.

Because Route118 separates the selector support into the atom q=1 and the band q>R, one may splice this into Route118 to obtain the legal hybrid
\[
\boxed{
\begin{aligned}
(\Lambda\oplus\nu_R)(N)
&=T_{1,117}(N)\\
&\quad+
\sum_{q\in\mathcal B_R}c_R(q)
\sum_{dk+qm=N\atop d/(d,q)>D_q}
\mu(d)\mu(m)\log k
+O_A(NL^{-A}),
\end{aligned}
}
\tag{23}
\]
where
\[
\mathcal B_R=
\{R<q\le Q_A:P^+(q)\le R,\ \operatorname{rad}(q)>R\}.
\tag{24}
\]
This is a valid theorem-facing sharpening of Route118's displayed q=1 term.

But it is **not a new cross-coordinate breakthrough**. It simply substitutes Route117's already-certified q=1 representation into Route118's disjoint q-decomposition. Reassembling Route117's deleted and surviving proper-divisor representations returns the q=1 prime--Möbius/Route111 face, while reassembling the q-band returns the selector `nu_R`.

---

## 7. Exact commuting-diagram / no-free-lunch certificate

At theorem scale, the relevant diagram is

```text
Route111 high-divisor centered residual
        |  complement high/low divisors
        |  low part = Möbius-BV error
        v
q=1 reflected prime-Möbius face S_1
        |  selector expansion nu_R = c_R * mu
        v
Route118 signed q-aggregate  sum_q c_R(q) S_q
        |  reassemble q | y
        v
Lambda ⊕ nu_R
```

Independently, on the q=1 branch,

```text
Route111 / q=1 hard divisor a>Q
        |  mu(a) proper-divisor expansion a=rs
        v
Route117 representation sum
        |  transformed BV deletes rk<=H
        v
Route117 survivor rs>Q, rk>H
```

The first diagram is an algebraic loop modulo already-proved one-Möbius BV errors. The second is a legal representation-level refinement, but its survivor has divisor-sum coefficients when pulled back to `(a,k,m)`, not the original signs times a smaller support indicator.

Therefore no composition of the currently certified arrows yields a new original-coordinate projector that simultaneously enforces the Route118 and Route117 survivor inequalities.

A genuinely new advance would need, for example, a theorem controlling the common-coordinate q>R sum with both gcd-sensitive conditions (20)--(21), or some nonlocal cancellation in the single fixed selector aggregate. Neither is supplied by the present routes.

---

## 8. Classification

- exact map `q=1 Route118 <-> Route111`: **PROVED**;
- endpoint/BV-exponent mismatch changes the hard object: **NO; theorem-controlled**;
- complementary high-divisor identity yields a new easy residual: **NO; it restores `Lambda ⊕ mu`**;
- Route117 transformed deletion is a 0/1 deletion of original Route111 cells: **NO; REFUTED algebraically**;
- Route117 proper-divisor expansion and Route118 selector expansion commute before cutoffs: **YES, exact**;
- Route117 and Route118 analytic Type-I truncations commute for q>R: **NO theorem; naive claim invalid**;
- direct q=1 collar plus Route117 transformed deletion are compatible: **YES, already certified by Route117**;
- legal hybrid replacing only Route118's q=1 atom by Route117's survivor: **YES**;
- this hybrid supplies a new selector-based cancellation mechanism: **NO**;
- existing routes give a strictly smaller residual in the original common support with unchanged signs/endpoints: **NO**;
- a new gcd-sensitive q>R cross-deletion might exist with additional work: **OPEN**;
- Goldbach conjecture: **OPEN**.

## Bottom line

The apparent opportunity to “stack” Route117 and Route118 is mostly a coordinate illusion. The q=1 slice really is the Route111 affine two-Möbius residual; complementary divisor identities merely turn it back into the reflected prime--Möbius face. Route117 can further delete a transformed Type-I region on that atom, but it does so after redistributing each original Möbius coefficient among proper-divisor representations. Route118's q>R band, meanwhile, is the selector projector and is absent on retained shares.

So the strongest safe combined statement is the hybrid formula (23). It is useful bookkeeping, but it does not reduce the invariant hard core beyond the already-certified individual routes. Any stronger intersection for q>R requires a new theorem rather than a recombination of existing ones.

**Goldbach remains OPEN.**
