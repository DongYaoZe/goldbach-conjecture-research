# G414 RESULT — global Route102/106 boundary obstruction map after importing I29/I30

Date: 2026-08-30  
Durable child: `goldbach-g414-260830`

## Verdict

**GLOBAL MAP REBUILT / NO GLOBAL ROUTE106 OR ROUTE119 CLOSURE. Goldbach remains OPEN.**

The cross-line import changes the current Route106 map substantially, but only locally. Route166 hostile-certifies the full-`Q_R` reflected-prime component on compact post-root cells

\[
\frac12<\alpha<\frac{17}{33}
\]

for every subpower first-high reflected prime block supported pointwise on `s>R`, including the literal block `R<s<=2R`. For fixed positive-power `s=N^\nu`, it certifies only

\[
\boxed{33\alpha+36\nu<17,}
\qquad
\boxed{\alpha+\nu<8/15.}
\tag{G414.1}
\]

The remaining `s<=R` branch has an exact finite-depth recursion, but as of the G414 freeze no G410–G413 RESULT existed. Hence the all-low lemma remains parent-proved/hostile-pending and the high-exit off-zero prefix-stability CRT/ABL/Bettin–Chandee step remains **conditional**. Even if that step passes, it only removes the low-prime core **inside the inherited Route166 region**; it does not enlarge (G414.1).

The ordinary central two-giant Route115/119 branch is disjoint bookkeeping. Route115 deletes

\[
\boxed{
17/33<S\le T<9/17,
\qquad T+\frac{11}{12}S<1,
}
\tag{G414.2}
\]

whereas the exact Route119 theorem gap is

\[
\boxed{
17/33<S\le T<9/17,
\qquad T+\frac{11}{12}S\ge1.
}
\tag{G414.3}
\]

I29/I30 does not touch (G414.3).

Finally, Route107 remains decisive: if the short-divisor boundary is fully completed before the new estimate, the ordinary boundary reconstructs `r_Lambda-S(N)N` and the centered boundary reconstructs `C_mu`. Thus local post-root deletion cannot be promoted by completion to a whole Route106 theorem.

---

## 1. Exact global partition

Let

\[
R=\exp((\log\log(3N))^3).
\]

Route106 represents every strict-high coefficient by cutoff crossings `c=rm`, `m<=R<rm`, and proves

\[
\kappa_R(c)\ge2\Longrightarrow c\le R^2.
\tag{G414.4}
\]

Hence the boundary splits exactly into:

1. **subpower multiple-crossing collar:** `c<=R^2`;
2. **macroscopic unique-crossing boundary:**
   \[
   c=P^+(c)m,\qquad m\le R;
   \tag{G414.5}
   \]
3. **centered residual classes**, which retain an extra Möbius sign and cannot be identified with the ordinary boundary termwise.

Equation (G414.5) is anatomy only. It is not a theorem saying every giant-prime boundary block is small.

---

## 2. Central ordinary two-giant cells: Route115 versus Route119

For the central smooth ordinary boundary take

\[
17/33<t_i<9/17,
\qquad T=\max(t_1,t_2),\quad S=\min(t_1,t_2).
\]

Route115 is hostile-certified on the strict Baker polygon (G414.2). Its zero mode has a genuine `N/L^2`-scale residue, but still satisfies `o(N/L)`, so whole smooth blocks there are deleted.

The surviving ordinary central corner is exactly (G414.3). On the diagonal it begins at

\[
T=S=12/23.
\]

At `S=17/33`, the Baker boundary is

\[
T=209/396,
\]

only `1/612` below the top `9/17`.

### Weakest clean Route119 theorem target

With `Q=N^T`, `X=N^S`, a sufficient uniform theorem is

\[
\boxed{
\mathcal A_R(Q,X)\ll QX^{8/9-\eta}
}
\tag{G414.6}
\]

for

\[
Q^{289/297+o(1)}\le X\le Q.
\]

Equivalently, improving both terms of Baker's Theorem 2 by

\[
\boxed{Q^{-1/36-\eta}}
\tag{G414.7}
\]

would cover the full central corridor. At `T=S=9/17` the second Baker term forces the `1/36`; the first requires only `1/90`.

This remains an open theorem interface.

---

## 3. Post-root reflected-prime cells after Route166

Fix compact margins

\[
\frac12+\delta_\alpha\le\alpha\le\frac{17}{33}-\delta_1.
\]

### A. Subpower first-high prime `s>R` — CERTIFIED DELETED

Every smooth `S=N^{o(1)}` block with pointwise support `s>R` is arbitrary-log negligible. In particular

\[
\boxed{R<s\le2R}
\]

is deleted. No `S/R\to\infty` condition is present.

### B. Fixed positive-power first-high prime — CERTIFIED ONLY INSIDE I29B

For `s=N^{\nu+o(1)}`, `nu>0`, the certified region is exactly (G414.1). In the imported post-root interval the binding inequality is

\[
\nu<\frac{17-33\alpha}{36}.
\tag{G414.8}
\]

At `alpha=1/2`, this gives `nu<1/72`; the width shrinks to zero as `alpha\uparrow17/33`.

### C. Fixed positive-power cells outside I29B — OPEN

Cells violating either inequality in (G414.1) are not deleted by Route166. Finite-depth low-prime recursion does not change this because its first high exit inherits the same Route166 theorem.

### D. Endpoint collars — OPEN UNIFORMLY

Route166 is a compact strict-cell theorem. No uniform claim is made at `alpha=1/2`, `alpha=17/33`, or on the exact I29B boundary.

---

## 4. Low-prime recursive branch `s<=R`

Route167 gives an exact depth-`k` decomposition.

### All-low remainder

The parent proof gives

\[
\boxed{
|\mathcal C_{\rm low,k}|
\ll_k
N(\log N)^C\log R
\left(\frac{\log R}{\log N}\right)^k
+N^{1/2+o(1)}.
}
\tag{G414.9}
\]

Thus fixed `k=k(A)` would make this `O_A(N\log^{-A}N)`. However G410 had no frozen RESULT at G414 freeze time, so this remains **proved_lemma / hostile-pending**, not promoted to hostile-certified.

### High-exit branches

After `j` low primes are grouped into a fixed squarefree prefix `c`, the branch again has

\[
\boxed{dpb+sL=N,\qquad c\mid L,\qquad s>R.}
\tag{G414.10}
\]

The principal term and literal `S\asymp R` diagonal have positive parent audits. The remaining gate is the exact off-zero noncoprime CRT and ABL common-modulus normalization.

Therefore:

> **Conditional consequence.** If fixed-depth prefix stability is hostile-certified, every high-exit branch is reduced to Route166 on the same strict exponent cell, and together with (G414.9) the pure `s<=R` recursive obstruction disappears inside the existing Route166 theorem region.

This statement is **not global** and does not enlarge (G414.1).

---

## 5. Subpower multiple-crossing collar

Route106 certifies only the structural fact

\[
\boxed{\kappa_R(c)\ge2\Rightarrow c\le R^2.}
\tag{G414.11}
\]

When the two least prime factors are `<=R`, the displayed crossing moduli are all subpower. Möbius-BV is available at one-variable discrepancy level, but the ordinary simultaneous opposite-side boundary convolution and its principal recombination are **not** thereby deleted.

So the ordinary multiple-crossing collar is still a theorem gap.

For the centered original high-divisor coordinate, Route111 separately removes

\[
R<a\le N^{1/2}(\log N)^{-B}
\]

with arbitrary-log saving. The Route106 crossing divisor `c` must not be identified termwise with that original `a`.

---

## 6. Centered residuals after all certified reductions

Route111 reduces the post-square-root centered obstruction to a fixed-target affine two-Möbius correlation. Route117 deletes one transformed Type-I sector but leaves balanced **and** unbalanced two-sign slices.

Routes116/118 give the sharper selector coordinate

\[
\nu_R=c_R*\mu,
\qquad c_R(q)=0\quad(2\le q\le R),
\]

remove the high-q smooth tail, and delete the actual-modulus Type-I range. The current exact residual target is

\[
\boxed{
\sum_{q\le Q_A}c_R(q)
\sum_{\substack{dk+qm=N\\
d/(d,q)>(N/q)^{1/2}(\log(N/q))^{-B}}}
\mu(d)\mu(m)\log k
=o(N/\log N).
}
\tag{G414.12}
\]

Route121 identifies its `q=1` slice with the same affine two-sign core of Routes111/117. Ordinary smooth localization in `q` would isolate that atom, so no localization-uniform theorem is known.

Route166 is a genuine pre-completion deletion of a structured reflected-prime component of this world. It does **not** prove (G414.12) or `E_R=o(N/L)` globally.

---

## 7. Route107 completion faces: mandatory no-overclaim guardrail

Exactly,

\[
\boxed{
\mathcal H_R^{(0)}(N)
=r_\Lambda(N)-\mathfrak S(N)N+O_A(N\log^{-A}N),
}
\tag{G414.13}
\]

\[
\boxed{
\mathcal E_R(N)=C_\mu(N)+O_A(N\log^{-A}N),
}
\tag{G414.14}
\]

and

\[
\boxed{
\mathcal H_R(N)=T_N-\mathfrak S(N)N+O_A(N\log^{-A}N).
}
\tag{G414.15}
\]

Consequently, a strategy that fully completes the short-divisor boundary before the decisive new estimate has simply returned to the pointwise binary von-Mangoldt Goldbach error and the fixed-shift prime–Möbius obstruction.

This is why the local Route166 theorem must remain local in the global ledger.

---

## 8. Status matrix

| Sector | Exact cell / condition | Current status |
|---|---|---|
| Ordinary central two-giant | `17/33<S<=T<9/17`, `T+11S/12<1` | **CERTIFIED DELETED** (Route115) |
| Ordinary central exterior | same corridor, `T+11S/12>=1` | **OPEN** (Route119) |
| Post-root reflected, subpower | compact `1/2<alpha<17/33`, support `s>R`, `S=N^{o(1)}` | **CERTIFIED DELETED** (Route166) |
| Literal first subpower block | `R<s<=2R` in same alpha region | **CERTIFIED DELETED** |
| Post-root reflected, fixed power | `nu>0`, (G414.1) | **CERTIFIED DELETED** |
| Fixed-power high exit outside I29B | violation of (G414.1) | **OPEN** |
| Low-prime all-low branch | depth `k`, (G414.9) | **PARENT-PROVED / HOSTILE-PENDING** |
| Low-prefix high exit | `c|L`, `s>R` | **CONDITIONAL ON PREFIX STABILITY** |
| Ordinary multiple crossing | `kappa_R(c)>=2`, hence `c<=R^2` | **STRUCTURALLY LOCALIZED / ANALYTICALLY OPEN** |
| Centered original BV collar | `R<a<=N^{1/2}L^{-B}` | **CERTIFIED DELETED** (Route111) |
| Centered transformed Type-I | Route117 `bd<=N^{1/2}L^{-B_*}` | **CERTIFIED DELETED** |
| Centered selector tail/Type-I | Route118 high-q + actual-modulus Type-I | **CERTIFIED DELETED** |
| Centered two-sign survivor | (G414.12) / Route117 equivalent core | **OPEN** |
| Full short-divisor completion | (G414.13)–(G414.15) | **NO-FREE-LUNCH FACE**, not an easier theorem |

Any macroscopic Route106 boundary cell not explicitly contained in a certified row remains unclaimed. Unique giant-prime anatomy alone is not a deletion theorem.

---

## 9. Weakest remaining theorems, ordered by local strength

### 9.1 Prefix stability — weakest local gate

No exponent improvement is needed. For every fixed low-prefix depth `j`, prove that imposing one squarefree subpower selector `c|L` preserves the Route166 off-zero CRT/ABL/Bettin–Chandee estimate with only `N^{o(1)}` restoration. This would certify the low-prime recursion inside the existing Route166 cells.

### 9.2 I29B boundary extension

The positive-power post-root gap starts at

\[
33\alpha+36\nu=17
\]

(with the second inherited condition `alpha+nu<8/15`). Any fixed-power improvement past this line opens new Route166 cells. Prefix stability cannot supply it.

### 9.3 Route119 ordinary-central theorem

The clean quantitative target is (G414.6), or equivalently the `Q^{-1/36-eta}` Baker-shaped gain (G414.7).

### 9.4 Centered fixed-target two-sign theorem

Prove (G414.12), or an equivalent signed aggregate, at `o(N/L)` without localizer-uniformity that isolates the `q=1` atom. This is a qualitatively deeper fixed-target parity interface.

---

## 10. H4/H5 comparison at global bookkeeping level only

The remaining Route106 cells are **additional global branches**, not aliases for H4/H5.

### H5 ledger

Frozen G400/G401 hostile-certify the primitive-squarefree T0 first-crossing deletion through

\[
\boxed{\beta<9/16,}
\]

and show `beta=9/16` is a genuine wall for the current bilinear FS selector architecture. Frozen G403 hostile-certifies the one-medium Lemma-2.7 attachment; above `beta=7/13` it leaves the certified upper collar

\[
1-\beta\lesssim\tau\lesssim12\beta-6
\qquad(7/13<\beta<13/24).
\]

Frozen G406/G407 do not close M2/M1. These H5 variables are not `alpha,nu,T,S`.

### H4 ledger

Frozen G408 independently certifies Route164's reduced complementary modulus extension. Combining it with frozen G409's exact residual integration, the all-gcd small-`E` collar is deleted when

\[
V\ge\exp(C_{J,K}(\log\log N)^2),
\qquad E\le(\log V)^K.
\]

The H4 residual is therefore the `e=1` ultra-short / large-`E` collar plus the Route159 top higher-prime-power strip. These variables `e,V,E` are not Route106 coordinates and must not be merged with (G414.1) or (G414.3).

---

## 11. G410–G413 availability at this run

At two checks during G414, none of

`outputs/G410/RESULT.md`, `outputs/G411/RESULT.md`, `outputs/G412/RESULT.md`, `outputs/G413/RESULT.md`

existed. Therefore this RESULT intentionally keeps:

- the all-low lemma hostile-pending;
- high-exit prefix stability conditional;
- the end-to-end finite-depth low-prime deletion conditional;
- any permutation/first-crossing reflected-Möbius simplification unpromoted.

A later parent integration may update these rows if those children freeze positive results.

## Goldbach

**OPEN.** G414 is a global obstruction map and anti-overclaim certificate. It does not prove Route106, Route119, H4, H5, or binary Goldbach as a whole.
