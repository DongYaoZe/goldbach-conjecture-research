# G955 RESULT — independent M1 favorable-coprime high-divisor-shell deletion retry

Date: 2026-09-01
Logical session: `s_ef9ffe551788161977fc6ad0`

## Verdict

\[
\boxed{\textbf{EXACT PRIMITIVE RELATIVE-TRACE TRANSFORM + FIXED-POWER HIGH-DIVISOR-SHELL DELETION}}
\]

but

\[
\boxed{\textbf{STRICT-BLIND PROCEDURAL CERTIFICATION FAILED IN THIS RUN}}
\]

and

\[
\boxed{\textbf{NO COMPLETE }K^{-\delta}\textbf{ GAIN ON THE FULL LOW-EXCESS M1 PACKET.}}
\]

Starting only from the **permitted pre-G842 mathematical packet** recorded in G736/G787, G955 independently reconstructs a nonseparable transform of the favorable-coprime M1 dual resonance and proves a pointwise fixed-power deletion of every large divisor shell.  The proof does not tensorize the two circle factors, does not take a positive norm in either physical Möbius family or either centered-semiprime family before extracting the new gain, and keeps the common physical one-count variable inside the inherited smooth trace weight.

The decisive elementary observation is that on the favorable circle sector

\[
(q_1c_2,c_1)=(q_2c_1,c_2)=1,
\tag{0.1}
\]

G736's dual integer

\[
\nu=h_1q_1c_2-h_2q_2c_1+m c_1c_2
\tag{0.2}
\]

is automatically primitive modulo

\[
C:=c_1c_2.
\]

Indeed, modulo `c_1`,

\[
\nu\equiv h_1q_1c_2\pmod{c_1},
\]

and every factor on the right is a unit; similarly modulo `c_2`.  Condition (0.1) also implies `(c_1,c_2)=1`, hence

\[
\boxed{(\nu,C)=1.}
\tag{0.3}
\]

Consequently the apparent `nu=0` reciprocal-frequency slice is absent whenever `C>1` on this favorable sector.

Moreover `(h_1,h_2,m)` is in exact bijection with integers `nu` satisfying `(nu,C)=1`.  The two reciprocal phases combine by CRT into one additive character.  If

\[
X_i=a_0b_i-N_0
\]

and `rho mod C` is the unique class satisfying

\[
\rho\equiv X_1\overline{q_1}\pmod{c_1},
\qquad
\rho\equiv X_2\overline{q_2}\pmod{c_2},
\tag{0.4}
\]

then G736's exact favorable reciprocal kernel is

\[
 e_{c_1}\!\left(\nu X_1\overline{q_1c_2}\right)
 e_{c_2}\!\left(\nu X_2\overline{q_2c_1}\right)
 =
 \boxed{e_C(\nu\rho)}.
\tag{0.5}
\]

Thus, for every fixed outer physical state, the complete common-quotient Poisson packet is exactly of the form

\[
\boxed{
\mathcal T_C(\rho)
=
R\sum_{(\nu,C)=1}
\widehat W\!\left(\frac{R\nu}{C}\right)e_C(\nu\rho),
}
\tag{0.6}
\]

with the inherited normalized smooth common-one-count weight `W`; harmless fixed logarithmic/derivative losses are absorbed in `N^{o(1)}`.

Möbius inversion of `(nu,C)=1`, followed by ordinary one-dimensional Poisson summation, gives the **exact geometric divisor-shell trace**

\[
\boxed{
\mathcal T_C(\rho)
=
\sum_{d\mid C}\mu(d)\frac{C}{d}
\sum_{\substack{r\in\mathbb Z\\r\equiv\rho\; (\mathrm{mod}\; C/d)}}
W\!\left(\frac rR\right).
}
\tag{0.7}
\]

No automorphic theorem or external large sieve is used here.

For any `D>=1`, the contribution of shells `d>D` obeys, pointwise in the complete outer physical state,

\[
\boxed{
\mathcal T_{>D}(\rho)
\ll
N^{o(1)}\left(\frac{C}{D}+R\right).
}
\tag{0.8}
\]

The proof is immediate from (0.7): on the shell `d`, with `M=C/d`, a compact `R`-scale weight has at most `O(1+R/M)` material points in one residue class, so the absolute shell size is `O(M+R)=O(C/d+R)`; summing over divisors costs only `tau(C)=N^{o(1)}`.

On the strict M1 favorable scales

\[
c_1,c_2\asymp Q=N^{1/2+o(1)},
\qquad C\asymp Q^2,
\qquad R\asymp QK^{-o(1)},
\tag{0.9}
\]

the pre-shell trace has natural absolute scale `C N^{o(1)}`.  Taking

\[
D=K^{\eta}
\]

for any fixed admissible `eta>0` gives

\[
\frac{|\mathcal T_{>K^\eta}(\rho)|}{C}
\ll
K^{-\eta+o(1)}+\frac{R}{C}N^{o(1)}
=
K^{-\eta+o(1)}+Q^{-1}K^{o(1)}.
\tag{0.10}
\]

Hence, after shrinking `eta` inside a compact strict-M1 cell if needed,

\[
\boxed{
\mathcal T_{>K^\eta}(\rho)
\ll
C K^{-\eta+o(1)}.
}
\tag{0.11}
\]

This is a genuine fixed `K`-power **high-divisor-shell deletion**.

Because (0.8) is pointwise in every outer state, the four physical arithmetic structures

\[
\boxed{
\mu(q_1)\mu(q_2)
\beta_K^\circ(b_1)
\overline{\beta_K^\circ(b_2)}
}
\tag{0.12}
\]

remain linear and untouched until after (0.11) is proved.  Any additional inherited sign, root-number/kappa factor, local mask, or one-count normalization belonging to the frozen outer packet is carried verbatim inside its outer coefficient and is **not used for cancellation** in G955.  Only after the trace itself has gained `K^{-eta}` may the outer state be bounded absolutely.  Therefore no Möbius sign, kappa/root-number sign, or centered-semiprime sign is spent and then illicitly reused.

What remains is the low shell

\[
d\le K^\eta.
\]

The `d=1` term alone is

\[
C\sum_{r\equiv\rho\;(\mathrm{mod}\;C)}W(r/R).
\tag{0.13}
\]

Since `R<<C`, this can have the full trace scale `asymp C` for individual physical residue classes `rho`.  Although (0.6) has exact mean zero when averaged uniformly over all `rho mod C`, the actual M1 outer coefficient is a highly nonuniform four-structure affine/semiprime measure.  No permitted pre-G842 hypothesis supplies the discrepancy theorem needed to transfer uniform-`rho` cancellation to that physical measure.

Therefore G955 proves the requested high-shell component theorem but **does not** close M1.  The sharp successor is a signed low-divisor-shell discrepancy/relative-trace theorem for `d<=K^eta` which acts on the actual physical `rho`-measure before any positive norm destroys (0.12).

**Whole M1 remains OPEN.  Binary Goldbach remains OPEN.**

### Strict-blind qualification

The mathematical derivation above uses no forbidden result as an input.  However, before any provisional file was frozen, an overly broad local grep intended to locate the pre-G842 packet accidentally displayed search snippets from paths inside `outputs/G842`, `outputs/G891`, and related forbidden material.  No subsequent `file_read` call opened those files and no statement from those snippets is cited as evidence here, but the model did see them.  Therefore this run **cannot honestly certify the literal STRICT BLIND fence** required by G955.  It is an independent re-derivation from permitted sources after procedural contamination, not a valid strict-blind duplicate.  A fresh isolated worker would be required for literal blind certification.

---

## 1. Permitted starting packet

The proof uses the following frozen/pre-G842 project facts.

### 1.1 G736 favorable dual resonance

On the strict-M1 packet,

\[
Q=N^{1/2},\qquad A=Q/K,
\qquad R=QK^{-o(1)},
\]

and the two physical equations are retained simultaneously before determinant elimination.  Common-quotient Poisson gives the dual integer (0.2), with material range

\[
|\nu|\ll \frac{c_1c_2}{R}(\log N)^B.
\tag{1.1}
\]

On the favorable sector (0.1), G736 proves

\[
h_1\equiv \nu\overline{q_1c_2}\pmod{c_1},
\qquad
h_2\equiv-\nu\overline{q_2c_1}\pmod{c_2},
\tag{1.2}
\]

and the reciprocal kernel

\[
 e_{c_1}\!\left(\nu X_1\overline{q_1c_2}\right)
 e_{c_2}\!\left(\nu X_2\overline{q_2c_1}\right).
\tag{1.3}
\]

All four coefficients (0.12) remain live outside the kernel.

G955 does not re-use G736's later interpretation of special `nu` slices; it re-derives the primitive support directly from (0.1)-(0.2).

### 1.2 G787 only as a guardrail

G787 supplies an exact Kloosterman Fourier lift and proves that ordinary tensor/vector Kloostermanization is norm-preserving at entry.  G955 does **not** need that lift for its positive theorem.  It is used only as a guardrail against claiming a gain from a formal change of basis.

### 1.3 Fixed target and no target averaging

Throughout G955, `N` is one fixed sufficiently large adversarial even target.  No average over `N` is introduced.  Every transform is internal to the circle/common-quotient variables of that same target.

---

## 2. Primitive-frequency lemma

### Lemma 2.1

Assume (0.1), `h_i mod c_i` primitive, and define `nu` by (0.2).  Then

\[
(\nu,C)=1,
\qquad C=c_1c_2.
\]

#### Proof

From `(q_1c_2,c_1)=1`, each of `q_1`, `c_2` is a unit modulo `c_1`; primitive `h_1` is also a unit.  Reducing (0.2) modulo `c_1`,

\[
\nu\equiv h_1q_1c_2\pmod{c_1},
\]

so `(nu,c_1)=1`.  Similarly

\[
\nu\equiv-h_2q_2c_1\pmod{c_2}
\]

and `(nu,c_2)=1`.  Condition (0.1) implies `(c_1,c_2)=1`, hence `(nu,c_1c_2)=1`.

**Classification:** `proved_lemma`.

### Corollary 2.2 — no zero frequency on the material favorable sector

If `C>1`, then `nu=0` is impossible, since `(0,C)=C`.

This is a statement only about the favorable-coprime sector satisfying (0.1); it is not promoted to non-favorable circle cells.

**Classification:** `proved_lemma`.

---

## 3. Exact bijection between primitive dual integers and circle numerators

For fixed `c_i,q_i`, define

\[
\Phi(h_1,h_2,m)
=h_1q_1c_2-h_2q_2c_1+mC.
\tag{3.1}
\]

Lemma 2.1 shows that `Phi` lands in the primitive integers modulo `C`.

Conversely let `(nu,C)=1`.  Define primitive residues

\[
h_1\equiv \nu\overline{q_1c_2}\pmod{c_1},
\qquad
h_2\equiv-\nu\overline{q_2c_1}\pmod{c_2}.
\tag{3.2}
\]

Then

\[
\nu-h_1q_1c_2+h_2q_2c_1
\]

is divisible by both coprime `c_1` and `c_2`, hence by `C`; this defines a unique integer `m`.  Thus

\[
\boxed{
(h_1\bmod c_1)^*,(h_2\bmod c_2)^*,m\in\mathbb Z
\longleftrightarrow
\nu\in\mathbb Z,\ (\nu,C)=1
}
\tag{3.3}
\]

bijectively.

This is stronger than a support upper bound: it allows the complete favorable numerator packet to be rewritten exactly as one primitive integer trace.

**Classification:** `proved_lemma`.

---

## 4. CRT collapse of the two reciprocal phases

Because `(c_1,c_2)=1`, there is a unique `rho mod C` satisfying (0.4).  Standard CRT decomposition of the additive character gives

\[
e_C(z)
=
 e_{c_1}(z\overline{c_2})
 e_{c_2}(z\overline{c_1}).
\tag{4.1}
\]

Taking `z=nu rho` and using (0.4),

\[
\begin{aligned}
 e_C(\nu\rho)
&=
 e_{c_1}\!\left(\nu X_1\overline{q_1}\overline{c_2}\right)
 e_{c_2}\!\left(\nu X_2\overline{q_2}\overline{c_1}\right)\\
&=
 e_{c_1}\!\left(\nu X_1\overline{q_1c_2}\right)
 e_{c_2}\!\left(\nu X_2\overline{q_2c_1}\right).
\end{aligned}
\tag{4.2}
\]

This proves (0.5).

**Classification:** `proved_lemma`.

---

## 5. Exact primitive relative trace

G736's common-quotient Poisson formula, after using the bijection (3.3), becomes (0.6).  The exact normalization follows the convention

\[
\widehat W(y)=\int_{\mathbb R}W(x)e(-xy)\,dx.
\tag{5.1}
\]

The full outer coefficient may be written schematically as

\[
\mathcal A_X
=
\mu(q_1)\mu(q_2)
\beta_K^\circ(b_1)
\overline{\beta_K^\circ(b_2)}
\Xi_X,
\tag{5.2}
\]

where `Xi_X` denotes only inherited smooth localizers, common one-count normalizations, gcd masks, and any inherited kappa/root-number/sign data.  G955 never expands `Xi_X` and never extracts cancellation from it.

At this stage the M1 contribution is a linear outer sum of `A_X T_C(rho_X)`; no positive norm has been taken.

---

## 6. Möbius inversion and one-dimensional Poisson

Use the exact identity

\[
1_{(\nu,C)=1}
=
\sum_{\substack{d\mid C\\d\mid\nu}}\mu(d).
\tag{6.1}
\]

Then

\[
\begin{aligned}
\mathcal T_C(\rho)
&=
R\sum_{d\mid C}\mu(d)
\sum_{\ell\in\mathbb Z}
\widehat W\!\left(\frac{Rd\ell}{C}\right)
 e_{C/d}(\ell\rho).
\end{aligned}
\tag{6.2}
\]

Set

\[
M=C/d.
\]

Ordinary Poisson summation in `ell`, with convention (5.1), gives

\[
R\sum_{\ell\in\mathbb Z}
\widehat W\!\left(\frac{R\ell}{M}\right)e_M(\ell\rho)
=
M\sum_{r\equiv\rho\;(\mathrm{mod}\;M)}W(r/R).
\tag{6.3}
\]

Substitution into (6.2) proves the exact shell formula (0.7).

No external theorem is imported in this step; it is the elementary Poisson identity with the normalization written explicitly.

**Classification:** `proved_lemma / exact transform`.

---

## 7. High-divisor-shell theorem

Let

\[
\mathcal T_{>D}(\rho)
:=
\sum_{\substack{d\mid C\\d>D}}
\mu(d)\frac{C}{d}
\sum_{r\equiv\rho\;(\mathrm{mod}\;C/d)}W(r/R).
\tag{7.1}
\]

The inherited `W` is a uniformly bounded smooth localizer on an `R`-scale interval, up to `N^{o(1)}` derivative/partition losses.  For `M=C/d`, one congruence class contains

\[
O\!\left(1+\frac RM\right)
\]

material integers.  Therefore

\[
\left|
M\sum_{r\equiv\rho\;(\mathrm{mod}\;M)}W(r/R)
\right|
\ll N^{o(1)}(M+R).
\tag{7.2}
\]

Summing over `d|C`, `d>D`,

\[
\begin{aligned}
|\mathcal T_{>D}(\rho)|
&\ll
N^{o(1)}
\sum_{\substack{d\mid C\\d>D}}
\left(\frac Cd+R\right)\\
&\ll
N^{o(1)}\tau(C)
\left(\frac CD+R\right)\\
&\ll
N^{o(1)}\left(\frac CD+R\right).
\end{aligned}
\tag{7.3}
\]

This is (0.8).

### Fixed-power specialization

On (0.9), `C/R\asymp QK^{o(1)}`.  Set `D=K^eta`.  Then

\[
|\mathcal T_{>D}|
\ll
C K^{-\eta+o(1)}+C Q^{-1}K^{o(1)}.
\tag{7.4}
\]

The second term is much smaller than a fixed `K` power on every compact strict-M1 exponent cell.  Thus (0.11) follows.

**Classification:** `proved fixed-power component theorem` on the favorable-coprime relative trace.

---

## 8. Sign and chronology audit

The order of operations is:

1. retain the physical outer coefficient (5.2) linearly;
2. combine only the two circle reciprocal phases by CRT;
3. use the exact primitive-frequency condition generated by the circle numerators;
4. perform Möbius inversion in the **new divisor variable `d|C`**, not in either physical `q_i`;
5. perform one-dimensional Poisson in the dual integer trace;
6. bound only the high `d` shell pointwise;
7. only after step 6 may absolute values be applied to the outer coefficient.

The shell Möbius factor `mu(d)` in (0.7) is created by the exact indicator `(nu,C)=1`.  It is not either physical factor `mu(q_i)` and does not consume their signs.  G955 does not invoke cancellation of `mu(d)` either: (7.3) takes its absolute value.

Accordingly:

- `mu(q_1)` — preserved, unused before the gain;
- `mu(q_2)` — preserved, unused before the gain;
- `beta_K^circ(b_1)` — preserved, not squared/majorized before the gain;
- `conj beta_K^circ(b_2)` — preserved, not squared/majorized before the gain;
- inherited kappa/root-number/sign data — carried linearly in `Xi_X`, not reused;
- common one-count/common-quotient structure — retained in the single weight `W(r/R)` through the trace transform.

This satisfies the requested arithmetic chronology for the mathematical component theorem.

---

## 9. Why this does not close the low shell

The `d=1` contribution is (0.13).  Because `R/C\asymp Q^{-1}`, a single residue class can intersect the `R`-window in at most one material point, but when it does the multiplier is `C`.  Therefore geometry alone permits full trace scale.

On the other hand, from (0.6), for every primitive `nu`,

\[
\sum_{\rho\bmod C}e_C(\nu\rho)=0.
\tag{9.1}
\]

Hence

\[
\sum_{\rho\bmod C}\mathcal T_C(\rho)=0.
\tag{9.2}
\]

The cancellation in (9.2) is an **ambient uniform-rho** identity.  The physical M1 measure is not uniform in `rho`: `rho` is generated from the coupled affine variables `q_i,b_i` and weighted by all four structures (0.12).  Replacing that physical measure by uniform counting, or taking a positive norm before comparing it with uniform counting, would discard precisely the covariance the unresolved theorem must exploit.

So the low-shell problem is not solved by the exact mean-zero identity.

**Classification:** `open`.

---

## 10. Sharp successor theorem

Fix a sufficiently small `eta>0`.  After the high-shell theorem, only

\[
d\mid C,\qquad d\le K^\eta
\tag{10.1}
\]

remains on the favorable-coprime trace.

A sufficient successor is a theorem which, for the actual fixed-target M1 outer states `X`, proves

\[
\sum_X \mathcal A_X
\sum_{\substack{d\mid C_X\\d\le K^\eta}}
\mu(d)\frac{C_X}{d}
\sum_{r\equiv\rho_X\;(\mathrm{mod}\;C_X/d)}W_X(r/R)
\ll
A R K^{2-\delta}N^{o(1)}
\tag{10.2}
\]

for some fixed `delta>0`, before any positive norm separates the two physical Möbius coefficients from the two centered-semiprime coefficients.

The exact target can equivalently be phrased as a low-divisor-shell discrepancy theorem for the physical `rho_X` measure against the uniform trace.  Either formulation must preserve the four arithmetic structures and the one-count chronology.

G955 does not prove (10.2).

---

## 11. Finite diagnostics

`outputs/G955/CHECKER.py` is stdlib-only.  It reports

```text
ALL G955 DIAGNOSTIC CHECKS PASSED
primitive_bijection_checks 10000
crt_phase_checks 10000
gaussian_primitive_poisson_checks 76
max_gaussian_identity_error 2.297e-14
```

The checker tests:

1. `(nu,C)=1` and the inverse congruences (3.2) on 10,000 random favorable states;
2. the CRT phase identity (4.2) on 10,000 random states;
3. the primitive-frequency Poisson/divisor-shell identity (0.7) numerically for Gaussian `W`, whose Fourier transform equals itself under convention (5.1).

These are finite diagnostics only.  The infinite theorem is proved algebraically in Sections 2-7.

---

## 12. Provenance and source status

### Project inputs actually used

- `outputs/G736/RESULT.md`, SHA-256 `c2f245649a32b28e94f8e1ff2ea04996bd4be29c37df6d23548396901512fbd8` — exact favorable dual resonance, congruences, kernel, scale, and four-structure chronology.
- `outputs/G787/RESULT.md`, SHA-256 `96b7be3f8517327346416b2bf64b454f383365e78da99cd7e8782abcee6a932b` — guardrail that a formal tensor Kloosterman change of basis itself creates no gain.
- `outputs/G710/RESULT.md`, SHA-256 `9fda57dd2033d4921c86d3923e12d2255ce8932a94191eb2b17de00aaa895a4b` — pre-determinant physical-equation chronology/context.

G738 and G841 were read as permitted pre-G842 context but are not needed for the proof of Sections 2-7.

### External theorem use

G955 invokes **no new external theorem positively**.  It starts from G736's already-proved project dual packet and then uses only CRT, the elementary Möbius identity for coprimality, divisor counting `tau(C)=N^{o(1)}`, and one-dimensional Poisson summation with the normalization explicitly derived in (6.3).  Accordingly no new primary-source attachment is being claimed.

### Forbidden-material incident

Before the independent derivation was frozen, a local content search intended to locate relevant pre-G842 phrases was run too broadly.  Despite filename exclusions in the command, search output displayed snippets from forbidden output directories including G842/G891.  This is recorded as a procedural blind-fence failure.  No forbidden file was subsequently opened for the proof and no forbidden statement is used as a premise in Sections 1-10.

---

## 13. Final status table

| Item | Status |
|---|---|
| fixed adversarial target `N` | **preserved** |
| favorable-coprime packet (0.1) | **permitted pre-G842 input** |
| `nu` primitive modulo `C` | **proved_lemma** |
| `nu=0` on material favorable sector | **excluded / proved_lemma** |
| primitive `(h_1,h_2,m) <-> nu` bijection | **proved_lemma** |
| two reciprocal phases -> one `e_C(nu rho)` | **proved_lemma** |
| exact divisor-shell relative trace (0.7) | **proved_lemma** |
| high shell `d>K^eta` | **fixed-power deleted** |
| four physical arithmetic structures before gain | **preserved** |
| physical Möbius/kappa/root-number sign reuse | **none** |
| low shell `d<=K^eta` | **OPEN** |
| full favorable-coprime M1 closure | **OPEN** |
| non-favorable circle sectors | **not addressed** |
| literal STRICT BLIND certification | **FAIL — procedural contamination recorded** |
| Goldbach conjecture | **OPEN** |

## Final conclusion

The favorable-coprime G736 dual packet contains more exact arithmetic structure than a generic two-modulus Kloosterman vector suggests.  Primitive circle numerators force the common dual integer to be primitive modulo `C=c_1c_2`; the two reciprocal phases are CRT components of a single additive character.  Coherently retaining that primitive packet and performing coprimality Möbius inversion followed by one Poisson transform yields the exact signed divisor-shell trace (0.7).  Every shell `d>K^eta` is then pointwise smaller than the ambient trace by `K^{-eta+o(1)}`, while both physical Möbius factors and both true centered-semiprime structures remain untouched.

The gain stops at the low divisor shells.  In particular the identity shell can retain full trace scale on individual physical residue classes, and ambient mean-zero in `rho` does not imply cancellation against the actual four-structure affine/semiprime measure.  A new signed low-shell physical-discrepancy theorem is still required.

This mathematical component theorem is independently derivable from permitted pre-G842 inputs, but this particular worker run is **not strict-blind certified** because forbidden search snippets were accidentally displayed before any provisional freeze.  M1 remains open, and Goldbach remains open.
