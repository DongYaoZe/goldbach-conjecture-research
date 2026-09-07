# G1073 RESULT — quarter-ridge two-spectrum quadratic theorem

Date: 2026-09-02  
Target: one fixed adversarial sufficiently large even integer `N` throughout.  
Goldbach status: **OPEN**.

## Executive verdict

\[
\boxed{\textbf{NO FIXED-POWER RIDGE THEOREM IS PROVED.}}
\]

G1073 does, however, prove a sharper exact obstruction than the `P^3` ridge-cardinality statement of frozen G1011.

Let

\[
C_1,C_2=P^{2+o(1)},\qquad (C_1,C_2)=1,\qquad
H=P^{1+o(1)},\qquad L=C_1C_2=P^{4+o(1)},
\]

and let the one physical dual variable `h` range in an interval `I` of length `H<\min(C_1,C_2)`. Write

\[
f_i(h)=\chi_{C_i}(h^2-D_i),
\]

and for a physical coefficient profile `B_h`,

\[
\Theta(\theta)=\sum_{h\in I}B_h e(-h\theta).
\]

Frozen G1011 gives the exact two-spectrum form

\[
T_{12}
=\frac1L\sum_{m_1\bmod C_1}\sum_{m_2\bmod C_2}
K_1(m_1)K_2(m_2)
\Theta\!\left(\frac{m_1}{C_1}+\frac{m_2}{C_2}\right),
\tag{0.1}
\]

where

\[
K_i(m)=\sum_{x\bmod C_i} f_i(x)e_{C_i}(mx).
\tag{0.2}
\]

G1011 showed that the smooth spectral window in (0.1) is one oblique ridge with about `L/H=P^3` relevant lattice points, not a `P x P` rectangle.

G1073 proves the exact **ridge singular-value decomposition** behind that geometry. Define

\[
u_h^{(i)}(m)=C_i^{-1/2}e(-hm/C_i).
\tag{0.3}
\]

Then the ridge matrix

\[
W_{m_1,m_2}
:=\Theta\!\left(\frac{m_1}{C_1}+\frac{m_2}{C_2}\right)
\tag{0.4}
\]

has the exact decomposition

\[
\boxed{
W=\sqrt L\sum_{h\in I} B_h\,
 u_h^{(1)}\bigl(u_h^{(2)}\bigr)^T.
}
\tag{0.5}
\]

Since `H<min(C_1,C_2)`, the local Fourier columns indexed by distinct physical `h` are orthonormal. Consequently the nonzero singular values of `W` are exactly

\[
\boxed{\sqrt L\,|B_h|\qquad(B_h\ne0).}
\tag{0.6}
\]

In particular

\[
\boxed{
\begin{aligned}
\operatorname{rank}W&=\#\{h:B_h\ne0\}\le H,\\
\|W\|_{op}&=\sqrt L\max_h|B_h|,\\
\|W\|_{HS}^2&=L\sum_h|B_h|^2,\\
\|W\|_{S_1}&=\sqrt L\sum_h|B_h|.
\end{aligned}}
\tag{0.7}
\]

Thus the `P^3` entry ridge is in fact a rank-`P` matrix. But that low rank supplies **no automatic saving**, because the arithmetic quadratic spectra exactly saturate the same singular directions. Finite Fourier inversion gives

\[
\boxed{
\left\langle u_h^{(i)},K_i\right\rangle
=\sqrt{C_i}\,f_i(-h)
=\sqrt{C_i}\,f_i(h),
}
\tag{0.8}
\]

where the final equality uses the evenness of `h^2-D_i`. At every nonroot physical `h`, the magnitude in (0.8) is exactly `sqrt(C_i)`.

Substituting (0.5) and (0.8) into (0.1) does not expose a hidden small singular coefficient: it returns exactly

\[
\boxed{
T_{12}=\sum_{h\in I}B_h f_1(h)f_2(h).
}
\tag{0.9}
\]

This is the key G1073 obstruction:

\[
\boxed{
\textbf{Fourier completion, local Parseval, ridge low-rankness, and generic Schatten-norm control do not by themselves create a fixed power.}
}
\tag{0.10}
\]

The obstruction is methodological, not an impossibility theorem for the arithmetic trace. A new theorem could still prove cancellation among the active `h` directions. What G1073 proves is that the two-spectrum transform has not created independent transverse entropy: its active singular coordinates are exactly the original one-count physical `h` coordinates, and the local quadratic spectra meet them at full Fourier size.

Accordingly the weakest direct successor remains a genuinely arithmetic ridge-preserving estimate

\[
\boxed{
\left|
\sum_{h\in I}B_h
\chi_{C_1}(h^2-D_1)
\chi_{C_2}(h^2-D_2)
\right|
\ll H P^{-\sigma+o(1)}
}
\tag{0.11}
\]

for some fixed `sigma>0`, uniformly on the actual clean coprime I30 top packet and its physical smooth weight class. Equivalently, prove the same fixed power directly in the two-spectrum form (0.1), **before** separating the ridge by positive norms.

No current primary theorem audited in G1073 has this exact one-window ridge input category. The nearby 2026 bilinear Kloosterman theorems have ample fixed-power cancellation in rectangular two-variable models, but a generic rank-one/Schatten transfer from an `H`-direction diagonal ridge can cost `H^{1/2}=P^{1/2}` and, more fundamentally, destroys the exact one-count geometry.

Therefore:

\[
\boxed{\textbf{I30 remains OPEN. Binary Goldbach remains OPEN.}}
\]

---

## 1. Task boundary and corrected provenance

The actual packet is

`tasks/G1073.md`, SHA-256

`b4ac1a3306110c1868632b81576e30c092221a72f269ec89ff55892e7e8a81b3`.

The research protocol is

`00_RESEARCH_PROTOCOL.md`, SHA-256

`67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.

The first pass on the bare label `G1073` was mistakenly aligned to an unrelated restricted-Goldbach promotion task. The actual task file was opened before any G1073 artifact was written or frozen, the error was corrected, and none of that unrelated calculation is a premise of this RESULT. The chronological record is preserved in `TRACE.md`.

The direct load-bearing frozen project input is G1011:

`outputs/G1011/RESULT.md`, SHA-256

`7d7935313b63b4f320203200680f535e29caa48f6f313d6905e05f580657402f`.

Its `RESULT.sha256` sidecar contains the same digest. G1011 is used for the exact physical two-spectrum identity, fixed-target chronology, and top scale. The new SVD and saturation lemmas below are rederived directly from that identity and elementary finite Fourier orthogonality.

Other I30 results were read for status/interface comparison, but no unfinished sibling theorem is needed positively for the new G1073 statements.

No target averaging is introduced.

---

## 2. Frozen G1011 geometry

Fix one clean coprime top pair. Let

\[
C_1,C_2\asymp P^2,
\qquad H\asymp P,
\qquad L=C_1C_2\asymp P^4.
\tag{2.1}
\]

The two quadratic rows are

\[
f_i(h)=\chi_{C_i}(h^2-D_i).
\tag{2.2}
\]

The physical common-`h` trace is

\[
T_{12}=\sum_{h\in I} B_h f_1(h)f_2(h).
\tag{2.3}
\]

There is only one physical `h`. The two local Fourier transforms are (0.2), and exact inversion gives (0.1).

G1011's smooth-window analysis shows that

\[
\Theta\!\left(\frac{m_1}{C_1}+\frac{m_2}{C_2}\right)
\]

is concentrated on

\[
\left\|\frac{m_1}{C_1}+\frac{m_2}{C_2}\right\|
\lesssim H^{-1}P^{o(1)}.
\tag{2.4}
\]

This leaves `L/H=P^{3+o(1)}` spectral lattice points. The task asks whether keeping both spectra can exploit that ridge without collapsing to the globally self-dual product-modulus trace.

---

## 3. G1073-A — exact ridge SVD

Let `I` be any set of consecutive integers of cardinality `H<min(C_1,C_2)`. Define `u_h^(i)` by (0.3).

For `h,k in I`,

\[
\begin{aligned}
\langle u_h^{(i)},u_k^{(i)}\rangle
&=\frac1{C_i}\sum_{m\bmod C_i}e((h-k)m/C_i)\\
&=\mathbf 1_{h=k},
\end{aligned}
\tag{3.1}
\]

because no two distinct elements of `I` are congruent modulo `C_i`.

Expanding the definition of `Theta`,

\[
\begin{aligned}
W_{m_1,m_2}
&=\sum_{h\in I}B_h
 e(-hm_1/C_1)e(-hm_2/C_2)\\
&=\sqrt L\sum_{h\in I}B_h
 u_h^{(1)}(m_1)u_h^{(2)}(m_2),
\end{aligned}
\tag{3.2}
\]

which is (0.5).

Set `v_h=conj(u_h^(2))`. Then the `v_h` are also orthonormal and

\[
W=U_1\,\operatorname{diag}(\sqrt L B_h)\,V^*,
\tag{3.3}
\]

where `U_1,V` have orthonormal columns. Absorbing the phase of `B_h` into one singular vector gives the SVD, proving (0.6)--(0.7).

**Classification:** `NEW EXACT LEMMA`; no external theorem.

### What the rank statement does and does not mean

The rank is only `H=P^{1+o(1)}`, much smaller than the `L/H=P^3` number of pointwise-large ridge entries. This is useful structural compression. It does **not** mean there is a small singular value: for a bounded nonvanishing physical profile the active singular values are all of size `sqrt(L)=P^{2+o(1)}`.

Thus low rank converts the oblique entry geometry back into the one physical `h` basis; it does not manufacture a new `P^{-sigma}`.

---

## 4. G1073-B — exact arithmetic saturation of the ridge directions

Use the finite Fourier convention (0.2). Then

\[
\begin{aligned}
\langle u_h^{(i)},K_i\rangle
&=\frac1{\sqrt{C_i}}
\sum_{m\bmod C_i}K_i(m)e(hm/C_i)\\
&=\frac1{\sqrt{C_i}}
\sum_{x\bmod C_i}f_i(x)
\sum_{m\bmod C_i}e((x+h)m/C_i)\\
&=\sqrt{C_i}\,f_i(-h)\\
&=\sqrt{C_i}\,f_i(h).
\end{aligned}
\tag{4.1}
\]

The last equality is exact because `f_i` depends on `h^2`.

If `h^2-D_i` is a unit modulo the squarefree conductor, `|f_i(h)|=1`; at a root the character value and the projection vanish. The root set is an arithmetic exceptional subset, not a uniform source of a polynomial saving.

Let `P_i` be the orthogonal projection onto the physical Fourier span generated by `{u_h^(i):h in I}`. Equation (4.1) gives

\[
\|P_iK_i\|_2^2
=C_i\sum_{h\in I}|f_i(h)|^2.
\tag{4.2}
\]

Thus the local quadratic spectra carry full Parseval-scale mass on precisely the rank-`H` singular subspaces selected by the ridge.

Finally, combining (3.3) and (4.1) with the normalization `1/L` in (0.1) returns (0.9) exactly. There is no hidden norm gain between the ridge SVD and the physical trace.

**Classification:** `NEW EXACT LEMMA / saturation identity`; no external theorem.

---

## 5. Exact method-class no-go

G1073 does **not** prove that (0.11) is false. It proves a narrower but rigorous statement about where a proof cannot come from automatically.

### 5.1 Fourier unitarity alone

Both local transforms are unitary up to the standard `sqrt(C_i)` normalization. Equations (3.3)--(4.2) show that the active ridge subspaces are exactly the Fourier images of the physical `h` basis. Repeating Fourier inversion or Parseval cannot create a strict norm contraction.

### 5.2 Ridge rank alone

The rank `H` is exact, but all active singular values are `sqrt L |B_h|`. A rank estimate with no arithmetic information on the signs/phases of `f_1(h)f_2(h)` therefore gives no fixed power beyond direct Cauchy on the `H` physical coordinates.

Indeed (0.9) gives

\[
|T_{12}|
\le \|B\|_2
\left(\sum_{h\in I}|f_1(h)f_2(h)|^2\right)^{1/2},
\tag{5.1}
\]

which is `H P^{o(1)}` for the physical bounded smooth profile and gives no fixed negative power.

### 5.3 Generic Schatten transfer

Suppose one ignores the special arithmetic alignment and converts a diagonal/ridge operator with `H` comparable nonzero singular values into rank-one pieces for use in a rectangular bilinear theorem. Then

\[
\frac{\|W\|_{S_1}}{\|W\|_{HS}}
\asymp H^{1/2}=P^{1/2}.
\tag{5.2}
\]

This is a **generic norm-transfer benchmark**, not a claim that every actual physical profile attains equality. It explains quantitatively why an arbitrary rank-one decomposition can destroy the nearby bilinear savings.

For a local modulus `c=P^{2+o(1)}`, a rectangular saving `c^{-gamma}=P^{-2gamma}` must have `gamma>1/4` merely to dominate the possible `P^{1/2}` transfer tax. For the product modulus `L=P^{4+o(1)}`, an `L^{-gamma}` saving must have `gamma>1/8` against the same benchmark.

The principal no-go is Sections 3--5.2; this Schatten calculation is a method-selection diagnostic.

---

## 6. Current primary literature audit

No external theorem is used positively in G1073's exact lemmas. The following current primary records were checked only to determine whether the missing theorem already exists in an attachable form.

### 6.1 Blomer--Pascadi 2026

Valentin Blomer and Alexandru Pascadi, *Bilinear forms with Kloosterman sums via quadratic characters*, arXiv:2607.24311v1, submitted 27 July 2026.

The current abstract states a `c^{-1/32}` saving over the trivial scale in the square-root critical range, valid for all moduli. Its theorem input is a bilinear form with **two independent interval variables and arbitrary coefficient sequences**.

That is not (0.1): G1073 has one physical window imposing one diagonal/ridge constraint. A generic rectangular embedding does not preserve the one-count singular geometry.

Current-status check on 2026-09-02: the arXiv record remains v1; no correction or withdrawal marker affecting this comparison was found.

### 6.2 Pascadi 2026

Alexandru Pascadi, *Non-Abelian Amplification and Bilinear Forms with Kloosterman Sums*, now published open access in *Geometric and Functional Analysis* on 21 August 2026.

The published Theorem 1.1 is again a rectangular Type-II sum in independent `m,n`; the paper's balanced two-prime-modulus examples reach a `c^{-1/12}` scale saving in the square-root range. This is strong nearby technology but not a theorem on the one-window ridge (0.1).

Current-status check on 2026-09-02: the publisher record is live; no correction/withdrawal affecting the cited comparison was found.

### 6.3 Chu 2025

Rena Chu, *Estimates for short character sums evaluated at homogeneous polynomials*, *J. London Math. Soc.* 112 (2025), e70351, first published 20 November 2025.

The published abstract assumes a **prime modulus** and a multidimensional box, and is nontrivial for side lengths as short as

\[
p^{1/4+\kappa}\qquad(\kappa>0).
\]

It does not cover the exact `1/4` endpoint, a one-dimensional slice, or the moving composite product modulus of G1073.

### 6.4 Chang's composite benchmark

Mei-Chu Chang, *Short character sums for composite moduli*, arXiv:1201.0299.

The squarefree Theorem 1' assumes strictly

\[
|I|>q^{1/4+\kappa}
\]

for some `kappa>0`. Its later small-prime-factor regime also requires prime factors much smaller than the hostile balanced factors; for example the main theorem imposes conditions incompatible with local primes of size comparable to the physical length `H`.

Thus standard composite short-character technology does not provide an exact-quarter fixed power here.

### Literature conclusion

Among these targeted primary/current sources, no theorem was found with the exact input category

\[
\boxed{\text{one physical }h\text{ window + two local quadratic spectra + oblique ridge + product conductor }P^4}
\]

and a fixed negative power. This is an interface audit, not a claim that no such theorem could exist elsewhere.

---

## 7. Weakest sufficient successor theorem

The direct pointwise successor is the following.

### Ridge theorem R1073

For the actual clean coprime top I30 rows, with

\[
C_i=P^{2+o(1)},\qquad H=P^{1+o(1)},
\]

locally admissible quadratic discriminants, and the inherited physical smooth coefficient class, prove for some fixed `sigma>0`

\[
\boxed{
|T_{12}|\ll H P^{-\sigma+o(1)}.
}
\tag{7.1}
\]

Equivalently, prove directly

\[
\boxed{
\left|
\frac1L\sum_{m_1,m_2}
K_1(m_1)K_2(m_2)
\Theta\!\left(\frac{m_1}{C_1}+\frac{m_2}{C_2}\right)
\right|
\ll H P^{-\sigma+o(1)}
}
\tag{7.2}
\]

without first placing the two local spectra, product modulus, or ridge singular directions into separate positive norms.

The essential new content must be **arithmetic decorrelation across the active h/singular directions**. Low rank or Fourier orthogonality is already fully accounted for by G1073-A/B.

For the full repaired I30 endpoint, the q/DFI physical-baseline calibration identified by the later Route423 audits is logically separate. A stronger one-shot successor may instead estimate the complete physical q/defect/two-spectrum packet before those resources are positively separated. G1073 does not claim that (7.1) by itself closes I30.

---

## 8. Finite diagnostic

Task-owned `CHECKER.py` uses only the Python standard library. It verifies on finite squarefree coprime examples:

- exact orthogonality of the physical Fourier columns;
- entrywise ridge-SVD reconstruction;
- singular-direction action;
- Hilbert-Schmidt identity;
- local quadratic-spectrum projection (4.1);
- direct/two-spectrum equality;
- the generic Schatten exponent ledger.

Recorded output:

```text
ridge SVD PASS rank=6 entry-reconstruction-error=1.511e-14 singular-action-error=3.107e-14 op=48.447817 nuclear=252.539375
arithmetic singular-direction saturation PASS projection-error=2.123e-13 two-spectrum-error=2.644e-14
Schatten transfer tax PASS local threshold gamma>1/4; 1/32 and 1/12 insufficient product threshold gamma>1/8; 1/32 insufficient
G1073 CHECKER PASS
```

Finite computation is diagnostic only; Sections 3--5 are the proofs.

---

## 9. Claim ledger

| Statement | G1073 status |
|---|---|
| fixed adversarial even `N`; no target averaging | **preserved** |
| G1011 exact two-spectrum one-window ridge identity | **frozen project input** |
| ridge matrix has rank at most `H` | **NEW EXACT LEMMA** |
| exact singular values are `sqrt(L)|B_h|` | **NEW EXACT LEMMA** |
| local quadratic spectra project to `sqrt(C_i) f_i(h)` on active Fourier directions | **NEW EXACT LEMMA** |
| two-spectrum SVD automatically yields a fixed power | **NO** |
| local Parseval/Fourier completion automatically yields a fixed power | **NO** |
| rank alone yields a fixed power | **NO** |
| generic rank-one transfer can incur `H^(1/2)=P^(1/2)` Schatten tax | **EXACT NORM BENCHMARK under comparable singular values** |
| Blomer--Pascadi/Pascadi rectangular bilinear theorem directly attaches to the ridge | **NO CURRENT INTERFACE** |
| Chu prime multidimensional theorem reaches exact composite quarter endpoint | **NO** |
| Chang squarefree theorem reaches exact `q^(1/4)` with fixed power | **NO; strict `+kappa` required** |
| direct ridge fixed-power estimate (7.1)/(7.2) | **OPEN / WEAKEST DIRECT SUCCESSOR** |
| arithmetic cancellation on the actual ridge is impossible | **NOT CLAIMED** |
| I30 | **OPEN** |
| binary Goldbach | **OPEN** |

---

## Bottom line

G1011 showed that the two local spectra are tied by a `P^3` one-window ridge. G1073 identifies the ridge operator exactly:

\[
\boxed{
W=\sqrt L\sum_h B_h u_h^{(1)}(u_h^{(2)})^T.
}
\]

It is only rank `H=P`, but its singular directions are exactly the physical Fourier images of the common `h` coordinate, and the local quadratic spectra meet those directions with the exact coefficients

\[
\sqrt{C_i}\chi_{C_i}(h^2-D_i).
\]

So the apparent spectral compression is not new transverse entropy. Applying the SVD simply reconstructs the original one-dimensional quarter-conductor trace. This is why Fourier completion, Parseval, low-rankness, or a generic Schatten transfer cannot be credited with a fixed power.

The remaining theorem is now maximally explicit: prove genuine arithmetic cancellation **along those active singular directions**, or prove a stronger physical-family relative trace before the ridge/q/defect coordinates are separated by positivity.

\[
\boxed{\textbf{I30 remains OPEN. Binary Goldbach remains OPEN.}}
\]
