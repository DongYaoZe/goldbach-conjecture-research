# G946 RESULT — physical determinant-slice restriction without ambient-box loss

Date: 2026-09-01  
Task: `G946`  
Durable session: `s_e1a5c9c8fe5e2a5f0875771c`

## Executive verdict

\[
\boxed{\textbf{NEW EXACT PHYSICAL-SLICE RESTRICTION PRINCIPLE; AMBIENT HALF-POWER LOSS REMOVED; FIXED-LOG ARITHMETIC ENERGY DEFICIT REMAINS OPEN.}}
\]

G946 starts from frozen G884's determinant-slice normalization barrier and asks for a restriction/second-moment theorem **directly against the physical C4 coefficient measure**, with a fixed logarithmic gain and no ambient-box Cauchy loss.

The requested fixed negative logarithm is **not proved**.  However, the ambient-box obstruction is removed completely and replaced by a sharper, exact theorem target.

There are three new proved structural statements.

First, a fixed determinant slice is intrinsically one-dimensional once the two slopes are fixed.  For integers

\[
a_2b_1-a_1b_2=D,
\qquad g=(a_1,a_2),
\tag{946.1}
\]

there are no integer solutions unless `g|D`.  If `g|D` and `(b_1^{(0)},b_2^{(0)})` is one solution, then **every** solution is

\[
\boxed{
(b_1,b_2)=
(b_1^{(0)},b_2^{(0)})
+t\left(\frac{a_1}{g},\frac{a_2}{g}\right),
\qquad t\in\mathbb Z.
}
\tag{946.2}
\]

Thus a physical determinant slice does not need to be obtained by restricting an ambient four-coefficient box.  The `H^{1/2}` codimension loss isolated by G884 is a loss of the **wrong proof normalization**, not an intrinsic cost of the slice.

Second, the G836 C4 light-cone coordinates give an even more literal physical parameterization.  On one cleaned outer state,

\[
s=\sigma_{p,q}+pq(u-t).
\tag{946.3}
\]

Hence a fixed determinant value `s` is populated only when

\[
s\equiv\sigma_{p,q}\pmod{pq},
\]

and then, with

\[
h=\frac{s-\sigma_{p,q}}{pq},
\]

the entire physical slice is exactly

\[
\boxed{u=t+h.}
\tag{946.4}
\]

There is no ambient restriction, no extra square-root multiplicity, and no duplicated one-count.  The physical `(t,u)` set is partitioned disjointly by the determinant/difference coordinate `h`.

Third, there is an exact **physical-mass restriction inequality** which is normalized only by the actual C4 measure.  Let `P` be any finite physical packet, let `pi:P->H` be its determinant-slice map, and write each literal physical summand as

\[
z_x=\varepsilon_x w_x,
\qquad w_x=|z_x|\ge0,
\qquad |\varepsilon_x|\le1,
\tag{946.5}
\]

with all Mobius/kappa/root-number/orientation/Fourier phases still contained in `epsilon_x` until this step.  For a slice `h`, define

\[
M_h:=\sum_{\pi(x)=h}w_x,
\qquad
C_h:=\sum_{\pi(x)=h}z_x,
\qquad
M:=\sum_h M_h.
\tag{946.6}
\]

Then

\[
\boxed{
\left|\sum_{x\in P}z_x\right|^2
\le
M\,\mathcal Q_{\rm phys},
\qquad
\mathcal Q_{\rm phys}
:=\sum_{h:M_h>0}\frac{|C_h|^2}{M_h}.
}
\tag{946.7}
\]

Moreover the trivial slice Cauchy bound is exactly

\[
\boxed{\mathcal Q_{\rm phys}\le M.}
\tag{946.8}
\]

Crucially, neither (946.7) nor (946.8) contains the ambient coefficient-box cardinality.  Therefore the exact sufficient theorem is now:

> for some fixed `delta>0`, prove directly on the physical C4 packet
> \[
> \boxed{
> \mathcal Q_{\rm phys}
> \ll M(\log N)^{-2\delta}.
> }
> \tag{946.9}
> \]

Then (946.7) immediately gives

\[
\boxed{
\left|\sum_{x\in P}z_x\right|
\ll M(\log N)^{-\delta},
}
\tag{946.10}
\]

with **zero ambient-box Cauchy loss**.

This proves that the normalization problem identified by G884 is repairable in principle: one should never embed the physical slice into an `H^4` coefficient cube and restrict back by Cauchy.  One should disintegrate the actual physical measure by determinant first and take the weighted slice energy (946.7).

But geometry alone does not prove (946.9).  If all physical phases are coherent on every slice, then `C_h=M_h`, so

\[
\mathcal Q_{\rm phys}=\sum_hM_h=M,
\tag{946.11}
\]

and both inequalities are saturated.  The same saturation persists after deleting any fixed-width small-determinant band.  Thus the macroscopic-determinant condition supplies no restriction-energy gap by itself.

For the literal C4 signs, a fixed slice has

\[
C_h=
\sum_t
\mu(A_t)\mu(C_t)
\mu(B_{t+h})\mu(D_{t+h})
\mathcal K^{\rm phys}_h(t),
\tag{946.12}
\]

where all inherited support masks and physical coefficients are retained.  Expanding the square in (946.9) creates, off the diagonal `t=t'`, the eight-sign correlation

\[
\begin{aligned}
&\mu(A_t)\mu(C_t)\mu(B_{t+h})\mu(D_{t+h})\\
&\qquad\times
\mu(A_{t'})\mu(C_{t'})\mu(B_{t'+h})\mu(D_{t'+h})
\end{aligned}
\tag{946.13}
\]

against the exact two-copy physical kernel.  Hence the direct second-moment route removes the geometric normalization loss but does **not** make the arithmetic free: the missing logarithm becomes an averaged fixed-target eight-Mobius determinant-slice covariance theorem, or some lower-complexity centered substitute that controls the same physical energy without expanding all eight signs.

The diagonal of this second moment is not the main obstruction.  In a `J x J` C4 box there are `O(J)` determinant slices and `O(J^2)` physical pairs.  The `t=t'` diagonal contributes only one physical-length unit per populated slice after division by `M_h`, hence is of order `O(J)` in the unit-weight model, far below the unsaved physical mass `O(J^2)`.  The difficulty is the coherent off-diagonal slice covariance.

This is a sharper endpoint than G884:

1. **ambient restriction loss:** removed exactly;
2. **determinant slice:** exact one-dimensional physical fiber;
3. **correct second moment:** the weighted physical energy `Q_phys`;
4. **fixed logarithm:** still open and purely arithmetic/phase-sensitive;
5. **naive second-moment expansion:** raises the surviving four-Mobius slice to an eight-Mobius off-diagonal correlation.

No external theorem is used positively to obtain a G946 saving.  Frozen G647 is used only as inherited evidence that currently audited fixed-target affine-Mobius/Gowers/shift theorems do not literally attach to the growing-coefficient H4 geometry.  Therefore G946 does not promote a literature theorem beyond its printed hypotheses.

\[
\boxed{\textbf{H4 remains OPEN. Binary Goldbach remains OPEN.}}
\]

---

## 1. Frozen inputs and chronology

G946 uses the following frozen/hash-valid project inputs positively:

- G884: determinant-slice ambient-normalization barrier and exact C4 aggregate theorem target;
- G836: exact C4 swapped-target representation and light-cone map;
- G647: fixed-target determinant-affine two-Mobius fiber and inherited literature-interface audit;
- G885: positive pair-lattice geometry can be useful only after sign-preserving centering; geometry alone is not arithmetic cancellation.

The fixed adversarial sufficiently large even Goldbach target is retained throughout.  No target averaging is introduced.

No sign is reused after positivity.  Equations (946.5)--(946.8) deliberately keep every physical phase inside `epsilon_x` until the single restriction/Cauchy step; after `|C_h|^2` is formed, those signs are regarded as spent within that second moment.

No Lean/lake command is used.  No push is performed.  All G946 writes are confined to `outputs/G946`.

---

## 2. Exact integer determinant-fiber theorem

Consider

\[
a_2b_1-a_1b_2=D.
\]

Let

\[
g=(a_1,a_2).
\]

The left side is divisible by `g`, so `g|D` is necessary.

Assume `g|D`.  Choose Bezout coefficients `x,y` such that

\[
a_1x+a_2y=g.
\tag{946.14}
\]

Then

\[
b_1^{(0)}=yD/g,
\qquad
b_2^{(0)}=-xD/g
\tag{946.15}
\]

satisfies

\[
a_2b_1^{(0)}-a_1b_2^{(0)}=D.
\]

If `(b_1,b_2)` is any other solution, subtracting (946.15) gives

\[
a_2(b_1-b_1^{(0)})
=a_1(b_2-b_2^{(0)}).
\tag{946.16}
\]

After dividing by `g`, the integers `a_1/g` and `a_2/g` are coprime.  Hence

\[
a_1/g\mid b_1-b_1^{(0)},
\qquad
a_2/g\mid b_2-b_2^{(0)},
\]

with the same integer parameter `t`, which proves (946.2).

Inside coefficient intervals, the allowed `t` are therefore simply an interval/intersection of intervals.  There is no reason to pay for the unused ambient fourth coordinate.

**Classification:** `proved_lemma / new G946 normalization repair`.

---

## 3. Exact specialization to the physical C4 light cone

Frozen G836 gives, on one legal C4 outer state,

\[
s=\sigma_{p,q}+pq(u-t),
\qquad
z=\zeta_{p,q}+\alpha\beta pq(t+u).
\tag{946.17}
\]

Fix `s`.  Since `p,q` and the outer state are fixed, the first equation is equivalent to (946.4).  Thus for every populated fixed determinant slice there is exactly one difference `h=u-t`.

Conversely every legal pair `(t,u)` belongs to exactly one such slice.  Hence the physical pair set is the disjoint union

\[
\boxed{
P_{p,q}
=\bigsqcup_h
\{(t,t+h): t\text{ and }t+h\text{ legal}\}.
}
\tag{946.18}
\]

For equal length `J` intervals the slice length is exactly

\[
J-|h|
\qquad(|h|<J),
\tag{946.19}
\]

up to the inherited endpoint support masks in the true packet.

This is stronger than saying the determinant slice has codimension one.  It is an explicit one-count-preserving physical coordinate.

**Classification:** `proved_lemma / direct consequence of frozen G836`.

---

## 4. Physical-mass restriction theorem

Let the physical contribution on one packet be

\[
S=\sum_{x\in P}z_x.
\]

Disintegrate by determinant:

\[
S=\sum_h C_h.
\]

For slices with `M_h>0`, write

\[
C_h=\sqrt{M_h}\,\frac{C_h}{\sqrt{M_h}}.
\]

Cauchy--Schwarz gives

\[
|S|^2
\le
\left(\sum_hM_h\right)
\left(\sum_h\frac{|C_h|^2}{M_h}\right),
\]

which is (946.7).

For each slice,

\[
C_h
=\sum_{\pi(x)=h}\sqrt{w_x}\,
\bigl(\varepsilon_x\sqrt{w_x}\bigr),
\]

so another Cauchy inequality yields

\[
|C_h|^2
\le
M_h
\sum_{\pi(x)=h}w_x|\varepsilon_x|^2
\le M_h^2.
\]

Dividing by `M_h` and summing proves (946.8).

This is the correct restriction inequality because its reference measure is exactly the positive mass of the physical packet.  No `|C_ambient|/|P|` ratio appears anywhere.

**Classification:** `proved_lemma / exact physical restriction inequality`.

---

## 5. The logarithmic theorem is exactly a physical energy deficit

Equations (946.7)--(946.8) isolate the requested gain cleanly.

The trivial bound is

\[
\mathcal Q_{\rm phys}\le M.
\]

A fixed logarithmic H4 gain follows if one can improve this by

\[
\mathcal Q_{\rm phys}
\ll M L^{-2\delta},
\qquad L=\log N.
\]

This is a true **restriction/second-moment theorem normalized on the physical determinant measure**.  It is exactly the kind of theorem G884 asked for, with no polynomial codimension penalty.

However G946 cannot prove the improvement.  The statement is not a consequence of determinant sparsity, pair-lattice near-orthogonality, or generic Hilbert-space geometry.  It is an arithmetic cancellation statement about the actual physical phases.

**Classification:** `OPEN / sharp successor theorem`.

---

## 6. Coherent saturation: why geometry alone cannot supply the log

Take any physical positive masses `w_x` and set all phases `epsilon_x=1`.  Then

\[
C_h=M_h
\]

for every slice and

\[
\mathcal Q_{\rm phys}
=\sum_h\frac{M_h^2}{M_h}
=M.
\]

Also

\[
S=M,
\]

so equality holds in (946.7).

The same remains true if one removes all slices in a central band `|h|<H_0`: on the surviving macroscopic determinant family, `Q_phys` still equals the surviving mass exactly.

Therefore the G884/G836 large-determinant cleanup cannot by itself create any negative logarithm.  A theorem must detect the actual Mobius/root-number/Fourier phases, or subtract and separately control a coherent physical main component before positivity.

**Classification:** `proved no-go for geometry-only fixed-log restriction`.

---

## 7. Literal C4 second moment and the eight-sign barrier

On a fixed C4 outer state, define

\[
F(t)=\mu(A_t)\mu(C_t),
\qquad
G(u)=\mu(B_u)\mu(D_u).
\]

After fixing determinant `h`, the slice contribution is (946.12).

Its square is

\[
\begin{aligned}
|C_h|^2
=\sum_{t,t'}
&F(t)G(t+h)F(t')G(t'+h)\\
&\times
\mathcal K_h^{\rm phys}(t)
\overline{\mathcal K_h^{\rm phys}(t')}.
\end{aligned}
\tag{946.20}
\]

Expanding `F,G` gives the eight Mobius signs in (946.13).  Thus a direct proof of (946.9) by expansion is a higher-order fixed-target affine-correlation problem.

There is an important favorable feature: the exact diagonal `t=t'` is thin.  In the unit-weight `J x J` model, after division by the slice mass `J-|h|`, each populated slice contributes only `1` from the diagonal, so the whole second-moment diagonal is `O(J)`, while the physical mass is `J^2`.  Hence the diagonal itself leaves enormous room for a logarithmic saving.

The obstacle is the off-diagonal `t!=t'`, where the eight signs are genuinely coupled by the same fixed target and the same physical outer state.  A positive estimate that erases them cannot later reuse them.

This explains both why the physical second-moment route is structurally promising and why G946 does not close it.

**Classification:** `proved exact expansion and diagonal accounting`; off-diagonal estimate `OPEN`.

---

## 8. Relation to the inherited theorem audits

G946 uses no external theorem positively for a new saving.

Frozen G647 already records the relevant primary-source comparisons:

- quantitative Mobius Gowers uniformity does not literally attach to the H4 growing-coefficient/proportional-linear-part system;
- current two-point natural correlation theorems have coefficient/shift and exceptional-scale restrictions incompatible with the fixed adversarial H4 packet;
- current growing-shift logarithmic Chowla results have the wrong harmonic/shift interface for the physical nonmultiplicative paired sequence.

G946 does not strengthen those literature claims and does not rely on them as a proof of impossibility.  They are inherited evidence only.  The new G946 statements are elementary exact algebra, measure disintegration, and Cauchy identities.

A future theorem could still attack (946.9) by a new source not covered by those audits.

---

## 9. Sharpened successor theorem

The best next target is not an ambient coefficient theorem.  It is the following physical energy statement.

For each cleaned hard `(d,e)` family, let `P_C4(d,e)` be the exact physical C4 packet after the already certified deletions, and let `pi` be the determinant/difference coordinate from G836.  Preserve every physical one-count, Mobius, kappa, root-number, orientation and Fourier/localizer coefficient in `z_x`.

Define `M_h,C_h,M,Q_phys` by (946.5)--(946.7).

A sufficient theorem is:

\[
\boxed{
\mathcal Q_{\rm phys}(d,e)
\ll
M(d,e)(\log N)^{-2\delta}
}
\tag{946.21}
\]

for some fixed `delta>0`, uniformly at the prescribed adversarial target, or an aggregate version summed over the exact hard outer states with the same physical normalization.

A potentially more tractable two-stage version is:

1. identify an explicit coherent slice main component `C_h^{main}` and prove its full physical contribution cancels by still-unspent outer signs or is separately negligible;
2. prove
   \[
   \sum_h
   \frac{|C_h-C_h^{main}|^2}{M_h}
   \ll M L^{-2\delta}.
   \tag{946.22}
   \]

Only after this sign-preserving centering should one use positive pair-lattice/Gram machinery such as the geometry isolated in frozen G885.

This is narrower than pointwise Chowla on every line and avoids the G884 ambient normalization barrier exactly.

**Status:** OPEN.

---

## 10. Diagnostics

`outputs/G946/checker.py` is stdlib-only and verifies:

1. the complete one-dimensional parameterization of bounded integer determinant slices;
2. the exact C4 `u=t+h` decomposition for fixed `s`;
3. the physical-mass restriction inequalities (946.7)--(946.8) on random weighted complex data;
4. exact coherent saturation, including after macroscopic-determinant deletion;
5. the literal eight-sign expansion of the slice second moment.

Final diagnostic output:

```text
PASS determinant-slice one-dimensional fiber parameterization cases=3934
PASS C4 fixed-determinant slices are exact u=t+h fibers pairs=31609
PASS physical-mass restriction inequality; coherent data saturate the trivial bound
PASS macroscopic-determinant deletion alone gives no restriction-energy saving
PASS literal slice second moment expands to the expected eight-sign correlation
ALL_G946_DIAGNOSTIC_CHECKS_PASSED
```

Finite computation is diagnostic only.  Sections 2--7 contain direct proofs.

---

## 11. Claim ledger

| Claim | G946 status |
|---|---|
| G884 ambient codimension Cauchy loss for a naive restriction from a larger coefficient box | frozen input |
| fixed determinant equation is one one-dimensional integer fiber after slopes are fixed | **proved_lemma / new** |
| G836 fixed `s` C4 slice is exactly `u=t+h` | **proved_lemma / exact specialization** |
| physical packet is disjointly partitioned by determinant slices | **proved_lemma** |
| physical-mass restriction inequality (946.7) has no ambient-cardinality factor | **proved_lemma / new** |
| trivial physical energy satisfies `Q_phys<=M` | **proved_lemma** |
| an estimate `Q_phys<<M L^{-2delta}` gives the desired `L^{-delta}` aggregate saving | **proved_lemma / exact implication** |
| determinant geometry alone forces that energy deficit | **NO; coherent saturation** |
| deleting the small-determinant band alone forces an energy deficit | **NO; coherent saturation persists** |
| literal C4 second-moment expansion has eight Mobius signs off the diagonal | **proved exact expansion** |
| second-moment diagonal is the obstruction | **NO; it is thin in the unit-weight model** |
| fixed-log physical energy deficit (946.21) | **OPEN** |
| fixed negative logarithmic H4 saving | **NOT PROVED** |
| binary Goldbach | **OPEN** |

---

## 12. Provenance

Directly read and hash-checked:

```text
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
70b43d56f72639e87bc206a9b294da23acea9ec8a94edc37dddfe69d28f4bc2b  tasks/G946.md
c7357c9ca7913102f26e1dcc4796ed1646c02e45d66518d7cb6dfaa37e789c49  outputs/G884/RESULT.md
584933a5d4bffcf3143151f40d6cc53a30b77f2a960fcdd92b5d9338c6764e61  outputs/G836/RESULT.md
0ebdfd066249c817a8a0d604bc82edad2061eb19c4256133d3fcf8f1aa2a1b7b  outputs/G647/RESULT.md
6dc6e32c27c72abc02fa7e762165662afc12f8b802ef39ddef6a3dfcc161b449  outputs/G885/RESULT.md
```

All four project RESULT inputs were read-only and their stored `RESULT.sha256` files matched at the G946 dependency gate.

No new external theorem is used positively.  No target averaging.  No Lean/lake.  No push.

---

## Parent-facing conclusion

G946 repairs the specific normalization defect exposed by G884.

The determinant slice should not be treated as a sparse subset of a larger four-coefficient box.  It has its own exact physical coordinate.  In general it is a one-dimensional lattice fiber; in the C4 light-cone coordinates it is literally

\[
\boxed{u=t+h.}
\]

Disintegrating the actual physical C4 mass by this determinant coordinate yields the exact restriction inequality

\[
\boxed{
|S|^2\le M
\sum_h\frac{|C_h|^2}{M_h},
}
\]

so the polynomial `H^{1/2}` ambient-Cauchy loss disappears completely.

What remains is now sharply isolated: prove a fixed-log deficit in the **physical normalized slice energy**.  Geometry cannot provide it because coherent phases saturate the bound, even on the macroscopic-determinant survivor.  Expanding the literal Mobius energy creates an eight-sign fixed-target off-diagonal correlation; its diagonal is thin, so the route is not structurally dead, but a new arithmetic covariance theorem or exact centering mechanism is required.

Therefore G946 makes the determinant-slice restriction route mathematically cleaner and removes one artificial obstruction, but it does not prove the requested fixed-log theorem.

\[
\boxed{\textbf{No H4 closure. Goldbach remains OPEN.}}
\]
