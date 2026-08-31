# G699 RESULT — hostile primary-source audit of G692 / Route346 Guo–KMT scale synchronization

Date: 2026-08-31  
Durable child: `goldbach-g699-260831`  
Logical session: `s_365f2da2ca38180a7862047b`

**Verdict: PASS WITH PRECISION REPAIR.**

G699 independently re-opened the current Guo v3 source, the KMT source used by Guo, a primary Landau–Page statement, and the relevant physical H4 conductor ancestry. The numerical scale synchronization asserted by G692 is correct and the candidate Route346 exceptional-conductor bookkeeping can be promoted after two precision repairs:

1. the physical derivative cutoff carries a fixed requested precision parameter `A`, so the common enlarged conductor window should be written
   \[
   T_{N,A}=\mathcal Q_N Q_{\partial,A}
   \]
   with `A` fixed before `N\to\infty`, rather than as an apparently `A`-uniform `T_N`;
2. the claim that the macroscopic H4 target `C` “cannot be a Guo shift” should be read narrowly and source-safely: **there is no literal direct Guo APF/KMT theorem attachment in which the physical H4 target is inserted as the source shift `h=C` while the source base is identified with an actual polynomial-size H4 summation scale.** This does not rule out a future indirect transform using Guo in a genuinely different coordinate system.

With these repairs, G692's main arithmetic is correct:

\[
\boxed{
\beta=5,\qquad
\rho=\frac52,\qquad
\gamma=\frac{15}{4},\qquad
 a=\frac1{2000},\qquad
\kappa:=\gamma-200a=\frac{73}{20}.
}
\tag{0.1}
\]

For every fixed adversarial even Goldbach target `N`, set

\[
\boxed{R_N=(\log N)^{1/5},\qquad x=N.}
\tag{0.2}
\]

Then Guo's source relation `\log x=R^\beta` holds exactly. For each fixed H4 precision parameter `A`, let

\[
\boxed{
\mathcal Q_N=e^{R_N^\rho}R_N^2,
\qquad
T_{N,A}=\mathcal Q_N Q_{\partial,A}.
}
\tag{0.3}
\]

The source and project ledgers give:

- every Guo/KMT primitive real exceptional conductor satisfies `q_0\le\mathcal Q_N`;
- every real H4 mask direction generated from that source family has primitive conductor at most `T_{N,A}`; on the coherent inherited branch G660 gives the exact formula `q_0d`, `d\mid D_+\le Q_{\partial,A}`;
- and
  \[
  \boxed{R_N^{-\kappa}\log T_{N,A}\longrightarrow0}
  \tag{0.4}
  \]
  for every fixed `A`.

Therefore a single ordinary Landau–Page uniqueness window at cutoff `T_{N,A}` contains the complete restored real-character family at the Guo/KMT bad-zero depth.

## Strongest source-safe exceptional-conductor statement

Fix `A` and all of Guo's source constants, including one sufficiently small fixed block parameter `\varepsilon_b`. There is `N_0(A)` such that for every fixed adversarial even `N\ge N_0(A)`:

> Among primitive real Dirichlet characters of conductor at most `T_{N,A}`, there is at most one character whose `L`-function has a real zero in the inherited Guo/KMT strip
> \[
> \beta_\chi>1-C_G R_N^{-73/20},
> \tag{0.5}
> \]
> where `C_G` is the fixed constant in Guo's bad-zero window.
>
> Consequently, after restoring every exact H4 quadratic gcd-mask direction, there is at most one near-`1` real exceptional direction. If Guo/KMT's original exceptional character exists and its main survives, that character occupies the unique slot, so every distinct restored real auxiliary twist is nonexceptional in (0.5). If the original Guo/KMT slot is empty, the enlarged cutoff may still expose at most one real auxiliary direction in (0.5); it must be retained explicitly rather than declared absent.

No estimate, sign, cancellation, or negligibility statement for that exceptional main is proved here.

This is an **exceptional-conductor bookkeeping theorem only**. H4 remains open and Goldbach remains **OPEN**.

---

## 1. Primary-source identity and version check

G699 independently downloaded the current arXiv v3 source archive for Jizhou Guo's paper from arXiv rather than relying only on G692's cache.

Task-owned archive:

`outputs/G699/sources/guo_v3.tar`

SHA-256:

`9dbf542383507343814acda2b4dccb19d81cf6ea77f58c54a5767e807f843eb3`.

The independently downloaded archive is byte-identical to the archive used by G692. In particular the three source-critical section hashes are:

- `sections/08_progression_fourier.tex`: `f60c71c31635ec954921b32c535076bf0ad96a35fc2ef6a9a4475d18d3df43fa`;
- `sections/09_exceptional_modulus.tex`: `698796585d87045f8316172c642cb84a9a64a307955113e28cfed85300cdead2`;
- `sections/10_superpolylog_transfer.tex`: `f3d38a68cd7c558af5a8a55f5ee4fdc615243643b3d0274c0b9c81d9d9eb0d0d`.

Thus this hostile replay is checking the same current v3 mathematics, not a stale preprint snapshot.

The local TeX title and arXiv metadata use slightly different title wording. That is bibliographic metadata only and has no effect on the statements audited below.

**Classification:** exact source/version verification.

---

## 2. Guo's source parameter region

Guo Section 8 fixes constants satisfying

\[
a>0,
\qquad 0<\rho<5,
\qquad 2.01<\gamma<\beta,
\qquad \rho<\gamma,
\tag{2.1}
\]

and, after a fixed Pilatte block parameter `\varepsilon_b` is chosen,

\[
a<\frac{1-\varepsilon_b}{200},
\qquad
\rho<\gamma-200a.
\tag{2.2}
\]

It defines

\[
H_R=\lfloor e^{R^\rho}\rfloor,
\qquad
\Omega=R^2,
\qquad
\epsilon_K=R^{-a},
\tag{2.3}
\]

and the local APF range

\[
1\le h\le H_R,
\qquad
 e^{R^{1-\varepsilon_b}}\le M\le e^R,
\qquad
\log Z\ge R^\gamma-R.
\tag{2.4}
\]

Section 10 then gives the explicit family, for every fixed `0<\eta<1`,

\[
\beta=5,
\qquad
\rho=5\eta,
\qquad
\gamma=\frac52(1+\eta),
\qquad
 a=\frac{1-\eta}{1000},
\tag{2.5}
\]

and computes

\[
\gamma-200a-\rho
=\frac{23}{10}(1-\eta)>0.
\tag{2.6}
\]

For `\eta=1/2`, this is exactly

\[
\beta=5,
\quad \rho=\frac52,
\quad \gamma=\frac{15}{4},
\quad a=\frac1{2000},
\tag{2.7}
\]

and

\[
200a=\frac1{10},
\qquad
\boxed{\kappa=\gamma-200a=\frac{73}{20}},
\tag{2.8}
\]

\[
\gamma-200a-\rho=\frac{23}{20}>0.
\tag{2.9}
\]

The useful exact ratios are

\[
\boxed{
\frac\rho\beta=\frac12,
\quad
\frac\gamma\beta=\frac34,
\quad
\frac\kappa\beta=\frac{73}{100},
\quad
\frac{\kappa-\rho}{\beta}=\frac{23}{100},
\quad
\frac\gamma\rho=\frac32.
}
\tag{2.10}
\]

All numerical values printed by G692/Route346 pass.

### Precision: `\varepsilon_b` remains an existential fixed source constant

Guo does not give one universal numerical `\varepsilon_b` in (2.5). After `a` is fixed, Section 10 chooses `\varepsilon_b>0` sufficiently small so that its second block system and subset-loss condition work, additionally taking `\varepsilon_b<1/100`.

This is source-legal and harmless for G692's synchronization, but the phrase “fully explicit parameter family” should not be read as meaning that every auxiliary block constant is numerically fixed in the paper. The five synchronization exponents in (2.7)--(2.8) are explicit; `\varepsilon_b` is a fixed existential source constant depending on the chosen `\eta`.

**Classification:** primary-source PASS with precision note.

---

## 3. The convention `R_N=(log N)^(1/5)`, `x=N`

Set

\[
R_N=(\log N)^{1/5},
\qquad x=N.
\]

Since `\beta=5`,

\[
\boxed{R_N^\beta=\log N=\log x.}
\tag{3.1}
\]

This is exactly Guo's Section 9 outer-scale convention `\log x=R^\beta`; it is not an asymptotic approximation.

With the audited ratios,

\[
R_N^\rho=(\log N)^{1/2},
\quad
R_N^\gamma=(\log N)^{3/4},
\quad
R_N^\kappa=(\log N)^{73/100}.
\tag{3.2}
\]

Therefore the source shift cap becomes

\[
H_{R_N}
=\exp((\log N)^{1/2}+o(1)),
\tag{3.3}
\]

while the outer KMT bases have logarithms in the deterministic source band

\[
\frac12(\log N)^{3/4}
\le \log X'
\le 2\log N
\tag{3.4}
\]

for sufficiently large `N`.

Nothing in this convention depends on `q_0`, the existence of an exceptional zero, the physical mask `D_+`, or an H4 row. The scale choice is therefore noncircular.

**Classification:** proved source-compatible construction.

---

## 4. KMT range audit inside Guo

The relevant KMT variance input, as specialized by Guo, requires

\[
X\ge L\ge10Q\ge10,
\tag{4.1}
\]

\[
(\log(L/Q))^{-1/200}\le\epsilon\le1,
\tag{4.2}
\]

\[
Q\le X^{\epsilon^{200}},
\tag{4.3}
\]

and the modulus `Q` to be `(L/Q)^{\epsilon^2}`-typical.

For a Guo rational major arc `a_0/q`, after exact gcd reduction Guo has

\[
Q_d=Q/d,
\qquad X_d=Z/d,
\qquad L_d=hM/d,
\qquad \frac{L_d}{Q_d}=\frac Mq,
\tag{4.4}
\]

where `Q=hq`, `q\le\Omega=R^2`, and `d\mid Q`.

For every consecutive partial `t` interval of length

\[
U\ge M/\Omega^4,
\tag{4.5}
\]

Guo verifies the same source ranges with `M` replaced by `U`.

### 4.1 Lower epsilon condition

From the local scale,

\[
\log(U/q)
\ge R^{1-\varepsilon_b}-O(\log R).
\tag{4.6}
\]

With `\epsilon=R^{-a}`, the inequality

\[
(\log(U/q))^{-1/200}\le R^{-a}
\]

follows precisely from

\[
a<\frac{1-\varepsilon_b}{200}.
\tag{4.7}
\]

This is one of the explicit source hypotheses.

### 4.2 Modulus ceiling `Q_d\le X_d^{\epsilon^{200}}`

Guo obtains

\[
\log(X_d^{\epsilon^{200}})
\ge R^{\gamma-200a+o(1)}.
\tag{4.8}
\]

Since

\[
\gamma-200a=\kappa>\rho,
\]

the right side dominates

\[
R^\rho+O(\log R)\ge \log(hq),
\]

which puts every reduced `Q_d` inside (4.3).

For the chosen exponents the gap is

\[
\kappa-\rho=\frac{23}{20}>0.
\tag{4.9}
\]

### 4.3 Typicality

The KMT primary source states that all moduli up to `Q` are `y`-typical once

\[
y\ge1000\log Q
\]

for sufficiently large `Q`.

Guo's partial-interval parameter is

\[
y_{\rm typ}=(U/q)^{\epsilon^2},
\]

with

\[
\log y_{\rm typ}
\ge R^{1-\varepsilon_b-2a+o(1)}.
\tag{4.10}
\]

The source choice of sufficiently small fixed `\varepsilon_b` makes the exponent positive. Consequently

\[
y_{\rm typ}\gg R^\rho+\log R\gg\log(hq),
\]

so every divisor `Q_d\le hq` is typical.

### 4.4 The elementary size relation `X_d\ge L_d`

The local physical source variables also satisfy

\[
\log Z\ge R^\gamma-R,
\qquad
\log(hM)\le R^\rho+R+O(1).
\]

Because `\gamma>\rho` and `\gamma>1`, one has `Z\gg hM`; division by the same `d` preserves `X_d\ge L_d`. The remaining `L_d\ge10Q_d` is equivalent to `M/q\ge10`, automatic from `M\ge e^{R^{1-\varepsilon_b}}` and `q\le R^2`.

Hence all KMT base, short-length, modulus, epsilon, typicality, and partial-interval inequalities invoked inside Guo survive the explicit `R_N` convention.

**Classification:** primary-source PASS.

---

## 5. Guo's global conductor ceiling

Guo Section 9 considers all KMT base points in the outer family

\[
e^{R^\gamma}\le N_{\rm src}\le e^Rx,
\qquad d_0\le e^R,
\qquad Z=N_{\rm src}/d_0,
\]

\[
0\le T\le e^R,
\qquad d\mid hq,
\qquad X'=\frac{Z+hT}{d}.
\tag{5.1}
\]

They lie in

\[
\exp(R^\gamma-R^\rho-O(R))
\le X'\le2e^Rx,
\tag{5.2}
\]

hence, for large `R`,

\[
\frac12R^\gamma\le\log X'\le2R^\beta.
\tag{5.3}
\]

The source's Global exceptional conductor lemma then states that at most one primitive real character can support a KMT main anywhere in this family, and its conductor obeys

\[
\boxed{q_0\le\mathcal Q_R:=e^{R^\rho}R^2.}
\tag{5.4}
\]

The associated real zero can only survive inside

\[
\theta>1-C_G R^{-(\gamma-200a)}
=1-C_G R^{-\kappa}.
\tag{5.5}
\]

Guo itself proves

\[
R^{-\kappa}\log\mathcal Q_R\to0
\]

before invoking Landau–Page uniqueness.

At `R=R_N`, (5.4) is exactly the `\mathcal Q_N` in (0.3).

**Classification:** primary-source PASS.

---

## 6. Physical `Q_partial` attachment and its quantifier

The physical H4 ancestry independently gives

\[
C=\frac{N}{gFH},
\tag{6.1}
\]

\[
q_{\rm orig}=FHBu,
\tag{6.2}
\]

\[
g\le Bu,
\tag{6.3}
\]

and, after the retained derivative high-modulus cutoff,

\[
q_{\rm orig}\le Q_{\partial,A},
\qquad
\log Q_{\partial,A}
=O_A((\log\log N)^4).
\tag{6.4}
\]

Therefore

\[
gFH\le BuFH=q_{\rm orig}\le Q_{\partial,A},
\]

so

\[
\boxed{
\frac{N}{Q_{\partial,A}}\le C\le N.
}
\tag{6.5}
\]

For every **fixed** `A`,

\[
\boxed{
\log C=\log N+O_A((\log\log N)^4)
=(1+o(1))\log N.
}
\tag{6.6}
\]

This confirms G692's macroscopic-target lemma.

### Precision repair

The notation in G692/Route346 suppresses the dependence of the physical cutoff on the fixed desired logarithmic precision `A`. Source-safely, the enlarged conductor cutoff should therefore be

\[
\boxed{T_{N,A}=\mathcal Q_NQ_{\partial,A}.}
\tag{6.7}
\]

All asymptotics below mean: first fix `A` and the source constants, then let `N\to\infty`. No uniformity for `A=A(N)\to\infty` is claimed.

This is a quantifier repair, not a failure of the synchronization.

**Classification:** project-ancestry PASS WITH PRECISION REPAIR.

---

## 7. Hostile audit of the literal `C`-as-Guo-shift claim

Suppose one attempts a **literal direct physical attachment** of Guo's APF/KMT theorem by setting

\[
h=C.
\tag{7.1}
\]

Guo requires `h\le H_R=e^{R^\rho}`. By (6.6), this gives

\[
R^\rho\ge\log C=(1-o(1))\log N.
\tag{7.2}
\]

But every KMT base in Guo's outer family satisfies

\[
\log X'\ge\frac12R^\gamma.
\tag{7.3}
\]

Combining (7.2)--(7.3),

\[
\log X'
\gg(\log N)^{\gamma/\rho}.
\tag{7.4}
\]

For the audited family,

\[
\frac\gamma\rho=\frac32,
\]

hence

\[
\frac{\log X'}{\log N}
\gg(\log N)^{1/2}\to\infty.
\tag{7.5}
\]

Thus

\[
X'>N^B
\]

for every fixed `B` once `N` is large.

The actual H4 equation

\[
Ek+Bun=C\le N
\]

has its Liouville/Möbius summation variables and naturally associated bases at polynomial size in `N` (indeed, on the positive support the principal variables are at most `N`, up to inherited fixed-power/tensor normalizations). Guo's theorem is a theorem for Liouville on its genuine interval/base; it is not a theorem for an arbitrary coefficient sequence that can be padded with zeros to an unrelated superpolynomial `X'`.

Therefore the following narrow statement is proved:

> **Direct-attachment no-go.** There is no source-legal literal direct Guo APF/KMT attachment of the macroscopic H4 packet in which the physical heavy target is taken as `h=C` and Guo's KMT base is identified with an actual polynomial-size H4 summation base.

This fully supports the bookkeeping interpretation used by G692: Guo's `q_0` can be synchronized as an exceptional-character label without pretending that `C` itself is a Guo growing shift.

It would be too strong to infer from (7.6) that no future indirect transformation could ever use Guo. G699 therefore recommends this narrower wording for Route346.

**Classification:** proved direct-theorem-interface no-go / wording repair.

---

## 8. Auxiliary H4 conductor attachment

G660's exact mask ledger gives, on the coherent inherited exceptional branch,

\[
D_+
=\prod_{\substack{p\mid g\\p\text{ odd}\\p\nmid acq_0}}p,
\tag{8.1}
\]

and for every product `d` of selected dangerous odd primes,

\[
d\mid D_+,
\qquad(d,q_0)=1,
\tag{8.2}
\]

\[
\boxed{\operatorname{cond}(\chi\psi_d)=q_0d.}
\tag{8.3}
\]

The prime `2` does not create a new primitive conductor in this ledger. A real auxiliary direction occurs only when all selected nonprincipal local characters are quadratic.

The physical bound gives

\[
D_+\le g\le Bu\le q_{\rm orig}\le Q_{\partial,A}.
\tag{8.4}
\]

Therefore

\[
\boxed{
\operatorname{cond}(\chi\psi_d)
=q_0d
\le \mathcal Q_NQ_{\partial,A}
=T_{N,A}.
}
\tag{8.5}
\]

More abstractly, if a source primitive character has conductor `f\le\mathcal Q_N` and a mask character has conductor dividing `d\le Q_{\partial,A}`, then even without coprimality

\[
\operatorname{cond}(\xi\psi_d)
\le\operatorname{lcm}(f,d)
\le fd
\le T_{N,A}.
\tag{8.6}
\]

Thus the common cutoff contains the complete restored real-character family, not only one selected exact branch.

**Classification:** proved project/source interface.

---

## 9. Exact synchronization asymptotic

From (0.1)--(0.2),

\[
R_N^\kappa
=(\log N)^{73/100}.
\tag{9.1}
\]

Also

\[
\log\mathcal Q_N
=R_N^\rho+2\log R_N
=(\log N)^{1/2}+\frac25\log\log N.
\tag{9.2}
\]

For fixed `A`,

\[
\log Q_{\partial,A}=O_A((\log\log N)^4).
\tag{9.3}
\]

Hence

\[
\begin{aligned}
R_N^{-\kappa}\log T_{N,A}
&=R_N^{-\kappa}
  (\log\mathcal Q_N+\log Q_{\partial,A})\\
&\ll
(\log N)^{-23/100}
+(\log N)^{-73/100}\log\log N\\
&\qquad
+O_A\!\left((\log N)^{-73/100}(\log\log N)^4\right).
\end{aligned}
\tag{9.4}
\]

Every term tends to zero. The dominant power is exactly

\[
\boxed{(\log N)^{-23/100}.}
\tag{9.5}
\]

Thus G692/Route346's asymptotic is correct after making the fixed-`A` quantifier explicit.

**Classification:** proved exact asymptotic.

---

## 10. Primary Landau–Page application

Primary source independently retained under G699:

Kevin Ford, James Maynard, Terence Tao, *Chains of large gaps between primes*, Lemma 2.1, task copy

`outputs/G699/sources/ford_maynard_tao_1511.04468.txt`

SHA-256

`91cb1390b7c85026c973d27bf1ca890029e0c9d3b94ea05565f6295069398803`.

The lemma states: for primitive `\chi` of conductor at most `Q`, a zero `s=\sigma+it` either satisfies

\[
1-\sigma\gg\frac1{\log(Q(1+|t|))},
\tag{10.1}
\]

or `t=0` and `\chi` is the one possible quadratic exceptional character, unique for that `Q`.

Apply it with

\[
Q=T_{N,A}.
\]

The inherited Guo/KMT bad real zero satisfies

\[
1-\beta_\chi<C_G R_N^{-\kappa}.
\tag{10.2}
\]

Equation (9.4) implies

\[
C_G R_N^{-\kappa}
=o\!\left(\frac1{\log T_{N,A}}\right).
\tag{10.3}
\]

Hence, for sufficiently large `N`, every primitive real character of conductor `\le T_{N,A}` with a zero in (10.2) must fall in the unique quadratic exceptional alternative of Landau–Page. There is at most one such direction.

If Guo's original KMT exceptional character exists, its conductor is at most `\mathcal Q_N` and its surviving main requires a zero in the same inherited bad window. It therefore occupies that unique slot. Every distinct auxiliary real twist in (8.5) is nonexceptional at that depth.

If the original slot is empty, ordinary Landau–Page does **not** imply that the larger window is empty: it permits at most one exceptional primitive real character at the enlarged cutoff. If the restored H4 mask family realizes it, that direction must remain explicit.

This is exactly the strongest statement justified by the source. It does not estimate the exceptional main.

**Classification:** literature-dependent proved application.

---

## 11. KMT source cross-check

The KMT primary manuscript used in Guo's proof was also directly inspected.

Relevant task-inherited source hashes:

- `mainthms.tex`: `48ae4146428eb2b6bcb2c9334fc1744dde4eb3635893857683980bcb011debd6`;
- `linnik.tex`: `39c229b951dbd2f4757ea78d6164e0685271bce75ac703633f4633d89c52131a`.

Two facts matter here:

1. the typical-modulus lemma indeed gives automatic typicality for all moduli `q\le Q` once `y\ge1000\log Q` and `Q` is large;
2. the Möbius corollary explicitly invokes Landau–Page/Siegel machinery to isolate one possible exceptional modulus and removes moduli divisible by that conductor. Thus Guo's use of a single source exceptional direction is compatible with the KMT proof architecture rather than an invented extra assumption.

G699 does not use KMT to estimate the H4 exceptional main.

**Classification:** primary-source compatibility PASS.

---

## 12. Comparison with G692 / Route346

| Claim | G699 hostile verdict |
|---|---|
| `beta=5` | **PASS** |
| `rho=5/2` | **PASS** |
| `gamma=15/4` | **PASS** |
| `a=1/2000` | **PASS** |
| `kappa=73/20` | **PASS** |
| `gamma-200a-rho=23/20` | **PASS** |
| `R_N=(log N)^(1/5), x=N` | **PASS / exact source relation** |
| Guo local shift cap `h<=e^{R^rho}` | **PASS** |
| Guo local `M,Z` ranges | **PASS** |
| KMT epsilon/modulus/typicality checks | **PASS** |
| KMT partial intervals `U>=M/Omega^4` | **PASS** |
| outer base band `1/2 R^gamma <= log X' <=2R^beta` | **PASS** |
| `q0<=e^{R^rho}R^2` | **PASS / primary source** |
| physical `D_+<=Q_partial` attachment | **PASS** |
| `T_N=Q_N Q_partial` | **RENAME to `T_{N,A}` for fixed-A quantifier** |
| `R_N^-kappa log T ->0` | **PASS; dominant `(log N)^(-23/100)`** |
| literal physical `h=C` direct Guo attachment | **NO / source-range impossible in direct H4 coordinate** |
| broad statement “C can never be a Guo shift by any transform” | **TOO STRONG; do not claim** |
| one global LP exceptional direction after full mask restoration | **PASS for fixed A** |
| original Guo exceptional character, if present, occupies global slot | **PASS** |
| empty original slot implies no enlarged-window exception | **NO; at most one may newly appear** |
| exceptional main is small | **NOT AUDITED / NOT CLAIMED** |
| H4 closed | **NO** |
| Goldbach closed | **NO** |

Accordingly:

\[
\boxed{\textbf{G692 / Route346 = PASS WITH PRECISION REPAIR.}}
\]

The core exceptional-conductor synchronization is source-safe and promotable once the fixed-`A` cutoff and the narrow direct-attachment wording are made explicit.

---

## 13. Diagnostic checker

`outputs/G699/checker.py` uses exact rational arithmetic to verify (0.1), (2.9), (2.10), and consistency with a sample sufficiently-small fixed `\varepsilon_b`. It also numerically diagnoses, without serving as proof, the two asymptotic tendencies:

\[
R_N^{-\kappa}\log T_{N,A}\to0,
\qquad
\frac{(\log N)^{\gamma/\rho}}{\log N}	o\infty.
\]

The checker output ends with

`ALL G699 EXACT/ASYMPTOTIC DIAGNOSTICS PASSED`.

Finite diagnostics are not used to prove any infinite statement.

---

## 14. Final claim classification

### Proved internally / exact

- all numerical exponents and ratios in G692;
- exact `R_N` / `x=N` relation;
- source-range algebra for all Guo-to-KMT calls under that convention;
- fixed-`A` physical target macroscopicity;
- direct literal `C`-as-H4-Guo-shift source incompatibility;
- containment of all restored H4 real directions in `T_{N,A}`;
- `R_N^{-73/20}\log T_{N,A}\to0`.

### Literature-dependent proved application

- at most one primitive real near-1 exceptional direction at cutoff `T_{N,A}`, by the directly inspected Landau–Page theorem;
- Guo/KMT's original exceptional character, when it exists and survives, occupies this unique direction.

### Precision repairs

- write `Q_{\partial,A}`, `T_{N,A}` and fix `A` before the asymptotic;
- keep Guo's `\varepsilon_b` as a sufficiently small fixed source constant rather than pretending every source constant is numerical;
- phrase the `C` no-go as a literal **direct physical APF/KMT attachment** no-go, not a universal no-go against all possible future transformations.

### Open / not claimed

- size or sign of the surviving exceptional main;
- localized third-pole extraction and finite exceptional rows;
- the generic fixed-target H4 correlation;
- H4 closure;
- binary Goldbach.

No Möbius, `\kappa`, root-number, or one-count sign was spent in this audit. No positive norm was used to manufacture cancellation.

No Lean/lake command was run. No push was performed.

\[
\boxed{\textbf{Goldbach remains OPEN.}}
\]
