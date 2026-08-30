# G285 RESULT — Cauchy generates families, but positive quadraticization exposes the fixed-target atom

Date: 2026-08-30  
Durable child: `goldbach-g285-260830`  
Logical session: `s_fc814bba2a311a53c73233fc`

## Verdict

**Negative certificate, with one reusable partial-region theorem interface.**

Starting from the Route111/117/121 core, Cauchy can indeed manufacture a second variable on genuinely two-dimensional dyadic boxes. The best orientation is Cauchy in the long Möbius divisor: it removes one original Möbius sign and replaces the box by an averaged second moment of two reflected affine Möbius forms.

But this does **not** remove the fixed-target obstruction. Three exact failures occur.

1. **Cauchy over the selector `q` family destroys the only potentially useful signed `c_R(q)` cancellation.** Every positive weighted Cauchy majorant is at least the square of the isolated `q=1` atom.
2. **Cauchy over the `k` family inside `q=1` similarly forces the fixed `k=2` atom.** Route121 identifies that atom with a parity-restricted fixed-target additive two-Möbius correlation.
3. **On that atom the generated family disappears.** Direct Cauchy leaves only positive squarefree energies of linear size, while differencing creates a four-Möbius fixed-target parallelogram correlation rather than an easier one-Möbius progression.

Thus an ordinary Cauchy/large-sieve route which is stable under positive quadraticization cannot close the parent obstruction. The only genuinely promising Cauchy output is a **new averaged fixed-`N` two-affine-Möbius second-moment theorem** on large quotient blocks. No audited theorem currently supplies it, and a uniform version would still contain the localized fixed-slope hard slice.

Goldbach remains **OPEN**.

---

## Averaging source

There are several different sources, with sharply different outcomes.

### 1. Cauchy in the long divisor `a`

For a Route122-type dyadic box
\[
C_{A,B}(N)=\sum_{a\asymp A}\sum_{b\asymp B}
\mu(a)\mu(N-ab)(\log b)W(a,b),
\qquad AB\asymp N,
\]
Cauchy in `a` gives
\[
|C_{A,B}|^2\le A M_a,
\]
with
\[
M_a=\sum_{a\asymp A}
\left|\sum_{b\asymp B}(\log b)\mu(N-ab)W(a,b)\right|^2.
\]
Expanding generates the pair `(b_1,b_2)`, equivalently `h=b_1-b_2`:
\[
M_a=\sum_{b_1,b_2}(\log b_1)(\log b_2)
\sum_a\mu(N-ab_1)\mu(N-ab_2)W_1W_2.
\tag{1}
\]

**Averaging source:** the slope pair `(b_1,b_2)` / difference `h`.

**Sign lost:** the original `mu(a)` factor is completely squared away.

**What remains:** a two-Möbius affine correlation with common fixed intercept `N`.

This is the only tested orientation which genuinely removes one original Möbius sign.

### 2. Cauchy in the short quotient `b`

Cauchy gives
\[
|C_{A,B}|^2\ll B(\log B)^2 M_b,
\]
where
\[
M_b=\sum_{b\asymp B}
\left|\sum_{a\asymp A}\mu(a)\mu(N-ab)W(a,b)\right|^2.
\]
Expansion gives
\[
M_b=\sum_{a_1,a_2}\mu(a_1)\mu(a_2)
\sum_b\mu(N-a_1b)\mu(N-a_2b)W_1W_2.
\tag{2}
\]

**Averaging source:** `(a_1,a_2)` / `h=a_2-a_1`.

**Sign lost:** none of the original two-sign difficulty is removed; instead the outer Möbius sign becomes `mu(a_1)mu(a_2)`.

Grouping by `h` displays the four-sign pattern
\[
\mu(a)\mu(a+h)\mu(N-ab)\mu(N-ab-hb).
\tag{3}
\]

### 3. Cauchy in `q` or `k`

The family exists, but positive quadraticization destroys its signs and forces individual atoms. This is an exact no-go, proved below.

### 4. Differencing the fixed atom

The generated variable is a shift `h`, but it comes with four Möbius factors. The target remains fixed.

---

## Fixed-N audit

Fixing `N` is never neutralized.

- In (1), the two forms are `N-ab_1` and `N-ab_2`; they have the same fixed intercept `N`. Writing `h=b_1-b_2` makes the separation `ah`, so the shift itself varies with the summation variable `a`.
- In (2), the reflected forms again share fixed `N`; regrouping by `h=a_2-a_1` produces (3), still tied to `N`.
- Cauchy over `q` cannot average away `q=1`: the positive quadratic majorant literally dominates that atom.
- Cauchy over `k` cannot average away `k=2` for the same reason.
- The `k=2` slice has no remaining slope/modulus family. Differencing creates a four-Möbius correlation at the same fixed target `N/2`.
- Cauchy after the Route117 additive-share reassembly simply removes the reflected `mu(y)` sign and leaves an `L^2` energy; it generates no independent target average.

A theorem that averages `N` itself would answer an almost-all-target problem, not the required every-fixed-even-`N` problem, unless an additional argument recovers every target. No such recovery is obtained here.

---

## Quantitative ledger

Let
\[
L=\log N,
\qquad
A\gtrsim N^{1/2}L^{-B_0},
\qquad
B\lesssim N^{1/2}L^{B_0},
\qquad AB\asymp N.
\]
The target is
\[
o(N/L).
\]

### Cauchy in `a`

From `|C|^2\le A M_a`, the target requires
\[
\boxed{
M_a=o\!\left(\frac{N^2}{A L^2}\right)
=o\!\left(\frac{A B^2}{L^2}\right).
}
\tag{4}
\]
The crude weighted scale is
\[
M_a\ll A B^2(\log B)^2.
\]
So termwise control misses (4) by the factor
\[
L^2(\log B)^2.
\]

A square-root-size second moment
\[
M_a\ll AB(\log B)^2L^{-K}
\tag{5}
\]
would imply
\[
\boxed{
|C_{A,B}|\ll
\frac{N\log B}{\sqrt B\,L^{K/2}}.
}
\tag{6}
\]
Hence (5) would close every region satisfying
\[
\boxed{
B L^K\gg L^2(\log B)^2.
}
\tag{7}
\]
For `K=0`, this is roughly `B\gg L^2(\log B)^2`.

Equation (5) is therefore a useful **partial-region theorem interface**. It is not proved here.

### Cauchy in `b`

Since `\sum_{b\asymp B}(\log b)^2\ll B(\log B)^2`, the target requires
\[
\boxed{
M_b=o\!\left(
\frac{N^2}{B(\log B)^2L^2}
\right)
=o\!\left(
\frac{A^2B}{(\log B)^2L^2}
\right).
}
\tag{8}
\]
A random-scale estimate
\[
M_b\ll AB L^{-K}
\tag{9}
\]
would give
\[
\boxed{
|C_{A,B}|\ll
\frac{N\log B}{\sqrt A\,L^{K/2}},
}
\tag{10}
\]
which is much smaller than `N/L` throughout the square-root-collar range.

But (9) is not an easier progression theorem: for a singleton `b` block, `M_b` is exactly the square of one fixed-target affine two-Möbius correlation.

### Why ordinary large-sieve intuition does not finish (4)

After Cauchy in `a`, each inner sum is a Möbius sum on the progression
\[
n\equiv N\pmod a
\]
with only about `B` points. But the surviving Route111 range has `a` at or beyond the classical Möbius-BV collar. The project’s audited all-residue maximal Möbius-BV theorem already removed the range where that one-Möbius progression estimate applies. Beyond the collar, mere orthogonality/positive energy does not provide the missing logarithmic cancellation; one needs arithmetic cancellation in the two-affine second moment (1).

---

## Exact Cauchy atom barrier

### Reusable lemma 1 — positive quadraticization forces every atom

Let
\[
T=\sum_{j\in J}c_jT_j,
\]
and let `w_j>0`. The usual weighted Cauchy inequality gives
\[
|T|^2\le
Q_w:=
\left(\sum_j|c_j|w_j\right)
\left(\sum_j|c_j|\frac{|T_j|^2}{w_j}\right).
\]
For every fixed `j_0`,
\[
\boxed{
Q_w\ge |c_{j_0}T_{j_0}|^2.
}
\tag{11}
\]
Indeed the first positive factor contains `|c_{j_0}|w_{j_0}` and the second contains `|c_{j_0}||T_{j_0}|^2/w_{j_0}`.

Thus Cauchy over a signed family cannot exploit cancellation between a hard atom and the rest: any successful bound for the Cauchy majorant must already control each atom separately at the same scale.

### Application to selector `q`

Route118/121 gives
\[
\mathcal P_R(N)=\sum_q c_R(q)T_q(N),
\qquad c_R(1)=1,
\]
with no support for `2\le q\le R`.

By (11), **every** positive weighted Cauchy majorant in `q` satisfies
\[
\boxed{Q_q\ge |T_1(N)|^2.}
\tag{12}
\]
So Cauchy destroys the signed `c_R(q)` cancellation (including the Route120 reciprocal zero moment) and collapses to the `q=1` hard core.

### Application to `k`

Inside `q=1`, write
\[
T_1=\sum_{k\ge2}(\log k)U_k.
\]
Then for every positive weighted Cauchy majorant,
\[
\boxed{Q_k\ge (\log2)^2|U_2|^2.}
\tag{13}
\]
Thus Cauchy over `k` forces the fixed `k=2` slice.

This atom lemma is stronger than merely saying a localization-uniform theorem contains the atom: **the Cauchy majorant itself** contains it positively.

---

## The fixed `k=2` slice: direct Cauchy is quantitatively too weak

Route121 gives, after the q=1 collar,
\[
U_2= -\sum_{D<d<M}
\mu(d)\mu(M-d)1_{M-d\text{ odd}},
\qquad M=N/2,
\qquad D=N^{1/2}L^{-B}.
\tag{14}
\]

Direct Cauchy yields
\[
|U_2|\le E_1^{1/2}E_2^{1/2},
\]
where
\[
E_1=\sum_{D<d<M}\mu^2(d),
\qquad
E_2=\sum_{0<y<M-D\atop y\text{ odd}}\mu^2(y).
\]

Both energies are `\gg N` by elementary square-divisibility counting.

For `E_1`, every nonsquarefree integer is divisible by `p^2` for some prime `p`, hence
\[
\#\{n\le M:\mu^2(n)=1\}
\ge M\left(1-\sum_p p^{-2}\right)
\ge \left(2-\frac{\pi^2}{6}\right)M.
\]
Since `D=o(M)`, this gives `E_1\gg N`.

For `E_2`, among odd integers the bad ones are divisible by `p^2` for an odd prime `p`, so
\[
E_2\ge
\frac{M-D}{2}
\left(1-\sum_{p\ge3}p^{-2}\right)
-O(\sqrt N).
\]
Using
\[
\sum_{p\ge3}p^{-2}
\le\sum_{n\ge3}n^{-2}
=\frac{\pi^2}{6}-\frac54<1,
\]
we again get `E_2\gg N`.

Therefore the **right-hand side produced by direct Cauchy is itself of order at least `N`**. It cannot certify `o(N/L)`. This does not prove the signed correlation is large; it quantifies exactly how much sign information direct Cauchy has discarded.

If one then squares/differences to recover cancellation, the correlations become
\[
\boxed{
\mu(d)\mu(d+h)\mu(M-d)\mu(M-d-h),
}
\tag{15}
\]
a four-Möbius fixed-target parallelogram. The new shift `h` is obtained only by doubling the multiplicative-sign complexity.

---

## Is the generated second moment easier than fixed-target Chowla?

| Cauchy / dispersion variable | generated family | sign information lost | resulting hard object | easier? |
|---|---|---|---|---|
| long `a` | `(b_1,b_2)` / `h` | `mu(a)` removed | averaged `mu(N-ab_1)mu(N-ab_2)` at fixed `N` | **possibly on large `B`, but no current theorem; still fixed-N** |
| short `b` | `(a_1,a_2)` / `h` | none; outer sign doubles | four-sign pattern (3) after regrouping | **no; structurally harder** |
| selector `q` | q-family | signed `c_R(q)` cancellation destroyed | positive majorant contains `q=1` | **no; exact atom barrier** |
| `k` inside q=1 | k-family | cross-k cancellation destroyed | positive majorant contains `k=2` | **no; exact atom barrier** |
| direct `k=2` Cauchy | none | both Möbius signs replaced by energies | linear-size squarefree energies | **no** |
| differencing `k=2` | shift `h` | none, but order doubles | four-Möbius parallelogram (15) | **no** |
| additive share `x` | none | reflected `mu(y)` erased | `L^2` coefficient energy | **no** |

The only nontrivial “maybe easier” output is (1), because one Möbius sign is genuinely removed and the new pair `(b_1,b_2)` is averaged. But this is still not a one-variable BV/large-sieve theorem, and it vanishes as an averaging source on the fixed-slope atom.

---

## Primary-source ledger

**No external theorem is used to prove the G285 negative certificate.** Therefore there is no external primary-source theorem whose hypotheses need to be imported here.

Project inputs read and used:

1. `PARENT_ROUTE_111_centered_Mobius_BV_square_root_collar.md`: exact affine residual after the square-root Möbius-BV collar and the fixed-target two-Möbius form.
2. `PARENT_ROUTE_117_affine_two_Mobius_TypeII_core.md`: exact reassembly and warning that highly unbalanced slices, including small fixed slopes, survive.
3. `PARENT_ROUTE_118_selector_compression_and_two_sign_TypeII_target.md`: `c_R(1)=1`, support gap, and selector-weighted two-sign residual.
4. `PARENT_ROUTE_120_selector_zero_moment_but_first_log_moment_revives.md`: signed `q` cancellation exists at the coefficient level, hence Cauchy over `q` would discard potentially relevant structure.
5. `PARENT_ROUTE_121_q1_selector_projection_and_centered_core_unification.md`: isolated `q=1` atom and explicit `k=2` fixed-target two-Möbius diagnostic.
6. `PARENT_ROUTE_122_quantitative_polynomial_uniformity_near_miss.md`: dyadic core `C_{A,B}(N)` and fixed-`N` theorem-interface warning.

All additional estimates in this RESULT are Cauchy identities, exact square expansions, or elementary square-divisibility union bounds proved here.

---

## Reusable statement

### Reusable no-go

> **Cauchy atom no-go for the centered selector core.**  
> Let the Route118 residual be decomposed as `sum_q c_R(q)T_q` with `c_R(1)=1`. Any proof step that applies positive weighted Cauchy across `q` produces a quadratic majorant at least `|T_1|^2`. If it then applies positive weighted Cauchy across the `k` decomposition of `T_1`, the majorant is at least `(log 2)^2|U_2|^2`, where `U_2` is the fixed-target parity-restricted two-Möbius correlation (14). Direct Cauchy on `U_2` has only linear-size positive squarefree energies and therefore cannot yield `o(N/log N)`; differencing produces the four-Möbius fixed-target correlation (15). Hence Cauchy/large-sieve quadraticization over the selector/slope families cannot close the centered core without a genuinely new fixed-target correlation theorem.

### Reusable positive interface

> **Large-quotient second-moment interface.**  
> For a dyadic box with `AB\asymp N`, a bound
> \[
> M_a\ll AB(\log B)^2L^{-K}
> \]
> for the Cauchy-in-`a` moment (1) yields
> \[
> |C_{A,B}(N)|\ll N(\log B)/(\sqrt B\,L^{K/2}).
> \]
> Thus it suffices on any region where `B L^K\gg L^2(\log B)^2`. This would be a real partial-region gain because one original Möbius sign has been removed. The missing theorem is nevertheless an averaged **fixed-target two-affine-Möbius** estimate, not an ordinary one-Möbius large-sieve bound.

---

## Goldbach

**OPEN.** G285 proves no Goldbach closure and introduces no unverified assumption as a theorem. Its contribution is a negative method certificate plus a precise second-moment interface for any future attempt to exploit Cauchy-generated averaging.
