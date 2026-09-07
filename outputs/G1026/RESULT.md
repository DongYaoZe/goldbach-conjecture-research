# G1026 RESULT ? three-Buchstab source enumeration, rigorous dominant-cell certificate, and a new safe restricted-Goldbach point

Date: 2026-09-02
Target: one fixed adversarial sufficiently large even integer `N` throughout.
Goldbach status: **OPEN**.

## Executive verdict

\[
\boxed{\textbf{PARTIAL PASS ? NEW RIGOROUS THIRD-BUCHSTAB SAVING; FULL THREE-LAYER OPTIMUM NOT CERTIFIED.}}
\]

G1026 completes the **source-side enumeration** of the top-three-prime actions supplied by Lichtman's primary factorization theorem and gives a rigorous, sign-safe, outward-interval certificate for a large explicit subfamily of the dominant third action.  Combining this new third-layer saving with the frozen G960 two-Buchstab core yields the conservative coefficient crossing

\[
\boxed{1.75103496<a_{\rm safe}<1.75103497.}
\tag{0.1}
\]

Therefore the explicit point

\[
\boxed{a=1.75103497}
\tag{0.2}
\]

is certified by the stated frozen inputs and primary source interface: for every sufficiently large fixed even `N`, the same fixed-target endgame as frozen G960 gives primes `P,q` and `r=1` or prime with

\[
\boxed{N=P+rq,\qquad r\le q^{0.75103497}.}
\tag{0.3}
\]

This improves the maintained Route426 point `1.7510548` by

\[
1.7510548-1.75103497=1.983\times10^{-5}.
\tag{0.4}
\]

However, (0.1) is the crossing of a **deliberately conservative explicit correction**, not the globally optimized two-/three-Buchstab threshold.  The task's stronger request for the complete source-legal three-layer optimum cannot be honestly claimed at the final dependency gate because the full source-legal two-prime optimizer (G961/G1025) is unavailable, and G1026 interval-certifies only one explicit `u<=4` third-action subpartition rather than every disjoint winner cell.  The correct final status is therefore a new rigorous theorem-sized saving plus a sharp remaining optimization target, not a claim of full optimality.

Binary Goldbach remains OPEN.

---

## 1. Evidence boundary

Task packet:

`tasks/G1026.md`

SHA-256

`6de3fd27fa3cbf948e43bc05cdbfd7ce533275a2cf1b49b2fa28021dccd3b45d`.

Protocol:

`00_RESEARCH_PROTOCOL.md`

SHA-256

`67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.

Maintained parent starting point:

- Route426, `PARENT_ROUTE_426_promoted_two_Buchstab_1p7510548.md`, SHA-256
  `87feb55d255e410d2ef988c36e41457c90d4dc38e01090ef8ea262f736d551e9`.

Frozen positive project inputs actually used:

- **G959**, independent outward interval engine for the repaired Route417 coefficient, final RESULT SHA-256
  `d8aa90ac9d0e78caa78bd653fbae34f8f42906129b7524408b46e7739124f0d4`;
- **G960**, source-shrunk two-Buchstab theorem, fixed-target cleanup, and end-to-end bridge, final RESULT SHA-256
  `988b1620eac3984d4b6335545f518d1c3655785b21f79851dc7edd86d1557d52`.

At G1026's final dependency gate:

- G961 had no final RESULT;
- G1021 and G1022 had no output directories;
- G1023 and G1024 had no final RESULT;
- G1025 had no output directory;
- G962's RESULT existed but was no longer read-only and had no valid final sidecar at the final gate.  G962 was therefore treated only as historical guidance and **is not a positive premise of (0.2)**.

This boundary is important: G1026 independently re-read the load-bearing Lichtman primary formula instead of promoting an unfinished or mutable sibling result.

---

## 2. Primary source gate

Primary local archive:

`literature/lichtman_2309.08522_source.tar`

SHA-256

`a9ddb5eb9b402aa9b934dfdf5cf8f347bea64dbd2c82b6dd58299ac144a8425f`.

Jared Duker Lichtman, *Primes in arithmetic progressions to large moduli, and Goldbach beyond the square-root barrier*, arXiv:2309.08522.

The primary TeX was read directly.  Load-bearing locations are:

1. Proposition `proposition:MainProp`, TeX lines 1176--1194, giving the triply well-factorable convolution estimate with literal source epsilon losses;
2. the anatomy function, lines 1353--1367;
3. Proposition `prop:piecewiseeta`, lines 1370--1394;
4. its proof, especially lines 1544--1605, which identifies the consecutive-product, nonconsecutive-pair, and greedy alternatives.

A current arXiv check on 2026-09-02 still showed arXiv:2309.08522 as the 30 Aug 2023 submission with no later version displayed and no withdrawal/correction notice found.  Maynard's well-factorable paper used in frozen G960 remains published as *Memoirs AMS* 306 (2025), no. 1543; no correction/withdrawal affecting the frozen interface was found in the current AMS record.

No new positive external theorem beyond this directly checked Lichtman interface is imported by G1026.  The explicit linear-sieve branch used below is inherited through frozen G960's already source-audited linear-sieve input.

---

## 3. Exact top-three-prime source enumeration

Write the ordered exposed Buchstab exponents as

\[
s>v>w>0,
\qquad
\ell\asymp x^s,
\quad p\asymp x^v,
\quad q\asymp x^w,
\tag{3.1}
\]

and put

\[
\mu=\frac{25}{128},
\qquad
\vartheta(t)=\min\left\{
\frac{1+t}{2},
\frac{32-34t}{39},
\frac{57}{64}-\frac{3t}{2}
\right\}.
\tag{3.2}
\]

For `s<=mu`, Lichtman's Proposition `piecewiseeta` gives the exact source envelope

\[
\Theta_3(s,v,w)=\max\{B_0,A_{123},A_{w1},A_{w2},A_{13},A_{23}\},
\tag{3.3}
\]

where the two-prime baseline is

\[
B_0(s,v)=\max\{\vartheta(s),\vartheta(v),\vartheta(s+v)\},
\tag{3.4}
\]

and the five genuinely third-prime-dependent candidate actions are

\[
A_{123}=\vartheta(s+v+w),
\tag{3.5}
\]

\[
A_{w1}=w_*(s,v,w),
\qquad
A_{w2}=w_*(s,w,v),
\tag{3.6}
\]

\[
A_{13}=\psi(\vartheta(s+w),s+2v+w),
\tag{3.7}
\]

\[
A_{23}=\psi(\vartheta(v+w),2s+v+w),
\tag{3.8}
\]

with

\[
\psi(X,Y)=X\,\mathbf 1_{X\ge Y}
\tag{3.9}
\]

and, after specializing the spectral exponent to `7/32` and Goldbach residue exponent to one,

\[
w_*(t_1,t_2,t_3)
=
\psi\left(
\min\left\{
\frac{66-34t_3}{107},
\frac{153}{256}-\frac{3t_3}{8},
1-2t_2
\right\},
\frac{1+t_1}{2}
\right).
\tag{3.10}
\]

This is the complete list of top-three-prime source actions in the primary proposition.  A formal disjoint winner partition is obtained by fixing any deterministic tie order on the five `A` terms and defining

\[
\mathcal C_j
=
\{A_j>B_0,\ A_j\ge A_i\text{ for earlier/later indices according to that tie rule}\}.
\tag{3.11}
\]

The cells `C_123,C_w1,C_w2,C_13,C_23` are pairwise disjoint up to measure-zero faces and their union is exactly the region where the primary top-three-prime envelope improves the baseline (3.4).

This source enumeration is exact.  What is **not** claimed is that (3.4) is the globally strongest possible two-prime transfer after every residual-factor placement: G958 already found that finite exposed-prime assignments do not by themselves exhaust every legal residual well-factorable placement.  This is the first reason the phrase ?full globally optimized two-/three-Buchstab polytope? remains too strong without a completed G961/G1025-type theorem.

---

## 4. Fixed source shrink

Fix

\[
\varepsilon=10^{-10},
\qquad
\vartheta_*(t)=\vartheta(t)-20\varepsilon.
\tag{4.1}
\]

The `20 epsilon` shrink is independently compatible with the literal inequalities of Lichtman Proposition 5.2.  If the distinguished source block has exponent `t`, the medium factor has exponent `nu`, and the total source level is

\[
\Theta=\vartheta(t)-20\varepsilon,
\]

choose total block exponents

\[
A=\nu-2\varepsilon,
\qquad B=t,
\qquad C=\Theta-t-\nu+2\varepsilon.
\tag{4.2}
\]

Then:

- `Q1<N x^{-epsilon}` has one epsilon of room;
- the `N^2Q2Q3^2` exponent is at most `1-36 epsilon`, hence below `1-8 epsilon`;
- the residue-dependent `a^theta NQ1Q2^5Q3^2` exponent is at most `2-38 epsilon`, hence below `2-15 epsilon`;
- the spectral inequality is also strictly inside its `2-15 epsilon` wall because the second anatomy branch gives
  \[
  (2+2\theta)\vartheta(t)+(3-4\theta)t\le2,
  \]
  and substituting `Theta=vartheta(t)-20 epsilon`, `theta=7/32`, leaves more than the required fixed epsilon reserve.

Thus G1026 never uses a principal anatomy endpoint as though the source theorem had no epsilon loss.

---

## 5. Sign-safe third Buchstab chronology

For a positive second Buchstab layer, the physical third opening is

\[
S(\mathcal A_{\ell p},p)
=
S(\mathcal A_{\ell p},z)
-
\sum_{z\le q<p}S(\mathcal A_{\ell p q},q).
\tag{5.1}
\]

In the final bad-semiprime upper chronology the layers have signs

\[
\boxed{-,+,-}.
\tag{5.2}
\]

Therefore a stronger **lower** estimate for the positive `S(A_{ell p q},q)` term decreases the upper bound only if the complete old third-prime family is first reconstructed at the old level.  G1026 enforces this locally before taking any gain.

On a fixed `(s,v)` cell with baseline `T2=B0(s,v)-20 epsilon`, a sufficient all-third-prime coverage condition is

\[
\boxed{T_2>s+3v.}
\tag{5.3}
\]

Indeed every physical third prime has `0<w<v`, and the two old assignments overlap already from the stronger worst-case inequality `T2>s+v+2w` at `w=v`.  Cells failing (5.3) are given zero G1026 credit.

The moving third cutoff is frozen on short multiplicative packets in the unfavorable direction.  On G1026's retained geometry,

\[
s+v+2w<4s<\frac{25}{32}<1,
\tag{5.4}
\]

so the elementary packet error is `O_A(x log^{-A}x)` for arbitrary fixed `A` after choosing the packet exponent large enough.

After freezing, every residual sieve prime is below `q<p<ell`; hence the three largest prime factors of the source modulus uniquely recover `ell,p,q`.  There is no `2`, `3`, or `3!` restoration factor.

No Mobius, kappa, Heath--Brown, or spectral sign that has crossed an absolute-value theorem is reused.  The only sign resource is the live physical Buchstab sign in (5.1).

---

## 6. Dominant certified source cell

G1026 obtains a rigorous saving from a strict subpartition of `C_23`, the nonconsecutive-pair action

\[
A_{23}=\psi(\vartheta(v+w),2s+v+w).
\tag{6.1}
\]

The retained branch satisfies

\[
\frac19<s<\frac{25}{128},
\qquad
s+v>\frac{25}{128},
\qquad
v+w<\frac{25}{128}.
\tag{6.2}
\]

Consequently the two source levels are explicit:

\[
T_2
=rac{57}{64}-\frac32(s+v)-20\varepsilon,
\tag{6.3}
\]

\[
T_7
=rac{1+v+w}{2}-20\varepsilon,
\tag{6.4}
\]

subject to the exact action gate

\[
T_7\ge2s+v+w.
\tag{6.5}
\]

The new lower-sieve parameters are

\[
u_0=\frac{T_2-s-v-w}{w},
\qquad
u_1=\frac{T_7-s-v-w}{w}.
\tag{6.6}
\]

G1026 retains only boxes for which the complete old-level firewall (5.3), the action gate, `T7>T2`, and

\[
2<u_0<u_1<4
\tag{6.7}
\]

hold on the **entire box**.

On (6.7), the normalized lower linear-sieve function is explicitly

\[
h(u)=\frac{\log(u-1)}u.
\tag{6.8}
\]

Thus no numerical solution of a sieve DDE for `u>4` enters the load-bearing proof.

---

## 7. Exact box parametrization and outward lower sum

Use normalized coordinates

\[
r=\frac vs,
\qquad
t=\frac wv,
\qquad
v=sr,\quad w=srt.
\tag{7.1}
\]

The Jacobian is

\[
dv\,dw=s^2r\,dr\,dt.
\tag{7.2}
\]

The third-layer coefficient increment is therefore

\[
E_3
=4\iiint
\frac{W_a(s)}{s^2r^2t^2}
\bigl(h(u_1)-h(u_0)\bigr)
\,ds\,dr\,dt,
\tag{7.3}
\]

where

\[
W_a(s)=
\int_{1/2}^{\min(1/a,\vartheta_*(s))}
\frac{dL}{L(1-L)}.
\tag{7.4}
\]

On the retained branch, (6.3)--(6.4) give explicit rational formulas for `u0,u1`.  Under the old-cover inequality (5.3), both functions decrease in each of `s,r,t`.  For example, with `B=57/64-20 epsilon`,

\[
u_0=rac{B}{srt}-\frac{5}{2rt}-\frac{5}{2t}-1,
\tag{7.5}
\]

and (5.3) implies the coefficients needed for all three partial derivatives to be negative.  Similarly, with `A=1/2-20 epsilon`,

\[
u_1=rac{A}{srt}-\frac1{rt}-\frac1{2t}-\frac12
\tag{7.6}
\]

is decreasing throughout the retained range.

Since `h` is increasing on `(2,4)`, a rational box

\[
[s_a,s_b]\times[r_a,r_b]\times[t_a,t_b]
\]

has the rigorous lower bound

\[
4\,\Delta s\Delta r\Delta t\,
\frac{W_a(s_a)}{s_b^2r_b^2t_b^2}
\left[h(u_1(s_b,r_b,t_b))-h(u_0(s_a,r_a,t_a))\right],
\tag{7.7}
\]

provided all source/sign/window inequalities hold on the whole box.  Because those branch inequalities are affine or multi-affine after (7.1), checking all rational corners is sufficient; a box not certified in this way contributes **zero** to the lower sum.

`E3_CERT.py` uses the exact rational grid

\[
96\times144\times144
\tag{7.8}
\]

and outward `mpmath.iv` intervals only for the logarithms in (7.7).  It accepts 5258 whole boxes and certifies, at `a=1.751035`,

\[
\boxed{
E_{3,\rm box}
\in
[0.00018124083491619442646330578951972392916107128124\ldots,
 0.00018124083491619442646330578951972392916107128125\ldots].}
\tag{7.9}
\]

In particular the simple rational constant

\[
\boxed{S_3:=\frac9{50000}=0.00018}
\tag{7.10}
\]

is rigorously safe.

The certificate also records strictly positive whole-box margins:

\[
T_2-(s+3v)\ge0.1137067986\ldots,
\tag{7.11}
\]

\[
T_7-(2s+v+w)\ge0.1521583819\ldots,
\tag{7.12}
\]

\[
T_7-T_2\ge0.0094865259\ldots,
\tag{7.13}
\]

and accepted parameter range

\[
2.65538\ldots\le u_0<u_1\le3.86883\ldots<4.
\tag{7.14}
\]

The lower sum is therefore far from every source or sieve-function endpoint.

---

## 8. No overlap with the frozen two-prime gain

Frozen G960's retained two-prime core lies in

\[
s+v\le\frac{25}{128}.
\tag{8.1}
\]

Every G1026 box counted in (7.9) satisfies strictly

\[
s+v>\frac{25}{128}.
\tag{8.2}
\]

Hence the G960 and G1026 numerical corrections are physically disjoint, apart from a measure-zero boundary that is never counted.  The additions

\[
S_2+S_3
\tag{8.3}
\]

therefore cannot double-count a physical two-prime gain.

Frozen G960 gives the strict safe two-prime subtraction

\[
S_2=0.0000102473425406276.
\tag{8.4}
\]

Thus

\[
\boxed{
S_2+S_3
=0.0001902473425406276.}
\tag{8.5}
\]

---

## 9. Rigorous conservative crossing

`ROOT_CERT.py` imports only frozen G959's independent interval engine

`outputs/G959/interval_certificate.py`

SHA-256

`31670b1f943300a6131ea18e6e7ff49f480e8611b335f51dd35e13b8525ac171`.

It subtracts only the rational constants (8.4) and (7.10) from the repaired Route417 coefficient.

At

\[
a_-=1.75103496
\]

it obtains

\[
K_{417}(a_-)-1.9728-S_2-S_3
>
2.3726633\times10^{-8}>0.
\tag{9.1}
\]

At

\[
a_+=1.75103497
\]

it obtains

\[
K_{417}(a_+)-1.9728-S_2-S_3
<
-6.7567937\times10^{-8}<0.
\tag{9.2}
\]

The same run checks the strict repaired support margins

\[
1/a<29/50,
\qquad
2/a-1>147/1280.
\tag{9.3}
\]

The E3 certificate was evaluated at the slightly larger point `1.751035`.  Decreasing `a` increases `1/a` and therefore can only enlarge the outer integration range in (7.4).  Hence the same `S3=0.00018` lower bound remains valid at both endpoints in (9.1)--(9.2).

Equations (9.1)--(9.2) prove the constant-subtraction crossing (0.1) and in particular the favorable explicit point (0.2).

This bracket is **not** asserted to be the actual optimized third-Buchstab crossing; omitted legal cells can only improve the coefficient further.

---

## 10. Fixed-target endgame

G1026 changes only the bad-semiprime upper coefficient.  Frozen G960 already supplies the fixed-target endgame and cleanup interfaces:

- proper analytic prime-power deweighting;
- exceptional equality and endpoint cleanup;
- terminal survivor excision;
- unique orientation of a bad semiprime;
- singular-series normalization;
- comparison with Runbo Li's fixed-target `1.9728` lower theorem.

All support inequalities used by that endgame remain strict at `a=1.75103497`, as checked in `ROOT_CERT.py`.

The new third-layer packet freeze is arbitrary-log small by (5.4), and every source discrepancy is arbitrary-log small.  The coefficient margin in (9.2) is fixed, independent of the fixed target `N`; therefore for sufficiently large `N` these errors are eventually smaller than the margin.

Consequently the same subtraction argument yields (0.3).

This is a restricted almost-prime Goldbach theorem, not binary Goldbach.

---

## 11. Why the requested full three-layer optimum is still open

G1026 does **not** report a fake ?best possible? decimal.  Two distinct gates remain.

### 11.1 Missing complete two-prime baseline

The primary top-three formula enumerates the five third-dependent actions (3.5)--(3.8), but G958 already showed that an exposed-prime assignment list alone need not exhaust every residual well-factorable placement.  The intended G961/G1025 full source-legal two-prime optimization was unavailable at the final dependency gate.

Without that baseline one cannot prove that the chosen `B0(s,v)` is the strongest legal two-prime value on every physical cell, hence one cannot honestly call the final two-/three-layer coefficient globally optimal.

### 11.2 Only one winner family is interval-integrated

G1026 exactly enumerates all five third-dependent source actions, but the rigorous numerical certificate deliberately uses only a strict subfamily of `C_23` with explicit `2<u0<u1<4`.  The remaining legal cells include:

- the rest of `C_23`;
- `C_13`;
- the consecutive-three product `C_123`;
- the two greedy families `C_w1,C_w2`;
- cells for which the relevant lower-sieve parameter extends beyond the explicit `u<=4` branch.

A non-load-bearing floating diagnostic indicates that the omitted source geometry may contain substantially more saving, but no such diagnostic is used in (0.1)--(0.3).

Therefore the sharp successor is:

> **G1026-FULL.** Freeze a complete source-legal two-prime state ledger; form the disjoint winner partition `C_123,C_w1,C_w2,C_13,C_23`; on each physical state first reconstruct the complete old third-prime family at its legal baseline; then interval-integrate every positive `Theta3-Theta2` increment, with validated linear-sieve functions on every required `u` branch and moving-cutoff errors carried in the unfavorable direction.

That theorem would turn G1026's exact source enumeration into a genuine globally optimized three-Buchstab threshold.

---

## 12. Reproducibility artifacts

Task-owned files:

- `E3_CERT.py` ? exact-rational whole-box source/sign checks and outward interval lower sum;
- `E3_CERT.txt` ? captured successful run;
- `ROOT_CERT.py` ? conservative combined crossing using frozen G959 and rational `S2,S3`;
- `ROOT_CERT.txt` ? captured successful run;
- `diagnostic_box.py` ? non-load-bearing exploratory precursor;
- `RESULT.md` ? this self-contained result;
- `TRACE.md` ? chronological audit.

Hashes before final sealing:

- `E3_CERT.py`: `8d23973335131732019b03728ff050adabdcee6b857f93240049df3ef780f202`;
- `E3_CERT.txt`: `3d301360de57a6432690a35616c40827cd338918e1572ee83308502b73f9be1b`;
- `ROOT_CERT.py`: `72921ec9c234b8948310e838f246730aa37ced171929f3b4cb409033d722f21c`;
- `ROOT_CERT.txt`: `e7cf13bf4ac7e9c55eab5c5d959bb3a4fd29006bc591782bffcdb6b1a249d3d5`.

No Lean/lake command was run.  No push was performed.

---

## 13. Claim-status ledger

| Statement | Status |
|---|---|
| Route426 point `1.7510548` | maintained parent input / frozen G960 theorem beneath it |
| G959 Route417 interval engine | **frozen proved project input** |
| G960 source-shrunk two-prime saving and fixed-N endgame | **frozen proved project input** |
| Lichtman Proposition 5.2 and `piecewiseeta` | **directly checked primary-source literature** |
| five third-dependent source actions (3.5)--(3.8) | **proved exact source enumeration** |
| disjoint winner partition by deterministic tie rule | **proved exact** |
| `20 epsilon` literal source shrink | **proved lemma** |
| old-level all-third coverage condition `T2>s+3v` | **proved sufficient lemma** |
| third cutoff freeze arbitrary-log small on retained cells | **proved lemma** |
| exact one-count of `ell,p,q` after freeze | **proved exact** |
| G960 core disjoint from certified G1026 cells | **proved exact** |
| `E3_box>0.00018` | **finite_verified outward interval certificate** |
| safe constant crossing `1.75103496<a_safe<1.75103497` | **finite_verified** |
| Proposition `(1+1.75103497)` from stated frozen/literature inputs | **candidate promotion-grade literature-dependent internal theorem; independent hostile duplicate still desirable** |
| globally optimized full two-/three-Buchstab threshold | **OPEN** |
| binary Goldbach | **OPEN** |

---

## Parent-facing conclusion

G1026 finds a real, much larger third-Buchstab correction than the earlier tiny witness while keeping the source/sign/one-count chronology literal.

The exact primary-source top-three envelope has five new action families beyond the two-prime baseline.  G1026 rigorously certifies a strict subfamily of the dominant nonconsecutive pair action

\[
\psi(\vartheta(v+w),2s+v+w)
\]

on 5258 exact rational boxes.  Every accepted box has complete old third-prime coverage, strict source margin, strict `2<u0<u1<4`, exact one-count, and an unfavorable moving-cutoff freeze.  Outward interval arithmetic gives

\[
E_3>0.00018124083491619\ldots>0.00018.
\]

Because these boxes satisfy `s+v>25/128` while frozen G960's retained core satisfies `s+v<=25/128`, the corrections are disjoint.  The conservative total subtraction is

\[
0.0001902473425406276,
\]

which yields

\[
\boxed{1.75103496<a_{\rm safe}<1.75103497}
\]

and the explicit favorable point `a=1.75103497`.

The full source-legal optimum is still not certified: the complete two-prime baseline is not frozen and four additional third-action families plus the rest of the dominant family remain unintegrated.  Those omissions are discarded, never guessed favorable.

\[
\boxed{\textbf{Goldbach remains OPEN.}}
\]
