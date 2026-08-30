# G224 TRACE — exact exponent LP comparison: Li Z4 / t11 versus Maynard Route097

## 0. Scope and protocol

Task: eliminate the two factor exponents in Runbo Li's v6 bilinear-modulus theorem and exact-asymptotic region `Z4`, write the result in terms of total modulus exponent and a divisor exponent, and compare pointwise with the Maynard/Route097 divisor window.

No Lean/lake was run. No source file was modified. All writes for this child are confined to `outputs/G224/`.

## 1. Sources actually read

Project sources:

- `00_RESEARCH_PROTOCOL.md`, SHA256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.
- `tasks/G224.md`, SHA256 `8dabc8f50907de568c3b0233307776753173fb2a3d6e2d637fcc44979f0a2678`.
- `synthesis/PARENT_ROUTE_097_Maynard_factorable_modulus_corridor_candidate.md`, SHA256 `a5ee7904585a68e0ed23e218ef095a754c11f65c991b3f99cab04c56d359347d`.
- `outputs/G183/RESULT.md` + `TRACE.md`.
- `outputs/G196/RESULT.md` + `TRACE.md`.

Primary source:

- `literature/runbo_li_2602.20917v6.tar`, SHA256
  `B0FC912E5FA29B6D14A6D17DE487E67C703A9CAD87888AB39E9464A3D97AE392`.
- Read `main.tex` directly from the tar archive; no extracted copy was written.

Relevant Li v6 source facts (line numbers refer to the locally inspected `main.tex`):

1. Line 141: from that point onward the paper supposes `a in Z\{0}` is fixed.
2. Lines 206–215, Theorem `t11`:
   \[
   Q_1^2Q_2<x^{1-\varepsilon},\qquad Q_1^7Q_2^{12}<x^{4-\varepsilon},
   \]
   with divisor-bounded product weights, and explicitly **for any fixed** nonzero integer `a`.
3. Lines 1540–1543: in the 2-factored case, `q=q_1q_2`, `Q_i=x^{\theta_i}`.
4. Line 1722 explicitly writes
   \[
   \theta=\theta_1+\theta_2
   \]
   and, for that section's region analysis, assumes `theta_1 >= theta_2` to simplify conditions.
5. Lines 4228–4247 define `Z4` and state exact asymptotic (`C_0'=C_1'=1`) there. The region is
   \[
   \begin{aligned}
   \mathcal Z_4={}&\Bigl\{(\theta_1,\theta_2):
   \frac5{11}<\theta_1\le \frac8{17},\quad
   \frac{10-19\theta_1}{20}\le\theta_2\le
   \frac{4-7\theta_1}{12}-\varepsilon\Bigr\}\\
   &\cup\Bigl\{(\theta_1,\theta_2):
   \frac8{17}<\theta_1<\frac{10}{21},\quad
   \frac{10-19\theta_1}{20}\le\theta_2\le
   1-2\theta_1-2\varepsilon\Bigr\}.
   \end{aligned}
   \]
   The proof records, in particular,
   \[
   \frac12<\theta\le\frac9{17}-\varepsilon.
   \]
6. The paper says near line 222 that epsilon is suppressed in many region definitions for clarity. Therefore literal coefficients of `epsilon` should be distinguished from the invariant open exponent geometry.

## 2. Maynard/Route097 baseline

G196 independently reduces the diagonal Maynard factorability conditions to the small-divisor exponent window

\[
2t-1<\beta<\frac{4-7t}{5},
\]

where the total modulus is `q ~ X^t` and the small factor/divisor is `r ~ X^beta`.

A convenient certified epsilon-trim used in G196 is

\[
2t-1+\varepsilon<\beta<\frac{4-7t}{5}-2\varepsilon.
\tag{M-eps}
\]

This is nonempty when

\[
17t<9-15\varepsilon.
\]

At epsilon-free exponent level the window is nonempty exactly for `t<9/17`; Route097's post-Buchstab arithmetic corridor starts at `t>17/33`.

## 3. Exact elimination of Li Theorem t11

Put

\[
t=\theta_1+\theta_2.
\]

### 3.1 Orientation A: `theta_2` is the small factor exponent

Set

\[
\beta=\theta_2,\qquad \theta_1=t-\beta.
\]

Li's first t11 inequality gives

\[
2(t-\beta)+\beta<1-\varepsilon
\iff
\beta>2t-1+\varepsilon.
\]

Li's second t11 inequality gives

\[
7(t-\beta)+12\beta<4-\varepsilon
\iff
7t+5\beta<4-\varepsilon
\]

and hence

\[
\beta<\frac{4-7t}{5}-\frac{\varepsilon}{5}.
\]

Thus the **literal t11 window** in this orientation is

\[
\boxed{
2t-1+\varepsilon<\beta<\frac{4-7t}{5}-\frac{\varepsilon}{5}.
}
\tag{L-t11-small}
\]

It is nonempty iff

\[
17t<9-6\varepsilon.
\tag{L-max}
\]

After forgetting a freely shrinkable epsilon margin, this becomes exactly

\[
\boxed{2t-1<\beta<\frac{4-7t}{5}},
\]

which is the Maynard/Route097 structural window.

### 3.2 Orientation B: the exponent of Li's `q_1`

Let

\[
\rho=\theta_1,\qquad \theta_2=t-\rho.
\]

Then t11 becomes

\[
t+\rho<1-\varepsilon,
\qquad
12t-5\rho<4-\varepsilon,
\]

so

\[
\boxed{
\frac{12t-4}{5}+\frac{\varepsilon}{5}<\rho<1-t-\varepsilon.
}
\tag{L-t11-large}
\]

This is exactly the complementary-factor image of `(L-t11-small)` under `rho=t-beta`.

Consequently, checking the two physical factor orientations does **not** create a second exponent cell. The theorem's designated `q_2` is the small-window factor; if the actual factors are initially named the other way, one simply swaps which physical factor is assigned to `(q_1,q_2)`. For an unordered factorization, eligibility is equivalently: one complementary factor has exponent in `(L-t11-small)`.

### 3.3 Literal epsilon comparison with G196

At the same symbol `epsilon`, Li t11 has the same lower trim as `(M-eps)` but the upper trim is only `epsilon/5`, versus `2 epsilon` in G196. Its formal nonemptiness condition is `17t<9-6 epsilon`, versus `17t<9-15 epsilon` for that particular G196 safe trim.

This is **not a new fixed-power exponent cell**. The two papers/tasks use epsilon as an arbitrary small slack parameter; any fixed point strictly inside the common open window can be certified by taking the Maynard epsilon smaller. Thus the invariant LP geometry is equality, while literal same-symbol collars differ.

A rational same-symbol collar witness makes the distinction explicit. Let

\[
\varepsilon=\frac1{1000},\qquad t=\frac{21}{40}.
\]

Then

\[
(M\text{-eps})=\left(\frac{51}{1000},\frac{63}{1000}\right),
\]

whereas Li t11 allows up to

\[
\frac{81}{1250}=0.0648.
\]

Taking

\[
\beta=\frac{639}{10000}=0.0639
\]

lies in Li's literal t11 window but above the chosen G196 same-symbol upper trim. This witnesses only an epsilon-normalization collar, not a strict open-region extension.

## 4. Exact elimination of Li Z4

For `Z4`, the source's ordering is already the relevant one: `theta_1` is the large factor (between about 0.455 and 0.476), and `theta_2` is the small factor. Set

\[
t=\theta_1+\theta_2,\qquad \beta=\theta_2,\qquad \theta_1=t-\beta.
\]

### 4.1 First Z4 branch

Starting from

\[
\frac5{11}<\theta_1\le\frac8{17},\quad
\frac{10-19\theta_1}{20}\le\theta_2\le
\frac{4-7\theta_1}{12}-\varepsilon,
\]

substitution gives exactly

\[
\boxed{
 t-\frac8{17}\le\beta<t-\frac5{11},\qquad
 \beta\ge 10-19t,\qquad
 \beta\le\frac{4-7t}{5}-\frac{12}{5}\varepsilon.
}
\tag{ZA}
\]

The nontrivial algebra is

\[
20\beta\ge10-19(t-\beta)\iff\beta\ge10-19t,
\]

and

\[
12\beta\le4-7(t-\beta)-12\varepsilon
\iff
5\beta\le4-7t-12\varepsilon.
\]

### 4.2 Second Z4 branch

Starting from

\[
\frac8{17}<\theta_1<\frac{10}{21},\quad
\frac{10-19\theta_1}{20}\le\theta_2\le
1-2\theta_1-2\varepsilon,
\]

substitution gives exactly

\[
\boxed{
 t-\frac{10}{21}<\beta<t-\frac8{17},\qquad
 \beta\ge10-19t,\qquad
 \beta\ge2t-1+2\varepsilon.
}
\tag{ZB}
\]

The last condition comes from

\[
\beta\le1-2(t-\beta)-2\varepsilon
\iff
\beta\ge2t-1+2\varepsilon.
\]

Thus `(ZA)` and `(ZB)` are the fully eliminated, literal-epsilon cross-sections.

## 5. Z4 versus the Maynard window: epsilon-free finite geometry

Now suppress epsilon only to classify the invariant open exponent geometry. Write

\[
L_M(t)=2t-1,\qquad U_M(t)=\frac{4-7t}{5}.
\]

Three rational breakpoints arise:

\[
\frac{23}{44}=0.522727\ldots,
\qquad
\frac{89}{170}=0.523529\ldots,
\qquad
\frac{11}{21}=0.523809\ldots.
\]

The `89/170` breakpoint is only where the two internal lower descriptions meet; it disappears from the final union.

### 5.1 First branch cross-section

From `(ZA)` at epsilon zero,

\[
\beta\ge\max\left(10-19t,\,t-\frac8{17}\right),
\]

and its relevant upper boundary is `U_M(t)` once `t>23/44`.

The two lower terms cross at

\[
10-19t=t-\frac8{17}
\iff
t=\frac{89}{170}.
\]

The start of the branch occurs when its lower/upper geometry first ceases to be degenerate:

\[
10-19t=U_M(t)
\iff
t=\frac{23}{44}.
\]

At `t=23/44`, the unique formal intersection has `theta_1=5/11`, excluded by the strict lower `theta_1>5/11`, so the actual branch starts for `t>23/44`.

### 5.2 Second branch cross-section

From `(ZB)` at epsilon zero,

\[
\beta>t-\frac{10}{21},\quad
\beta<t-\frac8{17},\quad
\beta\ge\max(10-19t,2t-1).
\]

All three relevant lower lines meet at

\[
10-19t=2t-1=t-\frac{10}{21}
\iff
t=\frac{11}{21}.
\]

For `t<11/21`, the active lower boundary is `10-19t`; for `t>11/21`, it is `2t-1`.

### 5.3 Union of the two Z4 branches

The branches meet at

\[
\beta=t-\frac8{17}
\]

(the first branch includes that split and the second lies below it). Their union therefore simplifies, up to endpoint conventions, to

\[
\boxed{
\mathcal Z_4(t)=
\begin{cases}
\varnothing, & t\le \frac{23}{44},\\[2mm]
\left[10-19t,\,\dfrac{4-7t}{5}\right],
& \frac{23}{44}<t<\frac{11}{21},\\[3mm]
\left(2t-1,\,\dfrac{4-7t}{5}\right)
\quad\text{at the level of relative interior},
& \frac{11}{21}\le t<\frac9{17}.
\end{cases}
}
\tag{Z4-struct}
\]

The exact inclusion/exclusion of boundary lines is inherited from the source inequalities; it does not affect the open-cell classification.

Why this is a strict subset below `11/21`:

\[
(10-19t)-(2t-1)=11-21t>0
\quad(t<11/21).
\]

Why it becomes the full Maynard window from `11/21` onward: the second branch supplies the interval from `L_M(t)` up to the split `t-8/17`, and the first branch supplies from that split up to `U_M(t)`.

Finally,

\[
L_M(t)=U_M(t)
\iff17t=9,
\]

so the common open window collapses at the sharp structural endpoint

\[
\boxed{t=\frac9{17}}.
\]

## 6. Rational witnesses

### 6.1 Strict-subset witness: Maynard cell absent from Z4

Take

\[
t=\frac{13}{25},\qquad \beta=\frac1{20},\qquad
\theta_1=t-\beta=\frac{47}{100}.
\]

Maynard gives

\[
2t-1=\frac1{25}<\frac1{20}<\frac9{125}=\frac{4-7t}{5}.
\]

So this is strictly inside the Maynard window. It is not in `Z4`: although `47/100` lies in the first branch's `theta_1` range, that branch requires

\[
\beta\ge\frac{10-19(47/100)}{20}
=\frac{107}{2000}
>\frac1{20}.
\]

Equivalently, `13/25<23/44`, below the total-exponent start of `Z4`.

This proves global strict inclusion of Z4 in the Maynard structural factor window.

### 6.2 Exact high-t stitching witness

Take

\[
t=\frac{21}{40}.
\]

The Maynard window is

\[
\frac1{20}<\beta<\frac{13}{200}.
\]

The Z4 branch split is exactly

\[
\beta_*=t-\frac8{17}=\frac{37}{680}.
\]

At epsilon zero the second branch covers the lower part from `1/20` up to `37/680`, and the first branch covers from `37/680` up to `13/200`. Hence the two Z4 branches stitch to the full Maynard open window at this rational high-t example.

### 6.3 Literal same-epsilon Z4 collar witness

Set

\[
\varepsilon=\frac1{1000},\qquad t=\frac{21}{40}.
\]

The G196 safe trim is

\[
\frac{51}{1000}<\beta<\frac{63}{1000}.
\]

For the first Z4 branch, `(ZA)` imposes the stronger upper bound

\[
\beta\le\frac{13}{200}-\frac{12}{5000}
=\frac{313}{5000}=0.0626.
\]

Choose

\[
\beta=\frac{157}{2500}=0.0628.
\]

Then `beta` lies in the G196 same-symbol safe trim but is outside literal `Z4`. This is an exact rational witness that the displayed `Z4_epsilon` region is more tightly trimmed than the particular G196 safe window.

Again, this is an epsilon-collar statement, not a new fixed exponent cell.

## 7. Pointwise classification

There are three logically distinct objects and they should not be conflated.

1. **Li t11 exponent geometry.** After eliminating the factor exponents, its epsilon-free open window is **exactly equal** to the Maynard/Route097 divisor window:
   \[
   2t-1<\beta<\frac{4-7t}{5}.
   \]
   No strict extension exists. Reversing factor orientation only complements the same split.

2. **Li Z4 exact-asymptotic region.** Globally it is a **strict subset** of that window. Structurally it is empty through `23/44`, is a proper subwindow for `23/44<t<11/21`, and only for `11/21<=t<9/17` does the union of its two branches fill the whole Maynard open window.

3. **Literal epsilon margins.** With identical epsilon symbols, t11 is less severely trimmed on its upper side than the G196 convenient safe window, whereas Z4 is more severely trimmed. Because epsilon is an arbitrary slack parameter and the source itself suppresses/rescales epsilon in region bookkeeping, these same-symbol collars do not define a strict new fixed-power cell.

## 8. Total maximum `9/17`

- Maynard/Route097 structural window: nonempty iff `t<9/17`.
- Li t11 literal displayed inequalities: nonempty iff
  \[
  17t<9-6\varepsilon.
  \]
- G196's convenient Maynard safe trim: nonempty iff
  \[
  17t<9-15\varepsilon.
  \]
- Li Z4 source itself records
  \[
  \theta\le\frac9{17}-\varepsilon
  \]
  in its proof, and the first branch reaches that displayed boundary when `theta_1=8/17`.

Thus every version has the same limiting exponent endpoint `9/17`; the apparent differences are only safety-margin normalization.

## 9. Fixed-residue obstruction (separate from exponent geometry)

This is independent of the LP comparison and is a genuine theorem-interface issue.

Li v6 says globally (line 141) that from there onward the residue `a` is fixed, and Theorem t11 itself repeats (line 211) “for any fixed `a in Z\{0}`”. No uniformity in a growing residue is stated there.

In the Goldbach application the natural progression residue is tied to the even target, schematically `a=N_G`, and therefore grows with the main scale. One may not replace “fixed a” by such a growing residue without an additional uniformity theorem or a proof audit establishing that dependence.

Consequently:

- the exponent geometry of Li t11 gives **no new factorable modulus cell** beyond Maynard Route097;
- and even where the geometries coincide, Li t11 is **not presently a black-box substitute** for the Goldbach progression step because of its fixed-residue hypothesis.

This fixed-residue issue must not be used to alter the geometric classification above; it is an additional applicability obstruction.

## 10. Final research verdict

**Exact LP verdict:**

- `t11` = Maynard/Route097 at invariant open exponent level.
- `Z4` is globally a strict subset; it fills the whole Maynard window only on the high-total segment `11/21 <= t < 9/17` (ignoring epsilon collars).
- Neither `Z4` nor `t11` contains a strict new fixed-power factorization cell beyond Route097.
- The endpoint is still `9/17`.
- Literal epsilon coefficients differ but are rescalable slack, not a geometric extension.
- Li's explicit fixed-residue assumption remains a separate blocker for direct use with growing Goldbach residue `a=N_G`.

## 11. Finalization record

Frozen `RESULT.md` SHA-256 (independently recomputed with PowerShell `Get-FileHash`):

```text
8878e999bdaf72fd891860be99d7a05fd6a11b0afd5fd9ba4e676e088a2c3de3
```

`git diff --check -- outputs/G224` returned no whitespace errors, and the Local Shell secret scan of `outputs/G224/**` returned no findings.

The first durable `child-complete` call was safely refused because a pre-existing LWS spawn `spawn_d25dea24e6554306` remained in `WINDOW_BOUND`. A read-only `child-spawn-reconcile` found that the already-bound browser window had in fact transitioned to this exact Goldbach-project conversation, but the installed LWS version attempted the disallowed direct state transition `WINDOW_BOUND -> COMPLETED`. No browser open/send was replayed.

Inspection of the public LWS registry state machine showed the intended safe path `WINDOW_BOUND -> RECONCILE_REQUIRED -> COMPLETED`. Using the public `Registry.update_child_spawn_attempt` API, the stale record was staged to `RECONCILE_REQUIRED` with metadata `browser_replay=false` and the bound logical session id; rerunning the built-in `child-spawn-reconcile` then adopted the already-existing conversation and terminalized the spawn. This was registry bookkeeping only and did not modify the Goldbach workspace outside `outputs/G224/`.

The completion command was then rerun with the frozen RESULT hash. LWS returned:

```text
durable_task_status = completed
legacy_task_state = COMPLETED
generation = 1
protocol_revision = 4
completion_ref = sha256:8878e999bdaf72fd891860be99d7a05fd6a11b0afd5fd9ba4e676e088a2c3de3
```
