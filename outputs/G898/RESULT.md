# G898 RESULT — second Buchstab correction beyond the `a_*` barrier

Date: 2026-09-01
Target: one adversarial sufficiently large fixed even integer `N` throughout.
Goldbach status: **OPEN**.

## Executive verdict

G898 finds a genuine second correction inside the repaired Bado/G856 architecture.  It is small, but it is explicit, source-compatible on a fixed rational rectangle, and large enough to move the optimized coefficient crossing strictly below the G856 threshold.

Let

\[
\vartheta(x)=\min\left\{\frac{1+x}{2},\frac{32-34x}{39},\frac{57}{64}-\frac{3x}{2}\right\}.
\]

On the rectangle

\[
\mathcal R:
\qquad
\frac{393}{2000}\le s\le\frac{79}{400},
\qquad
\frac{389}{2000}\le t\le\frac{39}{200},
\tag{E.1}
\]

we have `t<s`, the `s`-anatomy is on the third branch and the `t`-anatomy is on the first branch:

\[
\vartheta(s)=\frac{57}{64}-\frac{3s}{2},
\qquad
\vartheta(t)=\frac{1+t}{2}.
\tag{E.2}
\]

The exact margins

\[
\min_{\mathcal R}(\vartheta(t)-\vartheta(s))=\frac{11}{8000}>0,
\tag{E.3}
\]

\[
\min_{\mathcal R}(\vartheta(t)-2s-t)=\frac{3}{400}>0,
\tag{E.4}
\]

and

\[
\min_{\mathcal R}(\vartheta(s)-s-2t)=\frac{11}{1600}>0
\tag{E.5}
\]

permit two source-legal two-exposed-prime transfers.  The baseline transfer uses `q_2=ell` and total level `vartheta(s)`; the improved transfer uses `q_2=m` and total level `vartheta(t)`.  In both cases the other exposed prime can be absorbed into `q_1` or `q_3`, with the two alternatives overlapping because of (E.4) or (E.5).  The no-medium branch remains inside Lichtman Proposition 3.2 with a fixed power margin, and `(ell,m,d) -> ell m d` is injective because every prime factor of the sieve modulus `d` is `<m<ell`.

Opening the lower-sieve Buchstab identity one additional layer and replacing the baseline upper-sieve level by the improved level only on `R` gives the explicit positive saving

\[
\boxed{
C_2=
4\iint_{\mathcal R}
\left(
\frac1{\vartheta(s)-s-t}
-
\frac1{\vartheta(t)-s-t}
\right)
\frac{dt\,ds}{s t}.
}
\tag{E.6}
\]

A rigorous interval certificate gives

\[
\boxed{
\begin{aligned}
2.8067109725980127096633699966\times10^{-6}
<&\ C_2\\
<&2.8067109725980129836279633798\times10^{-6}.
\end{aligned}}
\tag{E.7}
\]

Thus G856's local coefficient

\[
\frac4L-\Delta(L)
\]

may be replaced by

\[
\boxed{\frac4L-\Delta(L)-C_2}
\tag{E.8}
\]

on the entire repaired support `1/2<=L<29/50`.  The rectangle (E.1) lies inside the favorable first-Buchstab range for every such `L`, since `2L-1<4/25<393/2000`.

If `K(a)` is G856's full repaired coefficient, define

\[
K_2(a)=K(a)-C_2[-\log(a-1)].
\tag{E.9}
\]

The persisted interval checker certifies the unique new crossing

\[
\boxed{
1.7510557131<a_2<1.7510557132.
}
\tag{E.10}
\]

G856 certified

\[
1.7510558011<a_*<1.7510558012,
\]

so the improvement is rigorously strict:

\[
\boxed{a_*-a_2>8.79\times10^{-8}.}
\tag{E.11}
\]

This is intentionally a narrow second correction rather than an attempted full optimization of all two-prime anatomy.  It proves that the `a_*` barrier of the one-Buchstab coefficient is not intrinsic to the repaired architecture.

**Promotion status.**  The algebraic/sieve-function correction, the rational source-fit margins and the interval root calculation are proved/finite-certified in this child.  The two-exposed-prime transfer is reconstructed from the same primary Lichtman Proposition 5.2/3.2 interfaces already hostilely audited in frozen G850/G851, with the new explicit-prime factor placements checked below.  Because this is a new strengthening not yet independently duplicated by a separate hostile child, G898 recommends parent status **candidate improvement / internally proved lemma pending duplicate audit**, not external theorem promotion.  Binary Goldbach remains OPEN.

---

## 1. Evidence boundary and immutable inputs

Current task SHA-256:

`tasks/G898.md`

`83d9e3bab56337165209cefea16876b9ec598069eb8160be8125dfbe97faae58`

Protocol:

`00_RESEARCH_PROTOCOL.md`

`67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`

Frozen project inputs used positively:

- G856 RESULT: `a1db4be693bfca3c0415b50025757d42c9120470f53b9b906a92ada6ba89f8e5`;
- G850 RESULT: `ba9606f246a6fddb3dcbb7c2294fcf26db0c0c611f80196c2697caac76fae97c`;
- G851 RESULT: `3a12773e7c60147f621f204856dac0af206bc7e659e10b2edef8c54a5d9ea988`;
- G801 RESULT: `38352019420c6c5837286a8692ed228de181c33de5bbaf64e1865f80e622b289`;
- G854 RESULT: `2211f8c093f1e4d1f1ca2dee1a93b5b80e9c5a3cb50441aa41d07d5e46984345`.

Primary source archive used for the new distribution fit:

`literature/lichtman_2309.08522_source.tar`

SHA-256

`a9ddb5eb9b402aa9b934dfdf5cf8f347bea64dbd2c82b6dd58299ac144a8425f`.

Primary published Runbo Li PDF, used only through the already-audited downstream `1.9728` comparison:

`outputs/G806/sources/li_2026_published.pdf`

SHA-256

`bb1acc7e2720360337ffd3e93c56aa4c76289dbe542cc29f72ec8eb6845e8a0e`.

No unfinished G893--G897 output was used positively during the derivation.  Those siblings were absent when G898 began and arrived only after the new rectangle transfer, `C2`, and root bracket had already been derived.  Before freeze, G898 performed a read-only late-arrival conflict check.  All five were frozen/hash-valid:

- G893 `1814b7a30b91b2ec7c06ff495eec72c798152b1fd620675640538d1476ffc5f2`;
- G894 `17015757237ebbbe30e90f1a5a2690aead25858371710b98f7805f33aac7ee0f`;
- G895 `ce31d9e1342ff51cda13863dd5eb48b210f1a021d9863f61c28f89b2461ad515`;
- G896 `fab2e49c0e5f92512c08ffe985307e6fe06dbc92c6a1fba01645dc9d5e9a4dcf`;
- G897 `5ae195491bd765ff02e26d792e06f329eb1e2ded9bca620e9179b048ea40fc5a`.

They do not overturn the G856 starting coefficient.  In particular G893/G895/G896 independently support the same `a_*` crossing.  G894 gives a **REPAIR, not FAIL** verdict: it adds the omitted local condition `sigma(L)<L/3` and requires fresh compact endpoint margins for each fixed `a>50/29`.  Both repairs are compatible with G898.  Indeed `sigma(L)<L/3` holds throughout `L<29/50`, while the G898 rectangle is a fixed compact interior box and all source epsilons are chosen only after its exact rational margins.  G897 independently reconstructs the earlier `(1+1.768)` chain without using G856.  These late siblings are evidence only, not premises of the G898 proof.

---

## 2. Current primary-source status audit

### 2.1 Lichtman

Jared Duker Lichtman, *Primes in arithmetic progressions to large moduli, and Goldbach beyond the square-root barrier*, arXiv:2309.08522.

The primary TeX archive was read directly.  The interfaces used here are:

- Proposition 5.2, TeX lines 1176--1194: the well-factorable convolution estimate with three modulus blocks `Q1,Q2,Q3`, arbitrary fixed logarithmic saving, and the displayed supremum over growing residues `0<|a|<x^(1+epsilon)`;
- the proof at lines 1273--1326, which shows how the three blocks are chosen and where the three anatomy facets arise;
- the well-factorable support/anatomy function at lines 1346--1394;
- modified Iwaniec upper/lower linear-sieve weights at lines 1610--1630;
- the standard linear-sieve functions at line 1738, including `F(u)=2 e^gamma/u` for `1<=u<=3` and `f(u)=2 e^gamma log(u-1)/u` for `2<=u<=4`.

A fresh arXiv status check on 2026-09-01 shows the active record still has only version `v1`, submitted 30 Aug 2023.  No later arXiv correction/withdrawal is listed.  This is the same version represented by the local source archive.

### 2.2 Runbo Li

Runbo Li, *On Chen's theorem, Goldbach's conjecture and almost prime twins II*, *Mathematical Reports* 28(78), nos. 1--2 (2026), 39--61, DOI `10.59277/mrar.2026.28.78.1.2.39`.

The current Romanian Academy journal contents page still lists the published article, and the author's current publication page still links it as a 2026 journal article.  No correction/retraction affecting the `1.9728` theorem was found in the targeted status check.  G898 does not reopen Li's internal sieve signs; it uses only the scalar fixed-target theorem already audited by G806/G856.

### 2.3 Bado manuscript

Idriss Olivier Bado, *Restricted almost-prime representations in the binary Goldbach problem*, August 2026 ResearchGate preprint.

A fresh search still exposes it as an August-2026 preprint.  G898 does **not** import the preprint as established literature.  Its role is historical/architectural; the positive theorem chain used here is the repaired frozen G850/G851/G856 reconstruction plus primary Lichtman/Li inputs.

---

## 3. Frozen G856 starting point

G856 proves on the true repaired support

\[
\frac12\le L<\frac{29}{50}
\tag{3.1}
\]

the local bad-semiprime coefficient

\[
B_1(L)=\frac4L-\Delta(L),
\tag{3.2}
\]

where

\[
\Delta(L)=4\int_{\sigma(L)}^{19/96}
\frac{h(\vartheta(s)/s-1)-h(L/s-1)}{s^2}\,ds,
\tag{3.3}
\]

\[
\sigma(L)=\max\{1/9,2L-1\},
\qquad
h(u)=\begin{cases}
0,&u\le2,\\
\log(u-1)/u,&2<u\le4.
\end{cases}
\tag{3.4}
\]

The global coefficient is

\[
K(a)=\int_{1/2}^{1/a}\frac{B_1(L)}{L(1-L)}\,dL
\tag{3.5}
\]

and G856 interval-certifies its crossing with Li's constant `1.9728` at

\[
1.7510558011<a_*<1.7510558012.
\tag{3.6}
\]

G898 leaves every earlier physical cleanup unchanged: fixed target `N`, unique orientation `r<=q`, terminal survivor excision, the `N-p=1` exception, moving-cutoff sign, singular-series normalization, prime-power removal, and the rule that a Heath--Brown/Mobius sign is dead once its discrepancy has entered an absolute norm.  The late G894 audit adds the harmless but necessary support condition `sigma(L)<L/3`; it holds because `L>1/2` gives `1/9<L/3` and `2L-1<L/3` is equivalent to `L<3/5`, while `29/50<3/5`.  G898 also follows G894's quantifier repair: every theorem statement is for a fixed `a>50/29`, so all endpoint/source epsilons are chosen beneath a fixed positive compact margin rather than at the open wall itself.

---

## 4. Which “second Buchstab prime” is being used

This point is essential for one-count.

The outer physical Buchstab identity is still

\[
S_\rho(N^{1/2})
=
S_\rho(N^\sigma)
-
\sum_\ell S_{\rho,\ell}(\ell).
\tag{4.1}
\]

Each physical bad object is assigned once to its first eligible prime `ell`.  G898 does not alter this partition.

To **lower-bound** a fixed positive layer `S_{rho,ell}(ell)`, choose a lower auxiliary cutoff `y<ell`.  Buchstab gives

\[
S_{\rho,\ell}(\ell)
=
S_{\rho,\ell}(y)
-
\sum_{y\le m<\ell}S_{\rho,\ell m}(m).
\tag{4.2}
\]

The `m` in (4.2) is an **auxiliary sieve prime in the lower-bound construction**, not a second assignment of an element of the physical outer layer.  Indeed the objects in the subtracted auxiliary terms are precisely objects excluded when the cutoff is raised from `y` to `ell`.

Multiplying (4.2) by the still-live outer minus sign gives

\[
-S_{\rho,\ell}(\ell)
=
-S_{\rho,\ell}(y)
+
\sum_{y\le m<\ell}S_{\rho,\ell m}(m).
\tag{4.3}
\]

Thus the auxiliary `m`-terms are **positive refill terms in the final upper-bound chronology**.  The legal way to improve the final upper bound is to make their upper-sieve bounds smaller.  No inner Mobius sign is being resurrected.

This is exactly what G898 does on the small rectangle `R`.

---

## 5. The rational rectangle

Set

\[
s_0=\frac{393}{2000}=0.1965,
\quad
s_1=\frac{79}{400}=0.1975,
\tag{5.1}
\]

\[
t_0=\frac{389}{2000}=0.1945,
\quad
t_1=\frac{39}{200}=0.195.
\tag{5.2}
\]

Then

\[
t_1<\frac{25}{128}<s_0<s_1<\frac{19}{96}.
\tag{5.3}
\]

Therefore

\[
\vartheta(t)=\frac{1+t}{2}
\quad(t_0\le t\le t_1),
\tag{5.4}
\]

and

\[
\vartheta(s)=\frac{57}{64}-\frac{3s}{2}
\quad(s_0\le s\le s_1).
\tag{5.5}
\]

The branch inequalities are checked exactly in `CHECKER.py`, not inferred from a floating grid.

The smallest anatomy gain occurs at `(s0,t0)`:

\[
\vartheta(t_0)-\vartheta(s_0)
=\frac{11}{8000}.
\tag{5.6}
\]

For every repaired `L<29/50`,

\[
\sigma(L)\le 2\frac{29}{50}-1=\frac4{25}=0.16<s_0.
\tag{5.7}
\]

Hence the whole rectangle is available uniformly in the local coefficient calculation all the way to the true support wall.

---

## 6. Baseline two-exposed-prime transfer on `R`

The auxiliary term has modulus

\[
\ell m d,
\qquad
\ell\asymp x^s,
\quad m\asymp x^t,
\quad P^+(d)<m<\ell.
\tag{6.1}
\]

First reproduce the baseline upper-sieve level `Theta_0=vartheta(s)`.  The remaining upper-sieve weight has level

\[
d\le x^{\Theta_0-s-t-O(\epsilon)}.
\tag{6.2}
\]

In a Type-II Heath--Brown cell isolate

\[
U=x^\nu,
\qquad
\eta_{HB}\le\nu\le 1/3-\eta_{HB}.
\tag{6.3}
\]

Use Lichtman Proposition 5.2 with the distinguished block

\[
Q_2\asymp\ell\asymp x^s.
\tag{6.4}
\]

As in G850, choose the target `Q1` exponent `nu-2 epsilon`.  The explicit prime `m` may be absorbed into either `Q1` or `Q3`.

### Case B0-1: `m` in `Q1`

This is legal when

\[
\nu-2\epsilon\ge t.
\tag{6.5}
\]

Write `Q1=m d1`; well-factorability of the modified upper-sieve weight supplies the needed complementary split of `d`, and the map `(m,d1)->m d1` is injective because `P^+(d1)<m`.  The resulting `Q1` coefficient is therefore 1-bounded after the same normalization as G850.

### Case B0-2: `m` in `Q3`

The target exponent of `Q3` is

\[
\Theta_0-s-\nu+2\epsilon.
\tag{6.6}
\]

So this case is legal when

\[
\nu\le\Theta_0-s-t+2\epsilon.
\tag{6.7}
\]

The two cases overlap provided, after reserving a sufficiently small fixed source epsilon,

\[
\Theta_0>s+2t.
\tag{6.8}
\]

On `R`, the exact worst margin is

\[
\min_{R}(\vartheta(s)-s-2t)=\frac{11}{1600}.
\tag{6.9}
\]

Thus the entire Type-II interval is covered with fixed room.

Once the explicit `m` is placed, the three numerical source inequalities are literally the same principal inequalities as in G850 with distinguished exponent `s`; hence they are satisfied by `Theta_0=vartheta(s)` after a fixed epsilon reserve.

---

## 7. Improved two-exposed-prime transfer on `R`

Now take

\[
\Theta_1=\vartheta(t)=\frac{1+t}{2}.
\tag{7.1}
\]

Use Lichtman Proposition 5.2 with

\[
Q_2\asymp m\asymp x^t.
\tag{7.2}
\]

The larger explicit prime `ell` is absorbed into `Q1` or `Q3`.

### Case B1-1: `ell` in `Q1`

This is legal when

\[
\nu-2\epsilon\ge s.
\tag{7.3}
\]

Because every prime of the corresponding sieve factor is `<m<ell`, the representation `ell d1` is again injective and its coefficient is 1-bounded after normalization.

### Case B1-2: `ell` in `Q3`

This is legal when

\[
\nu\le\Theta_1-s-t+2\epsilon.
\tag{7.4}
\]

The two cases cover all `nu` if

\[
\Theta_1>2s+t.
\tag{7.5}
\]

On `R`,

\[
\min_R(\vartheta(t)-2s-t)=\frac3{400}.
\tag{7.6}
\]

Thus a small fixed epsilon can be chosen after the rational rectangle so that all source inequalities remain strict.

Because `t<25/128`, the active anatomy facet is

\[
\Theta_1=\frac{1+t}{2}.
\]

The other two facets have fixed positive room; in particular the closest branch collision is still separated at `t=t1`.  Therefore, after subtracting the usual fixed epsilon reserve, the four hypotheses of Lichtman Proposition 5.2 follow exactly as in G850 with `s` replaced by `t`.

This is the key new analytic step: the auxiliary prime `m` becomes the distinguished source block, and the already-exposed `ell` is treated as part of another legal bounded modulus coefficient.

---

## 8. No-medium branch and other repaired interfaces

If no Heath--Brown factor lies in the medium interval, the G850/G851 dichotomy again leaves exactly two large prime-expansion variables and a product `M=x^{O(eta_HB)}` of the remaining small variables.

Lichtman Proposition 3.2 permits modulus

\[
Q\le(x/M)^{2/3-3\epsilon}.
\tag{8.1}
\]

On the improved rectangle

\[
\Theta_1\le\vartheta(t_1)=\frac{239}{400}=0.5975,
\tag{8.2}
\]

so the zero-order gap from `2/3` is larger than `0.069`.  Choosing the G850 margin hierarchy smaller than this gap closes the no-medium branch.

The source's absolute modulus sum does not introduce representation multiplicity.  Since

\[
P^+(d)<m<\ell,
\tag{8.3}
\]

the largest prime factor of `ell m d` is `ell` and the second largest is `m`; hence

\[
(\ell,m,d)\longmapsto \ell m d
\tag{8.4}
\]

is injective.

All other repaired interfaces are inherited without a new exponent cost:

- `(ell m d,N)=1` is physical from the `P_N` support;
- coupled parent-prime range inequalities are separated before regrouping, exactly as in G850/G851;
- the two Heath--Brown logarithms are removed/normalized before the source estimate;
- divisor-bounded tails are discarded with the same Lichtman divisor-function argument;
- proper prime powers are removed only after using the arithmetic-discrepancy modulus bound;
- unit atoms in well-factorable splits are separated first;
- no internal HB/Mobius sign is used after the absolute discrepancy estimate.

### Moving `m` cutoff

Partition the `m` interval into multiplicative packets `Z<m<=Z(1+eta_B)`.  For a positive auxiliary upper term,

\[
S(\mathcal A_{\ell m},m)\le S(\mathcal A_{\ell m},Z).
\tag{8.5}
\]

The overcount is

\[
S(\mathcal A_{\ell m},Z)-S(\mathcal A_{\ell m},m)
=
\sum_{Z\le p<m}S(\mathcal A_{\ell m p},p)\ge0.
\tag{8.6}
\]

Dropping the residual sift by positivity and using one-count of the fixed dyadic prime-pair product gives `O(x/(ell m p)+1)` per triple.  Summed over one short packet and then over `O(eta_B^{-1})` packets, the total is

\[
O(\eta_B x+\eta_B x^{s+2t+o(1)}).
\tag{8.7}
\]

On `R`, `s+2t<0.588`, so the second term is power-saving; taking `eta_B=(log x)^{-B}` with `B` large gives arbitrary logarithmic saving.  Thus the upper-sieve weight may be frozen on each `m` packet without circular distribution input.

---

## 9. Exact sieve-function identity and the coefficient sign

This section fixes the normalization and prevents a guessed factor.

Normalize the standard linear-sieve functions by

\[
\bar F(u)=\frac{F(u)}{2e^\gamma},
\qquad
\bar f(u)=\frac{f(u)}{2e^\gamma}.
\tag{9.1}
\]

On the ranges used here,

\[
\bar F(u)=\frac1u,
\qquad 1\le u\le3,
\tag{9.2}
\]

and

\[
\bar f(u)=\frac{\log(u-1)}u=h(u),
\qquad 2<u\le4.
\tag{9.3}
\]

Fix `s` and set the baseline remaining lower-sieve exponent

\[
D_s=\vartheta(s)-s.
\tag{9.4}
\]

The standard differential-difference relation

\[
(u\bar f(u))'=\bar F(u-1)
\tag{9.5}
\]

gives, by direct differentiation,

\[
\boxed{
\frac{d}{dt}\left[\frac{\bar f(D_s/t)}{t}\right]
=-\frac{\bar F(D_s/t-1)}{t^2}.
}
\tag{9.6}
\]

Thus the baseline lower-sieve main term at cutoff `ell=x^s` is exactly reconstructed from a lower cutoff plus the upper-sieve refill integral in (4.2).  No heuristic continuum approximation is being introduced beyond the same standard Riemann-sum passage already used in G856.

For an auxiliary prime `m=x^t`, the baseline upper-sieve parameter is

\[
v_0(s,t)=\frac{\vartheta(s)-s-t}{t},
\tag{9.7}
\]

while the improved transfer gives

\[
v_1(s,t)=\frac{\vartheta(t)-s-t}{t}.
\tag{9.8}
\]

`CHECKER.py` verifies at all monotonic extreme corners that

\[
1<v_0<v_1<3
\tag{9.9}
\]

throughout `R`.  Therefore (9.2) applies literally.

The positive refill terms in (4.3) have upper main coefficient `bar F(v)`.  Since `vartheta(t)>vartheta(s)`,

\[
\bar F(v_1)<\bar F(v_0).
\tag{9.10}
\]

Replacing the baseline upper bound by the improved one on `R` therefore **decreases** the final bad-count upper coefficient.  The physical outer sign has never been erased; internal analytic signs are irrelevant after the discrepancy norm.

Multiplying the improvement in (9.6) by the same outer density `4 ds/s` that produces G856's `4h(u)ds/s^2` gives exactly

\[
C_2=
4\int_{s_0}^{s_1}\int_{t_0}^{t_1}
\frac{\bar F(v_0)-\bar F(v_1)}{s t^2}\,dt\,ds.
\tag{9.11}
\]

Using `bar F(v)=1/v`, this is (E.6).  The factor `4` is therefore inherited exactly from the G856 normalization, not guessed.

---

## 10. Closed one-dimensional form for `C_2`

On `R`, put

\[
A(s)=\frac{57}{64}-\frac{5s}{2},
\qquad
C(s)=1-2s.
\tag{10.1}
\]

Then

\[
\vartheta(s)-s-t=A(s)-t,
\tag{10.2}
\]

and

\[
\vartheta(t)-s-t=\frac{C(s)-t}{2}.
\tag{10.3}
\]

Hence the inner integral can be evaluated exactly:

\[
\begin{aligned}
C_2
=4\int_{s_0}^{s_1}\frac{ds}{s}
\Bigg[&\frac1{A(s)}
\log\frac{t_1(A(s)-t_0)}{t_0(A(s)-t_1)}\\
&-\frac2{C(s)}
\log\frac{t_1(C(s)-t_0)}{t_0(C(s)-t_1)}\Bigg].
\end{aligned}
\tag{10.4}
\]

`CHECKER.py` interval-evaluates (10.4) by composite Simpson with an interval enclosure for the fourth derivative on every panel.  The rational endpoints `t0,t1` are passed as exact interval parameters.

This last detail matters: an early diagnostic implementation embedded the non-dyadic rationals through `lambdify`, silently converting them to binary floats and shifting the result by about `7.5e-18`.  The persisted checker repairs this and was independently cross-checked against the original double integral at 100 decimal digits before the interval certificate was accepted.

The final rigorous enclosure is (E.7).

---

## 11. New global coefficient and root

Because the rectangle is available for every `L` in (3.1), its saving is the same constant `C2` in every local block:

\[
B_2(L)=\frac4L-\Delta(L)-C_2.
\tag{11.1}
\]

G856 already proved

\[
\frac4L-\Delta(L)
>
\frac{200}{29}-\frac{75\log3}{19}.
\tag{11.2}
\]

The right side exceeds `2.5599`, whereas `C2<3e-6`.  Consequently

\[
B_2(L)>0
\tag{11.3}
\]

uniformly on the full support.

Thus the global coefficient is strictly decreasing in `a` and

\[
\begin{aligned}
K_2(a)
&=\int_{1/2}^{1/a}\frac{B_2(L)}{L(1-L)}\,dL\\
&=K(a)-C_2\int_{1/2}^{1/a}\frac{dL}{L(1-L)}\\
&=\boxed{K(a)-C_2[-\log(a-1)]}.
\end{aligned}
\tag{11.4}
\]

The checker recomputes G856's six exact reversed integrals with interval Simpson and combines them with the independent interval `C2`.

At

\[
a_-=1.7510557131,
\]

it certifies

\[
K_2(a_-)-1.9728
\in
[2.6889999051,3.0947650826]\times10^{-10}>0.
\tag{11.5}
\]

At

\[
a_+=1.7510557132,
\]

it certifies

\[
K_2(a_+)-1.9728
\in
[-6.4404715965,-6.0347064163]\times10^{-10}<0.
\tag{11.6}
\]

By (11.3), `K2` is strictly decreasing, so

\[
\boxed{1.7510557131<a_2<1.7510557132.}
\tag{11.7}
\]

Comparing with G856 (3.6) gives the strict certified separation (E.11).

A high-precision non-rigorous diagnostic value, retained only for orientation, is

\[
a_2\approx1.75105571313255125866.
\tag{11.8}
\]

The theorem statement uses only the interval bracket (11.7).

---

## 12. Fixed-target consequence and promotion firewall

The downstream G856 chain compares the bad-semiprime upper coefficient with Runbo Li's fixed-target lower constant `1.9728`.  Replacing `K` by the smaller `K2` changes none of the terminal count, singular-series, one-count, or normalization arguments.

Consequently, **within the repaired project chain and subject to independent duplication of the new G898 transfer before parent promotion**, every fixed

\[
a>a_2
\]

has a coefficient gap

\[
K_2(a)<1.9728.
\]

This is a candidate strengthening of the project's Proposition `(1+a)` theorem from `a>a_*` to `a>a_2`.

G898 deliberately does **not** label this a new externally verified theorem.  The second-transfer factor placement is novel to this child and deserves a hostile duplicate even though every positive external theorem interface was read directly and the exponent margins are rationally explicit.

It is also nowhere near binary Goldbach: `a_2` is still approximately `1.7510557`, whereas Goldbach corresponds essentially to `a=1`.

---

## 13. One-count/sign chronology ledger

1. The fixed adversarial target `N` is never averaged.
2. Each physical bad semiprime remains oriented once by `r<=q`.
3. The outer Buchstab identity (4.1) is unchanged; each physical object has one first eligible `ell`.
4. The auxiliary `m` in (4.2) belongs to a lower-sieve identity.  It is not a second physical assignment of a survivor.
5. The outer `ell` layer has sign `-`; after (4.2), the auxiliary `m` upper-sieve refill has sign `+` in (4.3).
6. G898 improves the argument by **reducing this positive refill upper bound**, hence subtracting the positive constant `C2` from the final upper coefficient.
7. Modified upper-sieve weights on the refill remain algebraically signed.  Their factorization does not create a new physical representation.
8. Heath--Brown/Mobius signs remain exact until an error discrepancy enters an absolute norm.  G898 never uses such a sign afterward.
9. No `kappa` or spectral root-number sign crosses the Lichtman theorem boundary into the physical main term.
10. The new correction is entirely generated by the still-visible physical Buchstab chronology plus the monotonicity of the upper linear-sieve function under a larger legal distribution level.

No sign resurrection or physical double count was found.

---

## 14. Claim-status ledger

- **proved_lemma:** exact rational rectangle branch identities (5.3)--(5.6).
- **proved_lemma:** baseline two-exposed-prime Type-II coverage using `q2=ell`, with exact coverage margin `11/1600`.
- **proved_lemma:** improved two-exposed-prime Type-II coverage using `q2=m`, with exact coverage margin `3/400`.
- **proved_lemma / literature-dependent:** full two-exposed transfer on `R`, using Lichtman Proposition 5.2 in medium cells and Proposition 3.2 in the no-medium complement, together with the frozen G850/G851 Heath--Brown/separation/tail/log repairs.
- **proved_lemma:** exact normalized sieve-function identity (9.6) and sign of the second correction.
- **finite_verified:** interval enclosure (E.7) for `C2`.
- **finite_verified:** root bracket (11.7), including an independent recomputation of the G856 six-integral coefficient.
- **literature:** Lichtman primary arXiv/source-TeX distribution propositions; Runbo Li published fixed-target `1.9728` lower theorem.
- **candidate improvement / pending hostile duplicate:** repaired Proposition `(1+a)` for every fixed `a>a2` using the new G898 transfer.
- **open:** optimization over the full two-/three-prime anatomy region; further Buchstab/switching improvements; binary Goldbach.

---

## 15. Sharp successor target

G898 does not need a new external distribution theorem merely to beat `a_*`: the tiny rational rectangle already closes with the existing primary Lichtman convolution estimates.

The natural next theorem target is stronger:

> **Full two-exposed-prime anatomy transfer.**  For `ell=x^s`, `m=x^t`, `P^+(d)<m<ell`, determine the maximal total level `Theta_2(s,t)` for the fixed-`N` prime-prime convolution discrepancy with modulus `ell m d`, using all legal placements of the two explicit primes into the three Lichtman modulus blocks and the multi-prime well-factorable support factorization.  Then integrate the resulting `F`-saving over the entire positive region `Theta_2(s,t)>vartheta(s)`.

The narrow G898 rectangle proves that this successor functional is nonzero.  It does not claim the rectangle is remotely optimal.

A separate hostile duplicate should first rederive Sections 6--9 before the parent promotes the new numerical exponent.

---

## Final conclusion

The one-Buchstab root

\[
1.7510558011<a_*<1.7510558012
\]

is not a genuine barrier of the repaired architecture.  A second lower-sieve Buchstab/anatomy layer on the explicit rational rectangle (E.1) permits the distinguished Lichtman modulus block to switch from `ell` to the slightly smaller auxiliary prime `m`.  The exact factor-placement inequalities leave fixed positive room, the no-medium branch remains source-legal, and the standard sieve-function differential relation turns the improvement into the positive constant

\[
C_2\approx2.806710972598013\times10^{-6}.
\]

The resulting coefficient crossing is rigorously

\[
\boxed{1.7510557131<a_2<1.7510557132},
\]

strictly below `a_*` by more than `8.79e-8`.

This is a small but real new correction.  It should receive an independent hostile duplicate before parent-level theorem promotion.  It does not prove binary Goldbach.

\[
\boxed{\text{Goldbach remains OPEN.}}
\]
