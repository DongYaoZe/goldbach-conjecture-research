# G310 RESULT — joint q-b aggregate and two-dimensional reciprocity

## Verdict

**Negative certificate, with a new quantitative singleton lemma.**

Keeping Route118's selector variable q and the dense slope b unresolved does **not** by itself create a genuine two-dimensional Poisson/reciprocity family. The exact equation
\[
db+qm=N
\]
has rank-one fibers over either row of the determinant matrix
\[
\begin{pmatrix}b&q\\m&-d\end{pmatrix},
\qquad \det=-N.
\]
Before the q-dependent Type-I deletion, an exact additive delta/Fourier transform factorizes coefficientwise back to the original prime-selector face `(Lambda oplus nu_R)(N)`. After the Route118 truncation/deletion, the hard q=1 slice is, up to an `N^{1/2+o(1)}` absolute error, **singleton even when q and b are allowed to vary jointly at fixed `(d,m)`**.

Therefore ordinary row-wise double Poisson, determinant normalization, or delta-symbol manipulations do not supply the missing H3 cancellation mechanism. A still-open possibility is a genuinely global signed determinant-surface theorem coupling *different* row fibers before localization or squaring.

Goldbach remains OPEN.

## Exact setup

From Route118, before the q-dependent Type-I deletion,
\[
\mathcal P_R(N)
=\sum_{q\ge1}c_R(q)
\sum_{db+qm=N}\mu(d)\mu(m)\log b,
\tag{1}
\]
with positive integers `q,b,d,m`. Route118 also permits, for any fixed desired logarithmic accuracy, truncation to
\[
1\le q\le Q,
\qquad
Q=Q_A=\exp(O_A((\log\log N)^4))=N^{o(1)},
\tag{2}
\]
with arbitrary-log error. On q=1, the certified post-BV hard range is
\[
d>Q_0:=N^{1/2}(\log N)^{-B}.
\tag{3}
\]

No sibling RESULT/TRACE was used. No new external theorem is invoked below.

## Lemma 1 — determinant/top-row fibers are exactly rank one

Fix `(q,b)` and put
\[
g=(q,b).
\]
A solution to `db+qm=N` requires `g|N`. Write
\[
q=gQ,\qquad b=gB,\qquad N=gK,
\qquad (B,Q)=1.
\]
Choose integers `r,s` such that
\[
Bs-Qr=1.
\]
Then every integral solution is exactly
\[
\boxed{
 d=Ks-Qt,\qquad m=Bt-Kr,\qquad t\in\mathbb Z.
}
\tag{4}
\]
The positive solutions are those with
\[
Kr/B<t<Ks/Q.
\tag{5}
\]
The interval length is
\[
\frac{K}{BQ}=\frac{Ng}{bq},
\tag{6}
\]
so the fiber contains at most
\[
1+\frac{Ng}{bq}
\tag{7}
\]
positive points.

Equivalently, if `v=(B,Q)` and `u=(r,s)` with `det(v,u)=1`, then the bottom row is
\[
(m,-d)=t\,v-Ku.
\tag{8}
\]
Thus determinant normalization converts the two Möbius signs to the one-parameter affine pair
\[
\mu(Ks-Qt)\mu(Bt-Kr).
\tag{9}
\]

### Double-Poisson consequence

For any smooth test F,
\[
\sum_{db+qm=N}F(d,m)
=\sum_{t\in\mathbb Z}F(Ks-Qt,Bt-Kr).
\tag{10}
\]
If Poisson is legally applicable after an arithmetic decomposition, it is a **one-dimensional** Poisson summation in t. There is one dual frequency, not two. The zero frequency remains and has no reciprocal oscillation.

Hence the determinant constraint itself does not create a second independent oscillatory coordinate.

## Lemma 2 — fixed bottom rows give a rank-one joint q-b family

Fix `(d,m)` and let
\[
h=(d,m).
\]
Any solution forces `h|N`. Write
\[
d=hD,\qquad m=hM,\qquad N=hK,
\qquad (D,M)=1.
\]
Then q and b satisfy
\[
Db+Mq=K.
\tag{11}
\]
Therefore
\[
\boxed{
q\equiv K\overline M\pmod D,
\qquad
b=(K-Mq)/D.
}
\tag{12}
\]
Consecutive positive pairs differ by
\[
(q,b)\mapsto(q+D,b-M).
\tag{13}
\]
Thus, after the Route118 truncation `q<=Q`,
\[
\boxed{
\#\{(q,b):Db+Mq=K,\ 1\le q\le Q,\ b>0\}
\le 1+Q/D.
}
\tag{14}
\]
This counts even q with `c_R(q)=0`, so it is stronger than the selector-supported statement.

## Main new lemma — almost all hard q=1 mass is singleton even under joint q-b variation

Consider the q=1 post-BV hard slice
\[
T_1(N)
=\sum_{d>Q_0}\mu(d)
\sum_{1\le b<N/d}\mu(N-db)\log b.
\tag{15}
\]
For a q=1 term set
\[
m=N-db.
\]
Then
\[
(d,m)=(d,N-db)=(d,N),
\tag{16}
\]
so the reduced modulus from Lemma 2 is
\[
\boxed{D=d/(d,N).}
\tag{17}
\]

If `D>Q`, q=1 is the **only** q in `[1,Q]` belonging to the residue class (12). Hence the entire truncated q-b fiber at this fixed `(d,m)` is exactly the single pair `(1,b)`.

Define the exceptional part by
\[
D=d/(d,N)\le Q.
\tag{18}
\]
Its total absolute log-weight satisfies
\[
\begin{aligned}
E
&:=\sum_{\substack{d>Q_0\\d/(d,N)\le Q}}
\sum_{1\le b<N/d}
|\mu(d)\mu(N-db)|\log b\\
&\le NL
\sum_{\substack{u\mid N\\u>Q_0/Q}}\frac1u
\sum_{D\le Q}\frac1D\\
&\le NL\,\frac{Q}{Q_0}\,\tau(N)(1+\log Q).
\end{aligned}
\tag{19}
\]
Therefore
\[
\boxed{
E\ll
N^{1/2}L^{B+1}Q\tau(N)(1+\log Q)
=N^{1/2+o(1)}.
}
\tag{20}
\]
Since `Q=N^{o(1)}` and the elementary divisor bound gives `tau(N)=N^{o(1)}`, this is
\[
E=O_C(NL^{-C})
\tag{21}
\]
for every fixed C, once N is sufficiently large.

Hence
\[
\boxed{
T_1(N)=T_{1,\mathrm{iso}}(N)+O_C(NL^{-C}),
}
\tag{22}
\]
where every term of `T_{1,iso}` is a singleton of its full truncated joint q-b fiber at fixed `(d,m)`.

This strengthens the ordinary q-localizer warning: even without localizing q or b, **row-wise q-b averaging has no nontrivial family on the nonnegligible q=1 hard slice.**

### Fixed b=2 diagnostic

For b=2 the exceptional set has at most
\[
\tau(N)Q=N^{o(1)}
\tag{23}
\]
possible d-values, so its absolute contribution is `N^{o(1)}`. Thus, apart from a negligible large-gcd subset, every hard q=1,b=2 term is also a singleton in the full joint q-b fiber.

This is not a lower bound for the b=2 correlation; it is a statement that the proposed q-b family is absent there.

## Delta-symbol audit — exact factorization back to the hard face

Before the q-dependent survivor cutoff, choose an integer `M>2N`. On the positive support of (1), finite Fourier inversion gives exactly
\[
1_{db+qm=N}
=\frac1M\sum_{r\bmod M}
 e\!\left(\frac{r(db+qm-N)}M\right).
\tag{24}
\]
Hence
\[
\mathcal P_R(N)
=\frac1M\sum_{r\bmod M}e(-rN/M)A(r)B(r),
\tag{25}
\]
where
\[
A(r)=\sum_{db<N}\mu(d)\log b\,e(rdb/M),
\tag{26}
\]
\[
B(r)=\sum_{qm<N}c_R(q)\mu(m)e(rqm/M).
\tag{27}
\]
The divisor sums reassemble coefficientwise:
\[
A(r)=\sum_{x<N}\Lambda(x)e(rx/M),
\tag{28}
\]
\[
B(r)=\sum_{y<N}\nu_R(y)e(ry/M).
\tag{29}
\]
Thus the exact delta transform is simply the Fourier representation of
\[
\boxed{(\Lambda\oplus\nu_R)(N).}
\tag{30}
\]
The q and b variables factor into the two original convolution factors; they do not become a common long modulus/residue family. The additive zero mode `r=0` is retained.

After the q-dependent Type-I deletion this exact factorization is broken by the survivor indicator, but then the singleton lemma (22) applies to the hard q=1 part.

## Reciprocity audit

The primitive top-row equation also gives
\[
d\equiv K\overline B\pmod Q,
\qquad
m\equiv K\overline Q\pmod B.
\tag{31}
\]
These inverse residues can produce reciprocal phases after a legal Poisson step, but they describe the **same one-parameter fiber** (4).

- The modulus-Q side has `Q<=q=N^{o(1)}` and disappears at q=1.
- The modulus-B side can be long because b is dense, but its coefficient still contains the two affine Möbius signs (9) unless an additional identity creates a smooth variable.
- Routes124/125 genuinely create extra theorem-facing variables through quotient isolation/log lifting. Merely retaining q and b does not reproduce that mechanism.

So the exact two-dimensional determinant coordinate is useful anatomically, but not a new source of two independent reciprocity averages.

## Quantitative ledger

- Selector range after inherited Route118 truncation:
  \[
  q\le Q=\exp(O_A((\log\log N)^4))=N^{o(1)}.
  \]
- q=1 post-BV hard threshold:
  \[
  d>Q_0=N^{1/2}L^{-B}.
  \]
- Top-row positive-fiber length:
  \[
  Ng/(bq),\qquad g=(b,q).
  \]
- Bottom-row q-b family size after truncation:
  \[
  \le1+Q/(d/(d,m)).
  \]
- On q=1, the bottom-row modulus is exactly:
  \[
  d/(d,N).
  \]
- Exceptional hard q=1 contribution where a second truncated q could exist:
  \[
  \ll N^{1/2}L^{B+1}Q\tau(N)(1+\log Q)=N^{1/2+o(1)}.
  \]
- Target scale:
  \[
  o(N/L).
  \]
Thus the exceptional set is far below the target.

No positive Cauchy, BDH, or absolute-value step is used on the main signed aggregate. Absolute values occur only in the explicitly isolated exceptional set (18), whose full loss is quantified in (19)–(21).

## Finite exact validation

`outputs/G310/check_g310.py` verifies the exact identities. Successful run:

```text
four-variable reassembly cases: 148
top-row determinant fibers checked: 79085; positive points: 35814
bottom-row AP fibers checked: 146027
q=1 singleton fibers checked: 27121
G310 finite exact checks: PASS
```

The first brute-force checker attempt timed out because of an unnecessary O(N^5) enumeration; it was replaced by the equivalent exact one-dimensional enumeration.

## Source ledger

### Project inputs

- Route116: reduction to the reflected prime-selector face.
- Route118: exact selector compression, q-support/truncation, and actual-modulus Type-I deletion.
- Routes120/121: selector moment/support-gap guardrails.
- Routes124/125: examples where an **additional** quotient/log-lift really creates a reciprocal theorem-facing variable.
- Route126: current localization/positive-norm/fixed-N obstruction map.

### External theorems actually used in G310's new argument

**None.**

The new rank-one, singleton, and delta-factorization statements are proved directly. The only analytic scale inputs are inherited parent-certified Route118 reductions, not newly imported literature claims.

## Reusable statement

**Joint-row singleton / determinant no-free-lunch lemma.** Let the Route118 q-sum be truncated at any `Q=N^{o(1)}`, and let the q=1 hard slice satisfy `d>N^{1/2}L^{-B}`. Then:

1. for each fixed top row `(b,q)`, the determinant equation `db+qm=N` has an affine rank-one bottom-row fiber, so exact Poisson on that fiber has only one dual frequency;
2. for each fixed bottom row `(d,m)`, the joint `(q,b)` solutions form one arithmetic progression with q-step `d/(d,m)`;
3. the q=1 hard contribution from terms with `d/(d,N)<=Q` is `N^{1/2+o(1)}` in absolute value;
4. consequently, up to `o(N/L)`, every q=1 hard term is the unique truncated `(q,b)` pair in its fixed-bottom-row fiber;
5. before the q-dependent deletion, exact additive delta/Fourier inversion factorizes the q and b divisor expansions back to `(Lambda oplus nu_R)(N)`.

Therefore any successful “joint q-b” theorem must be a genuinely **global cross-fiber signed determinant-surface estimate**, not a row-fiber double-Poisson/reciprocity/delta theorem in disguise.

## What remains open

The argument does **not** exclude cancellation between different `(d,m)` fibers and different `(q,b)` fibers in the one exact signed aggregate. Such a non-localization-stable cross-fiber theorem remains a legitimate H3 possibility.

It also does not estimate the fixed affine two-Möbius core itself.

## Goldbach

**OPEN.** No closure is claimed.
