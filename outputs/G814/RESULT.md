# G814 RESULT — adversarial off-shell audit of the G776 shell-replacement lemma

Date: 2026-09-01  
Durable child: `goldbach-g814-260901`  
Logical session: `s_a1b3f911a3c352afd25e519c`

## Executive verdict

\[
\boxed{\textbf{PRECISION REPAIR: arbitrary integer-on-shell extension is NOT theorem-facing legal.}}
\]

The exact shell-replacement identity in G776 is correct:

\[
W=W^\sharp\text{ on }\Delta=0
\quad\Longrightarrow\quad
\sum W1_{\Delta=0}=\sum W^\sharp1_{\Delta=0}.
\]

However, this statement alone does **not** imply that the two weights have the same major-arc contribution, the same minor-arc contribution, the same Fourier norms, or the same singular-integral/main-term functional. Those quantities are off-shell objects.

G814 gives exact finite countermodels in which two weights agree on every exact solution but an arbitrarily large off-shell perturbation:

- leaves the full exact circle integral unchanged;
- changes the major and minor pieces by equal and opposite arbitrarily large amounts;
- changes the Fourier `L^2` norm by an arbitrarily large factor;
- and, in a continuous-shell model, changes the singular-integral main while leaving all sampled integer-shell values unchanged.

Thus the sentence in G776 Lemma A that an arbitrary on-shell-equal `W^sharp` is “therefore a legal theorem-facing extension” is too strong.

The correct G724 legality criterion is:

\[
\boxed{
\begin{array}{l}
\text{(i) exact lattice-shell agreement;}\\
\text{(ii) G724 coefficient/norm admissibility;}\\
\text{(iii) equality, up to the allowed error, of the G724 main functional}\\
\qquad\text{with the pre-existing Route342/G671 physical main;}\\
\text{(iv) all major/minor analysis is performed on the same chosen extension.}
\end{array}}
\tag{0.1}
\]

Equivalently, if `R_Z` denotes restriction to the integer solution shell and `J` denotes the theorem's main functional, **every** on-shell extension would be legal only if

\[
\boxed{\ker R_Z\subseteq\ker J,}
\tag{0.2}
\]

up to the target error. This fails in general. Standard singular-integral mains are naturally functions of the **continuous real characteristic shell**, not merely of the finitely sampled integer shell.

For the **specific reciprocal-phase replacement inside G776**, the off-shell attack does not produce a counterexample. Frozen G671 defines the physical affine volume using the reciprocity factor in its legally reassembled on-shell form, and frozen G706/G776 identify that factor as

\[
\Phi_{N,k}(q_1,q_2)=e\!\left(-\frac{Nk}{q_1q_2}\right).
\]

If all remaining physical factors are retained exactly, replacing only the reciprocal pair by this collapsed factor is compatible with the real affine shell used by the Route342/G671 main. Thus **this phase replacement itself** can be made theorem-facing legal under the strengthened criterion, provided all major/minor analysis is then performed on the same replacement.

However, frozen/hash-valid sibling G813, completed during this audit, independently proves that G776 has a separate earlier blocking gap: the complete moving hard-`n` one-count/support/target-conditioned family `w_n` has not been shown to admit the claimed source-legal polylogarithmic projective decomposition. Therefore G814 does **not** restore G776's final Stage-B closure. Its narrower verdict is:

\[
\boxed{\textbf{the off-shell lemma needs repair; the reciprocal-phase replacement is repairable, but G776 Stage B remains OPEN for the independent G813 obstruction.}}
\]

No new exact solutions are introduced by an exact circle/delta detector. Truncated or partitioned circle/delta pieces can nevertheless see off-shell data and generate spurious intermediate major terms that are canceled only by complementary pieces. **Goldbach remains OPEN.**

---

## 1. Frozen inputs and evidence status

G814 used only hash-valid frozen project inputs:

- G724 RESULT: `60a4365c6053b3e00e0acfcfecb803a2e1da6f929a7214a7024fc228c189e728`;
- G776 RESULT: `13124926d45d12829deaa27641eb6cccc7d74237bf2d97366ff72d5576d827d9`;
- G671 RESULT: `d5b99e33021fb619e1bd0d9c734793fbccf8ee471cc3afb2e74d548ed3600aaa`;
- G706 RESULT: `b0bfa0d3d3acd0f5d95f2db67884e7fffc25268bccfc69c1589a6d49af879611`;
- G813 RESULT: `d2672bddf56e7ceb2eb3830899939c18080182d1fc3a1bf1f917c044d73d77d8`.

The first four hashes were independently recomputed before G813 finished. After G813 froze, its hash and Windows read-only attribute were also independently checked and passed.

No unfinished sibling output is used positively. No external analytic theorem is newly imported by G814; the new claims are elementary Fourier/operator identities and exact finite models. G724's analytic theorem is treated only as a frozen internal theorem interface.

---

## 2. Exact shell invariance versus split non-invariance

Write the G724 incidence abstractly as

\[
\Delta(x)=Ap_1-Bp_2-cn,
\]

where `x` denotes all theorem-facing variables and local cell labels. For a finite physical lattice `X_N`, define

\[
R_ZW:=W|_{\{x\in X_N:\Delta(x)=0\}}
\]

and the exact count functional

\[
C(W):=\sum_{x\in X_N}W(x)1_{\Delta(x)=0}.
\]

Fourier orthogonality gives

\[
C(W)=\int_0^1F_W(\alpha)\,d\alpha,
\qquad
F_W(\alpha)=\sum_{x\in X_N}W(x)e(\alpha\Delta(x)).
\tag{2.1}
\]

If `V=W^sharp-W` belongs to `ker R_Z`, then

\[
C(V)=0.
\tag{2.2}
\]

This is exactly the valid content of G776 Lemma A.

Now split the circle into a major set `M` and its complement `m`:

\[
C_M(V)=\int_MF_V(\alpha)d\alpha,
\qquad
C_m(V)=\int_mF_V(\alpha)d\alpha.
\]

Equation (2.2) implies only

\[
\boxed{C_M(V)+C_m(V)=0.}
\tag{2.3}
\]

There is no reason for either summand to vanish separately. In fact they can be arbitrarily large.

Therefore an exact shell replacement does **not** license any of the following statements:

\[
C_M(W)=C_M(W^sharp),
\quad
C_m(W)=C_m(W^sharp),
\quad
\|F_W\|=\|F_{W^sharp}\|,
\]

unless additional hypotheses are proved.

**Classification:** exact/proved operator identity.

---

## 3. Exact finite circle model: same solutions, arbitrarily different major/minor pieces

Take the exact finite Fourier model modulo a prime `m=101`. Choose two G724-shaped states:

\[
x_0:(A,p_1,B,p_2,c,n)=(1,5,1,3,1,2),
\]

so

\[
\Delta(x_0)=5-3-2=0,
\]

and

\[
x_1:(1,5,1,3,1,1),
\]

so

\[
\Delta(x_1)=5-3-1=1.
\]

Define

\[
W_0(x_0)=1,\quad W_0(x_1)=0,
\]

and for arbitrary `C`,

\[
W_C(x_0)=1,\quad W_C(x_1)=C.
\]

The two weights agree on the entire exact solution shell. Their exact finite-circle representations are

\[
C(W)=\frac1m\sum_{j=0}^{m-1}
\sum_xW(x)e(j\Delta(x)/m).
\tag{3.1}
\]

Since

\[
\frac1m\sum_{j=0}^{m-1}e(j/m)=0,
\]

both exact counts are exactly `1`.

Now call only `j=0` the finite-model major arc. Then the off-shell perturbation changes the major contribution by

\[
\boxed{\Delta C_M=C/m,}
\tag{3.2}
\]

while the complementary minor contribution changes by

\[
\boxed{\Delta C_m=-C/m.}
\tag{3.3}
\]

Thus the separate pieces can be made arbitrarily large while the exact count stays fixed.

Parseval gives an equally sharp norm obstruction. The Fourier vector is

\[
F_C(j)=1+Ce(j/m),
\]

so

\[
\frac1m\sum_j|F_C(j)|^2=1+|C|^2.
\tag{3.4}
\]

The Fourier `L^2` norm therefore changes from `1` to `\sqrt{1+C^2}`.

The perturbation at `x_1` is itself a single delta tensor in the theorem variables, hence rank one. This shows that even very low projective rank does not make a shell-null perturbation invisible to Fourier norms or to an individual major/minor piece.

The diagnostic `checker.py` uses `C=10000` and returns

```text
major_shift=99.00990099009901
minor_shift=-99.0099009900987
fourier_l2_before=1.0
fourier_l2_after=10000.000049999984
checks=PASS
```

The tiny deviation of the printed full count from exactly `1` is ordinary floating-point root-of-unity roundoff; the exact identity is (3.1).

**Classification:** exact finite Fourier countermodel; computation diagnostic only.

---

## 4. Integer-shell equality does not determine the singular integral

The major theorem does not merely output a full exact count. It identifies a main functional, which in a circle-method theorem contains a continuous singular integral / archimedean volume.

A minimal exact model shows why integer-shell data alone cannot determine that main.

Let the sampled integer shell consist of the two points `t=0,1`. Start from zero weight and add

\[
E_C(t)=Ct(1-t).
\]

Then

\[
E_C(0)=E_C(1)=0,
\]

so the integer-shell samples are unchanged. But the continuous shell integral changes by

\[
\boxed{
\int_0^1E_C(t)dt=\frac C6.
}
\tag{4.1}
\]

For `C=60`, the exact shift is `10`.

Therefore a theorem whose main contains a continuous-shell integral cannot have its main determined by `R_ZW` alone. An arbitrary interpolation between exact lattice solutions can change the main.

By contrast, if an extension difference has the algebraic form

\[
V=\Delta\,U
\tag{4.2}
\]

for a regular theorem-facing `U`, then `V` vanishes on the **entire real characteristic shell** `\Delta=0`, not merely on lattice solutions. Any singular-integral functional obtained by restricting the amplitude to that real shell annihilates `V`.

Equation (4.2) is only a convenient sufficient form; literal divisibility by `\Delta` is not necessary. What matters is continuous-shell/main-functional compatibility.

**Classification:** exact calculus/operator countermodel.

---

## 5. Proof-level legality criterion for G724

Let `A_N` denote the coefficient class to which the G724 theorem applies, including its projective tensor norm and source-legal long-prime conditions. Let

\[
J_N(E)
\]

denote the complete G724 theorem main for an admissible extension `E`, including the conditioned singular series and the matching archimedean factor. Let

\[
M_{\rm phys}
\]
be the already-defined Route342/G671 physical Stage-B main.

### Theorem G814.A — extension legality criterion

A theorem-facing extension `E` of the physical shell weight is legal for proving the desired G724 Stage-B asymptotic if the following hold:

1. **Discrete-shell equality**
   \[
   R_ZE=R_ZW_{\rm phys}.
   \tag{5.1}
   \]

2. **Theorem admissibility**
   \[
   E\in A_N
   \tag{5.2}
   \]
   with the required fixed-polylog projective norm and uniform coefficient/seminorm bounds.

3. **Main compatibility**
   \[
   \boxed{|J_N(E)-M_{\rm phys}|\le \text{allowed error}.}
   \tag{5.3}
   \]

4. **Approximation control.** If `E` itself is replaced by a finite tensor approximation, both the exact shell count error and the main-functional error of the truncation are below the same restoration budget.

Then the exact physical count equals the exact count of `E` by (5.1), G724 applies to `E` by (5.2), and its main is the desired physical main by (5.3). This proves the target estimate without ever comparing the physical off-shell major/minor pieces to those of `E`.

Conversely, if (5.3) fails by more than the target error, applying G724 to `E` proves an asymptotic to the wrong main and does not establish the desired physical Stage-B statement.

**Classification:** proved abstract criterion.

### Corollary G814.B — criterion for *arbitrary* on-shell extensions

Suppose one wants **every** admissible `E` satisfying (5.1) to have the same theorem main. Since `J_N` is linear on each fixed cell/tensor class, this is equivalent to

\[
\boxed{
\ker R_Z\cap A_N\subseteq\ker J_N
}
\tag{5.4}
\]

(up to the desired error tolerance).

The finite model in §4 proves that this inclusion fails for a generic continuous singular-integral main. Thus arbitrary integer-on-shell extension is not legal.

A natural stronger sufficient condition is available when the main factors through restriction `R_R` to the real characteristic shell:

\[
J_N=\widetilde J_N\circ R_R.
\]

Then it is enough that

\[
\boxed{R_RE=\Psi_{\rm phys}}
\tag{5.5}
\]

with the same local arithmetic normalization. This is the criterion relevant to the specific G776 replacement.

---

## 6. Exact circle versus delta-method variants

The distinction persists for delta-symbol proofs.

If a delta identity is exact,

\[
\delta(\Delta)=1_{\Delta=0},
\]

then a shell-null perturbation cannot create any new **exact** solution. The full delta expansion, summed over all of its pieces, annihilates it.

But a practical proof splits or truncates the detector:

\[
\delta(\Delta)=K_{\rm main}(\Delta)+K_{\rm rem}(\Delta)
\]

or uses a truncated approximation `K_Q(\Delta)`. For `\Delta\ne0`, neither individual piece need vanish. Hence an off-shell perturbation contributes

\[
\sum_xV(x)K_{\rm main}(\Delta(x))
\]

to an intermediate “major” expression and an opposite/complementary contribution elsewhere. If the proof discards or bounds the complementary piece using a norm that depends on the chosen extension, arbitrary shell replacement is again illegal.

Therefore the safe rule is the same for circle and delta methods:

\[
\boxed{
\text{exact solution invariance is global; theorem-piece invariance requires a separate operator/main check.}
}
\tag{6.1}
\]

No extra exact integer solutions arise from G776's replacement. What can arise are extra off-shell Fourier/delta contributions or apparent major terms in intermediate decompositions.

---

## 7. Audit of G776 line by line at the vulnerable interface

### 7.1 What survives unchanged

The following parts of G776 are not affected by this audit:

- exact modular reciprocal cancellation on the live incidence;
- exact Archimedean collapse to `e(-Nk/(q_1q_2))`;
- bounded-`k` low-rank Taylor separation of that surviving phase;
- residual-prime slope rigidity and one-count grouping;
- the projective norm calculation for the constructed theorem-facing coefficient;
- the chronology of Möbius/root-number signs.

G814 found no error in these algebraic steps.

### 7.2 What must be narrowed

G776 Lemma A proves only the full-count identity. The sentence

> `W^sharp` is therefore a legal theorem-facing extension

is not valid for an arbitrary `W^sharp` from (3.1) alone.

The valid replacement is:

> `W^sharp` is a legal theorem-facing extension if it agrees with the physical coefficient on the exact lattice shell, belongs to G724's coefficient class with the required norm, and its G724 major/main functional agrees with the already-fixed Route342/G671 physical main to the target error.

Likewise “use the replacement before the major/minor split” must mean:

\[
\boxed{\text{choose }W^sharp\text{ first and perform BOTH major and minor analysis on }W^sharp.}
\tag{7.1}
\]

It must not mean that the original and replacement weights have the same separate major/minor pieces.

---

## 8. Does the specific G776 replacement satisfy the repaired criterion?

### 8.1 Reciprocal-phase replacement: PASS at the off-shell interface

Frozen G671 defines the physical affine archimedean volume by parameterizing the exact affine solution line

\[
L_1(t)=u+Bt,\qquad L_2(t)=v+At
\]

and integrating the **actual joint physical weight**, with reciprocity factors retained “in their legally reassembled form,” along that line.

Frozen G706 and G776 prove that the legally reassembled reciprocal pair factor on the live affine relation is exactly

\[
\boxed{
\Phi_{N,k}(q_1,q_2)=e\!\left(-\frac{Nk}{q_1q_2}\right).
}
\tag{8.1}
\]

Therefore an extension which changes only the original off-shell reciprocal representation to (8.1), while retaining every other physical factor exactly, has the correct real-shell reciprocal amplitude and the same local affine/singular-series data. This **phase-only replacement** satisfies the main-compatibility requirement of §5.

The bounded-`k` Taylor approximation to (8.1) is uniform on the whole normalized box, hence also on the real shell, so its truncation can preserve both count and main to an arbitrarily small restoration error.

### 8.2 Complete G776 `W^sharp`: NOT CERTIFIED because of independent G813 gap

G813, now frozen/hash-valid, shows that G776 does not actually establish that every remaining physical factor can be kept exactly while simultaneously obtaining the claimed G724-admissible projective decomposition. The unresolved moving hard-`n` one-count/support/target-conditioned family `w_n` is precisely the missing equality-specific step.

Accordingly G814 must not infer

\[
\text{phase replacement PASS}\quad\Longrightarrow\quad\text{complete physical }W^sharp\text{ exists with G724 hypotheses}.
\]

The off-shell audit supplies a **necessary additional guardrail** for any future successful decomposition: once such a complete theorem-facing extension is constructed, it must also satisfy the physical-main compatibility condition (5.3), not merely the integer-shell identity (5.1).

**Important precision:** G814 does not claim that the original one-copy modular-phase extension and the collapsed extension have the same Fourier norms or the same major/minor integrals. They need not. A future proof must choose one complete main-compatible extension first and apply both the major and minor analysis to that same extension.

**Classification:** phase-only off-shell repair PASS; complete G776 Stage-B attachment remains OPEN by frozen G813.

---

## 9. Parent-facing theorem

### Theorem G814 — no arbitrary off-shell invariance; main-compatible extension principle

For the G724 incidence `Ap_1-Bp_2=cn`, equality of two theorem-facing weights on exact integer solutions guarantees equality only of the **full exact incidence count**. It does not guarantee equality of major/minor pieces, Fourier norms, delta-symbol pieces, or a continuous singular-integral main. Exact finite Fourier models show those quantities can change by an arbitrarily large amount under a shell-null perturbation.

A replacement is legal for G724 precisely when it is:

1. exact on the integer shell;
2. admissible with the required projective norm;
3. compatible with the pre-existing physical main functional;
4. used consistently for the entire major/minor proof.

For arbitrary extensions, main compatibility would require the G724 main to annihilate the kernel of integer-shell restriction, which is false in general. A sufficient practical substitute is equality on the entire real characteristic shell entering the singular integral.

The particular **reciprocal-phase replacement** used by G776 satisfies this stronger off-shell criterion because its real-shell reciprocal factor is exactly the already-certified physical reassembled factor `e(-Nk/(q_1q_2))`, and the Taylor truncation of that factor is uniform. This removes the off-shell objection to the phase collapse itself.

It does **not** certify G776's complete Stage-B attachment: frozen G813 separately shows that the remaining exact moving `w_n` family has not yet been placed in G724's projective/source class. Thus physical prime-residual Stage B remains OPEN.

**Goldbach remains OPEN.**

---

## 10. Status table

| item | G814 verdict |
|---|---|
| G776 full exact shell-count identity | **PROVED / CORRECT** |
| arbitrary integer-on-shell extension preserves major piece | **REFUTED** |
| arbitrary integer-on-shell extension preserves minor piece | **REFUTED** |
| arbitrary integer-on-shell extension preserves Fourier norms | **REFUTED** |
| exact replacement introduces new exact solutions | **NO** |
| partitioned/truncated circle/delta pieces can see off-shell data | **YES** |
| integer-shell equality alone fixes singular-integral main | **REFUTED** |
| legality criterion `shell + admissibility + main compatibility` | **PROVED** |
| arbitrary-extension criterion `ker R_Z subset ker J` | **PROVED** |
| real-shell equality is sufficient when main factors through real shell | **PROVED** |
| specific G776 collapsed phase matches G671 physical real-shell factor | **PASS from frozen G671/G706 definitions** |
| phase-only theorem-facing replacement | **PASS AFTER PRECISION REPAIR** |
| complete physical G776 `W^sharp` satisfies G724 hypotheses | **OPEN / independently blocked by frozen G813** |
| claim that original and replacement major/minor pieces coincide | **MUST NOT BE MADE** |
| G776 Stage-B closure | **NOT RESTORED; OPEN by G813** |
| Stage A | **OPEN / separate** |
| binary Goldbach | **OPEN** |
