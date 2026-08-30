# G310 TRACE — joint q-b aggregate / two-dimensional reciprocity

Date: 2026-08-30
Role: independent child exploration
Durable task: `goldbach-g310-260830`
Logical session: `s_f9230dd0969ed4ed373e9b3e`

## 0. Discipline and sources

Read independently:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G310.md`;
- parent synthesis Routes116–126.

No sibling `RESULT.md` or `TRACE.md` was read. The new argument below does not invoke any external theorem. It uses only exact algebra/elementary counting plus the already-parent-certified Route118 facts that the selector q-tail may be truncated at
\[
Q=Q_A=\exp(O_A((\log\log N)^4))=N^{o(1)}
\]
with arbitrary-log error, and that the q=1 post-BV survivor has
\[
d>Q_0:=N^{1/2}(\log N)^{-B}.
\]
Those are treated as inherited parent context, as permitted by the task packet.

Repository baseline before writing: `outputs/G310` was absent; the shared repository already had hundreds of concurrent dirty/untracked paths, so scope validation must be path-local.

## 1. Exact object and first attempted organization

Before the Route118 Type-I deletion, expand `Lambda=mu*log` in the reflected selector face:
\[
\mathcal P_R(N)
=\sum_{q\ge1}c_R(q)
\sum_{db+qm=N}\mu(d)\mu(m)\log b.
\tag{T1}
\]
All variables are positive integers. The task asks whether keeping **both** q and b unresolved can create a genuine two-dimensional averaging family.

The basic equation is
\[
\boxed{db+qm=N.}
\tag{T2}
\]
It is useful to package a solution as
\[
M=\begin{pmatrix}b&q\\m&-d\end{pmatrix},
\qquad \det M=-N.
\tag{T3}
\]
So the proposed “determinant coordinates” are exact, but the determinant surface has a rigid row-fiber geometry.

## 2. Top-row gcd extraction: the determinant fiber is rank one

Fix `(q,b)` and set
\[
g=(q,b).
\]
Equation (T2) has a solution only if `g|N`. When `g|N`, write
\[
q=gQ,\qquad b=gB,\qquad N=gK,
\qquad (B,Q)=1.
\tag{T4}
\]
Then
\[
Bd+Qm=K.
\tag{T5}
\]
Choose integers `r,s` with
\[
Bs-Qr=1.
\tag{T6}
\]
Every integral solution is exactly
\[
\boxed{
 d=Ks-Qt,\qquad m=Bt-Kr,
\qquad t\in\mathbb Z.
}
\tag{T7}
\]
Equivalently, for the primitive top row `v=(B,Q)` and Bezout row `u=(r,s)` with `det(v,u)=1`, the bottom row is
\[
(m,-d)=t(B,Q)-K(r,s).
\tag{T8}
\]
Thus fixing the entire joint pair `(q,b)` leaves a **one-dimensional**, not two-dimensional, fiber.

The positivity conditions are exact:
\[
Kr/B<t<Ks/Q.
\tag{T9}
\]
The interval length is
\[
\frac{Ks}{Q}-\frac{Kr}{B}
=\frac{K(Bs-Qr)}{BQ}
=\frac{K}{BQ}
=\frac{Ng}{bq}.
\tag{T10}
\]
Hence the number of positive `(d,m)` solutions is at most
\[
1+\frac{Ng}{bq}.
\tag{T11}
\]

### Consequence for “double Poisson”

For any smooth test `F`, the exact fiber sum is already
\[
\sum_{db+qm=N}F(d,m)
=\sum_{t\in\mathbb Z}F(Ks-Qt,Bt-Kr),
\tag{T12}
\]
with the positivity/endpoints inserted as required. If Poisson is legal after whatever arithmetic decomposition is used, it is **one-dimensional Poisson in t**:
\[
\sum_{h\in\mathbb Z}
\int_{\mathbb R}F(Ks-Qx,Bx-Kr)e(-hx)\,dx.
\tag{T13}
\]
There is only one genuine dual integer `h`. A purported pair of independent dual frequencies from “double Poisson in d and m” is redundant once the exact determinant constraint is restored.

The zero mode `h=0` is present in (T13) and carries no reciprocal oscillation. It cannot be silently discarded. This mirrors the zero-mode issue in Route125.

With Möbius weights, (T7) becomes the one-parameter affine two-sign correlation
\[
\mu(Ks-Qt)\mu(Bt-Kr),
\tag{T14}
\]
so determinant normalization has not removed the master difficulty; it has written it as two affine forms in one parameter.

The diagnostic top row `(b,q)=(2,1)` gives `(B,Q)=(2,1)` and recovers the fixed-target `b=2`, `q=1` two-Möbius slice after a harmless translation of `t`.

## 3. Reverse organization: fixed bottom row gives only a rank-one q-b AP

To give the joint q-b idea its strongest chance, next fix `(d,m)` and sum q and b together.

Let
\[
h=(d,m).
\]
Any solution forces `h|N`. Write
\[
d=hD,\qquad m=hM,\qquad N=hK,
\qquad (D,M)=1.
\tag{T15}
\]
Then the top row satisfies
\[
Db+Mq=K.
\tag{T16}
\]
Because `(D,M)=1`, q lies in one residue class modulo D:
\[
\boxed{
q\equiv K\overline M\pmod D,
\qquad b=(K-Mq)/D.
}
\tag{T17}
\]
If `(q,b)` and `(q',b')` are consecutive positive solutions, then exactly
\[
q'-q=D,\qquad b'-b=-M.
\tag{T18}
\]
Thus the **joint q-b family is itself rank one**.

After Route118 truncation `1<=q<=Q`, its cardinality is bounded by
\[
\boxed{
\#\{(q,b):Db+Mq=K,\ 1\le q\le Q,\ b>0\}
\le 1+Q/D.
}
\tag{T19}
\]
This bound even counts q for which `c_R(q)=0`, so it is stronger than needed.

## 4. New quantitative obstruction: the hard q=1 slice is almost entirely singleton under joint q-b variation

Take a q=1 term of the post-BV hard slice. Then
\[
m=N-db,
\qquad d>Q_0=N^{1/2}L^{-B},
\qquad L=\log N.
\tag{T20}
\]
For this term
\[
(d,m)=(d,N-db)=(d,N),
\tag{T21}
\]
so the reduced bottom-row modulus in (T17) is exactly
\[
\boxed{D=d/(d,N).}
\tag{T22}
\]
If
\[
D>Q,
\tag{T23}
\]
then the interval `1<=q<=Q` contains at most one q in the residue class (T17). Since q=1 is already one solution, the entire truncated joint q-b fiber is exactly
\[
\boxed{\{(q,b)\} = \{(1,b)\}.}
\tag{T24}
\]
So q and b cannot jointly average this term with any other selector q or slope b at fixed `(d,m)`.

It remains to bound the exceptional hard q=1 terms with
\[
D=d/(d,N)\le Q.
\tag{T25}
\]
Set `u=(d,N)`, so `u|N` and `d=uD`. Since `d>Q_0` and `D<=Q`,
\[
u>Q_0/Q.
\tag{T26}
\]
Taking absolute values **only on this exceptional set**, its complete log-weight is at most
\[
\begin{aligned}
E
&:=\sum_{\substack{d>Q_0\\ d/(d,N)\le Q}}
\sum_{1\le b<N/d}
|\mu(d)\mu(N-db)|\log b\\
&\le NL
\sum_{\substack{u\mid N\\u>Q_0/Q}}\frac1u
\sum_{D\le Q}\frac1D\\
&\le NL\,\frac{Q}{Q_0}\,\tau(N)(1+\log Q).
\end{aligned}
\tag{T27}
\]
Therefore
\[
\boxed{
E\ll N^{1/2}L^{B+1}Q\tau(N)(1+\log Q)
=N^{1/2+o(1)}.
}
\tag{T28}
\]
The last equality uses only the elementary facts `Q=N^{o(1)}` and `tau(N)=N^{o(1)}` (for example, for each fixed epsilon, `tau(N)<<_epsilon N^epsilon`, proved directly prime-power by prime-power). Hence, for every fixed `C`,
\[
E=O_C(NL^{-C})
\tag{T29}
\]
for sufficiently large N.

This is much stronger than the required `o(N/L)` scale.

### Fixed b=2 diagnostic

If b is fixed, especially `b=2`, the exceptional set is even smaller. The number of possible `d=uD` with `u|N` and `D<=Q` is at most `tau(N)Q=N^{o(1)}`. Thus the absolute exceptional contribution to the fixed `b=2` q=1 slice is
\[
O(\tau(N)Q)=N^{o(1)}.
\tag{T30}
\]
Outside that negligible large-gcd subset, every q=1,b=2 hard term is a singleton even in the full joint `(q,b)` fiber at fixed `(d,m)`.

This does **not** prove that the b=2 slice itself has a large value; it is a theorem-interface statement about the absence of the proposed averaging family.

## 5. Delta-symbol / additive Fourier attempt factorizes exactly

Before the q-dependent Type-I cutoff, a delta-symbol organization also fails to manufacture a joint q-b family.

Take an integer `M>2N`. Because on the positive support of (T1) both `db` and `qm` lie in `(0,N)`, equality may be detected exactly by finite additive Fourier inversion:
\[
1_{db+qm=N}
=\frac1M\sum_{r\bmod M}e\!\left(\frac{r(db+qm-N)}M\right).
\tag{T31}
\]
Substitution into (T1) gives
\[
\mathcal P_R(N)
=\frac1M\sum_{r\bmod M}e(-rN/M)A(r)B(r),
\tag{T32}
\]
where
\[
A(r)=\sum_{db<N}\mu(d)\log b\,e(rdb/M),
\tag{T33}
\]
\[
B(r)=\sum_{qm<N}c_R(q)\mu(m)e(rqm/M).
\tag{T34}
\]
But the two inner divisor sums recombine coefficientwise:
\[
A(r)=\sum_{x<N}\Lambda(x)e(rx/M),
\tag{T35}
\]
\[
B(r)=\sum_{y<N}\nu_R(y)e(ry/M).
\tag{T36}
\]
Thus the exact delta transform is simply the Fourier representation of
\[
(\Lambda\oplus\nu_R)(N).
\tag{T37}
\]
The q and b variables have **factorized into opposite sides** rather than becoming a common long modulus family. The additive zero mode `r=0` is included; no sign or endpoint was discarded.

After Route118 Type-I deletion the q-dependent survivor indicator prevents this clean factorization, but then Section 4 applies: on the nonnegligible q=1 hard part the truncated q-b fiber is already singleton at fixed bottom row.

This gives a useful dichotomy:

1. **before** the q-dependent deletion, delta/Fourier factorizes exactly back to the prime-selector face;
2. **after** the deletion, the q=1 hard mass has no nontrivial q-b fiber except for an arbitrary-log-negligible large-gcd subset.

## 6. Reciprocity interpretation

The primitive top-row parametrization has the simultaneous inverse congruences
\[
d\equiv K\overline B\pmod Q,
\qquad
m\equiv K\overline Q\pmod B.
\tag{T38}
\]
These may generate reciprocal phases after a legal Poisson step, but they are two descriptions of the **same t-fiber** (T7), not two independent averaging variables.

In particular:

- a modulus-Q reciprocal phase has `Q<=q<=N^{o(1)}` and disappears completely at q=1;
- a modulus-B phase can have dense `b`, but its coefficient still contains the two affine Möbius signs (T14) unless an additional identity creates a genuinely smooth variable;
- introducing such a new factor/smooth variable is exactly the kind of additional mechanism used in Routes124/125. Merely “keeping q and b unresolved” does not supply it.

Therefore the new result does not refute every conceivable global signed determinant-surface theorem. It refutes the claim that the **existing q-b coordinates by themselves** create a two-dimensional Poisson/reciprocity family.

## 7. What remains logically open

The full determinant-surface aggregate
\[
\sum_{\substack{b,q,d,m\ge1\\db+qm=N}}
c_R(q)\mu(d)\mu(m)\log b\,W
\tag{T39}
\]
could in principle exhibit cancellation between **different** bottom-row fibers and different top-row fibers, before any positive norm or ordinary localization. The singleton lemma does not rule out such global cross-fiber cancellation.

A theorem accomplishing that would be a genuinely new H3-type, non-localization-stable signed determinant-surface estimate. It cannot be justified merely by row-wise double Poisson, standard determinant normalization, or an exact additive delta expansion.

## 8. Finite exact checker

Created `outputs/G310/check_g310.py`.

The first deliberately brute-force version timed out because the top-row check used an unnecessary O(N^5) enumeration. It was replaced by an equivalent exact one-dimensional enumeration; no mathematical identity changed.

Successful run:

```text
four-variable reassembly cases: 148
top-row determinant fibers checked: 79085; positive points: 35814
bottom-row AP fibers checked: 146027
q=1 singleton fibers checked: 27121
G310 finite exact checks: PASS
```

The checker verifies:

1. the finite four-variable expansion equals `(Lambda oplus nu_R)(N)` for many small `(R,N)`;
2. the Bezout/determinant parametrization (T7) for all tested top-row fibers;
3. the bottom-row arithmetic progression (T17)–(T18);
4. the q=1 singleton criterion whenever `D>Qcap`.

## 9. Provisional classification

- determinant identity and both row-fiber parametrizations: **proved_lemma**;
- q=1 exceptional joint-family mass bound (T27)–(T29): **proved_lemma** from inherited Route118 q-truncation/BV threshold plus elementary counting;
- delta-symbol exact factorization: **proved_lemma**;
- “no global cross-fiber cancellation exists”: **NOT proved** and not claimed;
- current verdict: **negative certificate for row-fiber two-dimensional reciprocity/delta architectures, with a new quantitative singleton lemma**;
- Goldbach: **OPEN**.

## 10. Freeze / scope completion record

`RESULT.md` was frozen read-only after validation.

SHA-256:

```text
1778b86f109f552ee01c2e9228f5fb710fb38b80e0f40a3ffb62231d6ca963f5
```

Owned file set at freeze time:

- `outputs/G310/RESULT.md`
- `outputs/G310/TRACE.md`
- `outputs/G310/check_g310.py`

No project path outside `outputs/G310` was written by this child. The shared repository had a large pre-existing/concurrent dirty state, so validation was performed on the owned path rather than by requiring a globally clean worktree.
