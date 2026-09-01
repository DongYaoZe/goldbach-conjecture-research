# G768 RESULT — truncation side discharged; reciprocal side reduces to the pre-Cauchy Möbius/Kloosterman wall

Date: 2026-09-01
Durable child: `goldbach-g768-260901`
Logical session: `s_7a68bd114a8e9056f4a9f9a9`

## Verdict

**PARTIAL POSITIVE / PROVED TRUNCATION LEMMA + NEW ROUTE378 CONSEQUENCE / NO GOLDBACH CLOSURE.**

For a fixed adversarial even integer `N`, G768 independently checked the exact global gcd-incidence coordinate behind G745/Route378 and attacked its two finite errors without averaging the target.

The main positive result is that the completion/truncation term is not a second hard wall. For every fixed `A>0`,

\[
\boxed{
T_{\rm trunc}(N)=O_A\!\left(\frac{N}{(\log N)^A}\right).
}
\tag{0.1}
\]

The proof is unconditional. It rewrites the finite density sum in the original `(d,e)` variables, identifies it as a logarithmic differential operator applied to a two-variable cumulative Möbius kernel, and applies the classical zeta zero-free/Perron contour used in the primary Huang--Li source. The target-dependent Euler factors are harmless on the actual shrinking contour when `X,Y\asymp N`.

Consequently the G745 identity sharpens to

\[
\boxed{
R_\Lambda(N)-\mathfrak S(N)N
=D(N)+O_A\!\left(\frac{N}{(\log N)^A}\right).
}
\tag{0.2}
\]

Thus the Route378 strong target is reduced from `D+T_trunc=o(N)` to the single theorem

\[
\boxed{D(N)=o(N).}
\tag{0.3}
\]

G768 does **not** prove (0.3).

A direct smooth Poisson attack on `D` produces exactly a pre-Cauchy Bettin--Chandee trilinear Kloosterman-fraction form. With the physical Möbius coefficients retained, this gives genuine power saving on a substantial set of complete smooth boxes, including the balanced root, but it hits the familiar symmetric boundary

\[
\boxed{a,b\asymp M^t,\qquad t<17/33.}
\tag{0.4}
\]

Immediately beyond that boundary the first Bettin--Chandee term is too large. At `t=21/40`, for example, it is `M^{1+13/800+o(1)}`. Additive reciprocity only interchanges the two long Möbius variables, while divisor switching exposes fixed-target affine two-Möbius correlations; no current every-target unweighted theorem audited here controls those correlations.

The common-gcd variable itself supplies no hidden Möbius sign: after squarefree gcd descent the common sign is `mu(g)^2=1`. Hence any cancellation across `g|N` would have to come from the oscillatory block discrepancies themselves, not from a discarded root-number sign.

Goldbach remains **OPEN**.

---

## 1. Exact fixed-target coordinate, independently checked

Let

\[
R_\Lambda(N)=\sum_{1\le n<N}\Lambda(n)\Lambda(N-n).
\]

Using

\[
\Lambda(m)=-\sum_{d\mid m}\mu(d)\log d
\]

before any positive norm gives

\[
R_\Lambda(N)=
\sum_{d,e<N}\mu(d)\mu(e)\log d\log e\,C_N(d,e),
\tag{1.1}
\]

where

\[
C_N(d,e)=\#\{1\le n<N:d\mid n,\ e\mid N-n\}.
\tag{1.2}
\]

Let `g=(d,e)`. Compatibility forces `g|N`. On nonzero Möbius support, write

\[
d=ga,\qquad e=gb,\qquad N=gM.
\]

Squarefreeness makes `g,a,b` pairwise coprime, and therefore

\[
\mu(d)\mu(e)=\mu(g)^2\mu(a)\mu(b)=\mu(a)\mu(b).
\tag{1.3}
\]

Thus

\[
R_\Lambda(N)=
\sum_{\substack{g\mid N\\\mu^2(g)=1}}
\sum_{\substack{a,b<M\\(a,b)=1\\(ab,g)=1}}
\mu(a)\mu(b)\log(ga)\log(gb)C_M(a,b),
\tag{1.4}
\]

with

\[
C_M(a,b)=\#\{x,y\ge1:ax+by=M\}.
\tag{1.5}
\]

This derivation was performed before using G745 as evidence. The frozen strict-blind replay G750 was then read and independently agrees with the exact gcd coordinate. G750's warning that the literal finite `h=0`/nonzero split is coordinate-dependent is accepted here; no finite Fourier zero mode is identified algebraically with the singular series.

---

## 2. Raw form of the G745 density and discrepancy

Since

\[
[d,e]=gab
\]

on the descended support, the G745 finite density term has the exact raw-coordinate form

\[
\boxed{
Z(N)=NQ_N,
}
\tag{2.1}
\]

where

\[
\boxed{
Q_N=
\sum_{\substack{d,e<N\\(d,e)\mid N}}
\frac{\mu(d)\mu(e)\log d\log e}{[d,e]}.
}
\tag{2.2}
\]

Likewise

\[
\boxed{
D(N)=
\sum_{\substack{d,e<N\\(d,e)\mid N}}
\mu(d)\mu(e)\log d\log e
\left(C_N(d,e)-\frac{N}{[d,e]}\right).
}
\tag{2.3}
\]

Therefore

\[
R_\Lambda(N)=Z(N)+D(N)
\tag{2.4}
\]

exactly, and the G745 definition

\[
T_{\rm trunc}(N)=Z(N)-\mathfrak S(N)N
\tag{2.5}
\]

reduces the truncation question to estimating `Q_N-\mathfrak S(N)`.

---

## 3. Two-variable cumulative kernel

For nonintegral real `X,Y>1`, define

\[
K_N(X,Y)=
\sum_{\substack{d\le X,\ e\le Y\\(d,e)\mid N}}
\frac{\mu(d)\mu(e)}{[d,e]}
\log\frac Xd\log\frac Ye.
\tag{3.1}
\]

Put `u=log X`, `v=log Y`. Between cutoff points,

\[
(u\partial_u-1)(u-\log d)=\log d,
\qquad
(v\partial_v-1)(v-\log e)=\log e.
\tag{3.2}
\]

Hence the exact differential identity is

\[
\boxed{
(u\partial_u-1)(v\partial_v-1)K_N(X,Y)
=
\sum_{\substack{d\le X,e\le Y\\(d,e)\mid N}}
\frac{\mu(d)\mu(e)\log d\log e}{[d,e]}.
}
\tag{3.3}
\]

Taking

\[
X=Y=N-\tfrac12
\tag{3.4}
\]

makes the right side exactly `Q_N`.

---

## 4. Euler product and the singular-series residue

For `Re s,Re t>0`, set

\[
F_N(s,t)=
\sum_{\substack{d,e\ge1\\(d,e)\mid N}}
\frac{\mu(d)\mu(e)}{[d,e]d^s e^t}.
\tag{4.1}
\]

Möbius support leaves only exponents `0,1` at each prime. If `p\nmid N`, the simultaneous state `p|d,e` is forbidden, so

\[
F_{N,p}(s,t)=1-p^{-1-s}-p^{-1-t}.
\tag{4.2}
\]

If `p|N`, all four squarefree states are allowed and the double state has denominator `[p,p]=p`, giving

\[
F_{N,p}(s,t)=1-p^{-1-s}-p^{-1-t}+p^{-1-s-t}.
\tag{4.3}
\]

Factor

\[
F_N(s,t)=\zeta(1+s)^{-1}\zeta(1+t)^{-1}H_N(s,t).
\tag{4.4}
\]

At the origin, the local factor of `H_N` is

\[
H_{N,p}(0,0)=
\begin{cases}
1-\dfrac1{(p-1)^2},&p\nmid N,\\[1ex]
\dfrac p{p-1},&p\mid N.
\end{cases}
\tag{4.5}
\]

Since `N` is even, the `p=2` factor is `2`, and for each odd `p|N` the replacement of the generic factor multiplies by `(p-1)/(p-2)`. Thus

\[
\boxed{
H_N(0,0)=
2C_2\prod_{\substack{p\mid N\\p>2}}\frac{p-1}{p-2}
=\mathfrak S(N).
}
\tag{4.6}
\]

This is the same singular-series constant as in G745, now obtained from the raw cumulative kernel rather than from a claim about an exact finite Fourier zero mode.

---

## 5. Proved truncation lemma

Two-variable Perron inversion gives

\[
K_N(X,Y)=\frac1{(2\pi i)^2}
\iint F_N(s,t)\frac{X^sY^t}{s^2t^2}\,ds\,dt
\tag{5.1}
\]

with the usual finite-height truncation.

The same cumulative-kernel asymptotic structure is also present in the earlier frozen G171 zero-mode audit. G768 does not claim priority for that kernel estimate itself. The new Route378 consequence is the exact identification (2.1)--(3.3), which turns G745's specific `T_trunc` into a differentiated instance of that kernel and therefore discharges the truncation side of `D+T_trunc`.

The primary source checked directly for the contour input is Huang--Li, cached at

`outputs/G35/hl_v2_src/Huang-Li_CANT_2019_updated.tex`,

especially its proof of the coefficient-series lemma: factorization by `1/zeta(1+s)`, finite Perron truncation, a classical zero-free shift, target-prime Euler-product control, and the choice `T=exp(c sqrt(log R))` producing an `exp(-c sqrt(log R))` remainder.

For the present two-variable product, shift the `s` and `t` contours sequentially inside the same fixed-slack zero-free region. At `X,Y\asymp N`, the target and cutoff logarithms are comparable, so this is easier than the subpower-uniform extensions studied elsewhere in the project. The factors supported on primes dividing `N` remain subexponential on the actual contour; the `p\nmid N` part is absolutely convergent after extracting the two zeta factors.

Near `(0,0)`,

\[
\zeta(1+s)^{-1}=s+O(s^2),\qquad
\zeta(1+t)^{-1}=t+O(t^2).
\]

Therefore the two Perron poles leave exactly the residue `H_N(0,0)=\mathfrak S(N)`. The remaining vertical and horizontal pieces give, for every fixed `B>0`,

\[
K_N(X,Y)=\mathfrak S(N)+O_B((\log N)^{-B})
\tag{5.2}
\]

uniformly in a fixed neighborhood of `X,Y\asymp N` avoiding integer cutoffs.

The same contour estimate is stable under the first `u,v` derivatives required by (3.3): differentiating inserts only `s,t` and polynomial logarithmic factors. Since `B` is arbitrary, those losses are absorbed by first taking a larger `B`.

Applying (3.3) at (3.4) therefore gives

\[
Q_N=\mathfrak S(N)+O_A((\log N)^{-A})
\tag{5.3}
\]

for every fixed `A>0`. By (2.1) and (2.5),

\[
\boxed{
T_{\rm trunc}(N)=O_A\!\left(\frac{N}{(\log N)^A}\right).
}
\tag{5.4}
\]

Status: **proved_lemma**, using standard classical zeta zero-free/Perron input as read in the cited primary source.

---

## 6. Exact reciprocal form of the remaining discrepancy

For `(a,b)=1`, put

\[
T_a=\left\lfloor\frac{M-1}{a}\right\rfloor.
\]

Positive solutions are parameterized by

\[
1\le x\le T_a,
\qquad
x\equiv M\bar a\pmod b.
\]

For `b>1`, exact additive-character completion yields

\[
C_M(a,b)=\frac{T_a}{b}
+\frac1b\sum_{1\le h<b}
 e_b(-hM\bar a)
 \sum_{1\le x\le T_a}e_b(hx).
\tag{6.1}
\]

Thus `D` is a signed family of reciprocal phases with the **physical** coefficient

\[
\mu(a)\mu(b)\log(ga)\log(gb)
\tag{6.2}
\]

retained before any norm. The moving endpoint `T_a` is coupled to the same variable whose inverse occurs in the phase; smoothing/partitioning is therefore required before a black-box trilinear theorem can be used.

---

## 7. Reciprocity: exact but not a new saving

For `(a,b)=1`, the elementary reciprocal identity is

\[
\frac{\bar a}{b}+\frac{\bar b}{a}\equiv\frac1{ab}\pmod1.
\tag{7.1}
\]

Hence

\[
\boxed{
 e_b(-hM\bar a)
 =e_a(hM\bar b)e\!\left(-\frac{hM}{ab}\right).
}
\tag{7.2}
\]

The final factor is a smooth reciprocal perturbation on a dyadic box and is compatible with the perturbation mechanism in Bettin--Chandee Remark `ptrmk`. But (7.2) only exchanges the roles of `a` and `b`; it does not shrink the product `AB`, shorten the natural frequency family, or extend the symmetric exponent range.

Finite diagnostic: 2432 tuples `(M,a,b,h)` were checked exactly to numerical precision; all passed. This is diagnostic only.

---

## 8. Direct pre-Cauchy Bettin--Chandee estimate

Consider one complete smooth fixed-share block for a fixed common gcd `g`, with target `M=N/g`,

\[
a\asymp A,\qquad b\asymp B,
\]

and with the additive variables kept away from endpoint collars. Poisson summation in the progression variable has primal length

\[
X\asymp M/A
\]

and natural dual length

\[
H\asymp \frac{B}{X}\asymp\frac{AB}{M}.
\tag{8.1}
\]

For `H>=1`, the nonzero phase is in Bettin--Chandee form with

\[
(m,n,r,\vartheta)=(a,b,h,-M)
\tag{8.2}
\]

up to harmless sign conventions. Its conductor is

\[
1+\frac{|\vartheta|H}{AB}\asymp 1.
\tag{8.3}
\]

I read the primary Bettin--Chandee Theorem `thm:boundTri` directly from

`outputs/G55/bettin_chandee_primary.tex`.

After restoring the Poisson prefactor `M/(AB)=1/H`, the `L^2` norms of the two Möbius coefficient sequences and the `h`-sequence, and the logarithmic/smooth-separation costs, the two theorem terms become

\[
\boxed{
E_1\ll M^\varepsilon(\log M)^{O(1)}
M^{3/20}(AB)^{7/10}(A+B)^{1/4},
}
\tag{8.4}
\]

\[
\boxed{
E_2\ll M^\varepsilon(\log M)^{O(1)}
(AB)^{7/8}(A+B)^{1/8}.
}
\tag{8.5}
\]

This rederives, in the G768 variables, the same exponent geometry previously audited in G165/G166.

Write

\[
A=M^\alpha,\qquad B=M^\beta.
\]

Then

\[
e_1=\frac3{20}+\frac7{10}(\alpha+\beta)+\frac14\max(\alpha,\beta),
\tag{8.6}
\]

\[
e_2=\frac78(\alpha+\beta)+\frac18\max(\alpha,\beta).
\tag{8.7}
\]

### Balanced root

At `alpha=beta=1/2`,

\[
e_1=39/40,\qquad e_2=15/16.
\tag{8.8}
\]

So the balanced root has a true pre-Cauchy power saving while both Möbius signs are still present.

### Product root

If `alpha+beta=1` and `alpha>=beta`, the first term requires

\[
\alpha<3/5.
\]

By symmetry the certified open root band is

\[
\boxed{2/5<\alpha,\beta<3/5.}
\tag{8.9}
\]

### Symmetric high-high line

If `alpha=beta=t`,

\[
e_1=\frac3{20}+\frac{33}{20}t<1
\iff
\boxed{t<17/33}.
\tag{8.10}
\]

The second term only requires `t<8/15` and is not binding there.

At the concrete point

\[
t=21/40,
\]

the first term has exponent

\[
1+\frac{13}{800}.
\tag{8.11}
\]

Thus a coefficient-sensitive pre-Cauchy improvement of more than `M^{-13/800}` over the **complete first Bettin--Chandee term** would already cross this representative post-BC point. This is a precise local theorem-design target, not a Goldbach closure criterion by itself.

When `H<1` by a fixed power, smooth Poisson integration makes the nonzero tail rapidly decaying; the delicate transition is the root/high-high regime described above.

The complete smooth density shell in the same high-high range is arbitrary-log small by the same two-zeta zero-free/Mellin mechanism as Sections 3--5. Therefore, on fixed-margin complete smooth blocks lying inside the inequalities above, both density and nonzero pieces are negligible. Partial arithmetic subsectors and transition/endpoint blocks are **not** covered by this statement.

---

## 9. Aggregation over the common gcd

There is no remaining sign `mu(g)` after (1.3). Consequently no cross-`g` cancellation may be claimed from the common gcd itself.

On the other hand, the number of `g|N` is only `N^{o(1)}`. If a fixed-margin family of blocks at target `M=N/g` satisfies

\[
D_g\ll M^{1-\delta}
\]

for some fixed `delta>0`, then

\[
\sum_{g\mid N}|D_g|
\ll N^{1-\delta}
\sum_{g\mid N}g^{-1+\delta}
=N^{1-\delta+o(1)}.
\tag{9.1}
\]

Thus divisor aggregation does not erase a genuine fixed power saving. It also does not repair an uncovered block where the local exponent is at least one.

---

## 10. Divisor switching exposes a fixed-target two-Möbius correlation

Switch the physical incidence equation before positivity:

\[
ax+by=M.
\tag{10.1}
\]

Let

\[
\delta=(x,y),\qquad x=\delta r,\quad y=\delta s,\quad M=\delta K,\quad(r,s)=1.
\]

Then

\[
ar+bs=K.
\tag{10.2}
\]

For fixed `(r,s)`, eliminate `b`:

\[
b=\frac{K-ar}{s},
\qquad
ar\equiv K\pmod s.
\tag{10.3}
\]

The physical coefficient becomes an affine two-Möbius correlation

\[
\sum_{\substack{a<K/r\\ar\equiv K\,({\rm mod}\ s)}}
\mu(a)\mu\!\left(\frac{K-ar}{s}\right)
\log(ga)\log\!\left(g\frac{K-ar}{s}\right),
\tag{10.4}
\]

with the inherited coprimality conditions. The density subtraction from `D` must remain in a separate exact ledger.

Already the shortest quotient slice `r=s=1` contains

\[
\boxed{
\sum_{1\le a<K}
\mu(a)\mu(K-a)\log(ga)\log(g(K-a)).
}
\tag{10.5}
\]

Therefore switching and then bounding quotient slices separately does not produce an elementary divisor estimate; it asks for every-target cancellation in a reflected two-Möbius affine correlation.

Current source audit does not provide such a black box. Jizhou Guo, arXiv:2608.23500 (August 2026), proves an all-scales **logarithmically weighted** two-point Liouville estimate and explicitly states that the ordinary Cesàro two-point Chowla conjecture remains open even at shift `1`. Tao--Teräväinen, arXiv:2512.01739v2, give quantitative natural-average two-point estimates with an exceptional set of outer scales. These are substantial results, but neither is an every-target unweighted estimate for (10.4)/(10.5).

This comparison is a no-go statement about available theorem interfaces, not a claim that (10.5) is literally equivalent to fixed-shift Chowla.

---

## 11. Modern reciprocal inputs checked

### Bettin--Chandee

Primary TeX read directly. It supplies the positive fixed-margin estimates in Section 8, but its arbitrary-coefficient bound reaches the symmetric line only for `t<17/33`.

### Wright 2026

Primary TeX read directly at

`literature/wright_2604.25177/b-c_with_fixed_R_4.tex`.

Theorem `BCimprovement` improves Bettin--Chandee when the reciprocal denominator has a factor `R` held fixed across the trilinear family. The source explicitly notes that `R=1` recovers the Bettin--Chandee case. In G768 the generic denominator `b` has no single power-sized factor fixed throughout a complete Möbius shell; exposing such a factor creates a moving family that must be restored. Wright therefore improves special fixed-factor slices, not the complete generic shell.

### Dong--Robles--Zeindler 2026

The live arXiv record `2601.00292` was checked on 2026-09-01. It is withdrawn. Its correction states that an omitted `L^2` factor changes `L^5` to `L^7`, and that the argument no longer yields the claimed improved bound. In accordance with the task protocol, no advertised improvement from this withdrawn work is used.

---

## 12. What G768 has and has not removed

### Proved / certified here

1. Exact raw-coordinate identities (2.1)--(2.4).
2. Exact cumulative-kernel differential identity (3.3).
3. Exact local Euler factors and singular-series residue (4.2)--(4.6).
4. `T_trunc(N)=O_A(N/log^A N)` for every fixed `A`, by primary-source-audited Perron/zero-free machinery.
5. Exact reciprocity identity (7.2).
6. Direct mapping of smooth reciprocal blocks to primary Bettin--Chandee and exponent formulas (8.4)--(8.10).
7. Common-gcd aggregation preserves fixed power savings but carries no hidden Möbius sign.
8. Exact divisor-switched affine two-Möbius structure (10.4).

### Still open

1. A uniform `D(N)=o(N)` estimate for every sufficiently large fixed even `N`.
2. Complete control of symmetric high-high blocks at and beyond the first post-BC boundary `t=17/33`.
3. Transition collars where the BC power margin tends to zero.
4. Additive endpoint blocks not covered by the macroscopic smooth normalization.
5. A theorem exploiting the **actual Möbius coefficients before Cauchy** strongly enough to improve the full reciprocal bound.
6. Any every-target theorem strong enough to dispose of the divisor-switched correlations after quotient slicing.

---

## 13. Best successor theorem targets

The global target is now cleaner:

> **G768 global remainder target.** Prove `D(N)=o(N)` uniformly for all sufficiently large even `N` in (2.3), with the physical `mu(d)mu(e)log d log e` coefficients retained until cancellation has been extracted.

A narrower local breakthrough target is:

> **Pre-Cauchy Möbius reciprocal improvement.** Improve the full Bettin--Chandee right-hand side for the actual Möbius coefficient pair on a nonempty complete symmetric shell `a,b\asymp M^t` with `t>17/33`, without first squaring away one Möbius sequence. At `t=21/40`, a gain exceeding `M^{-13/800}` on the binding first term suffices to make that representative shell power-saving.

This would be genuine progress but would still need endpoint/transition/complement coverage before it could prove (0.3).

---

## 14. Finite diagnostics

Preserved under `outputs/G768`:

- `finite_reciprocal_check.py`;
- `finite_reciprocal_check.txt`.

The script checks for `N=30,60,100,120`:

- the direct von-Mangoldt convolution;
- the exact raw `Z+D` decomposition;
- the gcd-descended physical incidence sum;
- the reciprocity identity on 2432 finite tuples.

It ends with

`G768_FINITE_DIAGNOSTIC=PASS`.

SHA-256:

- script: `f71896f8bb41d0c0812b907c7d5b72cae528e20cc589c4dfe91572104f6e91b6`;
- output: `1c8019b350ae74256953522a1ed5a0665c6f20108d6d5224e1bbaf098940bdb2`.

These checks are diagnostic only and are not used as proof of any asymptotic statement.

---

## 15. Claim status table

| Statement | Status |
|---|---|
| Exact double-Möbius incidence expansion | **proved_lemma** |
| Exact gcd descent and common-sign cancellation | **proved_lemma** |
| Raw formulas for `Z(N)` and `D(N)` | **proved_lemma** |
| Two-variable kernel Euler product / `H_N(0,0)=S(N)` | **proved_lemma** |
| `T_trunc(N)=O_A(N/log^A N)` | **proved_lemma; standard zero-free/Perron input** |
| `R_Lambda-S(N)N=D+O_A(N/log^A N)` | **proved consequence** |
| Reciprocity (7.2) | **proved_lemma** |
| BC fixed-margin smooth-box saving | **literature-dependent proved application** |
| Symmetric BC boundary `t<17/33` | **proved consequence of primary theorem** |
| Wright fixed-`R` covers the generic complete shell | **false / not available** |
| Divisor switching by itself makes the remainder easy | **false as a theorem interface; exposes affine two-Möbius correlations** |
| `D(N)=o(N)` | **open theorem target** |
| Goldbach conjecture | **OPEN** |

## Bottom line

G768 removes one of the two apparent Route378 errors completely: the finite-to-completed density discrepancy `T_trunc` is arbitrary-logarithmically small. The global gcd-incidence architecture therefore has a sharper certified form,

\[
R_\Lambda(N)=\mathfrak S(N)N+D(N)+O_A(N/\log^A N).
\]

The remaining obstruction is genuinely oscillatory. On smooth blocks it is already the same pre-Cauchy reciprocal Kloosterman geometry on which Bettin--Chandee wins at the balanced root and fails immediately after its `17/33` symmetric boundary. Reciprocity does not alter that exponent geometry, divisor switching replaces it by an uncovered fixed-target two-Möbius correlation, and the common gcd has no sign left to donate.

\[
\boxed{\text{Goldbach remains OPEN.}}
\]

