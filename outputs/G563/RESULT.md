# G563 RESULT — direct M1 high-R affine weighted-Möbius/semiprime dispersion attack

Date: 2026-08-31  
Durable child: `goldbach-g563-260831`  
Logical session: `s_fb3fa1d156506bf2465de377`

## Verdict

**PARTIAL POSITIVE REDUCTION / SHARPENED NEGATIVE THEOREM INTERFACE.**

G563 does **not** prove a fixed `K^{-delta}` gain for the complete high-quotient M1 mean square, so no new whole-M1 deletion is claimed.

It does obtain three useful pieces of progress on the exact Route239/G549 target.

1. The top-quotient packet admits an exact two-dimensional form
   \[
   L_{j,k}=B_0+q_0k+cj+ajk,
   \qquad q_j=q_0+aj,
   \qquad r_k=c+ak,
   \]
   with
   \[
   q_2L_{1,k}-q_1L_{2,k}=N\Delta
   \]
   for `j_2-j_1=Delta`.  The fixed-target shifted determinant is therefore stable across the entire `k`-average.

2. On every compact strict M1 cell, **both physical prime factors in the true semiprime coefficient are much larger than the entire short box scale**:
   \[
   \boxed{P/K^2\ge N^{1/6+\eta},\qquad T_1/K^2\ge N^{1/12+\eta}}
   \]
   for some cell-dependent fixed `eta>0`.  Consequently opening either prime factor does not expose a long AP in `j` or `k`; it converts the problem to a sparse modular-hyperbola incidence.  This rules out a large class of naive Bombieri--Vinogradov / one-prime-opening attacks without losing the true factorization.

3. The **nonunit semiprime-overlap layer** `(q_j,L_{j,k})>1` is fixed-target forced and fixed-power negligible.  Any common prime is one of the two prime factors of `L_{j,k}` and divides the adversarial target `N`; there are only `O(1)` such fixed-positive-power primes.  Outside `ell|a` there is at most one `j` per such prime because `ell>K`; the `ell|a` outer family is itself reduced by `1/ell`, and `ell\gg K^2N^{\eta}`.  Thus the overlap part of the mean square is `\ll AR N^{o(1)}`, far below even the diagonal `ARK` scale.  The hard packet may therefore be restricted to the genuine unit face `(q_j,L_{j,k})=1` after keeping the target-forced overlap as a separately deleted component.

The main analytic obstruction can now be stated more sharply.  Even after replacing `beta_K` by a scalar, current Hooley--Vaughan / almost-all-modulus Möbius BDH inputs give only logarithmic-strength savings at the fixed-power depth `A=Q/K`, not the required `K^{-delta}`.  The true semiprime weight adds a second, harder covariance interface.  Thus the successor problem naturally splits into **(i) fixed-depth power-strength Möbius BDH and (ii) centered semiprime-dependent affine covariance**, with the true two-prime factorization retained before any Cauchy step destroys its `K`-geometry.

Goldbach remains **OPEN**.

---

## 1. Exact high-R coordinates

Retain the G549 top quotient
\[
A=Q/K,
\qquad R\asymp Q,
\qquad Q=N^{1/2}.
\]
On the primitive coprime face `(a,r)=1`, write
\[
r=c+ka,
\qquad 0\le c<a,
\qquad (c,a)=1,
\]
with `k\asymp K`.  The residue `q_0=q_0(a,c)` is defined by
\[
q_0c\equiv-N\pmod a.
\]
Then
\[
q_j=q_0+aj,
\qquad j\asymp K,
\]
and
\[
B_j:=\frac{N+q_jc}{a}=B_0+cj.
\]
Hence the long determinant entry on the actual `r=c+ak` fiber is
\[
\boxed{
L_{j,k}:=\frac{N+q_jr_k}{a}
=B_j+q_jk
=B_0+q_0k+cj+ajk.
}
\tag{563.1}
\]

Thus, modulo harmless smooth dyadic endpoints, the top mean square is exactly of the form
\[
\boxed{
\mathcal M_{\rm top}
\asymp
\sum_{a\asymp A}
\sum_{c\bmod a}^{*}
\sum_{k\asymp K}
\left|
\sum_{j\asymp K}
\mu(q_0+aj)\,
\beta_K(L_{j,k})W_{a,c}(j,k)
\right|^2.
}
\tag{563.2}
\]
There are `\asymp A^2K=AR` outer `(a,c,k)` states, and the inner `j`-length is `K`.  Therefore
\[
\mathcal M_{\rm top}^{\rm diag}\ll ARK N^{o(1)},
\qquad
\mathcal M_{\rm top}^{\rm triv}\ll ARK^2N^{o(1)}.
\]
The G549 target remains
\[
\boxed{
\mathcal M_{\rm top}
\ll ARK^{2-\delta}N^{o(1)}
}
\tag{563.3}
\]
for any fixed `delta>0`.

No target average has been introduced: `N` is fixed throughout.

---

## 2. The shifted determinant is constant across the `k`-average

Let
\[
j_2=j_1+\Delta,
\qquad 0<|\Delta|<K,
\]
and put `q_i=q_{j_i}`, `L_i=L_{j_i,k}`.  Since
\[
q_2-q_1=\Delta a,
\qquad B_2-B_1=\Delta c,
\]
one has exactly
\[
q_2B_1-q_1B_2=N\Delta.
\]
The `k` terms cancel:
\[
\boxed{
q_2L_1-q_1L_2
=q_2(B_1+q_1k)-q_1(B_2+q_2k)
=N\Delta.
}
\tag{563.4}
\]
Thus opening the square gives a `k`-family of two affine forms constrained by one fixed shifted determinant, not a collection of unrelated semiprime samples.

Opening the true coefficient
\[
\beta_K(L_i)=
\sum_{p_it_i=L_i}
\omega_P(p_i)\omega_{T_1}(t_i)
\]
recovers exactly
\[
\boxed{
q_2p_1t_1-q_1p_2t_1'=N\Delta,
}
\tag{563.5}
\]
with the simultaneous difference laws
\[
q_2-q_1=\Delta a,
\qquad
p_2t_1'-p_1t_1=\Delta r_k.
\tag{563.6}
\]
G563 never compresses `p_it_i` to an arbitrary coefficient before testing the possible `K`-gain.

---

## 3. New strict-M1 factor-size lemma: `P,T_1` are both larger than `K^2`

Use the exact strict-M1 exponent notation from G513:
\[
\frac47<\beta<\frac7{12},
\qquad
\tau:=\log_NP\in(2-3\beta,4\beta-2),
\]
\[
\sigma_1:=\log_NT_1=3\beta-\frac32-\varepsilon,
\qquad
\kappa:=\log_NK=	au+3\beta-2-\varepsilon.
\]
On a compact strict cell `varepsilon` and all endpoint gaps have a fixed positive margin.

First,
\[
\tau-2\kappa
=4-6\beta-\tau+2\varepsilon
>6-10\beta+2\varepsilon.
\]
As `\beta<7/12`, the limiting lower value is
\[
6-10\cdot\frac7{12}=\frac16.
\]
Therefore
\[
\boxed{P/K^2\ge N^{1/6+\eta_P}}
\tag{563.7}
\]
for some fixed `eta_P>0` on each compact strict cell.

Likewise,
\[
\sigma_1-2\kappa
=\frac52-3\beta-2\tau+\varepsilon
>\frac{13}{2}-11\beta+\varepsilon,
\]
and at `\beta=7/12` the limiting lower value is
\[
\frac{13}{2}-11\cdot\frac7{12}=\frac1{12}.
\]
Hence
\[
\boxed{T_1/K^2\ge N^{1/12+\eta_T}.}
\tag{563.8}
\]

The weaker inequalities
\[
P/K\ge N^{1/4+\eta},
\qquad
T_1/K\ge N^{1/6+\eta}
\]
follow as well.  A task-owned exact-rational check verifies all four endpoint calculations.

### Consequence for one-prime opening

Suppose first `(p,a q_j)=1`.  From `p|L_{j,k}` and (563.1), for fixed `(a,c,j,p)` the variable `k` lies in one residue class modulo `p`.  Since `p>K`, there is at most one physical `k`.

Equivalently, multiplying by `a` gives the modular hyperbola
\[
\boxed{
q_jr_k\equiv-N\pmod p.
}
\tag{563.9}
\]
Both `j` and `k` have length `K`, while `p\gg K^2N^{\eta}`.  Thus opening `p` does **not** reveal a long prime AP; it produces a sparse `K\times K` modular-hyperbola incidence.  The same argument applies after opening `t_1`.

For fixed `(a,c,k,p)`, the congruence in `j` is also a single residue modulo `p`, hence again contains at most one `j`.  Completing the hyperbola modulo `p` would give a square-root-size error of order `p^{1/2}` in the usual incomplete-Kloosterman treatment, which is larger than the physical `K` on the hostile range and therefore yields no `K^{-delta}`.

This is stronger than G549's earlier `T_1>K` sparsity observation: **both** true prime factors lie beyond the whole `K^2` box scale.

---

## 4. Positive component deletion: nonunit semiprime overlap

Consider a term in the opened coefficient with
\[
(q_j,L_{j,k})>1.
\]
Since
\[
L_{j,k}=p t_1
\]
with prime factors in fixed positive-power windows, any common prime `ell` is one of `p,t_1`.  From the physical determinant
\[
aL_{j,k}-q_jr_k=N
\]
we get
\[
\boxed{\ell\mid N.}
\tag{563.10}
\]
Thus `ell` is a fixed-target prime divisor.  In either prime window there are only `O(1)` such primes, because every such `ell\ge N^{c}` for fixed `c>0` and the product of distinct prime divisors of `N` is at most `N`.

Fix one such `ell`.

### Case 1: `ell\nmid a`

The congruence
\[
q_0+aj\equiv0\pmod\ell
\]
has one residue class in `j`.  Since `ell>K`, at most one physical `j` occurs.  Hence the overlap sub-sum for one `(a,r)` is `N^{o(1)}`.

### Case 2: `ell\mid a`

There are only
\[
O(A/\ell+1)
\]
possible `a` in the dyadic block.  Even paying the whole `j`-sum trivially gives the mean-square contribution
\[
\ll \frac{A}{\ell}R K^2N^{o(1)}.
\]
By (563.7)--(563.8), whichever physical prime factor is `ell` satisfies
\[
\ell\gg K^2N^{\eta},
\]
so this is
\[
\ll ARN^{-\eta+o(1)}.
\]

Combining both cases and the `O(1)` fixed-target prime choices gives
\[
\boxed{
\mathcal M_{(q,L)>1}
\ll ARN^{o(1)}.
}
\tag{563.11}
\]
This is fixed-power below the diagonal `ARK` on every fixed-power strict M1 cell.

Therefore the new analytic problem may legally be restricted to
\[
\boxed{(q_j,L_{j,k})=1}
\tag{563.12}
\]
with the target-forced overlap layer recorded separately rather than silently discarded.

The possible internal prime-square layer `p=t_1` inside `beta_K` is **not** removed by this argument and remains part of the unit packet unless it also meets (563.10).  Proper prime powers in `q` are already absent because `mu(q)=0` there.

---

## 5. What unweighted Möbius BDH actually gives — and why it is still short of a fixed K-power

The scalar Möbius progression is a standard BDH object, but the available quantitative remainder is still not strong enough for (563.3) at fixed-power depth.

On the further primitive face `(a,N)=1`, the map
\[
c\mapsto q_0(c)\pmod a,
\qquad q_0(c)c\equiv-N\pmod a,
\]
is a permutation of the reduced residue classes modulo `a`.

If `beta_K` were replaced by a scalar `lambda_K` independent of `(j,k,c)`, then after the `r=c+ak` regrouping
\[
\boxed{
\mathcal M_{\rm scalar}=|\lambda_K|^2K\,V_\mu(Q,A),
}
\tag{563.13}
\]
where, schematically after smooth dyadic localization,
\[
V_\mu(Q,A):=
\sum_{a\asymp A}
\sum_{u\bmod a}^{*}
\left|
\sum_{q\asymp Q\atop q\equiv u\,(a)}\mu(q)W(q/Q)
\right|^2.
\tag{563.14}
\]

The trivial scale is `AQK N^{o(1)}` and the random/diagonal scale is `AQ`.  Since `R\asymp Q`, a sufficient scalar theorem for the G549 target is only
\[
\boxed{
V_\mu(Q,A)\ll AQK^{1-\delta_0}N^{o(1)}
}
\tag{563.15}
\]
for some fixed `delta_0>0`: any fixed `K`-power saving over the trivial variance would suffice.

### Classical Hooley--Vaughan BDH: genuine near miss, not closure

Hooley's BDH-III paper explicitly records the Möbius analogue of the Montgomery--Hooley variance.  In the traditional Criterion-U formulation the available remainder has the shape
\[
O_B(Q^2(\log Q)^{-B})
\]
when translated to ambient integer length `Q`, whereas the natural diagonal main at modulus cutoff `A=Q/K` is only
\[
AQ=Q^2/K.
\]
For fixed-power `K`, the logarithmic remainder is larger than the diagonal main.  Relative to the trivial `AQK=Q^2` variance it gives only a logarithmic saving, not the fixed `K^{-\delta_0}` demanded by (563.15).

Vaughan's general-sequence refinement, reproduced source-level in Harper's 2025 paper, is applicable in the geometric sense `A>\sqrt Q\log Q` — here in fact `A>Q^{5/6+\eta}` — but its general Criterion-U error terms likewise do not automatically become a fixed power of `K` at the present gap `Q/A=K`.  A genuinely sharper quantitative Möbius specialization would be required before claiming (563.15).

### Modern almost-all-modulus results: the same quantitative wall

Klurman--Mangerel--Teräväinen, Theorem 1.5, gives for a bounded multiplicative function a variance estimate for typical moduli outside a nearly power-saving exceptional set.  At `a\asymp Q/K`, its displayed bound has scale
\[
\varepsilon\,\phi(a)(Q/a)^2\asymp\varepsilon QK.
\]
After summing `a\asymp A` and restoring the `k` family, this is an `\varepsilon` saving over the G563 trivial scale.  But their admissible `\varepsilon` is bounded below by a negative power of `\log(Q/a)=\log K`; it cannot be chosen `K^{-\delta}` on a fixed-power cell.  Their hybrid Theorem 1.6 adds short-interval averaging but has the same fixed-sequence interface.

Hence
\[
\boxed{
\text{unweighted Möbius BDH is a sharp near miss, but fixed-power (563.15) remains OPEN.}
}
\tag{563.16}
\]
The actual semiprime coefficient makes the problem strictly harder.

---

## 6. Center the semiprime weight: two exact successor gates

Choose any scalar dyadic/profile mean `lambda_K` and write the exact identity
\[
\boxed{
\beta_K(n)=\lambda_K+\beta_K^{\circ}(n).
}
\tag{563.17}
\]
No smallness of `beta_K^{\circ}` is assumed here.  Then the G563 target splits into two independent sufficient gates:

1. the scalar fixed-depth Möbius variance (563.15); and
2. a fixed-power estimate for
\[
\boxed{
\mathcal M_R^{\circ}
:=
\sum_{a\asymp A}
\sum_{c\bmod a}^{*}
\sum_{k\asymp K}
\left|
\sum_{j\asymp K}
\mu(q_j)\beta_K^{\circ}(L_{j,k})W
\right|^2
\ll
AR K^{2-\delta_1}N^{o(1)}.
}
\tag{563.18}
\]
If both hold for any fixed `delta_0,delta_1>0`, then the original mean square has a fixed `K`-power gain (with the smaller exponent, after harmless constants).  The point of (563.17) is to separate the standard scalar Möbius variance obstruction from the genuinely new semiprime fluctuation, not to assume either one away.

Opening the square, define for `j_2=j_1+Delta`
\[
\mathcal C_{a,c}(j_1,j_2)
:=
\sum_{k\asymp K}
\beta_K^{\circ}(L_{j_1,k})
\overline{\beta_K^{\circ}(L_{j_2,k})}W.
\tag{563.19}
\]
Then the exact off-diagonal is
\[
\sum_{a,c}
\sum_{0<|\Delta|<K}
\sum_{j}
\mu(q_j)\mu(q_{j+\Delta})
\mathcal C_{a,c}(j,j+\Delta),
\tag{563.20}
\]
with the fixed determinant (563.4) retained.

A sufficient stronger theorem is the centered semiprime covariance estimate
\[
\boxed{
\sum_{a,c}
\sum_{j_1\ne j_2}
|\mathcal C_{a,c}(j_1,j_2)|
\ll A^2K^{3-\delta}N^{o(1)}.
}
\tag{563.21}
\]
Since `AR=A^2K` at `R\asymp Q`, (563.21) implies (563.18) directly.  The actually necessary theorem is weaker because it may retain the signs `mu(q_1)mu(q_2)` in (563.20).

This gives a cleaner successor target than a generic determinant theorem:

> **High-R centered semiprime-weighted Möbius BDH.**  Obtain any fixed `K`-power cancellation in (563.20), uniformly in the fixed adversarial target and the Route514/G549 smooth/gcd localizers, while retaining the true `p_1t_1,p_2t_1'` factorizations until after the `K`-gain is extracted.

---

## 7. Why the four requested attack mechanisms stop

### 7.1 Weighted Möbius BDH

**Scalar part: sharp near miss.**  The exact reduction is (563.13)--(563.15), but the checked unconditional sources give logarithmic rather than fixed-`K`-power strength at `A=Q/K`.

**Actual weight: open.**  `beta_K(L_{j,k})` changes with the same `a,c,k` that define the Möbius residue class.  It is not a fixed test sequence.  Removing it by Cauchy gives back `ARK^2`.

### 7.2 Two-linear-form dispersion in `k`

The two forms satisfy the rigid determinant (563.4).  Absolute two-dimensional sieve estimates see the natural positive semiprime-pair density and can at best supply logarithmic-density savings.  They do not create a fixed power of `K`.  One must center the semiprime coefficient or retain the Möbius signs before the first absolute value.

### 7.3 Bilinear forms after opening one prime

By (563.7)--(563.8), either opened prime modulus exceeds `K^2` by a fixed power.  Fixing that prime leaves at most one `j` or one `k` on each one-dimensional fiber.  The resulting modular-hyperbola box is below the individual-modulus square-root-completion scale.  Thus ordinary prime BV, short AP distribution, or a single incomplete-Kloosterman completion does not yield the required `K^{-delta}`.

### 7.4 Averaged short-AP / shifted-correlation cancellation

Reorganizing `q_2-q_1=Delta a` turns the Möbius pair into short shifted correlations averaged over `(a,Delta)`.  Existing averaged Chowla / Möbius-on-shifted-prime theorems do give qualitative or logarithmic cancellation in broad shift families.  For example Lichtman's Theorem 1.3 obtains log-power-type savings for averaged Möbius correlations against fixed prime tuples.  This does not supply a fixed `K` power for the present semiprime-weighted, determinant-constrained family.

Recent almost-all-short-interval higher-uniformity results for `mu`, `Lambda`, and `d_k` likewise do not literally cover (563.20): the semiprime coefficient is a prime-window convolution evaluated on two coupled affine forms, and the required estimate is uniform after the fixed-target determinant and outer modulus families are restored.

---

## 8. Component and endpoint guardrails

1. **`Delta=0`.** This is the ordinary square diagonal and is retained as `O(ARKN^{o(1)})`; it is not part of the cancellation theorem.
2. **`(q,L)>1`.** Deleted separately by (563.11), not silently merged into the unit theorem.
3. **Proper prime powers of `q`.** Absent on Möbius support because `mu(q)=0`.
4. **Internal `p=t_1`.** Retained in `beta_K`; G563 does not claim a separate prime-square deletion.
5. **`(a,r)>1`.** As in G549, `e=(a,r)` forces `e|N` and descends to another coprime affine packet.  G563's new unit-overlap lemma and factor-size inequalities survive fixed subpower descents, but no whole-family uniform restoration theorem is claimed here.
6. **`(a,N)>1`.** The permutation `c->q_0(c)` used in the scalar BDH paragraph is not literal.  Those target-gcd fibers require the inherited descent bookkeeping; (563.14) is stated only on the primitive `(a,N)=1` face.
7. **Sharp top endpoints.** All power statements are on compact strict M1 cells with fixed positive margins and smooth/dyadic partitions.  No equality collar is promoted.
8. **Principal/zero terms.** No new character completion is used in the hard centered packet.  The scalar Möbius BDH input includes its correct progression mean (zero under the Möbius Criterion-U normalization); no principal character term is manually dropped.
9. **Family counts.** The complete `k` family is explicitly present in (563.2); no later hidden `#k` restoration is allowed.  Likewise the two prime families remain inside `beta_K` or its opened form.

---

## 9. Literature provenance checked for G563

- C. Hooley, *On the Barban--Davenport--Halberstam Theorem: III*, J. London Math. Soc. (2) 10 (1975), 249--256, DOI `10.1112/jlms/s2-10.2.249`.  The paper explicitly records the Möbius analogue of the BDH/Montgomery--Hooley variance.
- R. C. Vaughan, *On a variance associated with the distribution of general sequences in arithmetic progressions. II*, Philos. Trans. Roy. Soc. Lond. A 356 (1998), 793--809.  Harper's 2025 paper reproduces the relevant theorem and error terms: for `x>=Q>sqrt(x) log 2x`, Criterion-U/generalized-Criterion-U sequences have a Montgomery--Hooley variance formula with main size `Q sum|a_n|^2` and controlled errors.
- A. J. Harper, *Simple Barban--Davenport--Halberstam type asymptotics for general sequences*, J. London Math. Soc. 112 (2025), e70293; arXiv:2412.19644.  Used only to source-check the Vaughan/general-sequence interface and to compare against the modulus-dependent weight obstruction.
- O. Klurman, A. P. Mangerel, J. Teräväinen, *Multiplicative functions in short arithmetic progressions*, Proc. Lond. Math. Soc. 127 (2023); arXiv:1909.12280.  Theorems 1.5 and 1.6 provide almost-all-modulus variance/hybrid short-AP results for a fixed bounded multiplicative function, but not the `beta_K(L_{j,k})`-weighted family.
- J. D. Lichtman, *Averages of the Möbius Function on Shifted Primes*, Q. J. Math. 73 (2022); arXiv:2009.08969.  Theorem 1.3 gives averaged Möbius/prime-tuple correlations with logarithmic-type savings, not a fixed `K`-power theorem for (563.20).
- K. Matomäki, M. Radziwiłł, X. Shao, T. Tao, J. Teräväinen, *Higher uniformity of arithmetic functions in short intervals II. Almost all intervals*, arXiv:2411.05770, later Inventiones line.  Strong almost-all short-interval uniformity for `mu`, `Lambda`, and `d_k`; no literal specialization found for the present determinant-coupled prime-window semiprime covariance.

No checked source gives either the scalar fixed-depth power estimate (563.15) or the centered weighted estimates (563.18)/(563.21) with a fixed positive `delta` in the exact G563 geometry.

---

## 10. Final classification

| Item | G563 verdict |
|---|---|
| exact `K x K` high-R packet | **PASS / exact** |
| determinant stable across `k` | **PASS / exact** |
| `P>K^2` on strict M1 | **PASS / proved with fixed margin** |
| `T_1>K^2` on strict M1 | **PASS / proved with fixed margin** |
| one-prime opening gives long AP | **REFUTED** |
| nonunit `(q,b)>1` layer | **FIXED-POWER NEGLIGIBLE COMPONENT** |
| scalar/unweighted Möbius BDH part | **LOG-STRENGTH NEAR MISS; FIXED-K POWER OPEN** |
| actual semiprime-weighted Möbius BDH | **OPEN** |
| two-linear-form centered semiprime covariance | **OPEN / sharpened target** |
| existing averaged short-AP results give `K^{-delta}` | **NO LITERAL SOURCE FOUND** |
| full `M_R << ARK^(2-delta)` | **NOT PROVED** |
| M1 | **OPEN** |
| binary Goldbach | **OPEN** |

## Parent-facing conclusion

G563 narrows Route239's M1 high-quotient obstruction further.

The scalar Möbius progression is already a classical BDH-type object, but the checked unconditional quantitative remainders at `A=Q/K` still give only logarithmic-strength improvement over the trivial scale, not a fixed `K` power.  The true semiprime weight adds a second obstruction.  Nor can one simply open one of its two primes: strict M1 geometry places both prime factors beyond `K^2`, so the short affine box collapses to sparse modular-hyperbola incidences before standard AP technology can act.

After deleting the target-forced nonunit overlap, the genuinely live object is the **unit, centered, two-linear-form semiprime fluctuation coupled to the Möbius pair**:
\[
\boxed{
\sum_{a,c}\sum_{j,\Delta\ne0}
\mu(q_j)\mu(q_{j+\Delta})
\sum_{k\asymp K}
\beta_K^{\circ}(L_{j,k})
\overline{\beta_K^{\circ}(L_{j+\Delta,k})},
\qquad
q_{j+\Delta}L_{j,k}-q_jL_{j+\Delta,k}=N\Delta.
}
\]
Any fixed `K`-power saving over its trivial off-diagonal would close the top quotient component, but no current source-legal theorem checked by G563 supplies that saving.

**Goldbach remains OPEN.**
