# G757 RESULT — hostile audit of G738 determinant-local Ramanujan Gram and tail deletion

Date: 2026-09-01
Durable child: `goldbach-g757-260901`
Logical session: `s_8eb216cec1a43d6838919c23`

## Verdict

**MOST OF G738'S LOCAL/RAMANUJAN ALGEBRA SURVIVES, BUT ITS FINAL THREE-PIECE BOOKKEEPING IS NOT AN EXACT DECOMPOSITION. ONE MATERIAL CORRECTION IS REQUIRED. M1 remains OPEN. Binary Goldbach remains OPEN.**

G757 independently audited the frozen G738 result on the hostile-certified low-excess M1 core.

The audit verdict is:

1. **PASS — determinant-local factors and separated cofactor.** The unit-normalized local factors are correct, and the singular kernel is unchanged when `D` is replaced by the fully separated `D_*` because the removed factor is supported only on slope primes, whose local factor is exactly `1`.
2. **PASS WITH CONDITIONAL LABEL — candidate arithmetic main.** If a future valid two-form prime-product asymptotic has uncentered main `lambda_1 conjugate(lambda_2) S(D;q_1q_2)` and compatible one-point profiles, scalar centering leaves `lambda_1 conjugate(lambda_2)(S-1)`. G738 correctly does not prove that this is the true physical centered covariance asymptotic.
3. **PASS — all-mode Ramanujan Gram/PSD identity.** The formula is exact on the **full unmasked factorized affine row square**. The exterior `mu(q_1)mu(q_2)` pair can indeed be absorbed into an absolute square and therefore cannot be booked again as free cancellation. Pairwise survivor masks do not themselves preserve PSD and must be restored only through their separately certified support bounds.
4. **PASS AS A FORMAL-CANDIDATE-MAIN TAIL BOUND.** For fixed `0<theta<1`, the weighted absolute Ramanujan moment is `N^{o(1)}`, and on compact strict M1 cells `K=N^{kappa+o(1)}` with fixed `kappa>0`, so `r>K^rho` contributes `K^{-rho theta+o(1)}` relative to the trivial row-pair scale.
5. **PASS — pre-determinant Ramanujan factorization.** The identity
   \[
   c_r(q_2b_1-q_1b_2)=\sum_{h\bmod r}^{*}e_r(hq_2b_1)e_r(-hq_1b_2)
   \]
   is exact before either physical delta is collapsed.
6. **FAIL / BOOKKEEPING CORRECTION — G738's advertised three-piece split.** G738 defines the small-mode counterterm `C_L` and then
   \[
   R_L:=\beta_K^\circ(b_1)\overline{\beta_K^\circ(b_2)}-C_L.
   \]
   Therefore the exact identity is simply
   \[
   \boxed{\beta_K^\circ(b_1)\overline{\beta_K^\circ(b_2)}=C_L+R_L.}
   \]
   The large-`r` tail is already absent from `C_L` and is therefore absorbed into `R_L` relative to the full candidate main. Adding a separate tail term to `C_L+R_L` double-counts it. To retain a genuine three-piece architecture one must instead define the remainder against the **full** candidate main.

This bookkeeping defect does **not** invalidate the local-factor lemma, Gram identity, tail estimate, or counterterm identity. It does invalidate the statement that G738's currently defined `small main + R_L + tail` is an exact three-component decomposition of the physical centered covariance.

The clean successor architecture is therefore either:

- **two-piece:** small-mode counterterm `C_L` plus the exact remainder `R_L`; or
- **three-piece:** small modes `C_L`, large candidate tail `T_L`, and a newly defined full-main remainder `R_full := physical-(C_L+T_L)`.

The exact small-mode four-structure theorem target is stated in Section 7 below.

---

## 1. Certified low-excess M1 packet

Use the hostile-certified affine packet

\[
q_j=q_0+a_0j,\qquad B_j=B_0+c_0j,\qquad b_{j,k}=B_j+q_jk,
\]

with

\[
a_0B_0-q_0c_0=N_0.
\]

For two rows `j_1,j_2`, let

\[
\Delta=j_2-j_1,\qquad q_i=q_{j_i},\qquad b_i=b_{j_i,k},
\]

so the exact physical determinant is

\[
\boxed{D=q_2b_1-q_1b_2=N_0\Delta.}\tag{1.1}
\]

The live packet keeps the fixed adversarial even target `N`, both physical Möbius signs, both true centered one-count semiprime coefficients, the exact common-`k`/common-`u` selector, own/cross unit conditions, low common gcd/high lcm, no shared physical semiprime prime, and the previously certified high-excess deletion.

On squarefree Möbius support put

\[
g=(q_1,q_2),
\qquad
h_{q_1}(\Delta)=\prod_{p\mid q_1,\ p\mid\Delta}p^{\max(v_p(\Delta)-1,0)},
\]

and

\[
\boxed{D_*:=\frac{D}{g h_{q_1}(\Delta)}.}\tag{1.2}
\]

The certified conclusion is

\[
\boxed{(D_*,q_1q_2b_1b_2)=1.}\tag{1.3}
\]

No target averaging is used anywhere in this audit.

---

## 2. Local factors and `D_*` — PASS

For each prime `p`, the certified unit-normalized two-form local factor is

\[
\sigma_p(D;q_1,q_2)=
\begin{cases}
1,&p\mid q_1q_2,\\
p/(p-1),&p\nmid q_1q_2,\ p\mid D,\\
1-1/(p-1)^2,&p\nmid q_1q_2D.
\end{cases}
\tag{2.1}
\]

For `p\nmid q_1q_2`, the prime Ramanujan sum gives

\[
\boxed{\sigma_p(D;q_1,q_2)=1+\frac{c_p(D)}{(p-1)^2}.}\tag{2.2}
\]

Hence

\[
\boxed{
\mathfrak S(D;q_1q_2)
=
\sum_{\substack{r\ge1\;\mathrm{squarefree}\\(r,q_1q_2)=1}}
\frac{c_r(D)}{\varphi(r)^2}.
}\tag{2.3}
\]

The series is absolutely convergent for each legal determinant: determinant primes are finite, and all other prime perturbations are `O(p^{-2})`.

Now `D/D_*` is supported only on primes dividing `q_1q_2`. Every admissible Ramanujan modulus in (2.3) is coprime to `q_1q_2`, hence multiplication by `D/D_*` is a unit modulo `r`, so

\[
c_r(D)=c_r(D_*).
\]

Equivalently, every removed prime already has local factor `1`. Therefore

\[
\boxed{\mathfrak S(D;q_1q_2)=\mathfrak S(D_*;q_1q_2).}\tag{2.4}
\]

**Audit status:** `proved_lemma / PASS`.

---

## 3. Candidate centered arithmetic main — PASS only as a conditional local model

Suppose a future source-legal two-form prime-product theorem proves an uncentered main

\[
\lambda_1\overline{\lambda_2}\,\mathfrak S(D;q_1q_2)
\]

with the same one-point profiles used in the scalar centering. Then subtracting the two scalar one-point means removes the independent `r=1` term, leaving

\[
\boxed{
M_{\rm det}
=\lambda_1\overline{\lambda_2}
\bigl(\mathfrak S(D;q_1q_2)-1\bigr).
}\tag{3.1}
\]

This implication is algebraically correct.

But no theorem in G738 proves that the true physical quantity

\[
\beta_K^\circ(b_1)\overline{\beta_K^\circ(b_2)}
\]

has (3.1) as an asymptotic main term. Accordingly, the phrase “candidate/forced within that local model” is admissible; promotion to a proved physical covariance main is not.

**Audit status:** `conditional theorem-design main / PASS WITH LABEL`.

---

## 4. All-mode Ramanujan Gram identity — PASS with an important mask guardrail

Fix a primitive affine row family with

\[
(q_j,N_0)=1
\]

and arbitrary complex amplitudes `A_j`. Define

\[
\mathcal G
=
\sum_{j_1,j_2}A_{j_1}\overline{A_{j_2}}
\bigl(\mathfrak S(N_0(j_2-j_1);q_{j_1}q_{j_2})-1\bigr).
\tag{4.1}
\]

For squarefree `r>1`, write

\[
r_0=(r,N_0),\qquad r_1=r/r_0.
\]

Then `(r_0,r_1)=1`, `(r_0,q_j)=1`,

\[
c_{r_0}(N_0(j_2-j_1))=\varphi(r_0),
\]

and, because `(r_1,N_0)=1`,

\[
c_{r_1}(N_0(j_2-j_1))=c_{r_1}(j_2-j_1).
\]

Also

\[
1_{(r,q_{j_1}q_{j_2})=1}
=1_{(r_1,q_{j_1})=1}1_{(r_1,q_{j_2})=1}.
\]

Opening the Ramanujan sum gives exactly

\[
\boxed{
\mathcal G
=
\sum_{\substack{r>1\;\mathrm{squarefree}}}
\frac{1}{\varphi(r_0)\varphi(r_1)^2}
\sum_{h\bmod r_1}^{*}
\left|
\sum_jA_j1_{(r_1,q_j)=1}e_{r_1}(-hj)
\right|^2
\ge0.
}\tag{4.2}
\]

For `r_1=1`, this contributes the untwisted positive mode

\[
\frac1{\varphi(r_0)}\left|\sum_jA_j\right|^2.
\]

Thus if `A_j` contains the physical factor `mu(q_j)`, the Möbius pair is already inside the absolute square. No second independent Möbius saving may be claimed after this reorganization.

### Guardrail

Equation (4.2) is an identity for the **full factorized row square**. The actual low-excess survivor contains pairwise masks such as large-separation, low-gcd/excess and overlap exclusions. Multiplying a PSD kernel by an arbitrary pair mask need not preserve PSD. Therefore one may use (4.2) only by restoring the full square and subtracting previously certified support-small sectors with their own absolute bounds. G738 states this caveat, and G757 confirms it is essential.

**Audit status:** `proved_lemma / PASS on the full unmasked row square`.

---

## 5. Large Ramanujan tail — analytic estimate PASS, physical-component wording needs repair

Fix `0<theta<1` and define

\[
T_\theta(D;q_1q_2)
=
\sum_{\substack{r\ge1\;\mathrm{squarefree}\\(r,q_1q_2)=1}}
r^\theta\frac{|c_r(D)|}{\varphi(r)^2}.
\]

Multiplicativity gives

\[
T_\theta
\le
\prod_{p\mid D,\ p\nmid q_1q_2}
\left(1+\frac{p^\theta}{p-1}\right)
\prod_{p\nmid Dq_1q_2}
\left(1+\frac{p^\theta}{(p-1)^2}\right).
\tag{5.1}
\]

The generic-prime product converges. With `alpha=1-theta>0`,

\[
\log T_\theta
\ll_\theta 1+\sum_{p\mid D}p^{-\alpha}.
\]

For any `Y>=2`,

\[
\sum_{p\mid D}p^{-\alpha}
\le Y+Y^{-\alpha}\frac{\log(3|D|)}{\log2}.
\]

Taking `Y=(\log(3|D|))^{1/(1+\alpha)}` makes this `o(\log|D|)`. Since legal M1 determinants have polynomial size in `N`,

\[
\boxed{T_\theta(D;q_1q_2)\le N^{o(1)}.}\tag{5.2}
\]

Therefore

\[
\boxed{
\sum_{\substack{r>L\;\mathrm{squarefree}\\(r,q_1q_2)=1}}
\frac{|c_r(D)|}{\varphi(r)^2}
\ll L^{-\theta}N^{o(1)}.
}\tag{5.3}
\]

On compact strict M1 cells, the certified scale relation is

\[
K=N^{\kappa+o(1)},\qquad \kappa>0,
\]

so `N^{o(1)}=K^{o(1)}`. Taking `L=K^rho` gives

\[
K^{-\rho\theta+o(1)}.
\]

After the inherited `N^{o(1)}` pointwise profile bounds and the `ARK^2` row-pair count, the **formal full candidate-main tail** is therefore

\[
\ll ARK^{2-\rho\theta+o(1)}.
\]

That estimate is valid.

### The bookkeeping defect

Let

\[
M_{\rm full}=C_L+T_L
\]

be the full candidate arithmetic main split at `L`, where `C_L` is the small-`r` part and `T_L` the large-`r` part.

G738 defines

\[
\boxed{R_L:=P-C_L,}\tag{5.4}
\]

where

\[
P:=\beta_K^\circ(b_1)\overline{\beta_K^\circ(b_2)}.
\]

Then, by definition,

\[
\boxed{P=C_L+R_L.}\tag{5.5}
\]

If one also writes `P=C_L+T_L+R_L`, the right side equals `P+T_L`, not `P`, unless `T_L=0`.

To obtain a genuine three-piece split, define instead

\[
\boxed{R_{\rm full}:=P-M_{\rm full}=P-C_L-T_L.}\tag{5.6}
\]

Then

\[
\boxed{P=C_L+T_L+R_{\rm full},}\tag{5.7}
\]

and

\[
R_L=R_{\rm full}+T_L.
\tag{5.8}
\]

Thus the tail lemma is correct but is **not an additional physical component under G738's current definition of `R_L`**.

This is the principal hostile correction found by G757.

---

## 6. Pre-determinant counterterm — PASS

For every squarefree `r`, directly from the definition of the Ramanujan sum,

\[
\boxed{
 c_r(q_2b_1-q_1b_2)
 =\sum_{h\bmod r}^{*}
 e_r(hq_2b_1)e_r(-hq_1b_2).
}\tag{6.1}
\]

No determinant equation is required. Therefore the small-mode counterterm can be inserted before collapsing the two physical equations

\[
E_i=a_0b_i-q_ir_0-N_0=0,
\qquad i=1,2.
\tag{6.2}
\]

For `L=K^rho`, define

\[
\boxed{
C_L(q_1,q_2;b_1,b_2)
:=
\lambda_1\overline{\lambda_2}
\sum_{\substack{2\le r\le L\;\mathrm{sf}\\(r,q_1q_2)=1}}
\frac1{\varphi(r)^2}
\sum_{h\bmod r}^{*}
 e_r(hq_2b_1)e_r(-hq_1b_2).
}\tag{6.3}
\]

On physical support this equals the small-`r` determinant candidate main because `q_2b_1-q_1b_2=N_0\Delta`.

The identity preserves the two physical variables on each side of the determinant and therefore avoids the already-certified post-determinant character flatness. It is a theorem-design interface, not an estimate.

**Audit status:** `proved_lemma / PASS`.

---

## 7. Correct exact small-mode four-structure theorem target

Let `X` range over the complete hostile-certified low-excess **pre-determinant** M1 states. The state `X` includes all positive conductor/dyadic/localizer data and the exact common physical quotient/one-count structure. Write

\[
q_i=q_i(X),\quad b_i=b_i(X),\quad
E_i(X)=a_0b_i-q_ir_0-N_0,
\]

and let `W_X` denote the inherited factorized/smooth weight with no physical sign silently removed.

Fix `L=K^rho`. The exact small-mode remainder packet is

\[
\boxed{
\begin{aligned}
\mathfrak F_{\rm rem}^{\le L}
:=\sum_X &\mu(q_1)\mu(q_2)W_X
1_{E_1(X)=0}1_{E_2(X)=0}\\
&\times\Bigg[
\beta_K^\circ(b_1)\overline{\beta_K^\circ(b_2)}
-\lambda_1\overline{\lambda_2}
\sum_{\substack{2\le r\le L\;\mathrm{sf}\\(r,q_1q_2)=1}}
\frac1{\varphi(r)^2}
\sum_{h\bmod r}^{*}
 e_r(hq_2b_1)e_r(-hq_1b_2)
\Bigg].
\end{aligned}
}\tag{7.1}
\]

A sufficient **small-mode four-structure theorem** is: for some fixed `rho,delta_R>0`, uniformly on every compact strict M1 cell and fixed adversarial even `N`,

\[
\boxed{
|\mathfrak F_{\rm rem}^{\le K^\rho}|
\ll ARK^{2-\delta_R}N^{o(1)}.
}\tag{7.2}
\]

This theorem must be proved while both physical constraints remain simultaneously active. It may not:

- average over the target `N`;
- replace either centered semiprime coefficient by a generic positive norm and later reuse its sign;
- collapse one physical equation and then claim its detector supplies new oscillation;
- discard the exact common-`k`/common-`u` one-count selector;
- silently remove the pairwise low-excess/unit/conductor localizers.

The complementary small-mode arithmetic-main theorem is

\[
\boxed{
|\mathfrak F_{\rm main}^{\le K^\rho}|
\ll ARK^{2-\delta_M}N^{o(1)},
}\tag{7.3}
\]

where `F_main` is the same physical state sum with the bracket in (7.1) replaced by the explicit counterterm (6.3).

Then the exact two-piece identity is

\[
\boxed{
\mathfrak F_{\rm physical}
=
\mathfrak F_{\rm main}^{\le L}
+
\mathfrak F_{\rm rem}^{\le L}.
}\tag{7.4}
\]

Thus (7.2) and (7.3), together with the already-certified upstream support deletions, are sufficient for the low-excess core. The separately proved large-`r` candidate tail is useful only if one elects to work with the alternative full-main remainder `R_full` from (5.6).

No theorem proving either (7.2) or (7.3) is established by G738 or G757.

---

## 8. Finite diagnostic

`outputs/G757/checker.py` independently checks:

- prime-local factor/Ramanujan identity;
- 60 randomized truncated all-mode Gram identities including modes sharing factors with `N_0`;
- pre-determinant Ramanujan factorization;
- an exact rational bookkeeping witness showing that `C_L+R_L=P` but `C_L+T_L+R_L=P+T_L` with nonzero `T_L`.

The diagnostic is finite and is not evidence for an infinite asymptotic theorem. The proofs are the algebra in Sections 2, 4, 5 and 6.

---

## 9. Claim classification

| Claim | G757 audit |
|---|---|
| determinant-local factor (2.1) | **PASS / certified + independently checked** |
| `S(D;q_1q_2)=S(D_*;q_1q_2)` | **PASS / proved lemma** |
| centered candidate main `lambda_1 conjugate(lambda_2)(S-1)` | **PASS only conditionally within the stated local asymptotic model** |
| true physical centered covariance has that asymptotic | **NOT PROVED** |
| all-squarefree Gram/PSD identity | **PASS on full unmasked factorized row square** |
| arbitrary pair-masked low-excess survivor remains PSD | **NO / not implied** |
| exterior Möbius pair gives another free saving after Gram | **NO** |
| weighted absolute Ramanujan moment `N^{o(1)}` | **PASS** |
| formal full-candidate `r>K^rho` tail is fixed-power small | **PASS on compact strict M1 cells** |
| G738's `small main + R_L + tail` is an exact physical decomposition | **FAIL / tail double-counted** |
| corrected two-piece identity `physical=C_L+R_L` | **PASS / exact** |
| corrected three-piece identity using `R_full` | **PASS / exact** |
| pre-determinant counterterm factorization | **PASS / exact** |
| small-mode four-structure theorem (7.2) | **OPEN** |
| small-mode arithmetic-main theorem (7.3) | **OPEN** |
| low-excess M1 core | **OPEN** |
| whole M1 | **OPEN** |
| binary Goldbach | **OPEN** |

---

## 10. Provenance and source discipline

Frozen/project evidence directly read and hash-checked includes:

- `00_RESEARCH_PROTOCOL.md` — `67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3`;
- `tasks/G757.md` — `A028D0849793E5ED880DB034B1EA717812FE1A5B3ED3D1B879BB061CFF7C5CCD`;
- `tasks/G738.md` — `7D6CFDBA33AE95A82AA38C01E97DE3770814145180EA796D6B5352426B88891C`;
- frozen `outputs/G738/RESULT.md` — `21D599EC4CFD706E3FC5E9E79F8F9111F3F0A5C0AAF2AD074B4DE365C611B334`;
- `outputs/G662/RESULT.md` — `87C6640101BD66A72F2CF08BEDB1E993A8BA0E3E1B5D351F9C05D6D050DFFFC9`;
- `outputs/G678/RESULT.md` — `54976B7E58C124BAF65DA0C4BB326D084AEBFBEEC4D75A7FB3C2040EA1157022`;
- `outputs/G710/RESULT.md` — `9FDA57DD2033D4921C86D3923E12D2255CE8932A94191EB2B17DE00AAA895A4B`;
- `outputs/G607/RESULT.md` — `7959D9E10489DD6D1FE6CD94D213A2F7EFC81E85467DDB7ECD38FDC24844F612`;
- Route304 — `259AE83E07899314348ECE0758307275C51669242186B0E4C7F0B03A61BF80C8`;
- Route333 — `C76FE27ADD4E03389882CDC0560B883F1BE89883BB17C9A01A0476DAC6A943E7`;
- Route343 — `CA9E5738D378B4A60DCE2B242B983BE0ED6D679CD74BF85A631E722D0381A4A6`.

G757 uses no external theorem positively. The positive conclusions in this audit are elementary algebra/Ramanujan identities or explicitly hash-validated project inputs. Therefore no new external primary-source theorem is promoted here.

No Lean/lake. No push. Only `outputs/G757` was written by this child.

\[
\boxed{\textbf{M1 remains OPEN. Binary Goldbach remains OPEN.}}
\]
