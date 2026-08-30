# Parent Route 088 — Poisson in the dense variables exposes a Bettin–Chandee Kloosterman-fraction interface

Date: 2026-08-29

Status: **proved local lemma after two independent hostile audits G165/G166.** On every smooth fixed-share macroscopic `d>1` Route086 box, after retaining/subtracting the exact Poisson zero mode, the nonzero frequencies are controlled by Bettin–Chandee throughout the exponent region stated below. G165 and G166 independently rederived the gcd reduction, exact Poisson phase, smooth three-variable amplitude separation, short-frequency repair, exponent arithmetic and `g|N` aggregation. The center error is `N^(39/40+epsilon) log(N)^O(1)`, the product-root open segment is `2/5<alpha,gamma<3/5`, and the symmetric line reaches `t<17/33` by the direct trilinear route. This is a local discrepancy/off-zero theorem, not a Route085 closure: additive-share endpoints, exponent-transition collars, `d=1`, and exact partition-level zero-mode recombination remain open bookkeeping/analytic tasks. No Goldbach closure is claimed.

## 1. Starting dyadic box

Route086 gives
\[
T_N=\sum_{ab+cd=N}\mu(a)\mu(c)\log b\,G_N(d),
\qquad G_N(1)=\mathfrak S(N),\quad G_N(d)=\log d\ (d>1).
\]
Localize smoothly to
\[
a\asymp A,\quad b\asymp B,\quad c\asymp C,\quad d\asymp D,
\]
and first consider the interior where both products are macroscopic (or differ from fixed positive fractions of `N` only by polylogarithmic factors), so
\[
AB\asymp N,\qquad CD\asymp N.
\tag{1.1}
\]
The very short additive-endpoint regions can be separated and must be audited independently.

The crucial feature is that `a,c` carry the arbitrary signed Möbius coefficients while `b,d` carry smooth logarithmic weights. This is exactly the orientation needed for a lattice/Poisson treatment.

## 2. Gcd reduction and exact progression

Let
\[
g=(a,c),\quad a=ga_0,\quad c=gc_0.
\]
A solution requires `g|N`; write `N=gN_0`. On the nonzero Möbius support `a,c` are squarefree, hence `g,a_0,c_0` are pairwise coprime and
\[
\mu(a)\mu(c)=\mu(a_0)\mu(c_0).
\tag{2.1}
\]
The equation becomes
\[
a_0b+c_0d=N_0,
\]
so, since `(a_0,c_0)=1`,
\[
\boxed{d\equiv N_0\overline{c_0}\pmod{a_0}.}
\tag{2.2}
\]
For fixed `a_0,c_0`, write the smooth `d`-weight as
\[
F_{a_0,c_0}(d)
=W_D(d/D)
 W_B((N_0-c_0d)/(a_0B))
 \log((N_0-c_0d)/a_0)\,G_N(d),
\]
with a harmless smooth regularization of logarithms away from the endpoints. Under (1.1), derivatives are on the natural scale `D^{-j}` up to fixed/polylog factors.

Poisson modulo `a_0` gives exactly
\[
\sum_{d\equiv N_0\bar c_0\,(a_0)}F_{a_0,c_0}(d)
=
\frac1{a_0}
\sum_{h\in\mathbb Z}
\widehat F_{a_0,c_0}(h/a_0)
 e\!\left(hN_0\frac{\bar c_0}{a_0}\right).
\tag{2.3}
\]
The `h=0` term is the local lattice main and must be retained. The theorem-facing remainder is the sum over `h!=0`.

## 3. Frequency length and the BC phase

Smooth Fourier decay restricts the nonzero frequencies essentially to
\[
|h|\lesssim H,
\qquad
H\asymp \frac{a_0}{D}
\asymp \frac{AC}{gN}.
\tag{3.1}
\]
The amplitude has the natural prefactor
\[
\frac{D}{a_0}\asymp\frac{gD}{A}.
\tag{3.2}
\]
The oscillatory phase is
\[
\boxed{
e\!\left(\frac Ng\,h\frac{\bar c_0}{a_0}\right),
}
\tag{3.3}
\]
which is precisely the Bettin–Chandee trilinear Kloosterman-fraction phase
\[
e(\vartheta x\bar m/n)
\]
with frequency variable `x=h`, `m=c_0`, `n=a_0`, and `vartheta=N/g`.

The potentially dangerous BC conductor factor is naturally normalized:
\[
\frac{|\vartheta|H}{(C/g)(A/g)}
\asymp
\frac{N}{CD},
\tag{3.4}
\]
which is `O(1)` in the macroscopic interior. This is the key reason the interface is promising.

For `g>1`, the effective frequency length is reduced by `1/g`; near the central root box `H\asymp1/g`, so `g=1` is the worst oscillatory case. A full proof still has to sum the permitted squarefree divisors `g|N` without losing the saving.

## 4. Primary Bettin–Chandee input

BC Theorem `thm:boundTri` states for arbitrary coefficients
\[
\mathcal B(M_1,M_2,H)
=
\sum_{h,m,n}\nu_h\alpha_m\beta_n
 e(\vartheta h\bar m/n)
\]
that
\[
\begin{aligned}
\mathcal B
\ll&\ \|\alpha\|_2\|\beta\|_2\|\nu\|_2
\left(1+\frac{|\vartheta|H}{M_1M_2}\right)^{1/2}\\
&\times\Big[
(HM_1M_2)^{7/20+\varepsilon}(M_1+M_2)^{1/4}
+(HM_1M_2)^{3/8+\varepsilon}(HM_1+HM_2)^{1/8}
\Big].
\end{aligned}
\tag{4.1}
\]
The primary source also explicitly permits smooth perturbations of the reciprocal phase with controlled derivatives. What still requires audit here is the **amplitude** dependence of `hat F_{a,c}` on `a,c,h`; it must be reduced by partial summation/Mellin/Fourier separation with only fixed/polylog cost before (4.1) may be invoked.

## 4A. Direct determinant-corollary fallback

BC Corollary `c1` is even closer to the localized Route086 box: it treats a determinant equation with two arbitrary coefficient sequences on the `n_1,n_2` variables and two smooth weights on the `m_1,m_2` variables. Formally setting those coefficient variables to the Möbius factors `a,c` and the smooth variables to `b,d` gives exactly the desired architecture, except that the printed corollary uses a difference `m_1n_2-m_2n_1=Delta` whereas Route086 has a sum. A plus-sign/negative-variable extension must therefore be checked from the proof; it is not taken for granted here.

The correct variable assignment for the **plus-sign analogue** is
\[
(m_1,n_2,m_2,n_1)=(b,a,d,c).
\]
Therefore the corollary's ratio parameter is
\[
\boxed{
R=\frac{BA}{DC}+\frac{DC}{BA},
}
\tag{4.2}
\]
not `BC/(DA)+DA/(BC)`. In the macroscopic additive interior `AB\asymp CD\asymp N`, this is `O(1)` **independently of the power imbalance between `A` and `C`**. This corrects an earlier parent scratch calculation.

The printed Corollary `c1` error (ignoring fixed/polylog smoothness) would then be
\[
\boxed{
\|\mu_A\|_2\|\mu_C\|_2(AC)^{7/20}(A+C)^{1/4}N^{o(1)}
\asymp
(AC)^{17/20}(A+C)^{1/4}N^{o(1)}.
}
\tag{4.3}
\]
At the exact balanced root `A=C=N^{1/2}` this is
\[
N^{39/40+o(1)}.
\]
More generally, writing `A=N^alpha`, `C=N^gamma`, the determinant-corollary exponent is
\[
\boxed{
E_{\rm det}(\alpha,\gamma)
=\frac{17}{20}(\alpha+\gamma)+\frac14\max(\alpha,\gamma).
}
\tag{4.4}
\]
On the root line `alpha+gamma=1`, the condition `E_det<1` is exactly
\[
\boxed{2/5<\alpha,\gamma<3/5.}
\tag{4.5}
\]
Thus, if the plus-sign/negative-variable extension follows from the proof with no hidden loss, BC Corollary `c1` by itself already gives the broad `0.4--0.6` root band, without any custom Fourier-amplitude separation. For `alpha=gamma=t` it remains power-saving through `t<20/39`.

The direct trilinear reduction of Sections 2--5 is still useful because it may sharpen the region slightly when `AC>N` and provides a route to boxes not exactly in the determinant-corollary smooth setup. But it is no longer needed merely to obtain broad root-line coverage.

### Parent plus-sign derivation before hostile certification

The sign issue does not appear to change the nonzero-frequency theorem. Fix `a,c`, put `g=(a,c)`, `a=ga_0`, `c=gc_0`, `N=gN_0`. The plus equation is
\[
a_0b+c_0d=N_0.
\]
Summing in `d` gives the exact residue class
\[
d\equiv N_0\bar c_0\pmod{a_0},
\]
and Poisson therefore produces
\[
e\!\left(hN_0\frac{\bar c_0}{a_0}\right),
\]
which is the same BC reciprocal phase as in the determinant-corollary proof, up to the sign of the phase parameter (already allowed by `vartheta neq 0`). The continuous zero mode changes from the printed difference-parameterization to the corresponding plus/simplex integral, but the reciprocal-phase error mechanism is unchanged. This is a parent derivation, not yet a promoted theorem transfer; G165/G166 must still verify the complete smooth-weight/gcd/main bookkeeping.

The earlier G161/G162 audits concern Route086 *before* Route088 was formulated. Their negative statement that BC is not a direct theorem for an arbitrary fixed localized factor box is therefore not a refutation of the present macroscopic determinant-box reduction. In particular G162 correctly refutes the prematurely localized `b=d=2` diagnostic after legal one-side recombination; Route088 deliberately keeps the full smooth `b,d` box together before Poisson.

## 5. Parent exponent calculation for g=1

Write
\[
A=N^\alpha,\qquad C=N^\gamma,
\qquad \alpha\ge\gamma,
\qquad s=\alpha+\gamma.
\]
In the macroscopic interior,
\[
D=N^{1-\gamma},\qquad H=N^{s-1}.
\]
For `s<1` by a fixed amount, `H<1` by a fixed power and all nonzero Poisson modes are rapidly negligible by smoothness. Thus the true transition begins at `s=1+o(1)`.

For `s>=1`, use Möbius coefficient norms `A^{1/2}`, `C^{1/2}`, frequency norm `H^{1/2}`, and the prefactor `D/A=N^{1-s}`. The two BC terms have parent exponents
\[
\boxed{
E_1(\alpha,\gamma)
=\frac{7}{10}(\alpha+\gamma)+\frac14\alpha+\frac3{20},
}
\tag{5.1}
\]
and
\[
\boxed{
E_2(\alpha,\gamma)
=\frac78(\alpha+\gamma)+\frac18\alpha.
}
\tag{5.2}
\]
Thus a fixed-power-saving BC remainder is predicted wherever
\[
E_1<1,\qquad E_2<1.
\tag{5.3}
\]
These formulas must be independently recomputed; they assume unit-size normalized frequency coefficients after the smooth amplitude is separated.

### Central root

At
\[
\alpha=\gamma=1/2,
\]
\[
E_1=39/40,
\qquad
E_2=15/16.
\]
Hence the larger BC term is
\[
\boxed{N^{39/40+\varepsilon}},
\tag{5.4}
\]
a fixed power below `N/log N`.

### Root line AC~N

On `s=1`, condition `E_1<1` becomes
\[
\alpha<3/5,
\]
and by symmetry the proposed covered open root segment is
\[
\boxed{
2/5<\alpha,\gamma<3/5,\qquad \alpha+\gamma=1.
}
\tag{5.5}
\]
`E_2` is weaker on this segment. Thus the candidate mechanism covers far more than the single quarter/half balanced point in the **symmetric Möbius-divisor coordinate**.

For `A=C=N^t`, the first term remains power-saving up to
\[
t<17/33\approx0.51515,
\tag{5.6}
\]
so even a small region with `AC>N` is predicted to survive the BC bound.

## 6. Main-term and aggregation discipline

The `h=0` term is generally large. It is not an error and may not be discarded boxwise: Routes076/083/085 show that local mains can be `N/log N`-scale or larger and cancel only after recombination.

A successful Route088 proof must therefore establish:

1. the nonzero Poisson remainder satisfies a summable power/log saving over all covered boxes and all `g|N`;
2. the zero-frequency terms are kept with exact gcd/local factors;
3. after all covered boxes are recombined, their zero modes are compatible with the already-proved Route085 global major `mathfrak S(N)N` (or, equivalently, are subtracted from the coupled minor in a globally exact way).

The present route claims only a candidate **minor/off-zero estimate** in the BC region.

## 7. What this would change if certified

If G165/G166 certify the reduction, the symmetric coordinate has a genuine advantage over Route070:

- the reflected quotient-prime condition disappears;
- the root family-size endpoint `AC~N` becomes a Kloosterman-fraction problem with frequency length `H~1`;
- the central/root-relative-open band receives a fixed power saving from a published theorem;
- the remaining obstruction is pushed toward `AC>N^{1+delta}` / very small `BD`, where the dense logarithmic factors are short and fixed-target Möbius–Möbius correlations become visible (Route087).

This would not prove Goldbach. It would, however, delete a substantial part of the currently unresolved coupled minor by an existing theorem and give a new phase diagram whose hard side is structurally different from the old F4 root endpoint.

Goldbach remains open.
