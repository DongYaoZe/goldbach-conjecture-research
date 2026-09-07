# G952 RESULT — composite-conductor quadratic-character autocorrelation for I30

Date: 2026-09-01
Logical session: `s_3ec452fb7d3b72dd0119473a`

## Verdict

\[
\boxed{\textbf{EXACT SELF-DUAL TRANSFORM + SHARP BALANCED-SEMIPRIME OBSTRUCTION; THE REQUIRED }C^{-\eta}\textbf{ REMAINS OPEN}}
\]

G952 does **not** prove the requested uniform fixed power

\[
\sum_h W((h-h_0)/H)\chi_C(h^2-\Delta)
\ll H C^{-\eta+o(1)},
\qquad H\asymp C^{1/2},\quad \eta>\delta,
\tag{0.1}
\]

for the actual repaired moving composite I30 conductors. Therefore I30 remains open.

It does, however, identify the one-dimensional wall exactly. On every clean odd squarefree repaired orbital cell, with primitive quadratic character

\[
\chi_C(n)=\prod_{p\mid C}\Big(\frac np\Big)
\]

and locally nondegenerate discriminant `(\Delta,C)=1`, define

\[
F_\Delta(h):=\chi_C(h^2-\Delta).
\tag{0.2}
\]

Then the complete additive Fourier transform is **exactly**

\[
\boxed{
\widehat F_\Delta(m)
:=\sum_{h\bmod C}F_\Delta(h)e_C(mh)
=S\!\left(-\Delta,-\overline4\,m^2;C\right),
}
\tag{0.3}
\]

where

\[
S(a,b;C)=\sum_{x\bmod C}^{*}e_C(ax+b\bar x)
\tag{0.4}
\]

is the ordinary Kloosterman sum and `\overline4` is the inverse of `4 mod C`.

Thus the G887/G888 full-conductor quadratic-character trace is not merely “similar to” a Kloosterman problem. It is Fourier-dual to a **square-argument Kloosterman trace**. Smooth Poisson gives

\[
\boxed{
\sum_h W((h-h_0)/H)\chi_C(h^2-\Delta)
=
\frac HC\sum_{m\in\mathbf Z}
\widehat W(mH/C)e_C(-mh_0)
S\!\left(-\Delta,-\overline4\,m^2;C\right),
}
\tag{0.5}
\]

with the usual harmless convention change if the Fourier transform sign is reversed.

At the hostile top scale

\[
H\asymp C^{1/2},
\tag{0.6}
\]

the dual `m`-sum has the **same square-root length** `C/H\asymp C^{1/2}`. Weil termwise gives

\[
|S(-\Delta,-\overline4m^2;C)|
\ll \tau(C)C^{1/2}
\qquad ((\Delta,C)=1),
\tag{0.7}
\]

and substituting (0.7) into (0.5) gives only

\[
\ll C^{1/2+o(1)}\asymp H C^{o(1)},
\tag{0.8}
\]

which is exactly the trivial scale. Hence the I30 trace sits at a genuine **self-dual Pólya--Vinogradov/Weil critical point**: completion by itself cannot supply any fixed `C^{-\eta}`.

This also gives a sharper equivalent successor theorem. Equation (0.1) is equivalent, up to the fixed smooth Fourier normalization, to

\[
\boxed{
\sum_m
\widehat W(m/C^{1/2})e_C(-mh_0)
S\!\left(-\Delta,-\overline4\,m^2;C\right)
\ll C^{1-\eta+o(1)},
\qquad \eta>\delta,
}
\tag{0.9}
\]

uniformly on the actual repaired composite conductor packet. The coefficient-blind Weil bound is `C^{1+o(1)}`. Thus the missing theorem is exactly a fixed-power cancellation theorem for a square-root-length family of Kloosterman sums with a square second argument, or an equivalent direct quadratic-character theorem.

On the clean equal-slope subfamily `\Delta=4U^2`, one has away from the two root classes

\[
\boxed{
\chi_C(h^2-4U^2)
=
\chi_C\!\left(\frac{h-2U}{h+2U}\right),
}
\tag{0.10}
\]

because `\chi_C((h+2U)^2)=1` on units. Thus the same wall can be read as a short quadratic character sampled along a fractional-linear map. This algebra does **not** linearize the problem enough for ordinary Burgess: the Fourier transform remains the Kloosterman trace (0.3).

There is also a clean composite-factor obstruction on the balanced semiprime model

\[
C=p_1p_2,\qquad p_1,p_2\asymp P,\qquad H\asymp P\asymp C^{1/2}.
\tag{0.11}
\]

Writing `F=f_{p_1}f_{p_2}`, the obvious `q`-van-der-Corput divisor shift that cancels the `p_1`-component must use shifts by multiples of `p_1`. But the number of usable positive shifts is only

\[
R_1\le H/p_1=O(1),
\tag{0.12}
\]

and similarly `R_2\le H/p_2=O(1)`. Therefore the standard factor-cancelling A-process has no growing shift reservoir on the very balanced semiprime cell that a uniform theorem must handle. A constant number of shifts cannot yield a fixed negative power through the usual van-der-Corput first term. This does not rule out a new joint trace/reciprocity theorem; it rules out crediting a fixed power merely to the factorization `C=p_1p_2`.

The strongest conclusion is therefore:

\[
\boxed{
\begin{array}{l}
\text{clean quadratic trace }\longleftrightarrow\text{ square-argument Kloosterman trace: EXACT},\\
H=C^{1/2}\text{ is Fourier self-dual: EXACT},\\
\text{termwise Weil/completion gives a fixed power: NO},\\
\text{balanced semiprime factor-cancelling A-process has polynomial shift depth: NO},\\
\text{uniform }C^{-\eta}\ (\eta>\delta)\text{ for the repaired packet: OPEN},\\
\text{I30: OPEN},\qquad\text{Goldbach: OPEN}.
\end{array}
}
\tag{0.13}
\]

---

## 1. Fixed-target, one-count and sign chronology

The Goldbach target `N` is one fixed adversarial sufficiently large even integer throughout. No target average is introduced.

G952 starts only after the inherited I30 positive second moment and after frozen G887's legal use of the still-live common DFI/product-character phase. No erased physical Möbius, `kappa`, root-number or sign is reopened here.

The exact chronology is:

1. frozen G886 repairs the orbital dependence and proves that on one repaired cell the discriminant is fixed with respect to the DFI residues `r,r'`;
2. frozen G887 consumes the common DFI `r` phase/product-character channel before the new positivity and can retain the entire downstream common-`k` vector, recovering the full available top `Q^{-1}` resource;
3. frozen G838/G887 leave one full-conductor common-`k` trace of the form (0.1);
4. G952 acts only on this surviving one-dimensional `h` trace and does not use any spent DFI phase or old physical sign again.

The one-count common base is preserved: equation (0.5) is only a finite/additive Fourier transform in the already-existing common `h` coordinate. It creates no duplicate physical count.

---

## 2. Frozen dependency gate

Hash-valid frozen inputs used positively in G952:

```text
8031405dbbefa700a07f460d5320c2698e28ef0d7dfd8dfe114365a7205e09f1  outputs/G838/RESULT.md
b871ee884723054d42eee77839d03057051dd39e31b5e76154f3a50246b629c6  outputs/G886/RESULT.md
09d93ed8515933cb9826eae8d1a12c4f946a781b5318b032c121e8d9f888f181  outputs/G887/RESULT.md
350ee22211aebc0590471b10d0017291595dc75cb6720d8b7c1a17a94066401a  outputs/G888/RESULT.md
64eefb731bf86dd4f9dac6a98d3f772d89aaa26e3c5a7901f492a0897dcf1218  outputs/G889/RESULT.md
213240ebf4f9665805cbc98f717f073b3c60f90f5c626841c249b09fe74fd89b  outputs/G953/RESULT.md
```

Chronology note: G953 was first seen while still unfinished and was treated only as provisional orientation. Before G952's final drafting it became read-only/hash-valid with the final hash above; only then were its final weighted-support/no-go conclusions admissible as frozen corroboration.

G954 was still writable/unhashed when inspected and is therefore treated only as explicitly provisional literature evidence; no G954 statement is used as a theorem in the G952 proof.

---

## 3. Exact Fourier transform theorem

Let `C` be odd and squarefree and let

\[
\chi_C(n)=\prod_{p\mid C}\left(\frac np\right).
\tag{3.1}
\]

This is the primitive real quadratic Dirichlet character of conductor `C`. Assume `(\Delta,C)=1` and define `F_\Delta` by (0.2).

Let

\[
\tau_C:=\sum_{u\bmod C}\chi_C(u)e_C(u).
\tag{3.2}
\]

For a primitive character, finite Fourier inversion gives

\[
\chi_C(y)
=\frac1{\tau_C}
\sum_{t\bmod C}\chi_C(t)e_C(ty).
\tag{3.3}
\]

The identity includes nonunits because both sides vanish there.

Insert `y=h^2-\Delta` into (3.3):

\[
\widehat F_\Delta(m)
=
\frac1{\tau_C}
\sum_{t\bmod C}\chi_C(t)e_C(-t\Delta)
\sum_{h\bmod C}e_C(th^2+mh).
\tag{3.4}
\]

Only `(t,C)=1` contributes. Since `C` is odd, completing the square gives the quadratic Gauss identity

\[
\sum_{h\bmod C}e_C(th^2+mh)
=
\chi_C(t)\tau_C
 e_C(-\overline{4t}\,m^2).
\tag{3.5}
\]

Because `\chi_C(t)^2=1` on units, (3.4)--(3.5) reduce exactly to

\[
\widehat F_\Delta(m)
=
\sum_{t\bmod C}^{*}
 e_C(-\Delta t-\overline{4t}m^2).
\tag{3.6}
\]

Writing `\overline{4t}=\overline4\,\bar t` gives

\[
\widehat F_\Delta(m)
=S(-\Delta,-\overline4m^2;C),
\]

which proves (0.3).

**Classification:** `proved_lemma`; no external theorem is imported.

The special zero-frequency identity is

\[
\sum_{h\bmod C}\chi_C(h^2-\Delta)
=S(-\Delta,0;C)
=c_C(-\Delta)
=\mu(C)
\tag{3.7}
\]

when `(\Delta,C)=1`, matching the product of the local prime complete sums `-1`.

---

## 4. Smooth Poisson and exact self-duality

Use the Fourier convention

\[
\widehat W(\xi)=\int_{\mathbf R}W(x)e(-\xi x)\,dx.
\tag{4.1}
\]

Expand the `C`-periodic function `F_\Delta` by its finite Fourier series and apply ordinary Poisson summation to the smooth interval. This gives (0.5):

\[
T_{C,\Delta}(W;H,h_0)
=
\frac HC\sum_m
\widehat W(mH/C)e_C(-mh_0)
S(-\Delta,-\overline4m^2;C).
\tag{4.2}
\]

If `W` is fixed smooth compactly supported, `\widehat W` decays rapidly, so the effective dual length is

\[
M\asymp C/H.
\tag{4.3}
\]

At `H=C^{1/2+o(1)}` one has

\[
M=C^{1/2+o(1)}=H C^{o(1)}.
\tag{4.4}
\]

Thus the top I30 trace is self-dual at the power scale.

For `(\Delta,C)=1`, the classical multiplicative Weil bound for Kloosterman sums gives `C^{1/2+o(1)}` termwise. Since there are `C^{1/2+o(1)}` relevant dual frequencies and `H/C=C^{-1/2+o(1)}`, (4.2) yields only `C^{1/2+o(1)}`. This is the original trivial length.

Therefore any fixed-power improvement must exploit **correlation among the square-argument Kloosterman values as `m` varies**, not merely their individual Weil bounds.

**Classification:** exact reduction + sharp completion obstruction.

---

## 5. Equal-slope fractional-linear form

On the equal-slope clean subfamily inherited from G886/G887,

\[
\Delta=4U^2,\qquad (2U,C)=1.
\tag{5.1}
\]

For any `h` with `(h+2U,C)=1`,

\[
h^2-4U^2=(h-2U)(h+2U)
\]

and hence

\[
\begin{aligned}
\chi_C(h^2-4U^2)
&=\chi_C(h-2U)\chi_C(h+2U)\\
&=\chi_C((h-2U)(h+2U)^{-1}),
\end{aligned}
\tag{5.2}
\]

because `\chi_C((h+2U)^2)=1` on units. At a root/nonunit, the original character value is zero and must be retained explicitly.

This gives a literal shifted quadratic-character autocorrelation / Möbius-orbit interpretation. But applying the finite Fourier transform sends it back to (0.3); the rational parametrization does not evade the self-dual Kloosterman wall.

**Classification:** exact algebra.

---

## 6. Balanced semiprime divisor-shift obstruction

Take the hostile clean model

\[
C=pq,\qquad p,q\asymp P,\qquad H\asymp P.
\tag{6.1}
\]

By CRT,

\[
F_\Delta(n)=f_p(n)f_q(n),
\quad
f_p(n)=\left(\frac{n^2-\Delta}{p}\right),
\quad
f_q(n)=\left(\frac{n^2-\Delta}{q}\right).
\tag{6.2}
\]

A standard modulus-factor A-process tries to shift by a multiple of one factor, say `rp`, so that `f_p(n+rp)=f_p(n)` and the `p`-component disappears from the correlation.

But support overlap requires

\[
rp\ll H.
\tag{6.3}
\]

Hence the number of positive usable shifts satisfies

\[
R_p\ll H/p=O(1).
\tag{6.4}
\]

The same argument gives `R_q=O(1)`.

In the usual van-der-Corput inequality the diagonal/first term is of relative size `1/R`. A fixed `R=O(1)` cannot create `P^{-\varepsilon}`. Thus the balanced semiprime factorization contains no automatic polynomial A-process depth.

This is not a theorem that every composite-modulus Burgess or reciprocity argument fails. It is a precise no-go for the tempting statement “two comparable prime factors automatically give the required fixed power by q-van der Corput.” A successful theorem must exploit more than simple local-period cancellation.

**Classification:** proved structural obstruction.

---

## 7. Interaction with G953's later-frozen transversality theorem

Frozen G953 supplies a separate obstruction to replacing the direct trace theorem by `d`-averaging alone. Its weighted discriminant theorem requires effective fixed-conductor support

\[
D_{\rm eff}\ge C^{1+\eta}/H
\tag{7.1}
\]

to obtain `C^{-\eta}`. At `C=P^2`, `H=P`, this is `P^{1+2\eta}`. After G886, `r,r'` do not move the discriminant on a fixed orbital cell, and the physical `d` family contributes only `P^{1+o(1)}` states. Hence `d` alone is dimensionally critical and supplies no fixed power through the G888/G953 fixed-conductor Bessel mechanism.

G952 and G953 therefore point to the same two genuine options:

1. prove the direct self-dual trace theorem (0.1)/(0.9); or
2. expose an additional actual orbital/cross-conductor transverse family with enough weighted coherent support and prove a joint relative-trace theorem.

No `r,r'`, `q`, or physical sign resource may be counted twice.

---

## 8. Current literature/interface audit

No external theorem is used positively in the proof of Sections 3--7. All positive claims there are elementary finite Fourier/Gauss/CRT/van-der-Corput bookkeeping plus frozen project inputs.

For comparison, current primary publication records were checked on 2026-09-01:

- D. A. Burgess, *On the Quadratic Character of a Polynomial*, J. London Math. Soc. 42 (1967), 73--80: current version-of-record metadata remains available. This is historically relevant polynomial-character technology, but G952 does not import it as a composite-conductor square-root-length theorem.
- D. R. Heath-Brown, *Small solutions of quadratic congruences, and character sums with binary quadratic forms*, Mathematika 62 (2016), 551--571: the current publisher record describes a genuinely binary quadratic-form character-sum input. Restricting a two-variable theorem to a width-one slice is not source-legal and is not used here.
- Rena Chu, *Estimates for short character sums evaluated at homogeneous polynomials*, J. London Math. Soc. 112 (2025), e70351, first published 20 Nov 2025: the current publisher abstract explicitly assumes a **prime** modulus and multidimensional boxes, with nontriviality down to side length `p^{1/4+\kappa}`. The I30 top conductor is moving composite/squarefree and the physical trace is one-dimensional; homogenizing `h^2-\Delta` and fixing the extra coordinate to `1` is a thin slice not covered by the stated box theorem.

A provisional G954 literature raid, read only as unfinished sibling evidence, independently found no current primary theorem directly matching the fixed composite one-count trace. G952 does not promote that unfinished conclusion.

Thus the status of (0.1) is **open in this project**, not “disproved by literature” and not “proved by Burgess.”

---

## 9. Exact successor theorem

The cleanest successor target can now be stated in either of two exactly equivalent coordinates.

### Character coordinate

For every hostile-certified clean repaired top cell, uniformly in its actual composite/squarefree conductor `C`, locally admissible discriminant `\Delta`, inherited shift `h_0` and inherited smooth weight class,

\[
\boxed{
\sum_h W((h-h_0)/C^{1/2})\chi_C(h^2-\Delta)
\ll C^{1/2-\eta+o(1)}
}
\tag{9.1}
\]

for some fixed `\eta>\delta`.

### Kloosterman-square coordinate

Equivalently,

\[
\boxed{
\sum_m
\widehat W(m/C^{1/2})e_C(-mh_0)
S(-\Delta,-\overline4m^2;C)
\ll C^{1-\eta+o(1)}.
}
\tag{9.2}
\]

The theorem must be uniform on the actual repaired packet or be embedded in a stronger weighted cross-conductor/relative-trace theorem that proves the needed fixed-`N` energy bound. Averaging over Goldbach targets is not a substitute.

This is the sharpest theorem target returned by G952.

---

## 10. Finite diagnostics

`outputs/G952/CHECKER.py` verifies exactly on finite odd squarefree examples:

1. for `(3,5)`, `(5,7)`, `(7,11)`, `(5,11)`, all unit `\Delta` and every Fourier frequency `m`,
   \[
   \sum_h\chi_C(h^2-\Delta)e_C(mh)
   =S(-\Delta,-\overline4m^2;C);
   \]
2. the equal-slope fractional-linear identity (5.2) away from its nonunit/root set;
3. on balanced sample semiprimes, the number of factor-cancelling shifts of size one local period is `O(1)`.

The checker is diagnostic only; Sections 3--6 are exact proofs.

---

## 11. Claim classification

| Claim | G952 status |
|---|---|
| G838 full-conductor quadratic trace | frozen proved input |
| G886 discriminant fixed in `r,r'` on a repaired cell | frozen proved input |
| G887 full legal top `Q^{-1}` common-channel restoration | frozen proved input |
| Fourier transform `chi_C(h^2-Delta) -> S(-Delta,-m^2/4;C)` | **NEW PROVED EXACT LEMMA** |
| smooth square-root-length character trace is self-dual to square-root-length square-argument Kloosterman trace | **NEW PROVED EXACT REDUCTION** |
| termwise Weil/completion yields fixed `C^-eta` | **NO / EXACTLY CRITICAL** |
| equal-slope trace is fractional-linear quadratic character away from roots | **PROVED EXACT** |
| balanced semiprime factorization alone gives a polynomial q-vdC shift reservoir | **NO / PROVED STRUCTURAL OBSTRUCTION** |
| ordinary prime-modulus polynomial/form Burgess theorem directly covers actual moving composite trace | **NO DIRECT SOURCE INTERFACE** |
| direct fixed `C^-eta`, `eta>delta`, on the actual repaired packet | **OPEN** |
| equivalent square-argument Kloosterman trace bound `C^(1-eta)` | **OPEN / SHARP SUCCESSOR TARGET** |
| I30 | **OPEN** |
| Goldbach conjecture | **OPEN** |

---

## Bottom line

G952 turns the final I30 one-dimensional character wall into an exact Fourier statement:

\[
\boxed{
\chi_C(h^2-\Delta)
\quad\stackrel{\mathrm{DFT}}{\longleftrightarrow}\quad
S(-\Delta,-\overline4m^2;C).
}
\]

At `H=\sqrt C`, both sides live on the same square-root length. Ordinary completion plus Weil is therefore exactly critical, and the balanced semiprime factorization has no growing divisor-shift A-process depth. The hoped fixed power is neither a missing normalization nor a routine Burgess corollary.

The next theorem must genuinely prove cancellation in a square-root-length **square-argument Kloosterman trace** (equivalently the short shifted quadratic-character autocorrelation), or replace it by a stronger cross-conductor/two-spectrum relative-trace theorem with new transverse arithmetic information.

\[
\boxed{\textbf{I30 remains OPEN. Goldbach remains OPEN.}}
\]
