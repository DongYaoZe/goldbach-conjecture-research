# G636 RESULT — blind hostile duplicate of integrated H4 `h_tau(1)` deletion

Date: 2026-08-31  
Durable child: `goldbach-g636-260831`  
Logical session: `s_60938513efeb001b36019f37`

## Verdict

\[
\boxed{\textbf{PASS CORE, WITH TWO REQUIRED REPAIRS}}
\]

G636 was a strict blind hostile duplicate of G629. Before freezing a provisional, it did **not** read G629, Route294, Route298, or target-derived synthesis. The independent provisional was frozen read-only at

`dc54a3a6efd75a3cee99e34bf0c7f5e83f0da23f610d770bf01be1b81c3e616e`.

The central G629 advance survives independent hostile checking:

> once the **actual physical ratio-Fourier integral** is retained, the pointwise `h_tau(1)=1` prime face does not belong to any maintained balanced hard H4 Type-II factor cell. Its full-line integrated contribution is exactly absent, and its punctured-band contribution is arbitrary-log negligible after direct restoration of the omitted central and far Fourier windows.

However two repairs are required before parent promotion.

1. **Physical-coordinate repair.** In the post-collapse primitive coordinate the face is `E'=1`; in the **original H4 divisor variable** it is
   \[
   \boxed{E_{\rm phys}=g=(Bu,C),}
   \]
   not universally `E_phys=1`. More generally a primitive convolution divisor `r` reconstructs the original physical divisor `E_phys=g r`.
2. **Frontier repair.** G629's post-target-gcd `d/e` Möbius-BV re-entry gate must not be retained as unconditional. Hostile-certified Route287 has superseded that claim: the descendant carries `mu(n_2)1_(n_2,c)=1`, so the printed bare-Möbius progression theorem does not supply the required target-uniform sieved-Möbius BV estimate. This repair does **not** affect the integrated `h_tau(1)` deletion.

No whole H4 deletion follows. Goldbach remains OPEN.

---

## 1. Blindness certification

G636 read the following before provisional freeze:

- `00_RESEARCH_PROTOCOL.md` and `tasks/G636.md`;
- hostile-certified Routes261, 278, 287;
- pre-target exact H4 ratio/localizer sources Routes250/251 and G552/G567/G595/G609/G612.

It did not open G629/Route294/Route298 until `PROVISIONAL.md` had been written, made read-only, hashed, and re-hashed.

The blind provisional already contained the decisive result:

\[
\boxed{
 h_\tau(1)\text{ integrates to primitive }E'=1
 \text{ and original physical }E_{\rm phys}=g.
}
\]

Only after that freeze was the target comparison performed.

---

## 2. Exact physical ratio-Fourier setup

On one original physical H4 factor cell write

\[
m_{\rm phys}=kE_{\rm phys},
\qquad
z=\log(k/E_{\rm phys}).
\]

Let `F_{\xi,m}(z)` be the actual smooth factor-cell profile, with `xi` denoting all fixed outer/tensor labels. Use the hostile-certified Fourier convention

\[
\widehat F_{\xi,m}(\tau)
=\frac1{2\pi}\int_{\mathbb R}
F_{\xi,m}(z)e^{-i\tau z}\,dz,
\]

\[
F_{\xi,m}(z)
=\int_{\mathbb R}
\widehat F_{\xi,m}(\tau)e^{i\tau z}\,d\tau.
\tag{2.1}
\]

There is no `1/tau` singularity. G609 hostilely certifies the necessary mixed `(m,z)` seminorm ledger:

\[
|\widehat F_{\xi,m}(\tau)|\ll L^{C_0},
\qquad
|\widehat F_{\xi,m}(\tau)|
\ll_R L^{C_R}(1+|\tau|)^{-R},
\tag{2.2}
\]
for fixed legal localizer complexity, uniformly in the physical product variable and the outer state.

---

## 3. Restore the Route261 primitive collapse in the original divisor variable

On a surviving heavy H4 row write

\[
q=ga,
\qquad
C=gc,
\qquad
m_{\rm phys}=C-qn=gM,
\qquad
(a,c)=1.
\tag{3.1}
\]

Route261 gives, with the exact squarefree/coprimality indicators retained,

\[
\boxed{
\mathcal P_q^{(\tau)}(gM)
=\mu(g)g^{-i\tau}\mathcal P_1^{(\tau)}(M).
}
\tag{3.2}
\]

In factor variables this is exactly

\[
\boxed{E_{\rm phys}=gE',\qquad kE'=M.}
\tag{3.3}
\]

The localizer transport in Route261/G609 is the same substitution: the primitive divisor scale is the original physical divisor scale divided by `g`, while the ratio coordinate shifts by `-log g`, producing the unit factor `g^{-i tau}`.

This distinction between `E_phys` and the post-collapse primitive divisor `E'` is the key hostile normalization issue in G636.

---

## 4. Exact integrated projector in original physical coordinates

For the primitive projector,

\[
\mathcal P_1^{(\tau)}(M)
=\sum_{r\mid M}
\mu(r)\log\frac Mr
\left(\frac{M}{r^2}\right)^{i\tau}.
\tag{4.1}
\]

This is simply the original divisor definition with `E'=r`, and is also the exact reindexing of

\[
\mathcal P_1^{(\tau)}=\Lambda_\tau*h_\tau.
\]

Insert (4.1) into the **physical** Fourier reconstruction after (3.2):

\[
\begin{aligned}
\mathcal I_{\rm cell}(gM)
={}&\int_{\mathbb R}
\widehat F_{\xi,gM}(\tau)
\mu(g)g^{-i\tau}
\mathcal P_1^{(\tau)}(M)
\,d\tau\\
={}&\boxed{
\mu(g)\sum_{r\mid M}
\mu(r)\log\frac Mr
F_{\xi,gM}\!\left(\log\frac{M}{g r^2}\right).
}
\end{aligned}
\tag{4.2}
\]

Because `(M,g)=1` on the surviving Route261 branch,

\[
\mu(g)\mu(r)=\mu(gr).
\]

Now solve the factor equations corresponding to one term of (4.2):

\[
kE_{\rm phys}=gM,
\qquad
\frac{k}{E_{\rm phys}}=rac{M}{gr^2}.
\]

They give uniquely

\[
\boxed{k=M/r,\qquad E_{\rm phys}=gr.}
\tag{4.3}
\]

Hence (4.2) is exactly the original physical divisor cell. The primitive convolution/divisor index `r` is **not** itself the original physical divisor unless `g=1`; rather

\[
\boxed{r\longmapsto E_{\rm phys}=gr.}
\tag{4.4}
\]

This is the coordinate repair absent from Route294's shorthand wording.

**Classification:** proved exact lemma.

---

## 5. Exact meaning of the `h_tau(1)=1` face

Define

\[
\Lambda_\tau(a)=\Lambda(a)a^{i\tau},
\qquad
h_\tau(b)
=b^{i\tau}\sum_{d\mid b}\mu(d)d^{-2i\tau}.
\]

Then

\[
\mathcal P_1^{(\tau)}=\Lambda_\tau*h_\tau,
\qquad
\boxed{h_\tau(1)=1.}
\]

Pointwise in `tau`, the `b=1` face is therefore

\[
\Lambda(M)M^{i\tau}.
\tag{5.1}
\]

After restoring the Route261 phase and performing the **full physical** Fourier integral, this face is

\[
\begin{aligned}
\mathcal I_{h=1}(gM)
&=
\mu(g)\Lambda(M)
\int_{\mathbb R}
\widehat F_{\xi,gM}(\tau)
\left(\frac Mg\right)^{i\tau}
\,d\tau\\
&=\boxed{
\mu(g)\Lambda(M)
F_{\xi,gM}\!\left(\log\frac Mg\right).
}
\end{aligned}
\tag{5.2}
\]

The evaluation point corresponds to

\[
kE_{\rm phys}=gM,
\qquad
k/E_{\rm phys}=M/g,
\]
so

\[
\boxed{k=M,\qquad E_{\rm phys}=g.}
\tag{5.3}
\]

Equivalently, after primitive collapse,

\[
\boxed{E'=1.}
\tag{5.4}
\]

Thus the correct statement is:

\[
\boxed{
\text{integrated }h_\tau(1)
\text{ is the original boundary divisor }E_{\rm phys}=g=(Bu,C),
\text{ i.e. primitive }E'=1.
}
\tag{5.5}
\]

On the clean `g=1` branch, of course, this reduces to the literal original divisor `E_phys=1`.

This resolves the exact question posed by G636.

---

## 6. Why every maintained balanced hard Type-II cell excludes this face

Routes278/287 maintain the hard primitive H4 Type-II packet on a compact dyadic post-collapse divisor support

\[
\boxed{
E'\asymp E_0,
\qquad
E_0>Y^{1/2}L^{-B},
}
\tag{6.1}
\]
with macroscopic `Y` and fixed support constants.

For sufficiently large `N`, the support in (6.1) is disjoint from `E'=1`. In the original physical variables this is the statement that the transported physical cell support in

\[
E_{\rm phys}=gE'
\]
is disjoint from

\[
E_{\rm phys}=g.
\]

Therefore

\[
\boxed{
F_{\xi,gM}\!\left(\log\frac Mg\right)=0
}
\tag{6.2}
\]
cellwise on every maintained balanced hard Type-II cell.

By (5.2), the full-line integrated `h_tau(1)` contribution is therefore

\[
\boxed{\mathcal I_{h=1}^{\rm full}=0}
\tag{6.3}
\]
**exactly**, before using either physical Möbius sign.

This is a support theorem, not cancellation between different H4 cells.

It also explains why there is no contradiction with G612's pointwise tau-gauge no-go: for a frozen `tau`, the prime face is genuinely present. The deletion uses information that a coefficient-uniform pointwise theorem discards — namely the **actual physical ratio-Fourier integral and factor support**.

---

## 7. Punctured-band restoration: direct estimate of the omitted pieces

The maintained Route278 theorem works on

\[
\boxed{L^{-J}\le|\tau|\le L^D.}
\tag{7.1}
\]

Because the full-line h1 integral is exactly zero on the hard cell, it remains to show that the omitted central and far pieces are individually arbitrary-log small. G636 does this directly for the h1 face; no cancellation with other `h_tau` faces is borrowed.

### Central window

For

\[
|\tau|\le L^{-J},
\]
use (2.2), `|g^{-i tau}|=1`, and

\[
\Lambda(M)\le\log M\ll L.
\]

Per physical one-count unit,

\[
\left|
\Lambda(M)
\int_{|\tau|\le L^{-J}}
\widehat F_{\xi,gM}(\tau)(M/g)^{i\tau}d\tau
\right|
\ll L^{C_0+1-J}.
\]

The hostile-certified H4 restoration is exact one-count times a fixed logarithmic budget, not an unspecified `N^{o(1)}`. Therefore for every requested `A`, choosing fixed `J=J(A)` with enough spare logarithms gives

\[
\boxed{
\mathcal I_{h=1}^{\rm central}
=O_A(XY L^{-A}).
}
\tag{7.2}
\]

### Far Fourier tail

For fixed `R>=2`, (2.2) gives

\[
\int_{|\tau|>L^D}
|\widehat F_{\xi,gM}(\tau)|d\tau
\ll_R
L^{C_R-D(R-1)}.
\]

After the same `Lambda(M)` and fixed-log one-count restoration, choose fixed `R,D=D(A)` large enough to obtain

\[
\boxed{
\mathcal I_{h=1}^{\rm tail}
=O_A(XY L^{-A}).
}
\tag{7.3}
\]

Since (6.3) is exact,

\[
\mathcal I_{h=1}^{\rm punctured}
=-\mathcal I_{h=1}^{\rm central}
-\mathcal I_{h=1}^{\rm tail}.
\]

Hence

\[
\boxed{
\mathcal I_{h=1}^{\rm punctured}
=O_A(XY L^{-A}).
}
\tag{7.4}
\]

This independently certifies G629's core integrated deletion.

**Classification:** proved component estimate.

---

## 8. Endpoint/support guardrail

The deletion is deliberately **not** a statement about every H4 cell.

If a boundary or small-divisor cell allows the post-collapse divisor `E'=1`, equivalently original `E_phys=g`, then the evaluation (5.2) need not vanish. Such a cell lies on the small-divisor/Type-I boundary side rather than in the maintained balanced hard Type-II family.

Therefore parent wording should say:

\[
\boxed{
\text{the integrated h1 face is absent from every maintained balanced hard Type-II cell,}
}
\]

not

\[
\text{the h1 face vanishes in all H4 localizations.}
\]

No cross-cell cancellation is used or needed.

---

## 9. Target-gcd descent does not resurrect the boundary atom

Route287 starts from the post-collapse primitive row

\[
kE'+an=c
\tag{9.1}
\]
and defines

\[
d=(E',c),
\qquad
e=(k,c/d).
\]

For the integrated h1 state,

\[
E'=1,
\]
so

\[
\boxed{d=1.}
\tag{9.2}
\]

The second gcd `e` may be nontrivial, but after descent the remaining primitive divisor is still

\[
E_1=E'/d=1.
\]

Thus target-gcd descent cannot turn the excluded boundary state into a root-scale Type-II divisor.

The h1 deletion is therefore **upstream of and independent from** the post-descent Type-I re-entry question.

---

## 10. Hostile comparison with G629 after unblinding

### 10.1 Integrated projection: PASS

G629 proves in its normalized primitive coordinates

\[
\int\widehat F_m(\tau)\mathcal P_1^{(\tau)}(m)d\tau
=
\sum_{r|m}\mu(r)\log(m/r)
F_m\!\left(\log(m/r^2)\right).
\]

This is exactly G636's blind identity (4.2) after setting `g=1` or, equivalently, after the Route261 primitive collapse has already renamed the divisor variable.

### 10.2 Core h1 hard-cell deletion: PASS

G629's conclusion

\[
F_m(\log m)=0
\]
on the balanced `E'>>1` cell, and its direct central/tail restoration, agree with the blind G636 derivation.

The core Route294 component is therefore independently confirmed.

### 10.3 Physical-variable wording: REPAIR

G629/Route294 call this the **physical divisor state `E=1`**. That is accurate only in the post-collapse primitive coordinate where `E'` has been renamed `E`.

In the original H4 divisor variable required by G636, the exact statement is

\[
\boxed{E_{\rm phys}=g=(Bu,C).}
\]

More generally, G629's primitive divisor `r` corresponds to

\[
\boxed{E_{\rm phys}=gr.}
\]

This is a coordinate/wording repair, not a failure of the component deletion.

### 10.4 Post-descent BV gate: REPAIR / DO NOT RE-PROMOTE

G629 Section 1.1 accepts

\[
\frac de\ge\frac{E_0^2}{Y}L^{2B}
\]
as an unconditional Möbius-BV re-entry gate. Hostile-certified Route287 supersedes that claim: every populated descendant satisfies

\[
(n_2,c)=1,
\]
so the sequence is

\[
\mu(n_2)1_{(n_2,c)=1},
\]
and the printed bare-Möbius progression theorem does not state the target-uniform sieved estimate required for this application.

Therefore the `d/e` gate remains **conditional** pending a target-uniform sieved-Möbius BV theorem.

This does not touch (7.4), because the h1 support deletion occurs before and independently of that gate.

---

## 11. Diagnostic checker

`outputs/G636/CHECKER.py` performs finite coordinate checks only. It verifies

\[
k=M/r,
\qquad
E_{\rm phys}=gr,
\qquad
kE_{\rm phys}=gM,
\]

\[
\log(k/E_{\rm phys})
=\log\frac{M}{gr^2},
\]

and the special h1 state

\[
r=1\Longrightarrow E'=1,\quad E_{\rm phys}=g.
\]

It also checks that `E'=1` forces the first Route287 target gcd `d=(E',c)=1`.

Output:

```text
PASS physical projection / gcd checks=6754
h_tau(1): primitive E'=1, original physical E=g
```

These finite checks are diagnostic only. The infinite statements above are proved algebraically and by compact-support/Fourier estimates.

---

## 12. Source/provenance classification

No new external analytic theorem is used positively in G636.

Positive inputs are:

- hostile-certified project algebra/localizer statements from Routes261/278/287 and G609;
- exact finite divisor algebra;
- elementary Fourier inversion;
- compact dyadic support;
- direct absolute central-window and Fourier-tail integration.

Murty--Vatwani/Siebert--Wolke is **not** invoked positively by G636; Route287's hostile source repair is maintained, so the post-descent `d/e` gate remains conditional.

Fixed adversarial target throughout. No target averaging. No sign is reused after a positive norm; indeed the h1 component deletion spends no Möbius sign at all.

---

## 13. Final classification table

| Claim | G636 verdict |
|---|---|
| strict blind duplicate before provisional | **PASS** |
| exact primitive integrated projection | **PASS / independently proved** |
| general original-coordinate projection `r -> E_phys=g r` | **new explicit proved repair** |
| pointwise `h_tau(1)=1` exists | **PASS / exact** |
| integrated h1 projects to primitive `E'=1` | **PASS / exact** |
| integrated h1 projects to original physical `E_phys=1` for all rows | **NO; REPAIR to `E_phys=g`** |
| full integrated h1 face on maintained balanced hard Type II | **exactly zero** |
| punctured-band h1 face | **arbitrary-log negligible** |
| deletion uses Möbius cancellation | **NO; support/Fourier geometry only** |
| deletion valid for every H4 factor cell | **NO; only cells excluding `E'=1`** |
| target-gcd descent can resurrect h1 as hard Type II | **NO** |
| G629 post-descent `d/e` BV gate unconditional | **NO; superseded/conditional by Route287** |
| Route294 core component promotable after repair | **YES** |
| whole H4 | **OPEN** |
| binary Goldbach | **OPEN** |

---

## Bottom line

G636 independently confirms the substantive G629/Route294 advance:

\[
\boxed{
\text{the actual integrated punctured balanced H4 Type-II theorem does not need a standalone }h_\tau(1)\text{ prime-face estimate.}
}
\]

But the exact original-variable statement is

\[
\boxed{
 h_\tau(1)
 \xrightarrow{\text{physical ratio-Fourier integration}}
 E_{\rm phys}=g=(Bu,C),
 \qquad E'=1\text{ after primitive collapse}.
}
\]

Since every maintained balanced hard Type-II cell has post-collapse divisor support `E'>>1`, the full integrated face is exactly absent. Direct central/tail estimates then give

\[
\boxed{
\mathcal I_{h=1,\,L^{-J}\le|\tau|\le L^D}
=O_A(XY(\log N)^{-A}).
}
\]

Route294 can therefore be promoted only with the physical-coordinate wording repaired. Separately, G629's unconditional post-descent `d/e` BV gate must not be revived; Route287 keeps that interface conditional.

The remaining integrated H4 Type-II problem is still open. No whole-H4 deletion and no Goldbach proof follows.

\[
\boxed{\textbf{Goldbach remains OPEN.}}
\]
