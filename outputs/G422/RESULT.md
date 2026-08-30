# G422 RESULT — residual-n Möbius-BV deletion inside the H4 `E>X` sparse/compressed sector

Date: 2026-08-30
Durable child: `goldbach-g422-260830`
Logical session: `s_ea58ee885a6a67c483ff788d`

## Verdict

**PROVED PARTIAL DELETION / new H4 lemma, pending independent hostile duplication.**

The Route171 statement that the normalized free `u`-progression is empty or singleton when
\[
E>X:=V/(HJ)
\]
does **not** mean that all one-dimensional Möbius cancellation has disappeared. After the hostile-certified Route171 gcd normalization, fixing `u` makes the *other* Möbius variable `n` lie in one reduced residue class modulo the same reduced complementary modulus `E`.

Keeping the complete selected `E`-family until a modulus-average theorem is applied gives a new deletion. Write
\[
L=\log N,
\qquad
Y\asymp \frac{N}{gAV},
\qquad A=p^e h.
\]
For every requested saving exponent `S>0` there is a fixed constant `C_S>0` such that the exact normalized H4 contribution from
\[
\boxed{
E>X,
\qquad
E\le Y^{1/2}L^{-C_S}
}
\tag{G422.1}
\]
is
\[
\boxed{
\mathcal T_{\partial}^{E>X,\,E\le \sqrt Y L^{-C_S}}(N)
\ll_S N L^{-S}.
}
\tag{G422.2}
\]
This is pointwise in the fixed adversarial even target `N`; there is no target average.

The proof uses Murty--Vatwani Proposition 3 on the residual `n` variable, not on the singleton `u` variable. The finite-prime restriction on `n` is removed by the exact convolution `\mu*\rho_B`, but the associated semigroup Euler factors are **not** paid after freezing the target-gcd states. They are summed jointly with the reciprocal outer weight `1/(gAHJ)`. Every prime of the exclusion radical `B=gFH` is already charged reciprocally by `g`, `H`, or the factor `A` containing `F`; therefore the extra Rankin Euler factors cost only a fixed power of `log N` after the whole outer family is restored.

Consequently, the `E>X` residual should now be split into two genuinely different regimes:

1. **merely compressed / residual-square-root accessible:**
   \[
   X<E\le Y^{1/2}L^{-C_S},
   \]
   which is deleted by (G422.2);
2. **genuinely sparse large-`E`:**
   \[
   \boxed{E>\max\{X,\,Y^{1/2}L^{-C_S}\},}
   \tag{G422.3}
   \]
   which remains open.

Thus the analytic boundary for the sparse/compressed sector is not the singleton line `E=X`; after switching to the residual Möbius orientation it moves to the **residual-`n` square-root scale**, up to logarithms.

Goldbach remains **OPEN**.

---

## 1. Exact Route171 normalization and joint signed representation

Start from the hostile-certified pivotal representation of the Route127 Type-II survivor:
\[
\sum_{p\le R}(\log p)
\sum_{e\ge1}
\sum_{R/p<v\le R\atop(v,p)=1}\mu(v)
\sum_{P^+(h)\le R\atop q=p^evh\le Q_\partial}
\sum_{dk+qm=N}^{\mathrm{Route127\ gate}}
\mu(d)\mu(m)\log k.
\tag{1}
\]
Put
\[
A=p^eh,
\qquad q=Av.
\]
On a nonzero Möbius tuple set
\[
g=(d,m),\qquad d=gD,\qquad m=gn.
\]
Then, exactly as in hostile-certified Route171/G408,
\[
F=(D,A),\quad D=FD_1,\quad A=FA_0,
\]
\[
H=\gcd\!\left(D_1,\frac{N}{gF}\right),
\qquad D_1=HE,
\qquad v=Hw,
\]
and with
\[
C=\frac{N}{gFH}
\]
one gets
\[
Ek+A_0nw=C.
\tag{2}
\]
The second exact normalization is
\[
T=(g,A),\qquad g=Tg_1,
\]
\[
J=(g_1,w),\qquad w=Ju,\qquad G=g_1/J.
\]
Hence
\[
\boxed{
Ek+A_0nJu=C,
}
\tag{3}
\]
\[
\boxed{
q=AHJu,
\qquad
\frac d{(d,q)}=GE.
}
\tag{4}
\]
The exact Möbius sign is
\[
\boxed{
\mu(v)\mu(d)\mu(m)
=\mu(F)\mu(E)\mu(J)\mu(n)\mu(u).
}
\tag{5}
\]
Moreover
\[
(E,A_0nC)=1,
\qquad
(u,pHg_1)=1,
\tag{6}
\]
and the squarefree gcd normalization gives
\[
(n,gFHE)=1.
\tag{7}
\]
Since the residue below already forces `(n,E)=1`, the extra finite-prime restriction on the residual Möbius variable is exactly
\[
(n,B)=1,
\qquad
\boxed{B:=gFH.}
\tag{8}
\]
All primes of `B` occur in the exact reciprocal outer geometry: `g` and `H` occur explicitly in the denominator below, while `F|A` is paid by the `1/A` pivotal weight.

For a dyadic pivotal block `v\asymp V`, the free `u` scale is
\[
\boxed{X\asymp V/(HJ).}
\tag{9}
\]
Fixing `u` in (3) instead of fixing `n` gives the second reduced congruence
\[
\boxed{
n\equiv C(A_0Ju)^{-1}\pmod E.
}
\tag{10}
\]
This inverse exists because `(E,A_0JuC)=1` on every exact normalized tuple.

The positivity range for `n` is
\[
n<\frac{C}{A_0Ju}
=\frac{N}{gAHJu},
\]
so on `v\asymp V`,
\[
\boxed{
Y\asymp \frac{N}{gAV}.
}
\tag{11}
\]
The product of the two free lengths is the key reciprocal identity
\[
\boxed{
XY\asymp \frac{N}{gAHJ}.
}
\tag{12}
\]
Finally
\[
\log k
=
\log\frac{C-A_0Jun}{E}
\tag{13}
\]
is monotone in `n`; its endpoint size plus total variation is `O(L)`.

Thus the exact `E>X` piece may be written schematically, with every Route171 gcd/coprimality/physical gate retained, as
\[
\sum_{\mathcal O}(\log p)\mu(F)\mu(J)
\sum_{u\asymp X}\mu(u)
\sum_{E\in\mathscr E_u\atop E>X}\mu(E)
\sum_{n\in I_{E,u}\atop n\equiv b_{E,u}(E),\ (n,B)=1}
\mu(n)\,W_{E,u}(n),
\tag{14}
\]
where `W_{E,u}(n)` contains (13) and any interval cut, and
\[
\|W\|_\infty+\operatorname{Var}(W)\ll L.
\tag{15}
\]
The exact selected set `\mathscr E_u` includes squarefreeness, all Route171 gcd exactness, `q\le Q_\partial`, and the Route127 lower gate
\[
GE>\sqrt{N/q}\,(\log(N/q))^{-B_\partial}.
\tag{16}
\]
Crucially, (16) depends on the outer variables and `u`, not on `n`. Therefore it is a legal subset of the modulus family in the residual-`n` Bombieri--Vinogradov step.

---

## 2. The singleton observation and why it is not the final obstruction

When
\[
E>X,
\]
for fixed `E,n` the congruence
\[
u\equiv C(A_0nJ)^{-1}\pmod E
\]
has at most one solution in an interval of length `X`. Hence the Route171 `u`-progression estimate is indeed empty or singleton and gives no cancellation.

But after changing orientation, `u` is merely an outer variable and (10) is a Möbius progression of residual length `Y`. Therefore `E>X` can be caused in two very different ways:

- `X` is tiny because `HJ` compresses `V`, while `E` is still far below `sqrt Y`;
- `E` itself is genuinely larger than the residual square-root scale.

Only the second is intrinsically sparse for **both** Möbius orientations.

A finite exact check over 36,104 normalized small tuples, including 11,137 tuples with `E>X`, found zero failures in (3), (4), (5), both the `u` and `n` congruences, reducedness, and singleton uniqueness. This is a finite sanity check only; the proof is the exact algebra above.

---

## 3. Primary analytic input

The only external distribution theorem used in the new deletion is:

M. Ram Murty and Akshaa Vatwani, *A remark on a conjecture of Chowla*, J. Ramanujan Math. Soc. **33** (2018), 111--123.

Project PDF SHA-256:

`8c24673584e4bf71975467b39b33b48806a1dce410510a262d4b81d102e6257e`.

Printed p.115, Proposition 3 (citing Siebert--Wolke): for every `A_1>0` there is `B_1=B_1(A_1)>0` such that
\[
\boxed{
\sum_{q\le x^{1/2}(\log x)^{-B_1}}
\max_{a\pmod q}\max_{y\le x}
\left|\sum_{n\le y\atop n\equiv a(q)}\mu(n)\right|
\ll_{A_1}\frac{x}{(\log x)^{A_1}}.
}
\tag{17}
\]
The theorem is an `L^1` average over the modulus and is uniform in **all** residue classes and all prefix endpoints. Hence:

- the exact fixed target residue in (10) is legal;
- the selected lower gate (16), `E>X`, squarefree `E`, and all other exact `E` restrictions may remain intact until after the theorem and then be enlarged to all `E<=Q`;
- interval endpoints and the logarithmic weight (13) are handled by two prefix differences plus Abel summation, costing one factor `L`.

No averaging over `N` is introduced.

---

## 4. Exact finite-prime removal on the residual n variable

The extra restriction is `(n,B)=1`, with `B=gFH` and `(B,E)=1`.
Use the exact coefficient identity already used in Route171:
\[
\boxed{
\mu(n)1_{(n,B)=1}=(\mu*\rho_B)(n),
}
\tag{18}
\]
where `rho_B(t)` is the indicator of the multiplicative semigroup generated by primes dividing `B`.

Thus after `n=tr`, the inner sequence is ordinary `mu(r)` in one residue class modulo `E`, because `(t,E)=1`.

For `0<eta<1` define
\[
\mathcal R_\eta(B)
:=
\sum_{P^+(t)\mid\operatorname{rad}(B)}t^{-1+\eta}
=
\prod_{\ell\mid B}(1-\ell^{-1+\eta})^{-1}.
\tag{19}
\]
We use `eta=1/2`.

The key G422 point is that this Euler factor must not be paid after freezing `g,F,H`. In the complete outer family it is harmless. From (12), the natural absolute outer weight after a full `u x n` block is
\[
\frac{N}{gAHJ}.
\tag{20}
\]
Every prime `ell|B=gFH` is already paid reciprocally:

- if `ell|g`, by `1/g`;
- if `ell|H`, by `1/H`;
- if `ell|F`, then `F|A`, hence by `1/A`.

Therefore inserting `mathcal R_{1/2}(B)` changes every selected local prime factor only by
\[
\frac{1}{\ell(1-\ell^{-1/2})}=O(1/\ell).
\]
Dropping coprimality restrictions only enlarges the family, so an Euler-product bound gives
\[
\boxed{
\sum_{\mathcal O}
\frac{(\log p)\,\mathcal R_{1/2}(gFH)}{gAHJ}
\ll L^{C_0}
}
\tag{21}
\]
for some fixed `C_0`. The pivotal nonuniqueness remains a fixed Euler power:
\[
\sum_{p\le R}(\log p)
\sum_{e\ge1}
\sum_{P^+(h)\le R}
\frac{C^{\omega(p^eh)}}{p^eh}
\ll (\log R)^{O_C(1)},
\]
and target-divisor `g,H,J` sums with the inserted factors are bounded by products of the form
\[
\prod_{\ell\mid N}(1+O(1/\ell))
\ll L^{O(1)}.
\]
Thus all radical/representation costs in (21) are fixed logarithmic powers, not `N^{o(1)}` losses.

This joint reciprocal-radical summation is what permits a polynomial-log semigroup cutoff, instead of the Route171 `exp(C(loglog N)^2)` cutoff required when one fixed target-gcd state is treated pointwise.

---

## 5. Proof of the new residual-square-root deletion

Fix the requested final saving `S`. Choose a large auxiliary saving `A_1`, and let `B_1=B_1(A_1)` be supplied by (17). Choose fixed constants `D,C` with
\[
D\gg S+C_0+10,
\qquad
C>B_1+D/2+S+C_0+10.
\tag{22}
\]
Set
\[
T=L^D,
\qquad
Q_n=Y^{1/2}L^{-C}.
\tag{23}
\]
We estimate the exact selected `E`-family in (14) with
\[
E\le Q_n.
\]
The lower restrictions `E>X` and (16) are retained until the `L^1` modulus estimate, then safely enlarged away.

### 5.1 Small semigroup factors t <= T

For `t<=T`, the ordinary Möbius variable `r` has length `asymp Y/t`. On every macroscopic residual block (`Y>=N^delta` for a fixed small `delta>0`),
\[
\log(Y/t)\asymp L,
\]
and (22)--(23) ensure
\[
Q_n
\le
(Y/t)^{1/2}(\log(Y/t))^{-B_1}.
\]
Therefore Proposition 3, followed by Abel summation using (15), gives for each fixed `u,t`
\[
\sum_{E\le Q_n}
\left|
\sum_{r}^{\mathrm{exact\ interval/residue}}
\mu(r)W(tr)
\right|
\ll
L\frac{Y/t}{L^{A_1}}.
\tag{24}
\]
Summing `t<=T` costs
\[
\sum_{t\in\mathcal S(B)}\frac1t
\le \mathcal R_{1/2}(B).
\]
Hence the whole small-`t` piece for one `u` is
\[
\ll Y L^{1-A_1}\mathcal R_{1/2}(B).
\tag{25}
\]

### 5.2 Large semigroup factors t > T

Here no Möbius theorem is needed. Enlarge the exact selected moduli to all `E<=Q_n`. For each `t,E`, a residue class contains at most
\[
\frac{Y}{tE}+1
\]
possible `r` values. Since `|W|<<L`,
\[
\sum_{E\le Q_n}
\sum_{t>T}
\sum_r |W(tr)|
\ll
L\left(
YL\sum_{t>T}\frac1t
+Q_n\#\{t\le O(Y):t\in\mathcal S(B)\}
\right).
\tag{26}
\]
Rankin with exponent `1/2` gives
\[
\sum_{t>T}\frac1t
\le T^{-1/2}\mathcal R_{1/2}(B),
\tag{27}
\]
and
\[
\#\{t\le O(Y):t\in\mathcal S(B)\}
\ll Y^{1/2}\mathcal R_{1/2}(B).
\tag{28}
\]
Therefore the large-`t` piece for one `u` is
\[
\ll
Y\mathcal R_{1/2}(B)
\left(
L^2T^{-1/2}+L^{1-C}
\right).
\tag{29}
\]

### 5.3 Restore u and all exact outer families

There are `O(X)` admissible `u` in the dyadic block. Combining (25) and (29), then using (12), gives an outer-cell scale
\[
\frac{N}{gAHJ}\mathcal R_{1/2}(B)
\left(
L^{1-A_1}+L^2T^{-1/2}+L^{1-C}
\right).
\tag{30}
\]
Now (21) restores the complete signed pivotal/gcd family after the legal `L^1` modulus estimate. Taking `A_1,D,C` with the spare powers in (22) yields
\[
\ll_S NL^{-S}.
\]

If `Y<N^\delta`, no distribution theorem is required: because `q=AHJu\asymp AV\le Q_\partial=N^{o(1)}`,
\[
Y\asymp\frac{N}{gAV}<N^\delta
\]
forces
\[
g>N^{1-\delta-o(1)}.
\]
The same trivial `E`-progression count is `O(XY L)` (since `Q_n<=sqrt Y<=Y` when nonempty), and the reciprocal `1/g` outer ledger makes the entire short-`Y` portion power-saving. Thus (G422.2) holds without a residual-length exception.

This proves the displayed new deletion.

---

## 6. What happened to the E>X singleton condition?

It remains structurally correct but is not used as a cancellation source in the proof.

The new theorem is stronger conceptually: one may sum the exact selected `E`-family and orient the congruence along the long residual Möbius variable. The condition `E>X` then merely records that the old `u` orientation is dead. The new analytic threshold is
\[
E\asymp\sqrt Y
\]
up to logarithms.

Therefore an `E>X` cell is **merely compressed** when
\[
X<E\ll\sqrt Y,
\]
and is **genuinely sparse** only when it also lies beyond the residual square-root scale.

---

## 7. Tests of the other requested mechanisms

### 7.1 Large sieve / dispersion

Below `sqrt Y`, Murty--Vatwani's Möbius Bombieri--Vinogradov theorem is already the correct stronger tool. Beyond `sqrt Y`, a generic Cauchy/large-sieve treatment introduces the usual modulus-square cost; the `Q^2` term is at least the residual length scale once `Q>sqrt Y`. No arbitrary-log `N` saving follows from positivity alone.

If one disperses the exact congruence before absolute values, the off-diagonal condition is of the shape
\[
n_1u_1\equiv n_2u_2\pmod E
\]
with two Möbius signs. Thus the first genuinely new object beyond the residual square-root is a signed two-Möbius product-congruence correlation, not another one-dimensional progression.

### 7.2 Divisor switching in E

From (3), for fixed outer variables, `n,u`, put
\[
M=C-A_0Jun>0.
\]
Then
\[
E\mid M,
\qquad k=M/E.
\]
The exact selected `E`-sum contains the truncated divisor expression
\[
\sum_{E\mid M\atop E>E_0(u),\ \mathrm{exact\ gcd/gate}}
\mu(E)\log(M/E).
\tag{31}
\]
If one illegally completes all divisors and forgets the exact `E`-selection,
\[
\sum_{E\mid M}\mu(E)\log(M/E)=\Lambda(M).
\tag{32}
\]
This is precisely the sort of sectorwise completion forbidden by the task: it destroys the reduced-modulus/gate selection and returns a fixed-target prime--Möbius object rather than proving cancellation in the sparse sector.

Switching to the complementary divisor `k=M/E` gives
\[
\mu(M/k)\log k,
\]
whose Möbius coefficient depends on the moving fixed-target linear form `M`; it is not an ordinary independent coefficient to which the existing one-dimensional BV theorem applies.

Hence divisor switching supplies an exact reformulation but no further unconditional deletion beyond (G422.2).

### 7.3 Reciprocal-radical summation

This is the successful new mechanism. Its role is not to cancel the main Möbius sum by itself, but to make the exact finite-prime deletion compatible with an `E`-average at only fixed logarithmic cost. The key is to sum the semigroup Euler factor **together with** the reciprocal target-gcd/pivotal family before paying absolute values family-by-family.

---

## 8. Quantitative ledger

For one dyadic normalized block:

- free singleton-or-short variable:
  \[
  X\asymp V/(HJ);
  \]
- residual Möbius length:
  \[
  Y\asymp N/(gAV);
  \]
- product scale:
  \[
  XY\asymp N/(gAHJ);
  \]
- new modulus range:
  \[
  E\le \sqrt Y L^{-C_S};
  \]
- small semigroup cutoff:
  \[
  T=L^D;
  \]
- small-`t` Möbius-BV contribution per `u`:
  \[
  \ll YL^{1-A_1}\mathcal R_{1/2}(B);
  \]
- large-`t` contribution per `u`:
  \[
  \ll Y\mathcal R_{1/2}(B)
  (L^2T^{-1/2}+L^{1-C_S});
  \]
- full inserted radical Euler factor after outer restoration:
  \[
  \sum_{\mathcal O}
  \frac{(\log p)\mathcal R_{1/2}(gFH)}{gAHJ}
  \ll L^{O(1)};
  \]
- pivotal representation nonuniqueness remains only a fixed power of `log R`;
- no polynomial family count is restored after Proposition 3, because the theorem itself sums the complete `E` family in `L^1`.

All spare powers are fixed in terms of the requested final `S`.

---

## 9. Reusable statement

### Proposition G422.A — residual-n orientation

Under the hostile-certified Route171 normalization,
\[
Ek+A_0nJu=C,
\qquad
q=AHJu,
\qquad
\frac d{(d,q)}=GE,
\]
and
\[
\mu(v)\mu(d)\mu(m)
=\mu(F)\mu(E)\mu(J)\mu(n)\mu(u).
\]
For every exact fixed outer state and fixed `u`, the residual Möbius variable satisfies one reduced congruence
\[
n\equiv C(A_0Ju)^{-1}\pmod E,
\]
with only the finite-prime exclusion `(n,gFH)=1`.

### Proposition G422.B — joint radical-weighted Möbius-BV deletion

For every fixed `S>0`, there is `C_S>0` such that the complete exact Route171 family satisfying
\[
E\le
\left(\frac{N}{gAV}\right)^{1/2}
(\log N)^{-C_S}
\]
contributes `O_S(N log^{-S}N)` after the Route127 gate and all exact gcd/pivotal restrictions are retained. In particular this deletes the entire G422 sparse/compressed subfamily
\[
\boxed{
V/(HJ)<E\le
\left(\frac{N}{gAV}\right)^{1/2}
(\log N)^{-C_S}.
}
\]
The proof requires the `E`-average in Murty--Vatwani Proposition 3 and the joint reciprocal-radical ledger (21); it is not a pointwise-in-`E` statement.

### Remaining theorem interface

After G422, the sparse/compressed H4 target can be restricted to
\[
\boxed{
E>\max\left\{
\frac{V}{HJ},
\left(\frac{N}{gAV}\right)^{1/2}L^{-C_S}
\right\}.
}
\tag{33}
\]
A sufficient genuinely new theorem would be an arbitrary-log bound for the single exact signed aggregate (14) in this large-`E` range, allowing the full outer `p,e,h,g,F,H,J,u,E` family but **not** promising stability under arbitrary `E` localization or sectorwise completion. Dispersion of that aggregate naturally produces two-Möbius product-congruence correlations.

---

## Goldbach

**OPEN.** G422 proves a new H4 partial deletion inside the `E>X` sparse/compressed sector. It does not control the genuinely large reduced-complementary-modulus range (33), the whole H4 derivative packet, or binary Goldbach.