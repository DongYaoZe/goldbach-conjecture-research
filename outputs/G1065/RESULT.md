# G1065 RESULT — sub-quarter exceptional matched theorem audit

Date: 2026-09-03  
Target: one fixed adversarial sufficiently large even integer `N`  
Durable logical session: `s_5169109458bdd23b7642b87a`

## Verdict

\[
\boxed{
\begin{array}{c}
\textbf{NO FIXED CONDUCTOR-POWER GAIN }q_*^{-\delta}\textbf{ IS ESTABLISHED BELOW }1/4,\\[1mm]
\textbf{BUT THE SYNCHRONIZED EXCEPTIONAL ZERO GIVES A UNIFORM}\\
\textbf{CONDUCTOR-LOG SAVING ON EVERY FIXED COMPACT SUB-QUARTER CORRIDOR.}
\end{array}}
\]

More precisely, let `chi_*` be the synchronized primitive real exceptional character of conductor `q_*`, with simple exceptional zero `beta_*`. Fix constants

\[
0<\theta_0<\theta_1<\frac14.
\]

On every legal literal physical factor cell from the repaired G939 matched residue with

\[
q_*^{\theta_0}\le K\le q_*^{\theta_1},
\]

G1065 proves the uniform weighted estimate

\[
\boxed{
\left|
\sum_{k\asymp K}
\chi_*(k)(\log k)k^{-\beta_*}
F\!\left(\log\frac{k^2}{m}\right)
\right|
\ll_{A,\theta_0,\theta_1}
(\log q_*)^{-1/100}
K^{1-\beta_*}(1+\log K)(\log N)^{C_F}.
}
\tag{1065.1}
\]

Equivalently, the underlying prefixes satisfy

\[
\boxed{
\left|\sum_{n\le x}\chi_*(n)\right|
\ll_{\theta_0,\theta_1}
\frac{x}{(\log q_*)^{1/100}}
}
\tag{1065.2}
\]

uniformly whenever `x` lies in any fixed bounded-multiple enlargement of the same corridor.

This is a genuine theorem below the Burgess quarter-power barrier for the special synchronized exceptional character. It is only conductor-logarithmic, however. The complete H4 restoration costs a fixed positive power of `log N`, while frozen G1059 gives

\[
\log q_*\ll_A(\log\log N)^4.
\]

Therefore (1065.1) does **not** yield arbitrary-log deletion of the sub-quarter corridor and does not supply the requested fixed conductor power.

The full synchronized character structure also does not provide independent extra oscillations. From the frozen G716 matched eigenrelation and the exact factorization `M_h=kE'`, every nonzero matched discrete row satisfies

\[
\boxed{
\chi_*(k)\chi_*(E')\chi_*(v)\chi_*(n)
=
\sigma(r_h^*)\chi_*(-a_h).
}
\tag{1065.3}
\]

Thus the visible exceptional-character factors resonate to one deterministic row orientation. They cannot legally be spent as several independent Burgess/bilinear signs.

The smallest honest remaining object is the **pre-third physical packet**, before the third `v` contour and before positivity, where the genuinely live pair is

\[
\boxed{\mu(v)\chi_*(v)\,\chi_*(k)}.
\tag{1065.4}
\]

A fixed conductor-power theorem for that complete joint packet on any one fixed nonempty sub-quarter corridor would suffice. No such theorem is established here.

\[
\boxed{\textbf{H4 remains OPEN. Binary Goldbach remains OPEN.}}
\]

---

## 1. Provenance gate

Positive frozen project inputs were hash-checked on 2026-09-03:

```text
c6f9858cd531adfe7c9a28bb8800ca581e83f5e3ce00a88f0dbcfef98e265371  outputs/G716/RESULT.md
832adb8c2e81178ca6baec776d9213c8b5a6f4b1efe41f743723b89e528b6364  outputs/G939/RESULT.md
819a707d74b3e72ec1702235de1f5aa4a811be0d2da2929e07ce1144da3219d6  outputs/G940/RESULT.md
fa7678d06c9ad455ef606eeb1d1a805ea0d0b69641b37017a19c7ba7a537d034  outputs/G999/RESULT.md
b516380dab59c63e3a9742e0d10d8c1ca8091d0d84c276693b742a4838f7b213  outputs/G1059/RESULT.md
b530a15626751b5fa60eaf65ef86f88480d143271d31ff9a3e5e9ae742ebb5bc  outputs/G879/RESULT.md
d853d388c7b24617ea2ae92995e5858fa9037b1ec8ebc72c584e5a8ea9107311  outputs/G882/RESULT.md
```

All seven matched their sidecars and were read-only when checked.

`outputs/G942/RESULT.md` was also inspected for scope comparison, but on 2026-09-03 it had **no `RESULT.sha256` sidecar and was not read-only**. It is therefore classified here as an unfinished/current sibling artifact and is **not a positive premise** of any G1065 theorem.

`G1001` is frozen but its quantitative `(log log N)^(-1/8)` claim was already found by frozen G1059 to exceed the explicit amplitude range of Granville--Soundararajan Theorem 1.4. G1065 does not use that quantitative claim positively. Equation (1065.3) is instead reconstructed directly from frozen G716 and multiplicativity.

---

## 2. Exact physical starting point and chronology

Frozen G939 repairs the residue-specific Fourier chronology before exposing the physical factor variable. On a literal dyadic factor cell the surviving one-dimensional signed factor is

\[
S_A(K;m)
=
\sum_{k\asymp K}
\chi_*(k)(\log k)k^{-\beta_*}
F\!\left(\log\frac{k^2}{m}\right).
\tag{1065.5}
\]

The localizer `F` is the literal physical ratio profile after the full ratio Fourier line has been restored. The factor-side Möbius sign used to create the exceptional pole is already spent. The only sign used in the scalar estimate (1065.1) is the still-live `chi_*(k)` sign, and it is used before any positive norm.

After (1065.1), all target-sharing, localizer, parity/mask, one-count and residue-repair families are restored positively. No Möbius, kappa, root-number, Buchstab or exceptional-character sign is reused.

**Status:** frozen exact physical input + chronology.

---

## 3. Current primary-source input

G1065 directly rechecked the two external results used positively.

### 3.1 Granville--Soundararajan

A. Granville and K. Soundararajan, *Large character sums: Burgess's theorem and zeros of L-functions*, arXiv:1501.01804v2.

The live arXiv record checked 2026-09-03 lists v2, last revised 20 June 2017. Their Theorem 1.4 applies to a primitive character of order `k` when

\[
\exp(\sqrt{\log q})\le x\le\sqrt q,
\qquad
1\le \mathcal N\le(\log x)^{1/100},
\]

and `|S(x,chi)|=x/\mathcal N`. For order `k=2`, if the zero-count parameter `\mathcal M` satisfies

\[
\mathcal M\ge(c\mathcal N)^8,
\qquad
\mathcal M\le\frac12\log x,
\]

the theorem forces at least `\mathcal M/400` zeros of `L(s,chi)` into the printed disk near `1`. On a fixed power scale `x=q^theta`, the disk radius is

\[
\ll_{\theta}\frac{\mathcal M\log q}{(\log x)^2}.
\tag{1065.6}
\]

The explicit amplitude ceiling `\mathcal N\le(\log x)^{1/100}` is essential below.

### 3.2 Benli--Goel--Twiss--Zaman

K. Benli, S. Goel, H. Twiss, A. Zaman, *Explicit Deuring--Heilbronn phenomenon for Dirichlet L-functions*, arXiv:2410.06082v3.

The live arXiv record checked 2026-09-03 lists v3, last revised 8 January 2026, and related DOI `10.1090/proc/17450`. Corollary 1.1 states that for `T>=4`, `q>400000`, and an exceptional zero

\[
\beta_1>1-\frac1{10\log q},
\]

any other zero `rho=beta+i gamma` of the product over characters modulo `q`, with `beta>1/2` and `|gamma|<=T`, obeys

\[
\beta<1-
\frac{
\log\!\left(
\dfrac{1}{16(1-\beta_1)(10\log q+\log T+107)}
\right)
}{10\log q+\log T+107}.
\tag{1065.7}
\]

No later correction or withdrawal was found in the current record.

**Status:** current primary-source literature, directly rechecked.

---

## 4. Exceptional H4 scale

Frozen G1059, attached to the repaired G939 corridor, gives

\[
\delta_*:=1-\beta_*\ll_A(\log N)^{-73/100},
\qquad
\log q_*\ll_A(\log\log N)^4.
\tag{1065.8}
\]

Hence

\[
\delta_*\log q_*\to0.
\tag{1065.9}
\]

For sufficiently large synchronized conductor, BGTZ Corollary 1.1 applies with `q=q_*`, `beta_1=beta_*`, and fixed `T=4`. The same calculation as in frozen G1059 yields that every other zero in the relevant low-height strip is separated from `1` by

\[
1-\Re\rho
\gg_A
\frac{\log\log N}{\log q_*}.
\tag{1065.10}
\]

Using the second bound in (1065.8), one may weaken this to the convenient conductor-only form

\[
\boxed{
1-\Re\rho\gg_A(\log q_*)^{-3/4}.
}
\tag{1065.11}
\]

The exceptional zero itself is simple and is the only zero allowed inside a sufficiently small disk of this scale.

**Status:** frozen scale attachment + current BGTZ theorem.

---

## 5. New fixed-subquarter prefix theorem

Fix

\[
0<\theta_0<\theta_1<\frac14.
\]

Let `x` lie in a fixed bounded-multiple enlargement of

\[
q_*^{\theta_0}\le x\le q_*^{\theta_1}.
\tag{1065.12}
\]

After harmlessly shrinking/enlarging the endpoint constants, there are fixed numbers

\[
0<\theta_0'<\theta_1'<\frac14
\]

such that all relevant prefix endpoints satisfy `q_*^{theta_0'}<=x<=q_*^{theta_1'}` for sufficiently large `q_*`. Therefore

\[
\exp(\sqrt{\log q_*})\le x\le\sqrt{q_*}
\]

and the Granville--Soundararajan source range is automatic.

Suppose, for contradiction, that a prefix is too large. Put

\[
\mathcal N:=\frac{x}{|S(x,\chi_*)|}.
\]

If

\[
|S(x,\chi_*)|
\gg
\frac{x}{(\log x)^{1/100}},
\tag{1065.13}
\]

then, after absorbing the absolute source constant, `\mathcal N<= (log x)^{1/100}`. Choose

\[
\mathcal M\asymp \max\{1,\mathcal N^8\}
\]

with a sufficiently large absolute constant so that `\mathcal M/400>1`. The source lower condition is satisfied, while

\[
\mathcal M\ll(\log x)^{8/100}\ll_{\theta_0,\theta_1}(\log q_*)^{2/25}
\]

and hence `\mathcal M<\tfrac12\log x` for all sufficiently large `q_*`.

The Granville--Soundararajan forced-zero disk then has radius

\[
R_{GS}
\ll_{\theta_0,\theta_1}
(\log q_*)^{2/25}
\frac{\log q_*}{(\log q_*)^2}
=
\boxed{O_{\theta_0,\theta_1}((\log q_*)^{-23/25})}.
\tag{1065.14}
\]

But BGTZ gives the exclusion scale

\[
R_{DH}\gg_A(\log q_*)^{-3/4}.
\tag{1065.15}
\]

Since

\[
\frac{23}{25}>\frac34,
\]

we have

\[
R_{GS}=o(R_{DH}).
\tag{1065.16}
\]

Thus the GS disk lies strictly inside a region containing at most the one simple exceptional zero, while Theorem 1.4 forces more than one zero there. Contradiction.

Therefore

\[
\left|S(x,\chi_*)\right|
\ll_{A,\theta_0,\theta_1}
\frac{x}{(\log x)^{1/100}}
\asymp_{\theta_0,\theta_1}
\frac{x}{(\log q_*)^{1/100}},
\]

which is (1065.2).

This is a strict sub-quarter theorem: no Burgess estimate is being applied below `1/4`. The saving comes from the combination “large exceptional-character sum forces many zeros” + synchronized Deuring--Heilbronn repulsion.

**Status:** new proved lemma from two current primary theorems and frozen H4 scale bounds.

---

## 6. Abel transfer to the literal physical cell

A legal dyadic physical cell has support in a bounded union of intervals with endpoints fixed multiples of `K`. By the buffered-corridor observation in Section 5, every such endpoint is covered by (1065.2). Thus any physical subinterval `I` of a legal cell satisfies

\[
\sup_I\left|\sum_{n\in I}\chi_*(n)\right|
\ll_{A,\theta_0,\theta_1}
\frac{K}{(\log q_*)^{1/100}}.
\tag{1065.17}
\]

Frozen G939 gives the same physical weight seminorm bound used in G1059:

\[
\|A\|_\infty+\int|A'|
\ll_A
K^{-\beta_*}(1+\log K)(\log N)^{C_F},
\tag{1065.18}
\]

for

\[
A(k)=(\log k)k^{-\beta_*}F\!\left(\log\frac{k^2}{m}\right).
\]

Abel summation gives

\[
|S_A(K;m)|
\ll_{A,\theta_0,\theta_1}
(\log q_*)^{-1/100}
K^{1-\beta_*}(1+\log K)(\log N)^{C_F},
\]

which is (1065.1).

The physical one-count is untouched. The estimate is uniform in each legal external state; no target or conductor ensemble is manufactured.

**Status:** new proved component row estimate.

---

## 7. Why this does not produce a fixed conductor power

The obstruction is quantitative and source-visible.

Granville--Soundararajan Theorem 1.4 assumes

\[
\boxed{\mathcal N\le(\log x)^{1/100}.}
\tag{1065.19}
\]

A desired fixed conductor-power character-sum saving at `x=q_*^theta` would correspond to an amplitude denominator of size

\[
\mathcal N\asymp q_*^{\delta},
\]

which violates (1065.19) by an exponential margin for every fixed `delta>0`.

The current zero-forcing mechanism can therefore prove at most a conductor-log saving from this source interface. G1059 already checked that the Kerr--Klurman--Thorner refinement does not remove the relevant amplitude ceiling in the character specialization; G1065's current-source audit found no theorem in the inspected chain that upgrades the literal physical interval estimate to `q_*^{-delta}`.

This is not an impossibility theorem for future methods. It is the exact wall of the current audited zero-forcing route.

**Status:** proved source-interface obstruction; fixed conductor-power theorem remains open.

---

## 8. Generic Burgess is strictly worse below quarter power

For comparison only, the standard fixed-`r` cube-free Burgess exponent used in frozen G940/G999 gives, relative to the trivial interval length `H=q_*^theta`, the conductor factor

\[
q_*^{-\theta/r+(r+1)/(4r^2)+\varepsilon}.
\]

Ignoring the arbitrarily small positive source epsilon, the exact exponent is

\[
\boxed{
\frac{(1/4-\theta)r+1/4}{r^2}.
}
\tag{1065.20}
\]

For every finite `r>=2` and every fixed `theta<1/4`, (1065.20) is strictly positive. Thus fixed-`r` Burgess is not merely non-saving at the endpoint; it has the wrong conductor-power sign throughout every strict sub-quarter corridor.

Allowing `r` to move cannot turn the positive algebraic conductor exponent into a fixed negative power on a fixed `theta<1/4` corridor. The generic cube-free theorem also does not provide the uniform moving-`r` constants needed for a different asymptotic conclusion.

**Status:** exact algebraic obstruction from the frozen Burgess theorem interface.

---

## 9. Full synchronized character coupling is resonant

The task asks whether target-sharing and synchronized character structure can provide an additional factor beyond the scalar sum. The exact discrete matched algebra points the other way.

Frozen G716 gives, on a nonzero matched row,

\[
M_h=c_h-a_hvn
\tag{1065.21}
\]

and the hostile-certified eigenrelation

\[
\chi_*(M_h)
=
\sigma(r_h^*)\chi_*(-a_h)\chi_*(v)\chi_*(n),
\qquad
r_h^*\in\{1,2\}.
\tag{1065.22}
\]

The physical factorization is

\[
M_h=kE'.
\tag{1065.23}
\]

Multiplicativity gives

\[
\chi_*(M_h)=\chi_*(k)\chi_*(E').
\tag{1065.24}
\]

Combining (1065.22)--(1065.24) proves (1065.3):

\[
\chi_*(k)\chi_*(E')\chi_*(v)\chi_*(n)
=
\sigma(r_h^*)\chi_*(-a_h).
\]

Therefore the four visible exceptional-character values are different presentations of the same synchronized row constraint. They are **not four independent sources of cancellation**. Applying Burgess independently to two of them, or reusing one after a pole extraction/positive norm, would double-count the same exceptional structure.

This conclusion does not depend on the defective quantitative theorem in G1001; it is reconstructed here from frozen G716.

**Status:** new explicit reconstruction of a frozen exact algebraic obstruction.

---

## 10. Target-sharing support does not itself supply the missing power

Frozen G716 gives the synchronized matched support condition

\[
\frac{q_*}{(q_*,2)}\mid c_h,
\qquad
r_h^*=\frac{q_*}{(q_*,c_h)}\in\{1,2\}.
\tag{1065.25}
\]

This is strong arithmetic sparsity, but it is a deterministic support condition at one fixed target. It does not create an honest average over exceptional conductors: synchronization leaves one `q_*`. The variables `h,t_h,g_h,r_h^*` are deterministic selectors attached to the same physical one-count tuple, not independent averaging families.

Frozen G879 further shows that legal positive restoration of the target-sharing family is reciprocal and fixed-polylogarithmic. No uniform `q_*^{-delta}` density factor for the surviving rows is proved by (1065.25) alone.

Thus target-sharing sparsity may delete individual cells exactly, but on the nonempty surviving sub-quarter corridor it does not currently upgrade (1065.1) to a conductor power.

**Status:** exact support interpretation; no new density theorem claimed.

---

## 11. The genuine remaining signed object

Frozen G716 deliberately stops one contour earlier than the matched third residue. Its honest long theorem interface contains

\[
\mu(v)\chi_*(v)
\frac{L'(\beta_*-2i\tau,\chi_*)}{L'(\beta_*,\chi_*)^2}
\]

with all physical target-sharing and localizer data retained. Expanding the numerator derivative before the third contour exposes the second live sign `chi_*(k)`. The resulting signed core therefore contains exactly the pair

\[
\mu(v)\chi_*(v)\chi_*(k)
\]

before positivity.

The `v` sign is not a free independent cancellation source after contour completion: the Dirichlet series of `mu(v)chi_*(v)` is `1/L(s,chi_*)`, whose exceptional zero produces a pole at `s=beta_*`. Taking the third contour in the usual way therefore recreates the exceptional main term rather than furnishing a conductor-power cancellation factor.

Consequently the next theorem must act **jointly before the third pole is taken**, retaining:

- the fixed adversarial target `N`;
- `mu(v)chi_*(v)chi_*(k)` before positivity;
- `M_h=c_h-a_hvn=kE'`;
- primitive-`g` and matched-conductor support;
- all affine endpoints, factor/product/ratio localizers and masks;
- the unique physical one-count.

This is a genuinely two-variable/factor-coupled theorem interface, not a second scalar character-sum problem.

**Status:** frozen G716 interface + exact consequence of the synchronized algebra.

---

## 12. Weakest sufficient successor theorem

Let `mathcal P_{theta_0,theta_1}` denote the complete zero-extended pre-third physical packet restricted to one fixed nonempty corridor

\[
q_*^{\theta_0}\le K\le q_*^{\theta_1},
\qquad
0<\theta_0<\theta_1<\frac14,
\]

with every item in Section 11 retained.

A clean sufficient theorem is:

> **Sub-quarter exceptional matched packet theorem.** There exist fixed constants `delta>0` and `0<theta_0<theta_1<1/4` such that, uniformly for every legal fixed-target matched state,
> \[
> |\mathcal P_{\theta_0,\theta_1}|
> \ll
> q_*^{-\delta}
> \times
> (\text{natural physical absolute envelope}).
> \tag{1065.26}
> \]

Frozen G882 gives

\[
q_*\gg_{A,C}(\log N)^C
\quad\text{for every fixed }C>0,
\tag{1065.27}
\]

so any fixed `q_*^{-delta}` in (1065.26) pays every fixed power of `log N` required by the G879/G939 restoration and would produce arbitrary fixed logarithmic accuracy on that corridor.

More generally, if a future theorem gives a relative factor `E(q_*,N)`, the asymptotically weaker sufficient condition inherited from G1059 is

\[
\boxed{
\frac{-\log E(q_*,N)}{\log\log N}\longrightarrow+\infty.
}
\tag{1065.28}
\]

A fixed conductor power satisfies (1065.28); a fixed power of `log q_*` does not.

No theorem meeting (1065.26) or (1065.28) for the complete pre-third packet is proved here.

---

## 13. Diagnostics

`outputs/G1065/CHECKER.py` is standard-library only. It checks:

1. the strict positivity of the fixed-`r` Burgess relative exponent (1065.20) on sample sub-quarter rational exponents for `2<=r<=200`;
2. the exact zero-disk exponent separation `23/25>3/4`;
3. that the GS order-two amplitude ceiling produces `8/100=2/25` in the zero-count parameter and hence `23/25` in the forced-zero radius;
4. the algebraic resonance identity in a finite multiplicative sign model.

These are finite/algebraic diagnostics only; they are not a proof of any infinite number-theoretic statement beyond the displayed exact algebra.

---

## 14. Claim-status ledger

| Claim | G1065 status |
|---|---|
| G939 literal physical `k` reconstruction and chronology | **FROZEN PROVED INPUT** |
| G716 matched eigenrelation / pre-third interface | **FROZEN PROVED INPUT** |
| G879 fixed-polylog physical restoration | **FROZEN PROVED INPUT** |
| G882 super-polylog exceptional-conductor lower bound | **FROZEN PROVED INPUT** |
| G1059 quarter-power conductor-log theorem / G1001 source-range repair | **FROZEN PROVED INPUT** |
| GS Theorem 1.4 current source | **PRIMARY-SOURCE PASS, v2 current 2026-09-03** |
| BGTZ Corollary 1.1 current source | **PRIMARY-SOURCE PASS, v3 current 2026-09-03** |
| fixed compact sub-quarter prefix gain `(log q_*)^-1/100` | **NEW PROVED LEMMA** |
| literal weighted sub-quarter physical cell same gain | **NEW PROVED COMPONENT ESTIMATE** |
| G1001 `(log log N)^(-1/8)` quantitative theorem | **NOT USED; SOURCE-RANGE DEFECT PER G1059** |
| fixed-`r` Burgess gives conductor saving below `1/4` | **NO; EXACT POSITIVE DEFECT** |
| visible matched exceptional characters are independent amplifiers | **NO; EXACT RESONANCE (1065.3)** |
| target-sharing support alone yields `q_*^-delta` mass saving | **NOT ESTABLISHED** |
| fixed conductor-power sub-quarter packet theorem | **OPEN** |
| H4 | **OPEN** |
| binary Goldbach | **OPEN** |

No target averaging was used. No Lean/lake command was run. No push/reset/rebase/clean was performed. G1065 writes only under `outputs/G1065`.

---

## Parent-facing statement

> **G1065 sub-quarter exceptional matched theorem audit.** Work at one fixed adversarial sufficiently large even target `N` on the frozen repaired matched H4 corridor. For every fixed compact exponent corridor `0<theta_0<theta_1<1/4`, the synchronized exceptional real character enjoys a genuine source-legal cancellation estimate below Burgess: `S(x,chi_*) << x/(log q_*)^(1/100)` uniformly for `q_*^theta_0 <= x <= q_*^theta_1`, and Abel summation transfers the same relative gain to every literal smooth physical `k` cell. The proof combines current Granville--Soundararajan Theorem 1.4 with current Benli--Goel--Twiss--Zaman Corollary 1.1. A large prefix within the explicit GS amplitude range would force more than one zero into a disk of radius `O((log q_*)^(-23/25))`, while synchronized Deuring--Heilbronn repulsion leaves only the simple exceptional zero in the larger `Omega((log q_*)^(-3/4))` disk. This gives a real fixed-subquarter theorem, but only a conductor-log factor; GS explicitly assumes `mathcal N <= (log x)^(1/100)`, so the mechanism cannot furnish `q_*^-delta`. Independently, the full matched exceptional-character structure is resonant: frozen G716 plus `M_h=kE'` gives `chi_*(k)chi_*(E')chi_*(v)chi_*(n)=sigma(r_h^*)chi_*(-a_h)`, so the visible character factors are not independent bilinear signs. The honest unresolved object is the pre-third physical packet with live `mu(v)chi_*(v)chi_*(k)` before positivity. Any fixed `q_*^-delta` gain for that complete packet on one nonempty fixed sub-quarter corridor would pay all fixed-log restoration costs by frozen G882, but no such theorem is established. H4 and binary Goldbach remain open.

\[
\boxed{\textbf{Goldbach remains OPEN.}}
\]
