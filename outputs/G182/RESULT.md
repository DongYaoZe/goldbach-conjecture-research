# G182 RESULT — double-Möbius pre-Cauchy research: no existing post-BC box, but the missing gain is now quantitatively isolated

Date: 2026-08-30  
Durable child: `goldbach-g182-260829`  
Logical session: `s_b548580a12a9a6a02f02f5a6`

## Executive verdict

**Classification:** `proved_lemma` for the normalization/failure calculations below; `refuted` for the naive Conrey/Deshouillers--Iwaniec `4/7` transfer; `conditional` for the proposed double-Möbius theorem and its enlarged phase diagram; **`open`** for an unconditional Route094 enlargement and for Goldbach.

I started from the exact Route088 nonzero Poisson packet, not from a simplified surrogate. After `g=(a,c)` extraction, the primitive fixed-share component is schematically

\[
\mathcal E_g
=\frac{gD}{A}
\sum_{0<|h|\asymp H_g}\nu_h
\sum_{a_0\asymp A/g}\mu(a_0)
\sum_{c_0\asymp C/g}\mu(c_0)
 e\!\left(\frac Ng h\frac{\overline{c_0}}{a_0}\right),
\qquad
H_g\asymp\frac{AC}{gN},
\tag{0.1}
\]

up to the smooth amplitude already certified by G165/G166. Every `h=0` Poisson mode and the exact `d=1` centered atom are retained in the parent ledger; G182 does not delete them.

The central constructive finding is that the most attractive classical way to exploit Möbius **before Cauchy** really does exist in closely related work: Conrey's 1989 `4/7` mollifier argument applies a Vaughan identity to a Möbius coefficient before attaching a Deshouillers--Iwaniec Kloosterman average. Bettin--Chandee themselves note that their arbitrary-coefficient theorem can be non-optimal when extra coefficient information is known.

However, the `4/7` mechanism does **not** transfer to the fixed-Goldbach-target form (0.1). In the generalized Deshouillers--Iwaniec estimate the fixed reciprocal multiplier appears explicitly in a spectral/diagonal term

\[
 h w D^2UV^2.
\]

For the Goldbach numerator one must have `hw` carrying `N/g`. In a symmetric strict-high-high box

\[
A=C=N^t,\qquad H=N^{2t-1},\qquad t>\frac12,
\]

factorizing one Möbius variable by Vaughan as `c=vd`, `V=N^v`, already gives from this one term the fully restored exponent

\[
\boxed{\frac12+t+\frac v4>1.}
\tag{0.2}
\]

Thus **one-sided Vaughan + the existing DI absolute-value theorem fails everywhere in strict high-high**, before any optimistic use of the remaining terms. The tempting formal rectangle `max(alpha,gamma)<4/7` obtained by pretending the fixed multiplier is free is therefore refuted.

I then tried to spend the second Möbius sign as well: factor both long squarefree variables, use CRT/reciprocity, fixed-factor Kloosterman theorems, pre-Poisson progression variance, multiplicative characters, and finite Fourier completion. Every audited current interface hits the same first structural loss: the varying modulus/factor must be put behind an absolute value or a Cauchy step, at which point its Möbius sign has become `L^2` energy. No checked theorem averages the varying high-high modulus/factor **with its Möbius coefficient still live** strongly enough to improve Route094.

So G182 does **not** prove a new unconditional relative-open exponent box outside the certified Bettin--Chandee polygon. It does, however, isolate the exact missing theorem and quantify how little extra pre-Cauchy cancellation would suffice.

Let

\[
 s=\alpha+\gamma,
 \qquad m=\max(\alpha,\gamma),
 \qquad H=N^{s-1}.
\]

Route094's arbitrary-coefficient BC exponents are

\[
E_1=\frac3{20}+\frac7{10}s+\frac14m,
\qquad
E_2=\frac78s+\frac18m,
\tag{0.3}
\]

and its first certified boundary is

\[
14s+5m<17.
\tag{0.4}
\]

A coefficient-sensitive theorem saving merely a fixed power `H^{-delta}` over the **whole** BC right-hand side for the actual double-Möbius coefficients would replace (0.3) by

\[
E_{1,\delta}=E_1-\delta(s-1),
\qquad
E_{2,\delta}=E_2-\delta(s-1),
\tag{0.5}
\]

and certify the explicit larger region

\[
\boxed{(14-20\delta)s+5m<17-20\delta,}
\tag{0.6}
\]
\[
\boxed{(7-8\delta)s+m<8-8\delta.}
\tag{0.7}
\]

On `alpha=gamma=t`, the first boundary becomes

\[
 t<\frac{17-20\delta}{33-40\delta},
\tag{0.8}
\]

which is strictly greater than `17/33` for every sufficiently small fixed `delta>0`. For the benchmark `delta=1/2`, (0.6)--(0.7) become

\[
4s+5m<7,
\qquad 3s+m<4,
\tag{0.9}
\]

and the diagonal reaches

\[
\boxed{t<\frac7{13}},
\tag{0.10}
\]

with the second inequality only imposing `t<4/7`. For example, the full relative-open square

\[
0.520<\alpha,\gamma<0.525
\tag{0.11}
\]

is strictly outside Route094 (`14s+5m>17`) but would be controlled by the conditional `H^{-1/2}` double-Möbius theorem. This is a theorem target, **not** an established estimate.

For the explicit Vaughan--DI route, an equivalent quantitative target is even sharper: with the favorable split of the fixed target `h_DI=1`, `w_DI=N`, a future signed-modulus DI estimate carrying an extra factor `A^{-rho}` would cross the BC endpoint `t_0=17/33` as soon as

\[
\boxed{\rho>\frac{19}{68}.}
\tag{0.12}
\]

The present DI theorem has no such signed-modulus factor (`rho=0`). A square-root gain in the varying Möbius modulus would therefore be more than enough, but no current theorem checked here provides it.

**Goldbach remains open.**

---

## 1. Exact Route088 normalization and the existing boundary

On nonzero Möbius support, put

\[
g=(a,c),\quad a=ga_0,\quad c=gc_0,\quad N=gN_0.
\]

Then `g,a0,c0` are pairwise coprime and

\[
\mu(a)\mu(c)=\mu(a_0)\mu(c_0).
\]

The product equation becomes

\[
a_0b+c_0d=N_0,
\]

so

\[
d\equiv N_0\overline{c_0}\pmod{a_0}.
\]

Poisson in `d` gives exactly

\[
\frac1{a_0}\sum_h
\widehat F_{a_0,c_0}(h/a_0)
 e\!\left(hN_0\frac{\overline{c_0}}{a_0}\right).
\]

In a smooth fixed-additive-share box `AB\asymp CD\asymp N`, the nonzero frequency scale is

\[
H_g\asymp\frac{AC}{gN},
\]

and the Fourier prefactor is `gD/A`. G165/G166 proved that the coupled smooth amplitude can be separated at only polylogarithmic cost and that divisor aggregation over `g|N` does not change the open power region.

At `g=1`, Bettin--Chandee gives (0.3). Route094 records the certified first inequality (0.4), equivalently, if `alpha>=gamma`,

\[
19\alpha+14\gamma<17.
\]

On the diagonal `alpha=gamma=t`, this is exactly

\[
t<17/33.
\]

The whole G182 search is therefore about producing **coefficient-sensitive cancellation before BC has replaced the Möbius sequences by their `L^2` norms**.

---

## 2. Where Bettin--Chandee discards the Möbius information

The primary Bettin--Chandee proof was inspected, not only the theorem statement. Their trilinear form is

\[
\mathcal B(M,N,A)
=
\sum_{a,m,n}\alpha_m\beta_n\nu_a
 e\!\left(\vartheta a\frac{\bar m}{n}\right),
\]

with arbitrary coefficients. The proof starts by Cauchy--Schwarz in one long coefficient variable:

\[
\mathcal B(M,N,A)
\ll \|\alpha\|_2\,\mathcal C_1^{1/2}.
\]

It then amplifies the square and later applies another Cauchy step to a second group of long variables. The final theorem consequently knows the arithmetic coefficients essentially only through `L^2` norms.

For (0.1), either long coefficient may be identified with a Möbius sequence. Therefore:

> **Any genuine double-Möbius improvement must be inserted before the first destructive Cauchy, or must replace a later positive second moment by a theorem that still remembers the signed modulus/factor.**

This observation is the organizing principle for all attempts below.

---

## 3. Vaughan/Conrey is the right architecture -- but the fixed Goldbach multiplier changes the exponent

### 3.1 Why Conrey is genuinely relevant

Conrey's 1989 proof of the classical mollifier length beyond `1/2` contains a Kloosterman-fraction packet with two coefficients carrying Möbius structure. Crucially, he decomposes one Möbius coefficient **before** the Kloosterman Cauchy step by the Vaughan identity generated from

\[
\frac1\zeta
=
\frac1\zeta(1-\zeta M)^2+2M-\zeta M^2,
\qquad
M(s)=\sum_{n\le W}\frac{\mu(n)}{n^s}.
\tag{3.1}
\]

With the classical choice `W=U^{1/4}`, this creates Type-I/II pieces having a useful medium factor and permits a Deshouillers--Iwaniec average over Kloosterman fractions. This is exactly the sort of pre-Cauchy use of `mu` requested in G182.

If one suppresses the fixed multiplier in (0.1), the resulting Conrey-scale arithmetic resembles a `4/7` barrier and would formally reach beyond `17/33`. That formal analogy motivated the detailed audit.

### 3.2 The fixed-multiplier term

The original Deshouillers--Iwaniec lemma controls an average of phases of the form

\[
e\!\left(u\frac{\overline{vd}}c\right).
\]

The standard generalized form with fixed coprime factors `h,f,w` controls

\[
e\!\left(
\frac{uw\,\overline{vd}\,h}{cf}
\right)
\]

with a right-hand side containing

\[
\big[
 fCD(wU+hV)(fC+hV^2)
 +hwD^2UV^2
\big]^{1/4}.
\tag{3.2}
\]

In Goldbach, the reciprocal numerator contains the fixed target `N/g`. After the usual gcd normalization this target must be carried by `hw`; it cannot be declared `O(1)` uniformly in the varying modulus.

This is the point at which the naive Conrey transfer fails.

---

## 4. Explicit one-sided Vaughan--DI failure ledger

It is enough to test the favorable primitive symmetric component

\[
A=C=N^t,\qquad H=N^{2t-1},\qquad t>1/2.
\]

Factor the `c`-Möbius variable in a Type-II piece as

\[
c=vd,\qquad V=N^v,\qquad D_c=N^{t-v}.
\]

Map the generalized DI variables as

\[
C_{DI}=A,\qquad D_{DI}=D_c,\qquad U_{DI}=H,\qquad V_{DI}=V,
\]

with `f=1` and `h_DI w_DI=N`.

The last term in (3.2) is then

\[
h_{DI}w_{DI}D_c^2HV^2
=N\cdot N^{2(t-v)}\cdot N^{2t-1}\cdot N^{2v}
=\boxed{N^{4t}}.
\tag{4.1}
\]

It is independent of how the fixed target is split between `h_DI` and `w_DI`.

The outer `(CDUV)^{1/2}` factor contributes exponent `2t-1/2`, and the Route088 Poisson prefactor contributes `1-2t`. The contribution of (4.1), including the remaining `(U+V)^{1/4}`, is therefore at least

\[
\boxed{
N^{1/2+t+v/4-o(1)}.
}
\tag{4.2}
\]

For every `t>1/2` and every genuine factor length `v>0`, (4.2) is larger than `N` by a fixed power. Hence it cannot be `o(N/log N)`.

This establishes the promised first unavoidable loss:

> **The existing DI absolute-value interface has a fixed-target spectral/diagonal term which destroys the one-sided Möbius gain before the post-BC high-high collar is reached.**

This is a method refutation, not a lower bound for the true arithmetic sum.

---

## 5. Why factorizing both Möbius variables still needs a genuinely new theorem

I next wrote both long squarefree variables in factorized form, schematically

\[
a=rs,\qquad c=vd,
\]

before any Cauchy. Three natural ways to use this were tested.

### 5.1 Put a varying factor into a fixed-factor theorem

Wright-type or generalized DI estimates can benefit from a fixed denominator factor. But here `r` (or `s`) ranges with its Möbius coefficient. Treating every `r` separately and then summing absolute values puts the missing sign outside the theorem. G168 already showed quantitatively that even an unrealistically favorable square-root aggregation of such fixed-factor slices loses the post-BC gain.

Thus factorization alone is not cancellation.

### 5.2 CRT split the reciprocal phase

For `(r,s)=1`, CRT decomposes a reciprocal phase modulo `rs` into reciprocal phases modulo `r` and `s`. The two pieces are still coupled through the same `c` and `h`. The standard operation that decouples them is Cauchy; after squaring, one has a product/lcm modulus family and the outer Möbius coefficient has become energy. This is precisely the G167/G168 post-Cauchy obstruction in another coordinate.

### 5.3 Use Bettin--Chandee separately on factor slices

On one fixed factor slice, the `L^2` norms can shrink. But summing the number of slices restores exactly the lost factor (or, after another Cauchy, restores its square-root). There is no net uniform power improvement unless the theorem itself averages the varying factor with its arithmetic sign.

Therefore a **second Vaughan identity is not by itself an estimate**. The missing ingredient is a signed varying-modulus/factor Kloosterman theorem.

---

## 6. Other pre-Cauchy attempts

### 6.1 Progressions / Möbius Barban--Davenport--Halberstam

Before Poisson, the product equation gives a residue class for one Möbius variable modulo the other. This suggests using Möbius distribution in arithmetic progressions first.

In the root/collar `A\asymp C`, however, a BDH theorem controls a **positive variance**. Attaching it to the outer `mu(a)` by Cauchy discards that sign and restores diagonal-size energy. Existing Möbius BDH/Davenport--Halberstam statements therefore have the wrong signed-modulus shape; they do not improve the full double-Möbius shell.

### 6.2 Multiplicative characters

For fixed `a`, expand the reciprocal phase on `(Z/aZ)^*` in multiplicative characters. The inner sums become twists `sum mu(c)chi(c)`, but the hybrid large sieve over `a\asymp A` pays a conductor term of order `A^2` at `C\asymp A`. Cauchy again turns `mu(a)` into `L^2` energy. No post-BC power remains.

### 6.3 Finite additive Fourier completion + Davenport

The exact unit-group identity

\[
e_a(K\bar c)
=
\frac1a\sum_{r\bmod a}S(K,r;a)e_a(rc)
\tag{6.1}
\]

makes Davenport's arbitrary-logarithmic cancellation for `mu(c)e(rc/a)` available. But summing all `r` by Weil/Parseval costs the complementary square-root/full Fourier energy. This reproduces G168's completion loss. Linear Fourier pseudorandomness of Möbius is not enough by itself.

### 6.4 Reciprocity

\[
e\!\left(K\frac{\bar c}a\right)
=
e\!\left(-K\frac{\bar a}c\right)
 e\!\left(\frac K{ac}\right).
\tag{6.2}
\]

The final factor is a smooth perturbation on a fixed box, while the first factor merely swaps the two Möbius roles. Reciprocity therefore gives symmetry but no extra cancellation.

---

## 7. Current theorem audit after the constructive decompositions

The relevant current interfaces were checked against the exact normalization rather than by headline savings.

1. **Bettin--Chandee:** accepts arbitrary coefficients and is exactly what gives Route094, but its proof Cauchy-squares away the coefficient structure at the start.
2. **Duke--Friedlander--Iwaniec / Deshouillers--Iwaniec:** supply the classical amplification/Kloosterman architecture exploited by Conrey, but the fixed Goldbach numerator enters their generalized bound through the fatal term in (3.2).
3. **Conrey 1989:** demonstrates that Vaughan-before-Cauchy can exploit Möbius in a reciprocal problem, but his parameter environment does not contain the growing fixed Goldbach multiplier in the same way; the `4/7` exponent therefore does not transfer.
4. **Direct Möbius reciprocal/trace-function results** (Deng; Fouvry--Michel; Fouvry--Kowalski--Michel; Korolev; Korolev--Shparlinski; related current trace-function work): as audited in G178 and rechecked here, they are either pointwise/fixed-modulus, prime-modulus, logarithmic-strength, or have fully normalized polygons already inside BC on the strict high-high complete shell. They spend only one Möbius sign.
5. **Pascadi / Blomer--Pascadi 2026:** very strong complete-Kloosterman technology after completion, but G167/G168's exact Cauchy/product-modulus restoration leaves no high-high point below exponent `1` through that interface.
6. **Wright 2026:** useful on thin fixed-factor families, but the generic Route088 denominator has no common nontrivial fixed factor; restoring the varying factor loses the apparent gain.
7. **Dong--Robles--Zeindler 2026:** the current correction removes the originally advertised improvement, so it supplies no missing complete-shell theorem here.
8. **Averaged Chowla/Elliott technology:** Route090/G169 shows that after Cauchy the required four-Möbius second moment needs essentially a full lattice-length power saving, whereas current averaged-correlation theorems give logarithmic/qualitative relative savings and the wrong linked-shift geometry.

I found no current theorem that acts on the complete signed double-Möbius reciprocal form (0.1) before the destructive norm step.

---

## 8. Weakest useful new theorem: coefficient-sensitive BC saving

Define, for smooth dyadic weights,

\[
\mathcal K_\mu(A,C,H;\Theta)
:=
\sum_{h\asymp H}\nu_h
\sum_{a\asymp A}\mu(a)W_A(a/A)
\sum_{\substack{c\asymp C\\(a,c)=1}}
\mu(c)W_C(c/C)
 e\!\left(\Theta h\frac{\bar c}a\right).
\tag{8.1}
\]

Assume the Route088 conductor balance

\[
\frac{|\Theta|H}{AC}\asymp1,
\qquad H\asymp\frac{AC}{N}.
\tag{8.2}
\]

A very economical theorem sufficient to advance the parent route is:

> **Double-Möbius BC gain target.** There exists a fixed `delta>0` such that, on a relative-open high-high collar containing points with `min(alpha,gamma)>1/2`,
> \[
> |\mathcal K_\mu|
> \ll
> H^{-\delta}\,\mathcal B_{BC}(A,C,H;\Theta)\,N^{o(1)},
> \tag{8.3}
> \]
> where `B_BC` is the full arbitrary-coefficient Bettin--Chandee right-hand side with the actual coefficient norms inserted.

It is important that the saving apply to the **whole** BC output, or that corresponding savings be proved for both BC terms. Saving only the first term eventually exposes the second BC term as the next boundary.

Since `H=N^{s-1}`, (8.3) yields (0.6)--(0.7):

\[
(14-20\delta)s+5m<17-20\delta,
\]
\[
(7-8\delta)s+m<8-8\delta.
\]

This is an explicit answer to “how much new cancellation is enough?” Any fixed `delta>0` opens a post-BC diagonal collar. At `delta=1/2`, one gets the clean conditional range (0.9), diagonal `t<7/13`, and the concrete outside-BC box (0.11).

The logically weakest global statement could of course be even more local -- an `N^{-eta}` improvement over BC on any fixed neighborhood of one boundary point would suffice. Equation (8.3) is preferable as a theorem-facing target because it explains *where the gain should come from*: the long frequency `H` exists only after the two high Möbius factors push `AC` past `N`.

---

## 9. A sharper target for the Vaughan--DI architecture

For the explicit construction in Sections 3--4, choose the favorable fixed-target split

\[
h_{DI}=1,\qquad w_{DI}=N.
\]

The first generalized-DI spectral contribution then has normalized exponent

\[
\frac12+\frac54t
\tag{9.1}
\]

on the symmetric line, before any cancellation in the outer varying Möbius modulus.

Suppose a future signed-modulus DI theorem retained that outer `mu(a)` and improved the bound by `A^{-rho}=N^{-rho t}`. To beat exponent `1` at

\[
t_0=17/33,
\]

one needs

\[
\frac12+\left(\frac54-\rho\right)t_0<1,
\]

i.e.

\[
\boxed{\rho>\frac{19}{68}.}
\]

This number is the exact threshold for this particular Vaughan--DI attachment, **not** a universal lower bound on all possible approaches. It is useful because it converts the vague missing phrase “average the varying factor” into a quantitative research specification.

A theorem with square-root cancellation in that signed modulus (`rho=1/2`) would comfortably clear the threshold. Existing DI/Wright/fixed-modulus statements do not provide it.

---

## 10. Claim classification

| Claim | G182 status |
|---|---|
| Exact Route088 reciprocal form and BC exponent ledger | inherited `proved_lemma` (G165/G166/Route094), independently rechecked |
| BC uses only arbitrary-coefficient `L^2` information after an early Cauchy | `literature`, primary proof checked |
| Vaughan-before-Cauchy is a genuine classical way to exploit Möbius in a Kloosterman fraction problem | `literature` (Conrey 1989 + DI architecture) |
| Conrey `4/7` can be transplanted to Goldbach by treating `N/g` as harmless | **`refuted`** |
| Generalized DI contains an explicit fixed-multiplier diagonal/spectral term | `literature`, theorem form checked |
| One-sided Vaughan + existing generalized DI controls any strict high-high symmetric box | **`refuted` as a method** by (4.2) |
| Factorizing both Möbius variables and then summing fixed-factor slices gives a free gain | **`refuted` as a method**; varying-factor aggregation restores the loss |
| Ordinary Möbius BDH / character large sieve / additive completion closes the gap | **`refuted` for the audited norm placements** |
| Current direct Möbius trace/Kloosterman theorems give a complete-shell post-BC box | **no audited match** |
| Current post-Cauchy Pascadi/Blomer--Pascadi/Wright machinery gives such a box | **no**, consistent with G167/G168 |
| Unconditional relative-open G182 box outside Route094 | **`open`; none proved** |
| Conditional `H^{-delta}` double-Möbius improvement enlarges Route094 by (0.6)--(0.8) | **`conditional`, exponent arithmetic proved** |
| `delta=1/2` would reach symmetric `t<7/13` | **`conditional`, exact arithmetic checked** |
| Vaughan--DI signed-modulus threshold at `t=17/33` is `rho>19/68` | **`proved_lemma` for this interface** |
| Goldbach conjecture | **open** |

---

## 11. Primary-source provenance and project sources

Project material read in full or in the exact relevant sections:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G182.md`;
- Routes 082, 084, 088, 089, 090, 091, 092, 093, 094;
- G152, G153, G165, G166, G167, G168, G169, G178.

Primary/current mathematical sources checked for this task include:

- Sandro Bettin and Vorrapan Chandee, *Trilinear forms with Kloosterman fractions*, especially Theorem `thm:boundTri`, Remark `ptrmk`, and the proof's Cauchy/amplification stages; local primary TeX: `outputs/G55/bettin_chandee_primary.tex`.
- W. Duke, J. B. Friedlander and H. Iwaniec, *Bilinear forms with Kloosterman fractions*, Invent. Math. 128 (1997), 23--43.
- J.-M. Deshouillers and H. Iwaniec, *Power mean-values for Dirichlet's polynomials and the Riemann zeta-function, II*, Acta Arith. 43 (1984), 305--312, especially the Kloosterman-average lemma and its later standard fixed-parameter adaptation.
- J. B. Conrey, *More than two fifths of the zeros of the Riemann zeta function are on the critical line*, J. reine angew. Math. 399 (1989), 1--26, especially the Vaughan decomposition before the Kloosterman step.
- É. Fouvry, E. Kowalski and P. Michel, *Algebraic trace functions over the primes*, Duke Math. J. 163 (2014), 1683--1736, together with the Möbius/trace-function interface used in the related literature.
- M. A. Korolev and I. E. Shparlinski, *Sums of algebraic trace functions twisted by arithmetic functions*, Pacific J. Math. 304 (2020), 505--522.
- Alexandru Pascadi, *Non-Abelian Amplification and Bilinear Forms with Kloosterman Sums*, published 2026; and Valentin Blomer--Alexandru Pascadi, 2026 all-moduli work, as normalization cross-checks against the post-Cauchy route.
- Thomas Wright, *Trilinear Kloosterman fractions I: partially fixed moduli and unbalanced convolutions*, arXiv:2604.25177 (2026), for the fixed-factor comparison.
- Anji Dong, Nicolas Robles and Dirk Zeindler, 2026 Kloosterman-fraction preprint in its current corrected status; the originally advertised improved bound is not used.

The detailed failed decompositions and intermediate calculations are preserved in `outputs/G182/TRACE.md`.

No Lean/lake command was used. No push was performed. All G182-owned writes are under `outputs/G182/`.

