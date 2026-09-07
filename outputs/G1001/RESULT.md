# G1001 RESULT — sub-quarter matched short-k theorem

Date: 2026-09-01
Target: one fixed adversarial sufficiently large even integer `N`
Durable child: `goldbach-g1001-260901`
Logical session: `s_7b90184271c6b366118a93ea`

## Verdict

\[
\boxed{
\textbf{NEW STRICTLY SUB-QUARTER CANCELLATION FOR THE SPECIAL EXCEPTIONAL CHARACTER,}
\quad
\textbf{BUT NO ARBITRARY-LOG H4 COMPONENT DELETION.}
}
\]

G1001 attacks the matched H4 short-`k` residue left by G940 below the generic Burgess threshold. It obtains one genuine new theorem and one exact obstruction.

### New theorem

Let

\[
\mathcal L:=\log N,
\qquad
\ell:=\log\mathcal L=\log\log N,
\]

and let `chi_*` be the synchronized primitive real exceptional character of conductor `q_*`, with simple exceptional zero `beta_*`. Fix any constants

\[
0<\theta_0<\theta_1<\frac14.
\]

Then, uniformly for

\[
q_*^{\theta_0}\le x\le q_*^{\theta_1},
\]

G1001 proves

\[
\boxed{
\left|\sum_{n\le x}\chi_*(n)\right|
\ll_{A,\theta_0,\theta_1}
\frac{x}{(\log\log N)^{1/8}}.
}
\tag{1001.1}
\]

Consequently every literal smooth physical matched `k\asymp K` cell wholly contained in such a fixed sub-quarter exponent corridor satisfies

\[
\boxed{
\left|
\sum_{k\asymp K}
\chi_*(k)(\log k)k^{-\beta_*}
F\!\left(\log\frac{k^2}{m}\right)
\right|
\ll
\frac{
K^{1-\beta_*}(1+\log K)(\log N)^{C_F}
}{(\log\log N)^{1/8}}.
}
\tag{1001.2}
\]

This genuinely crosses below the Burgess `1/4` barrier for the special H4 exceptional character. It is not a generic character-sum theorem.

### Why it does not delete the H4 corridor

The gain in (1001.2) is only

\[
(\log\log N)^{-1/8}.
\]

The complete legal H4 restoration costs a fixed positive power of `log N`. Therefore this gain cannot produce

\[
O_A(XY(\log N)^{-A})
\]

for arbitrary requested fixed `A`, and it is not a fixed negative power `q_*^{-\delta}`. Thus G1001 does **not** promote a complete sub-quarter H4 component deletion.

### Exact factor-coupling obstruction

Trying to exploit all matched exceptional character factors as an independent bilinear amplifier fails algebraically. On the original discrete matched support,

\[
M_h:=c_h-a_hvn=kE'
\]

and the hostile-certified matched eigenrelation is

\[
\chi_*(M_h)
=
\sigma(r_h^*)\chi_*(-a_h)\chi_*(v)\chi_*(n).
\]

Multiplicativity also gives `chi_*(M_h)=chi_*(k)chi_*(E')`. Hence every nonzero matched row satisfies

\[
\boxed{
\chi_*(k)\chi_*(E')\chi_*(v)\chi_*(n)
=
\sigma(r_h^*)\chi_*(-a_h).
}
\tag{1001.3}
\]

The four visible exceptional character signs therefore resonate to the deterministic row orientation; they are not four independent sources of cancellation. Reusing them after a pole extraction or positive norm would double-count the same exceptional structure.

The sharp remaining theorem wall is instead the G942 **pre-third** physical packet, which still contains the genuinely live signed pair

\[
\mu(v)\chi_*(v)\,\chi_*(k)
\]

before positivity, together with all target-sharing, primitive-`g`, affine, endpoint, ratio and one-count data.

A sufficient successor theorem is any fixed conductor-power gain

\[
\boxed{
|\mathcal S^*_{v,k}|
\ll
q_*^{-\delta}
\times
(\text{natural physical absolute envelope})
}
\tag{1001.4}
\]

for some fixed `delta>0` on one nonempty fixed sub-quarter exponent corridor. Frozen exceptional-conductor lower bounds would then convert (1001.4) into arbitrary fixed logarithmic savings after the full H4 restoration.

\[
\boxed{\textbf{H4 remains OPEN. Binary Goldbach remains OPEN.}}
\]

---

## 1. Certified starting point

G940 proves arbitrary-log deletion for every fixed `eta>0` when

\[
K\ge q_*^{1/4+\eta}.
\]

After the G939 Fourier chronology repair, the surviving matched residue is a literal physical factor cell

\[
S_A(K;m)
=
\sum_{k\asymp K}
\chi_*(k)(\log k)k^{-\beta_*}
F\!\left(\log\frac{k^2}{m}\right),
\tag{1001.5}
\]

with

\[
\|A\|_\infty+
\int|A'|
\ll
K^{-\beta_*}(1+\log K)(\log N)^{C_F}.
\tag{1001.6}
\]

G942 shows that before the third `v` contour the same physical `chi_*(k)` sign coexists with the still-live factor

\[
\mu(v)\chi_*(v).
\tag{1001.7}
\]

No target average is present.

Frozen positive ancestry used by G1001 includes G940, G939, G942, G732, G716 and G880; hashes are recorded in `TRACE.md`.

---

## 2. H4 exceptional-zero scale

The synchronized exceptional input gives

\[
\delta_*:=1-\beta_*\ll_A(\log N)^{-73/100},
\tag{1001.8}
\]

and

\[
\log q_*\le(\log N)^{1/2}+O_A((\log\log N)^4).
\tag{1001.9}
\]

Hence

\[
\delta_*\log q_*\ll_A(\log N)^{-23/100}+o(1)\to0.
\tag{1001.10}
\]

Also, for every fixed `C>0`, frozen G882/G940 gives

\[
q_*\gg_{A,C}(\log N)^C.
\tag{1001.11}
\]

The latter is useful only once a fixed negative power of `q_*` has actually been proved.

---

## 3. Explicit Deuring–Heilbronn gap for the other zeros of `L(s,chi_*)`

G1001 directly inspected Benli–Goel–Twiss–Zaman, arXiv:2410.06082v3, Corollary 1.1. With `T=4`, their explicit constants

\[
c_1=10,\quad c_2=1,\quad c_3=107,\quad c_4=1/16
\]
give every zero `rho` other than `beta_*` a repulsion

\[
1-\Re\rho
\ge
\frac{
\log\!\left(
\dfrac{1}{16\delta_*(10\log q_*+O(1))}
\right)
}{10\log q_*+O(1)}.
\tag{1001.12}
\]

Using (1001.8)–(1001.10),

\[
\log\frac1{\delta_*\log q_*}
\ge
\frac{23}{100}\log\log N-O_A(\log\log\log N),
\]

so for sufficiently large `N`,

\[
\boxed{
1-\Re\rho
\gg_A
\frac{\log\log N}{\log q_*}
}
\tag{1001.13}
\]

for all other zeros with `|Im rho|<=4`. Thus a disk about `1` of radius

\[
c\frac{\log\log N}{\log q_*}
\tag{1001.14}
\]

contains at most the one simple zero `beta_*`.

**Status:** primary-source literature plus proved H4 scale substitution.

---

## 4. Granville–Soundararajan forces sub-quarter cancellation

G1001 directly inspected Granville–Soundararajan, *Large character sums: Burgess's theorem and zeros of L-functions*, arXiv:1501.01804v2, Theorem 1.4.

For a primitive character of order `k`, if

\[
|S(x,\chi)|=x/\mathcal N,
\]

then for every

\[
\frac12\log x\ge\mathcal M\ge(c\mathcal N)^{2k^2},
\]
the disk

\[
|s-1|<\frac{\mathcal M\log q}{(\log x)^2}
\]

contains at least `mathcal M/400` zeros of `L(s,chi)`.

Here `chi_*` has order two, so the amplitude threshold is

\[
\mathcal M\ge(c\mathcal N)^8.
\tag{1001.15}
\]

Take `x=q_*^theta` with `theta` in a fixed compact sub-quarter interval `[theta_0,theta_1]`. Choose

\[
\mathcal M=a\log\log N
\]

with `a>0` sufficiently small. The resulting Granville–Soundararajan disk has radius

\[
\frac{a\log\log N}{\theta^2\log q_*},
\tag{1001.16}
\]

which can be made strictly smaller than the Deuring–Heilbronn disk (1001.14), uniformly in `theta>=theta_0`.

If

\[
\mathcal N\ll(\log\log N)^{1/8},
\]
then (1001.15) holds. Granville–Soundararajan would then force `asymp log log N` zeros into a disk in which Deuring–Heilbronn allows at most the one simple exceptional zero. For sufficiently large `N` this is impossible. Hence

\[
\mathcal N\gg(\log\log N)^{1/8},
\]
which is exactly (1001.1).

All source-range conditions hold for fixed `theta>0`: eventually

\[
\exp(\sqrt{\log q_*})<q_*^\theta<\sqrt{q_*},
\]
and `(log log N)^{1/8}` lies far below the permitted `(log x)^{1/100}` amplitude ceiling.

**Status:** new proved lemma from two directly inspected primary theorems.

---

## 5. Weighted physical cell

The prefix estimate (1001.1) is uniform on a buffered fixed sub-quarter exponent corridor, so differences of two prefixes give

\[
\sup_{I\asymp K}
\left|\sum_{n\in I}\chi_*(n)\right|
\ll
K(\log\log N)^{-1/8}.
\tag{1001.17}
\]

Apply Abel summation using (1001.6). This gives (1001.2).

Relative to the same physical seminorm absolute envelope, the new gain is exactly of iterated-log type:

\[
\boxed{(\log\log N)^{-1/8}.}
\tag{1001.18}
\]

This is a real improvement over the generic Burgess frontier because the exponent interval lies strictly below `1/4`.

But the G939/G940 aggregate restoration has a fixed `(log N)^{C_rest}` budget. Therefore

\[
(\log N)^{C_{\rm rest}}(\log\log N)^{-1/8}
\]

cannot be made `O_A((log N)^{-A})` by choosing the fixed corridor. No arbitrary-log H4 deletion follows.

---

## 6. Why the newer Kerr–Klurman–Thorner theorem does not improve the final H4 strength

G1001 also directly inspected Kerr–Klurman–Thorner, arXiv:2408.03938v1, Corollary 1.1. It quantitatively improves the zero localization resulting from a large partial sum. For characters, however, the amplitude parameter enters the relevant lower zero-count scale as `N^{10}`.

To keep the new zero disk inside the H4 Deuring–Heilbronn exclusion radius, its zero-count parameter can still be only `O(log log N)`. The direct combination therefore yields at best an amplitude gain of order

\[
(\log\log N)^{-1/10},
\]
weaker than the `1/8` obtained from the older order-two Granville–Soundararajan Theorem 1.4.

Thus the newer theorem confirms and sharpens the zero-distribution mechanism but does not convert it into an arbitrary-log or conductor-power H4 estimate.

Current-source correction: as of the 2026-09-01 audit, arXiv lists `2408.03938` only as v1 submitted 2024-08-07, with no journal reference displayed. G1001 does not use any earlier description of this source as a 2026 publication.

---

## 7. Full matched character coupling is resonant

The task asks whether target-sharing/factor coupling can beat the scalar threshold. At the exact discrete matched level it instead produces the identity (1001.3).

Indeed

\[
M_h=c_h-a_hvn=kE'
\]
and the matched affine eigenrelation gives

\[
\chi_*(M_h)
=
\sigma(r_h^*)\chi_*(-a_h)\chi_*(v)\chi_*(n).
\]

On the other hand,

\[
\chi_*(M_h)=\chi_*(k)\chi_*(E').
\]

On nonzero support all factors are units for the character, and therefore the four moving character values collapse to the fixed row orientation (1001.3).

So there is no legal theorem of the form “apply Burgess independently in `k` and another matched exceptional variable” merely from the visible character factors. The character oscillations are different presentations of the same matched exceptional constraint.

The pre-third G942 packet still contains the Möbius-weighted direction `mu(v)chi_*(v)` together with `chi_*(k)`. That is the genuinely new joint object; controlling it would require a theorem that keeps the complete physical coefficient before positivity.

---

## 8. Primitive-g and target-sharing sparsity do not upgrade the iterated-log gain

G942's exact matched support gives

\[
q_*^{\rm odd}\mid c_h,
\qquad
h q_*^{\rm odd}\mid C,
\]
with primewise exact zero conditions. These remove some cells, but there is no uniform negative logarithmic density on every fixed target. A single large tight conductor prime can change the positive reciprocal `h` mass only by `1-O(1/p)`.

The one-count architecture also prevents treating `h`, `t_h`, `g_h` and the conductor state as independent averaging families. Hence the support restrictions do not supply the missing factor needed to promote (1001.18) to arbitrary-log decay.

---

## 9. Minimal successor theorem

A successful successor should act directly on the full G942 pre-third packet in one fixed sub-quarter corridor, before any positive norm destroys the live signs.

It is enough to prove **any** fixed `delta>0` such that

\[
|\mathcal S^*_{v,k}|
\ll
q_*^{-\delta}
\times
(\text{natural physical absolute envelope}).
\]

No particular numerical size of `delta` is required. By (1001.11), a fixed `q_*^{-delta}` pays every fixed power of `log N` needed by the physical restoration.

The theorem must retain simultaneously:

- the fixed adversarial target;
- `mu(v)chi_*(v)chi_*(k)` before positivity;
- `M_h=c_h-a_hvn=kE'`;
- primitive-g and matched conductor support;
- factor/product/ratio localizers and endpoints;
- the unique physical one-count.

Standard scalar Burgess, a second use of the resonant character factors, or a target average does not meet this interface.

---

## 10. Provenance and claim ledger

Primary sources directly inspected:

```text
2b55c864541a4df336ccaae69e76b34b0c0d8ff1c09119c5c08e99a920954bd0  granville_soundararajan_1501.01804v2.pdf
08d7901b6a074106cd9057313398718898a82f8b8e8751008d2e086a5788890c  kerr_klurman_thorner_2408.03938.pdf
01059a1a6baadf97f740f2dfdf5651b4add5a796f35c38ac7484ebdad4b4012f  BGTZ main-arxiv-v3.tex
```

| Claim | Status |
|---|---|
| G940 `K>=q_*^(1/4+eta)` arbitrary-log theorem | **frozen proved input** |
| BGTZ H4 repulsion width `>> (log log N)/log q_*` | **proved literature attachment** |
| GS order-two large-sum zero theorem | **primary-source literature** |
| fixed sub-quarter prefix gain `(log log N)^-1/8` | **NEW PROVED LEMMA** |
| weighted physical k-cell same relative gain | **NEW PROVED COMPONENT ESTIMATE** |
| full sub-quarter H4 corridor arbitrary-log negligible | **NO / OPEN** |
| KKT raises this to conductor-power or arbitrary-log | **NO** |
| four matched character factors provide independent oscillations | **NO / exact resonance** |
| primitive-g/one-count alone adds a fixed logarithmic saving | **NO** |
| any fixed `q_*^-delta` joint `(v,k)` gain would suffice | **YES** |
| H4 | **OPEN** |
| binary Goldbach | **OPEN** |

No target averaging was used. No Lean/lake command was run. No push/reset/rebase/clean was performed. G1001 wrote only inside `outputs/G1001`.

## Parent-facing statement

> **G1001 sub-quarter exceptional-character theorem and obstruction.** Fix a sufficiently large adversarial even target `N`, and let `chi_* mod q_*` be the synchronized primitive real H4 exceptional character. For every fixed `0<theta_0<theta_1<1/4`, the exceptional depth `1-beta_* << (log N)^(-73/100)` and `log q_* <= (log N)^(1/2)+O((loglog N)^4)`, combined with the explicit Benli–Goel–Twiss–Zaman Deuring–Heilbronn theorem, leave only the one simple zero `beta_*` in a disk of radius `>> (loglog N)/log q_*` about `1`. Granville–Soundararajan Theorem 1.4 for order-two characters says a partial sum of relative size `1/mathcal N` forces at least `mathcal M/400` zeros in a disk of radius `mathcal M log q_*/(log x)^2` whenever `mathcal M >= (c mathcal N)^8`. Taking `x=q_*^theta` and `mathcal M` a small multiple of `loglog N` contradicts Deuring–Heilbronn unless `mathcal N >> (loglog N)^(1/8)`. Hence all fixed strictly sub-quarter prefix sums, and by Abel summation the literal smooth G939/G940 physical `k` cells, gain `(loglog N)^(-1/8)`. This is genuine below-quarter cancellation but is too weak to pay the fixed-polylog H4 restoration and therefore is not an arbitrary-log component deletion. Returning to the exact discrete matched support also shows `chi_*(k)chi_*(E')chi_*(v)chi_*(n)=sigma(r_h^*)chi_*(-a_h)`: the full matched exceptional character factors resonate to a fixed orientation rather than providing an independent bilinear amplifier. The smallest remaining theorem target is therefore the G942 pre-third fixed-target packet with live `mu(v)chi_*(v)chi_*(k)` and complete affine/primitive-g/one-count structure. Any fixed `q_*^-delta` saving for that packet would suffice. H4 and binary Goldbach remain open.

\[
\boxed{\textbf{Goldbach remains OPEN.}}
\]
