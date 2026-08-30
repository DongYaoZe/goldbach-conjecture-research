# G222 RESULT — Runbo Li 2026 versus Route097: exponent-support equality, no new Goldbach cell

Date: 2026-08-30  
Durable child: `goldbach-g222-260830`  
Logical session: `s_cd65e8325847f606e7ff7f1e`

## Classification

**Verdict:** `EXACT EXPONENT-SUPPORT EQUALITY / NO NEW USABLE CELL / FIXED-RESIDUE GAP`.

Runbo Li's arXiv v6 Theorem 1.1 (`t11`) is a genuine improvement over the **prime-counting** consequence of Maynard's large-moduli theorem: it removes Maynard's third modulus inequality
\[
Q_1^{19}Q_2^{20}<x^{10-\varepsilon}
\]
and thereby reaches bilinear factored moduli up to the headline exponent `9/17`.

However, after mapping the two modulus factors to the symmetric Route086/097 variables, the two inequalities that remain in Li are **exactly the same unordered divisor-factorization window already certified in Route097 by Maynard's Zhang-type Type-II proposition**. At the epsilon-free exponent level, if
\[
a_G\asymp X^t,
\qquad a_G=q_1q_2,
\qquad q_1\asymp X^{t-\beta},
\qquad q_2\asymp X^{\beta},
\]
then Li Theorem 1.1 is possible exactly when
\[
\boxed{2t-1<\beta<\frac{4-7t}{5}.}
\tag{1}
\]
This is precisely the Route097/G196 small-divisor window. Its width is
\[
\frac{9-17t}{5},
\]
so its diagonal supremum is again
\[
\boxed{t<\frac9{17}.}
\]
There is therefore **no divisor-factorization exponent cell in Li's `9/17` range that was absent from Route097**.

Li's `\mathcal Z_4` region is also not a new Route097 cell. It is the exact-asymptotic wedge in which the **old Maynard prime theorem's third inequality fails**. In `(t,\beta)` coordinates its characteristic lower boundary is
\[
\boxed{\beta\ge 10-19t,}
\tag{2}
\]
whereas the old Maynard prime theorem required
\[
\boxed{\beta<10-19t.}
\tag{3}
\]
Thus Li fills the missing wedge for prime counting, but both sides of that wedge already lie inside the same Route097 factorability window (1).

There is a second, independent obstruction to importing Li into a pointwise Goldbach proof: Li explicitly fixes the residue parameter `a` once and for all. Under the Goldbach map the residue would be the growing target `a_{Li}=N_G\asymp x`. Neither Theorem 1.1 nor the proof chain states uniformity in such a growing residue. The paper globally says that `a` is fixed, Theorem 1.1 repeats “for any fixed `a`,” and the relevant source lemmas are invoked under that convention. Consequently **one may not set `a=N_G` in the published theorem** without a new uniformity result.

Finally, Theorem 1.1 estimates a weighted **prime-counting progression discrepancy**. Route097 directly estimates the pre-Poisson bilinear `c,d` product-progression discrepancy. One can turn `\sum_{cd=n}\mu(c)\log d` into `\Lambda(n)` only after a complete divisor recombination; a strict high-high `c` shell is a truncated convolution and cannot silently be replaced by the prime indicator. Route093/100 bookkeeping therefore remains relevant even if the residue issue were repaired.

**Genuinely new usable Goldbach cell from Li v6: none.**

This does not prove Goldbach.

---

## 1. Primary source and v6 status

Primary source required by the task:

`literature/runbo_li_2602.20917v6.tar`

Verified archive SHA-256:

`B0FC912E5FA29B6D14A6D17DE487E67C703A9CAD87888AB39E9464A3D97AE392`

Members are `00README.json`, `bib.bib`, and `main.tex`. The extracted `main.tex` used in this audit has SHA-256

`b4199a6ad96db87e18dc8a055a14132dc99da6532fcb2074723f0f06b3e51fd4`.

The current arXiv record identifies the source as v6, last revised 2026-05-27, with the comment **“Corrected an error in Section 2.5.2.”** To audit that correction rather than merely trust the version label, I independently downloaded v5 to

`outputs/G222/sources/runbo_li_v5.tar`

with archive SHA-256

`9B186919A7151FDD5B00E40F9E513FA1490CA4E29182D262AF3FB3339C659A12`.

Its extracted `main.tex` has SHA-256

`c8d8d4f288995e683979feef8468611037a3e761ccc74b5c97b5d9ea07a8bae2`.

A direct v5-to-v6 TeX diff gives 14 hunks. The substantive correction is indeed in Section 2.5.2 (the second lower-bound method): v6 introduces the short interval `y=x/(log x)^4`, repairs several `d^2` localization/error terms, and changes the corresponding almost-all-moduli lower-bound bookkeeping. Crucially for G222:

1. the full text of Theorem `t11` is unchanged between v5 and v6;
2. the displayed definition and proof opening of `\mathcal Z_4` are unchanged between v5 and v6;
3. v6 **does not** remove or weaken the phrase “fixed `a`” in Theorem `t11`.

So the current audit is against the corrected v6 source, and the correction does not create a new factorization region or a growing-residue statement for Theorem 1.1.

---

## 2. Exact Route086/097 map

Use `N_G` for the Goldbach target to avoid confusing it with Li's residue letter `a`.

On a symmetric Route086 high-high box,
\[
a_G\asymp X^t,
\qquad c\asymp X^t,
\qquad X\asymp N_G.
\tag{4}
\]
Factor the Goldbach modulus as
\[
a_G=q_1q_2,
\qquad q_1\asymp X^{\theta_1},
\qquad q_2\asymp X^{\theta_2},
\qquad \theta_1+\theta_2=t.
\tag{5}
\]
In the favorable orientation used by Route097, `q_2` is the small complementary divisor, so put
\[
\boxed{\theta_1=t-\beta,\qquad \theta_2=\beta.}
\tag{6}
\]

The relevant Goldbach congruence is
\[
cd\equiv N_G\pmod{a_G}.
\tag{7}
\]
If one tries to use Li after a complete `c,d` convolution to a prime variable, the Li residue parameter would therefore have to be
\[
\boxed{a_{Li}=N_G.}
\tag{8}
\]
This observation is decisive for the uniformity audit below.

---

## 3. Eliminate Li's `q_1,q_2` exponents exactly

Li Theorem 1.1 assumes
\[
Q_1^2Q_2<x^{1-\varepsilon},
\qquad
Q_1^7Q_2^{12}<x^{4-\varepsilon}.
\tag{9}
\]
With (6), the first inequality becomes
\[
2(t-\beta)+\beta<1-\varepsilon,
\]
that is
\[
\boxed{\beta>2t-1+\varepsilon.}
\tag{10}
\]
The second becomes
\[
7(t-\beta)+12\beta<4-\varepsilon,
\]
that is
\[
\boxed{\beta<\frac{4-7t}{5}-\frac{\varepsilon}{5}.}
\tag{11}
\]
Ignoring only the arbitrarily small theorem margin,
\[
\boxed{2t-1<\beta<\frac{4-7t}{5}.}
\tag{12}
\]
This is equation (1).

The window is nonempty exactly when
\[
2t-1<\frac{4-7t}{5}
\iff 17t<9.
\tag{13}
\]
Thus Li's headline endpoint is
\[
\boxed{t<9/17.}
\]
With the literal epsilon in (9), nonemptiness of (10)-(11) gives `17t<9-6 epsilon`; Li's `\mathcal Z_4` proof uses a safely stronger `t\le 9/17-\varepsilon`. These epsilon coefficients do not alter the relative-open exponent region.

### Swapping the factors gives no hidden second cell

If instead `q_1` is assigned exponent `\beta` and `q_2` exponent `t-\beta`, then (9) gives
\[
t+\beta<1-\varepsilon,
\qquad
12t-5\beta<4-\varepsilon.
\]
The complementary factor exponent `\beta'=t-\beta` again satisfies (12), up to epsilon margins. Therefore the unordered divisor-factorization class is exactly the same; the apparent asymmetry of the labels `q_1,q_2` does not produce a second Route097 cell.

---

## 4. Exact comparison with Route097/G196

G196 independently eliminated Maynard's Zhang-type Type-II parameters on the diagonal and obtained the epsilon-free small-cofactor window
\[
\boxed{2t-1<\beta<\frac{4-7t}{5}.}
\tag{14}
\]
Its safe theorem-margin version was recorded as
\[
X^{2t-1+\varepsilon}<r<X^{(4-7t)/5-2\varepsilon}.
\tag{15}
\]
The different numerical coefficients multiplying `\varepsilon` in Li and G196 are not an exponent-cell extension: in both theorems `\varepsilon` is an arbitrarily small fixed parameter. Given any compact exponent cell strictly inside (14), one simply chooses the respective theorem epsilon sufficiently small. Hence at the theorem-facing relative-open exponent level,
\[
\boxed{\mathcal R_{Li,t11}=\mathcal R_{Route097}.}
\tag{16}
\]
This is **equality**, not strict inclusion in either direction.

In particular:

- Route094 direct Bettin--Chandee diagonal frontier: `t<17/33`;
- Route097 Maynard-factorable primitive corridor: `17/33<t<9/17`;
- Li t11 factorability support: the **same** corridor, not a further extension.

The clean Route097 witness remains a useful check. Take
\[
t=\frac{21}{40},
\qquad
\beta=\frac1{16},
\qquad
\theta_1=\frac{37}{80},
\qquad
\theta_2=\frac1{16}.
\tag{17}
\]
Then
\[
2\theta_1+\theta_2=\frac{79}{80}<1,
\qquad
7\theta_1+12\theta_2=\frac{319}{80}<4,
\tag{18}
\]
and the Route097 window is
\[
\frac1{20}<\beta<\frac{13}{200}.
\tag{19}
\]
Thus Li accepts the witness, but it was already accepted by Route097.

---

## 5. What `\mathcal Z_4` actually adds

Li's source says that the `\mathcal Z_4` theorem, **combined with Maynard's Theorem 1.1**, implies Li Theorem `t11`. This is the correct way to interpret the new region.

The source defines, with `\theta_1\ge\theta_2`,
\[
\mathcal Z_4=Z_{4A}\cup Z_{4B},
\]
where
\[
\frac5{11}<\theta_1\le\frac8{17},
\qquad
\frac{10-19\theta_1}{20}\le\theta_2
\le\frac{4-7\theta_1}{12}-\varepsilon
\tag{20}
\]
or
\[
\frac8{17}<\theta_1<\frac{10}{21},
\qquad
\frac{10-19\theta_1}{20}\le\theta_2
\le 1-2\theta_1-2\varepsilon.
\tag{21}
\]
Substitute (6).

For branch A, (20) becomes
\[
\boxed{
 t-\frac8{17}\le\beta<t-\frac5{11},
\quad
\beta\ge 10-19t,
\quad
\beta\le\frac{4-7t}{5}-\frac{12}{5}\varepsilon.
}
\tag{22}
\]
For branch B, (21) becomes
\[
\boxed{
 t-\frac{10}{21}<\beta<t-\frac8{17},
\quad
\beta\ge 10-19t,
\quad
\beta\ge 2t-1+2\varepsilon.
}
\tag{23}
\]
The apparently reversed last inequality in (23) is just the algebraic image of the source's upper bound on `\theta_2`, because `\theta_1=t-\beta` is being held in a separate interval.

Now compare with the third inequality in the Maynard prime-distribution theorem quoted by Li:
\[
Q_1^{19}Q_2^{20}<x^{10-\varepsilon}.
\tag{24}
\]
At the epsilon-free level this is
\[
19(t-\beta)+20\beta<10,
\]
so
\[
\boxed{\beta<10-19t.}
\tag{25}
\]
But every `\mathcal Z_4` point has the opposite inequality
\[
\boxed{\beta\ge10-19t.}
\tag{26}
\]
Therefore the geometry is exact:

> **Maynard's old prime theorem covers the part of the two-inequality window below `\beta=10-19t`; Li's `\mathcal Z_4` is the exact-asymptotic repair wedge on/above that boundary.**

This explains why Li can improve the prime theorem without improving Route097. Route097 did **not** obtain its `9/17` corridor from Maynard's three-inequality prime-counting theorem; it used Maynard's Zhang-type Type-II proposition directly, whose diagonal elimination already produced (14).

Two rational transition checks are useful:

1. the old third boundary meets the lower Route097 boundary when
   \[
   10-19t=2t-1
   \iff t=\frac{11}{21};
   \]
   hence the old prime theorem cannot cover any divisor cell beyond `11/21`, while Li reaches `9/17`;
2. the old third boundary first meets the upper Route097 boundary when
   \[
   10-19t=\frac{4-7t}{5}
   \iff t=\frac{23}{44}.
   \]
   Thus `\mathcal Z_4` begins as a wedge already near `23/44`, overlaps old-Mayard-covered cells for a while, and eventually supplies all of the remaining two-inequality prime-theorem range up to `9/17`.

At the clean Route097 witness `t=21/40,\beta=1/16`, the old Maynard third condition fails:
\[
19\theta_1+20\theta_2=\frac{803}{80}>10,
\]
while `\mathcal Z_4` accepts it. This is a **new prime-distribution use of the same modulus factorization**, not a new Route097 factorization.

A direct finite grid sanity check over 29,994 epsilon-free `\mathcal Z_4` sample points found every point inside the Route097/Li two-inequality window; its numerical `t` projection was approximately `[23/44,9/17)` as predicted by the exact boundaries. The proof above is algebraic; the grid is only a check.

---

## 6. Hostile audit of the fixed-residue hypothesis

This issue is independent of the exponent equality.

### 6.1 The source is explicit

Near the beginning of the paper, before the large-moduli discussion, Li writes:

> `From here, we suppose that a in Z \ {0} is fixed.`

Theorem `t11` then repeats:

> `for any fixed a in Z \ {0}`.

Thus the theorem is an asymptotic statement for each fixed residue as `x\to\infty`. Under the Goldbach map (7)-(8), however, the required residue is `N_G`, and the same parameter is of size `x`. A statement of the form
\[
C(a,\varepsilon,A)\frac{x}{(\log x)^A}
\]
for each fixed `a`, or even a threshold `x_0(a,\varepsilon,A)`, is useless for a pointwise Goldbach application when `a=N_G\asymp x` unless quantitative uniformity in `a` is supplied.

The printed theorem supplies no such quantitative dependence.

### 6.2 Absence of an `a` subscript on `\ll` does not create uniformity

The displayed bounds often end simply with
\[
\ll x(\log x)^{-A}
\]
without writing `\ll_{a,\varepsilon,A}`. Because the paper has already globally frozen `a`, this notation cannot be read as a claim of uniformity in arbitrary growing `a`. The theorem's prose hypothesis controls the quantifiers.

### 6.3 The `\mathcal Z_4` proof inherits the same convention through several inputs

The opening of the `\mathcal Z_4` proof invokes, among others, Lemmas `l212`, `l211`, `l216`, `l35`, and `l38`.

- `l211` is proved from Li's Lemmas `l23`--`l27`; these are progression-discrepancy inputs stated after the global fixed-`a` convention.
- `l23` is imported from Fouvry; `l24` is imported from Wright. Immediately after `l24`, Li explicitly says that the listed related estimates are deduced in this problem **when `a` is a fixed nonzero integer**, and likewise describes the Wright deductions for a fixed nonzero integer.
- `l35` is Maynard Proposition 8.2 rewritten as a two-factored Type-II discrepancy.
- `l38` is a Lichtman proposition in the same fixed-residue framework.
- `l216` invokes Maynard's Heath--Brown-identity machinery and Li's preceding Type-II inputs.

Some of the imported original theorems may possess stronger residue uniformity than Li needs, and individual algebraic steps may well be uniform after further work. That is not enough. The published Li proof never states, tracks, or proves the uniform dependence needed to let `|a|` grow on the `x` scale throughout the entire chain.

Therefore the only defensible classification is
\[
\boxed{\text{Li t11 with }a=N_G:\ \textbf{NOT CERTIFIED}.}
\tag{27}
\]
A future proof could revisit every imported input and re-run Li's argument with explicit uniform constants; G222 does not claim this is impossible. It records that the present source does not provide it.

### 6.4 v6 does not repair this issue

The v6 correction modifies Section 2.5.2's lower-bound sieve bookkeeping, including short-interval localization and “almost all `q`” estimates. It does not alter the global fixed-residue declaration, Theorem `t11`, or the `\mathcal Z_4` statement. No new uniform-in-`a` theorem is inserted.

So the correction status is **current and incorporated**, but irrelevant to the growing-residue gap.

---

## 7. The theorem-class interface is not a free replacement for Route097

Even granting a hypothetical uniform residue extension, one must distinguish the two analytic objects.

Route097 applies a Zhang-type Type-II theorem before Poisson to a centered product-progression discrepancy of schematic form
\[
\sum_{c\asymp C}\mu(c)
\sum_{d\asymp D}(\log d)W(c,d)
\left(1_{cd\equiv N_G\ (a_G)}-
\frac{1_{(cd,a_G)=1}}{\phi(a_G)}\right).
\tag{28}
\]
Li Theorem `t11`, by contrast, controls
\[
\pi(x;q_1q_2,a_{Li})-rac{\pi(x)}{\phi(q_1q_2)}
\tag{29}
\]
with divisor-bounded separated weights on the modulus factors.

The identity
\[
\sum_{cd=n}\mu(c)\log d=\Lambda(n)
\tag{30}
\]
shows why Li is structurally nearby. But (30) requires the **complete divisor convolution**. A Route086/094 dyadic high-high `c` shell, or Route100's strict condition `c>R`, contains only a truncated set of divisors and is not equal to `\Lambda(n)`.

Thus a legal Li-based route would need to:

1. recombine the complete `c,d` side (or exactly account for the omitted low-`c` packet);
2. preserve the unique Route093/100 principal/zero-mode bookkeeping;
3. obtain a Li-strength estimate uniform in the growing residue `N_G`;
4. then handle the modulus anatomy not factorable in (12), which G197 proves is not sparse.

None of these steps creates a new factorization exponent cell relative to Route097. At best Li suggests an **alternative recombined-prime interface** on the same factorable moduli, contingent on a new uniform-residue theorem.

---

## 8. Exact inclusion/equality/extension ledger

### Relative to Maynard's three-inequality prime-counting theorem

**Strict extension.** Li removes the third condition `19\theta_1+20\theta_2<10`; `\mathcal Z_4` fills the complementary wedge and increases the diagonal prime-counting factored-modulus endpoint from `11/21` to `9/17`.

### Relative to Route097's Maynard Zhang-type Type-II factorability class

**Exact equality at exponent support.** Both give
\[
2t-1<\beta<(4-7t)/5,
\qquad t<9/17.
\]
No relative-open divisor cell is new.

### Relative to the complete Route094 shell

**No extension.** Even Route097 is only partial arithmetic coverage; G197's nonfactorable complement has positive density. Li does not alter that anatomy fact.

### Fixed residue

**Published-source mismatch.** Li fixes `a`; Goldbach needs `a=N_G\asymp x`. No required uniformity is stated or proved in the source chain audited here.

### New usable Goldbach cell

\[
\boxed{\varnothing.}
\]

No new cell is certified beyond Route097.

---

## 9. Consequence for the parent route

The parent should **not** create a new `Route097+Li` exponent corridor. The correct integration is more modest:

1. record Li 2026 as an independent confirmation that `9/17` is a natural boundary for these two modulus inequalities;
2. record `\mathcal Z_4` as a strict improvement of the factored-modulus **prime-counting** theorem over Maynard's third-inequality limitation;
3. mark its symmetric divisor support as **identical to Route097**;
4. retain G196/G197's complement obstruction unchanged;
5. retain a hard `fixed residue -> growing Goldbach target` theorem gap;
6. optionally keep Li as a candidate tool for a future complete-side Möbius-log recombination, but only after uniformity in the residue has been proved from primary inputs.

The main strategic frontier therefore does not move.

---

## Provenance

Read independently as required:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G222.md`;
- `synthesis/PARENT_ROUTE_094_certified_symmetric_coordinate_phase_diagram.md`;
- `synthesis/PARENT_ROUTE_097_Maynard_factorable_modulus_corridor_candidate.md`;
- `synthesis/PARENT_ROUTE_100_low_boundary_union_physical_parity_candidate.md`;
- `synthesis/PARENT_ROUTE_101_negative_parity_mass_no_go.md`;
- `outputs/G183/RESULT.md`;
- `outputs/G191/RESULT.md`;
- `outputs/G196/RESULT.md`;
- `outputs/G197/RESULT.md`;
- Runbo Li v6 primary source `literature/runbo_li_2602.20917v6.tar`, member `main.tex`;
- independently downloaded v5 source under `outputs/G222/sources/` for the correction diff;
- current arXiv version metadata for correction status.

No Lean or `lake` command was run. No push was performed. No files outside `outputs/G222/` were written by this child.