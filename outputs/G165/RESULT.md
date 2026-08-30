# G165 RESULT — Route088 Poisson→Bettin–Chandee interface survives on the smooth macroscopic interior, with two repairs

Date: 2026-08-29  
Durable child: `goldbach-g165-260829`  
Logical session: `s_08fe06870e27a632bf9470ff`

## Executive verdict

**PARTIAL POSITIVE / NO GOLDBACH CLOSURE.** I independently re-derived the Route086/088 local Poisson transform and checked the primary Bettin–Chandee theorem. The central reciprocal-phase mechanism is real: after fixing the exact gcd `g=(a,c)`, Poisson summation in `d` produces the phase

\[
 e\!\left(\frac{N}{g}\,h\frac{\overline{c_0}}{a_0}\right),
 \qquad a=ga_0,\quad c=gc_0,
\]

with `(a0,c0)=1`, exactly of Bettin–Chandee type. On a smooth **macroscopic interior** box, where both additive products are fixed positive fractions of `N`, all simultaneous `b,d` cutoffs and logarithms can be retained at only `log^{O(1)}N` cost by multivariable partial summation (equivalently Mellin/Fourier separation), and the extra Fourier phase can be handled by Bettin–Chandee Remark `ptrmk` without a power loss.

For `g=1`, the direct trilinear Bettin–Chandee bound gives exactly

\[
E_1(\alpha,\gamma)
=\frac3{20}+\frac7{10}(\alpha+\gamma)
 +\frac14\max(\alpha,\gamma),
\]
\[
E_2(\alpha,\gamma)
=\frac78(\alpha+\gamma)
 +\frac18\max(\alpha,\gamma),
\]

for `A=N^alpha`, `C=N^gamma`. Hence Route088's advertised checks are correct:

\[
E_1(1/2,1/2)=\frac{39}{40},\qquad
E_2(1/2,1/2)=\frac{15}{16};
\]

on the product root `alpha+gamma=1`, the first term is nontrivial exactly for

\[
\boxed{\frac25<\alpha,\gamma<\frac35};
\]

and on the symmetric line `alpha=gamma=t`, the limiting first term is nontrivial for

\[
\boxed{t<\frac{17}{33}}.
\]

However, two repairs are necessary.

1. **Short-frequency repair.** Route088 writes `H\asymp AC/(gN)` as though a dyadic Bettin–Chandee `h`-range of that cardinality always exists. When `H<1`, this is false: one must either use the smooth Fourier tail directly, or apply Bettin–Chandee to the actual first block with
   \[
   H_*:=\max(1,H).
   \]
   On the root `AC\asymp N`, this weakens the displayed `g`-decay for fixed `g>1`, but does **not** change any exponent of `N`; the divisor aggregation is still `N^{o(1)}` and is absorbed by the fixed power saving. If `AC\le N^{1-\delta}`, the first nonzero Fourier mode is already at frequency `\gg N^\delta`, and repeated integration by parts gives arbitrary fixed power saving in the smooth interior.

2. **Determinant-corollary sign repair.** Bettin–Chandee Corollary `c1` is printed for
   \[
   m_1n_2-m_2n_1=\Delta
   \]
   with all four variables in positive dyadic intervals. The substitution turning `ab+cd=N` into that determinant equation requires a negative variable. I did not find a printed plus-sign version in the cited primary statement. Therefore Route088's determinant-corollary route is **not certified as written without an explicit sign-extension argument**. Its error exponent is arithmetically correct if that extension is supplied, but this fallback is unnecessary: the direct Poisson→trilinear Bettin–Chandee argument already proves the interior off-zero estimate.

The zero Poisson mode is a genuine local density/main term and must be kept. It agrees algebraically with the density main that the determinant calculation would produce after gcd extraction, but its **global** recombination to Route085/G151 is not proved by Bettin–Chandee and must remain in the existing main-term ledger.

Thus Route088 is a genuine new **interior off-zero estimate**, not a global closure theorem. The `d=1` centered atom, fixed/small `d` boundary strips (including G162's `d=3` survivor), additive endpoint boxes, and any boxes outside the certified exponent region remain untouched. Goldbach remains open.

---

## 1. Exact localized object and gcd extraction

Take a smooth Route086 box on the `d>1` part,

\[
\mathcal S(A,B,C,D)
=
\sum_{ab+cd=N}
 \mu(a)\mu(c)\log b\log d\,
 W_A(a/A)W_B(b/B)W_C(c/C)W_D(d/D),
\tag{1.1}
\]

where the weights are fixed `C_c^\infty` functions supported in positive dyadic intervals. The exceptional `d=1` atom is excluded here and restored in Section 10.

Because `mu(a)mu(c)` vanishes unless both `a,c` are squarefree, write

\[
g=(a,c),\qquad a=ga_0,\qquad c=gc_0.
\]

Then `g,a0,c0` are pairwise coprime, `g` is squarefree, and

\[
\mu(a)\mu(c)
=\mu(g)^2\mu(a_0)\mu(c_0)
=\boxed{\mu(a_0)\mu(c_0)}.
\tag{1.2}
\]

A solution exists only if `g|N`. Writing `N0=N/g`, the equation is

\[
a_0b+c_0d=N_0.
\tag{1.3}
\]

Since `(a0,c0)=1`,

\[
\boxed{d\equiv N_0\overline{c_0}\pmod{a_0}}.
\tag{1.4}
\]

If `d_*` is any fixed representative of this residue class, every exact lattice point is

\[
d=d_*+a_0k,
\qquad
b=\frac{N_0-c_0d_*}{a_0}-c_0k.
\tag{1.5}
\]

For sharp intervals, the admissible `k` are the exact intersection of the two corresponding floor/ceiling intervals. For the smooth partition used here, there is no floor error: extending the weight by zero to `R` encodes the same endpoints exactly.

---

## 2. Exact Poisson formula and the simultaneous `b,d` cutoff

For fixed `(g,a0,c0)`, define

\[
F_{a_0,c_0}(x)
:=W_D(x/D)
 W_B\!\left(\frac{N_0-c_0x}{a_0B}\right)
 \log\!\left(\frac{N_0-c_0x}{a_0}\right)
 \log x.
\tag{2.1}
\]

The second weight is not optional: it is the exact simultaneous `b` cutoff. With the Fourier convention

\[
\widehat F(\xi)=\int_{\mathbb R}F(x)e(-\xi x)\,dx,
\]

Poisson on the residue class (1.4) gives the exact identity

\[
\boxed{
\sum_{d\equiv N_0\bar c_0\,(a_0)}F_{a_0,c_0}(d)
=
\frac1{a_0}\sum_{h\in\mathbb Z}
\widehat F_{a_0,c_0}(h/a_0)
 e\!\left(\frac{hN_0\bar c_0}{a_0}\right).
}
\tag{2.2}
\]

There is no deleted quotient, no changed residue, and no sign change.

The true spatial variation length is not literally always `D`. Differentiating both smooth factors shows

\[
L_{\rm eff}^{-1}
\asymp D^{-1}+\frac{c_0}{a_0B},
\qquad
L_{\rm eff}
\asymp
\left(D^{-1}+\frac{c_0}{a_0B}\right)^{-1}.
\tag{2.3}
\]

Thus the true Fourier scale is

\[
H_{\rm eff}\asymp \frac{a_0}{L_{\rm eff}}.
\tag{2.4}
\]

On the intended macroscopic interior, `AB\asymp N` and `CD\asymp N` with both products bounded away from `0` and `N` as fixed fractions, so

\[
\frac{a_0B}{c_0}\asymp D,
\quad
L_{\rm eff}\asymp D,
\quad
H_0:=\frac{a_0}{D}\asymp\frac{A}{gD}\asymp\frac{AC}{gN}.
\tag{2.5}
\]

This is the precise regime in which Route088's displayed `H` is valid up to constants.

Repeated integration by parts gives, for every fixed `J`,

\[
\widehat F(h/a_0)
\ll_J D(\log N)^2
 \left(1+\frac{|h|D}{a_0}\right)^{-J}
\tag{2.6}
\]

in the smooth interior.

---

## 3. Zero frequency: exact local density main

The `h=0` term is

\[
\boxed{
\mathcal M_g
=
\sum_{a_0,c_0}
\mu(a_0)\mu(c_0)W_A(ga_0/A)W_C(gc_0/C)
\frac1{a_0}
\int_{\mathbb R}F_{a_0,c_0}(x)\,dx.
}
\tag{3.1}
\]

It is not an error term. Returning to `a=ga0,c=gc0`, its lattice-density factor is

\[
\frac1{a_0}=\frac ga.
\tag{3.2}
\]

Equivalently, if one uses the product coordinate `X=cd`, then

\[
\frac{(a,c)}{ac}\,dX
=\frac g{ac}\,c\,dd
=\frac ga\,dd,
\tag{3.3}
\]

which is exactly the same density factor. Thus the Poisson zero mode is algebraically compatible with the main term occurring in determinant-equation treatments.

What is **not** proved locally is that an individual box main equals the global Route085 major. Routes076/080/083/G151 explicitly forbid such a sectorwise deletion. All `M_g` must remain in the ledger and be recombined only after the whole relevant partition is restored.

---

## 4. Nonzero phase and exact Bettin–Chandee variables

For `h != 0`, the reciprocal phase in (2.2) is

\[
 e\!\left(N_0 h\frac{\bar c_0}{a_0}\right).
\tag{4.1}
\]

For fixed `g`, the Bettin–Chandee variables are therefore

\[
\boxed{
 x=|h|,\qquad m=c_0,\qquad n=a_0,
\qquad \vartheta=\operatorname{sgn}(h)\frac Ng.
}
\tag{4.2}
\]

The theorem's coprimality hypothesis `(m,n)=1` is exactly `(c0,a0)=1`; no extra gcd deletion is needed. The Möbius factors, smooth `a,c` weights, and conditions `(a0,g)=(c0,g)=1` are allowed arbitrary coefficients in the two theorem slots.

With

\[
M\asymp C/g,\qquad
N_1\asymp A/g,\qquad
H\asymp A/(gD),
\tag{4.3}
\]

the primary Bettin–Chandee conductor is

\[
1+\frac{|\vartheta|H}{MN_1}
\asymp
1+\frac{N}{CD}
\asymp 1
\tag{4.4}
\]

on the macroscopic interior. Thus there is no hidden conductor power.

---

## 5. Why the coupled amplitude is legal

A point omitted in the short Route088 sketch is that `hat F(h/a0)` depends simultaneously on `a0,c0,h`. This dependence is not an arbitrary three-variable coefficient.

Put `x=Dy`, `a0=(A/g)u`, `c0=(C/g)v`. Then

\[
\frac bB
=
\frac{N/(AB)-(CD/AB)vy}{u}.
\tag{5.1}
\]

On a fixed interior box, `u,v,y` range in compact sets and the ratios `N/(AB)` and `CD/(AB)` are `asymp 1`. All derivatives of the cutoff/logarithm amplitude in `u,v` are therefore `log^{O(1)}N` on their natural scales.

There are two equivalent legal routes.

### 5.1 Partial summation / Fourier separation

On every dyadic `h` block, normalize `h=H_j z`. The resulting amplitude is smooth in `(u,v,z)` on a fixed compact set. A three-variable Fourier/Mellin expansion, or repeated Abel summation, separates it into admissible one-variable coefficients with total `L^1` transform `log^{O(1)}N`. For `H_j` above the natural scale, (2.6) supplies arbitrary polynomial decay, so summing all dyadic frequency blocks costs only `log^{O(1)}N`.

### 5.2 Direct use of Bettin–Chandee Remark `ptrmk`

Before carrying out the `y` integral, the additional Fourier phase is

\[
f_h(c_0,a_0)=-\frac{hDy}{a_0}.
\tag{5.2}
\]

Its `c0` derivative is zero and its `a0` derivative is `asymp |h|D/a0^2`. In the notation of the primary remark this is admissible with

\[
X\asymp |h|D(C/g).
\tag{5.3}
\]

For the natural block `|h|\ll A/(gD)`,

\[
X\ll \frac{AC}{g^2}\,N^{o(1)}\asymp MN_1N^{o(1)},
\tag{5.4}
\]

so the perturbed conductor remains `N^{o(1)}`. The remaining coupled smooth amplitude is removed by two-dimensional partial summation at only `log^{O(1)}N` cost.

Therefore the simultaneous `b,d` cutoffs and the two logarithms do **not** destroy the Bettin–Chandee saving on a smooth interior box.

---

## 6. Primary Bettin–Chandee bound and the `g=1` exponents

The primary theorem is

\[
\mathcal B(M,N_1,H)
\ll
\|\alpha\|_2\|\beta\|_2\|\nu\|_2
\left(1+\frac{|\vartheta|H}{MN_1}\right)^{1/2}
\]
\[
\times\left[
(HMN_1)^{7/20+\varepsilon}(M+N_1)^{1/4}
+(HMN_1)^{3/8+\varepsilon}(HN_1+HM)^{1/8}
\right].
\tag{6.1}
\]

The Poisson prefactor is `D/a0\asymp gD/A`. On the natural long-frequency regime `H0=A/(gD)>=1`, the coefficient norms are

\[
\|\mu(c_0)\|_2\ll(C/g)^{1/2},\quad
\|\mu(a_0)\|_2\ll(A/g)^{1/2},\quad
\|1_{h\asymp H_0}\|_2\ll H_0^{1/2}.
\tag{6.2}
\]

Writing `Y=CD\asymp N`, a direct substitution gives for fixed `g`

\[
\boxed{
\mathcal E_{g,1}
\ll N^\varepsilon(\log N)^{O(1)}
Y^{3/20}(AC)^{7/10}(A+C)^{1/4}g^{-9/5},
}
\tag{6.3}
\]

and

\[
\boxed{
\mathcal E_{g,2}
\ll N^\varepsilon(\log N)^{O(1)}
(AC)^{7/8}(A+C)^{1/8}g^{-15/8}.
}
\tag{6.4}
\]

For `g=1`, `Y\asymp N`, `A=N^alpha`, `C=N^gamma`, this is precisely

\[
E_1
=\frac3{20}+\frac7{10}(\alpha+\gamma)
+\frac14\max(\alpha,\gamma),
\tag{6.5}
\]

\[
E_2
=\frac78(\alpha+\gamma)
+\frac18\max(\alpha,\gamma).
\tag{6.6}
\]

---

## 7. Independent exponent audit

### 7.1 Central box

At `alpha=gamma=1/2`,

\[
E_1=\frac3{20}+\frac7{10}+\frac18
=\boxed{\frac{39}{40}},
\]

\[
E_2=\frac78+\frac1{16}
=\boxed{\frac{15}{16}}.
\tag{7.1}
\]

So the central off-zero error has a genuine `N^{-1/40+epsilon}` power margin before polylogarithmic aggregation.

### 7.2 Product root `alpha+gamma=1`

Assume `alpha>=gamma`. Then

\[
E_1=\frac{17}{20}+\frac\alpha4<1
\iff \alpha<\frac35.
\tag{7.2}
\]

By symmetry `gamma<3/5`; together with `alpha+gamma=1`,

\[
\boxed{2/5<\alpha,\gamma<3/5}.
\tag{7.3}
\]

The second Bettin–Chandee term is weaker on this root near the boundary.

### 7.3 Symmetric line

For `alpha=gamma=t`,

\[
E_1=\frac3{20}+\frac{33}{20}t<1
\iff
\boxed{t<17/33}.
\tag{7.4}
\]

The second term only requires `t<8/15`, hence (7.4) is limiting.

These three Route088 numerical claims are correct.

---

## 8. The short-`H` repair and aggregation over `g|N`

The formula `H0=A/(gD)` can be smaller than `1`. A dyadic sequence of length `H0<1` does not exist, so inserting `sqrt(H0)` into (6.2) is invalid.

Define

\[
H_*:=\max(1,H_0).
\tag{8.1}
\]

If `H0<=N^{-delta}`, (2.6) makes every `h != 0` an arbitrarily small Fourier tail after choosing enough integrations by parts. This covers every fixed-power interior region `alpha+gamma<1` with a fixed gap.

The delicate case is `H0\asymp1/g`, e.g. the product root. For the actual first `h` block `H_*=1`, Bettin–Chandee gives instead

\[
\mathcal E^{<1}_{g,1}
\ll
N^\varepsilon L^{O(1)}
Y(AC)^{-3/20}(A+C)^{1/4}
 g^{-19/20}
\left(1+\frac{gN}{AC}\right)^{1/2},
\tag{8.2}
\]

\[
\mathcal E^{<1}_{g,2}
\ll
N^\varepsilon L^{O(1)}
Y(AC)^{-1/8}(A+C)^{1/8}
 g^{-7/8}
\left(1+\frac{gN}{AC}\right)^{1/2}.
\tag{8.3}
\]

On `AC\asymp N`, these have the **same `N` exponents** (6.5)–(6.6); only the `g` decay weakens to `g^{-9/20}` and `g^{-3/8}` for large fixed `g`. Consequently

\[
\sum_{g|N}g^{-9/20},\quad
\sum_{g|N}g^{-3/8}
\ll_\varepsilon N^\varepsilon,
\tag{8.4}
\]

which is harmless inside any fixed open power-saving region.

If `AC>N` by a fixed power, split at

\[
G:=AC/Y.
\tag{8.5}
\]

For `g<=G`, use (6.3)–(6.4). For `g>G`, use (8.2)–(8.3); the lower bound `g>G` gives an additional negative power of `G`, so this tail is no worse in `N` than the `g=1` term. Thus the `g` aggregation does not shrink the stated open exponent region.

This is the main quantitative correction to Route088.

---

## 9. Determinant Corollary `c1`: arithmetic right, sign interface not certified

Bettin–Chandee Corollary `c1` states an asymptotic for

\[
m_1n_2-m_2n_1=\Delta
\tag{9.1}
\]

with `m1,m2,n1,n2` all in positive dyadic intervals, with error

\[
O\!\left(
(\eta R)^{3/2}\|\alpha\|_2\|\beta\|_2
(N_1N_2)^{7/20}(N_1+N_2)^{1/4+\varepsilon}
(M_1M_2)^\varepsilon
\right).
\tag{9.2}
\]

If a valid plus-sign extension is supplied and one maps the two arbitrary coefficients to `a,c`, the resulting arithmetic error is

\[
\boxed{(AC)^{17/20}(A+C)^{1/4}N^{o(1)}}
\tag{9.3}
\]

in the balanced macroscopic geometry. This has central exponent `39/40`; on `alpha+gamma=1` it again gives the open root `(2/5,3/5)`; on `alpha=gamma=t` it gives `t<20/39`, slightly weaker than the direct trilinear `17/33`.

But the printed corollary does **not** itself cover `ab+cd=N` with all variables positive. Converting the plus sign to (9.1) requires reflecting one variable to a negative interval. The proof in the Bettin–Chandee source says it proceeds as DFI's determinant argument, but the cited statement still has positive supports. Therefore (9.3) is a valid **conditional fallback calculation**, not a theorem application certified from the printed corollary alone.

The direct Poisson route of Sections 2–8 does not need this extension.

---

## 10. Boundary and exceptional packets

The certified interior estimate must not be advertised as a complete Route086 estimate.

- **`b=1`:** vanishes exactly because `log 1=0`.
- **`d=1`:** is not part of the `log d` interior. Since `G_N(1)=S(N)`, it is exactly the centered Möbius atom `S(N)C_mu(N)` in Route086 and remains in the Route085/G151 coupled problem.
- **Fixed/small `d>1`:** the macroscopic `D` Poisson/BC argument does not apply. G162's fixed odd `d=3` correlation remains a certified survivor of the currently audited theorem set.
- **Additive endpoints:** if one product is not a fixed positive fraction of `N`, then `L_eff` need not be `asymp D` and the conductor/shape must be recomputed. No endpoint theorem is claimed here.
- **Sharp partitions:** Route088's power saving is safely stated after a smooth dyadic partition. Sharp cutoffs can be recovered only with the usual boundary bookkeeping; no free zero-error replacement was used here.
- **Proper prime powers:** Route086's von Mangoldt convolution identity already includes them. When translating back to prime-only Goldbach representations, the standard global proper-prime-power correction remains `N^{1/2}log^{O(1)}N`, negligible relative to `N/log N`; it must not be silently subtracted from a local main.
- **Nonprimitive/gcd states:** no coprime `(a,c)=1` assumption was imposed globally. The exact `g|N` decomposition above retains all such states and shows their off-zero sum is harmless inside the open BC region.

---

## 11. What is now actually certified

A defensible theorem extracted from Route088 is the following.

> **Smooth interior reciprocal-phase lemma.** Fix a compact macroscopic additive geometry in which `AB` and `CD` are positive fixed fractions of `N`, and smooth dyadic weights of bounded derivative complexity. On the `d>1` part of Route086, after subtracting the exact Poisson zero mode, the nonzero modes are `o(N/log N)` throughout every fixed open exponent region where
> \[
> E_1<1,\qquad E_2<1,
> \]
> with `E1,E2` as in (6.5)–(6.6), after the short-frequency convention `H_*=max(1,H0)` and summation over `g|N`. If `alpha+gamma<1` by a fixed amount, smooth Fourier decay is already stronger. In particular the central box, the product-root strip `2/5<alpha,gamma<3/5`, and the symmetric range `t<17/33` are certified.

This is a genuine theorem-facing gain over the old phase-blind treatment.

It is **not** a proof of Route085/G151's full minor target because the zero modes, small-`d` boundary, endpoint geometry, and exponent boxes outside the BC region remain. Route086 remains globally equivalent to the centered binary problem. Goldbach remains open.

---

## 12. Primary-source audit

Primary materials checked:

1. **Bettin–Chandee**, local source `literature/bettin_chandee_1502.00769_source` (gzip-compressed TeX), especially Theorem `thm:boundTri`, Remark `ptrmk`, Corollary `c1`, and Section `Proof of Corollary c1`.
   - The theorem has exactly the two exponents `7/20` and `3/8`, arbitrary `L2` coefficient slots, and conductor `(1+|vartheta|A/(MN))^{1/2}`.
   - Remark `ptrmk` explicitly permits a smooth phase perturbation at the cost of replacing the conductor numerator by `|vartheta|A+X`.
   - Corollary `c1` is explicitly a **difference** determinant equation with positive dyadic supports.
2. **Duke–Friedlander–Iwaniec**, *Bilinear forms with Kloosterman fractions*, Invent. Math. 128 (1997), 23–43, primary PDF. Its Theorem 2 is the predecessor
   \[
   \|\alpha\|\|\beta\|(a+MN)^{3/8}(M+N)^{11/48+\varepsilon},
   \]
   and its weighted version explicitly allows smooth two-variable weights with derivative control. This supports the structural partial-summation treatment but is quantitatively weaker than Bettin–Chandee.
3. **Duke–Friedlander–Iwaniec**, *Representations by the determinant and mean values of L-functions*, LMS Lecture Note Series 237 (1997), pp. 109–115/116. The accessible publisher material confirms the primary chapter and Bettin–Chandee explicitly states that Corollary `c1` improves its determinant estimate. I did not assume an unprinted plus-sign extension from this citation.

No theorem statement was upgraded beyond what was checked.
