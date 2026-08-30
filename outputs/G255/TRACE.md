# G255 TRACE — complementary-k attack on the selector-retained q=1 large-d core

Date: 2026-08-30  
Durable child: `goldbach-g255-260830`  
Logical session: `s_7d5b2d9dfa1af1b903dc33d7`

## Scope and constraints

Task packet: `tasks/G255.md`.  This child investigated whether the short complementary variable `k` can remove a fixed-power part of the selector-retained `q=1` large-`d` core left by Routes111/118/121.  All writes are confined to `outputs/G255`.  No Lean/lake command and no push was used.

The target coordinate was kept as
\[
T_{\rm ret}(N)=
\sum_{\substack{dk+y=N\\d>D_0\\s_R(y)\le R}}
\mu(d)\mu(y)\log k,
\qquad
D_0=N^{1/2}(\log N)^{-B_0},
\]
with `k=1` absent because `log 1=0` and hence
\[
2\le k<N/D_0<N^{1/2}(\log N)^{B_0}.
\]
The selector condition was always imposed on the common additive-share coordinate `y=N-kd` before auxiliary transformations.

## Project sources read independently

- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.
- `tasks/G255.md`, SHA-256 `7cde62825752410ddbe2ab7846bf61d1fe89071eadb8faabc6274c9f907fe679`.
- `synthesis/PARENT_ROUTE_111_centered_Mobius_BV_square_root_collar.md`, SHA-256 `fd13a3e30755e0222c2b477323a76a60b358bceda04ff275ae018334fa1e85ea`.
- `synthesis/PARENT_ROUTE_118_selector_compression_and_two_sign_TypeII_target.md`, SHA-256 `39d2753d51674a508fdf45cc87417fda1809d127184a74589e9663020730401f`.
- `synthesis/PARENT_ROUTE_121_q1_selector_projection_and_centered_core_unification.md`, SHA-256 `821b316fb705ba603c24aab7bad33fd54ee7635d54fbe5ac47df1e783866e871`.
- `outputs/G243/RESULT.md`, SHA-256 `6873a685a3ddefc493688c77b9ab928680ecfa1d6b99d89749aee7abfc0de04c`.
- `outputs/G245/RESULT.md`, SHA-256 `a33cae69cff9053328c3ed23c3e9a2f6fdb2617a8c78682b06202e478118ead5`.
- `outputs/G247/RESULT.md`, SHA-256 `a96f7dd1148e511ea4e2890da95126d96042b5a750c84c029ef17bf3060e4c69`.
- For comparison with the already-certified divisor switch, `synthesis/PARENT_ROUTE_117_affine_two_Mobius_TypeII_core.md`, SHA-256 `0327a2ba1c239a9c366b7a7ac6196fef4e1876c20faaa404df8a2d26930dd3ba`.
- For selector/beta-sieve bookkeeping, `outputs/G236/RESULT.md`, SHA-256 `f40c0cb053d23f5c98220d06e64b41283381da8fa7b7dc663c48bf454c75cd99`.

## Primary theorem interfaces checked

1. **Murty--Vatwani, Proposition 3 (Siebert--Wolke).**  Cached primary text `outputs/G238/sources/murty_vatwani_chowla.txt` was inspected directly.  It gives maximal-in-endpoint Möbius Bombieri--Vinogradov, summed over moduli through `X^{1/2}/(log X)^B`, with a maximum over all residue classes.  This controls an *unweighted* Möbius progression; it does not allow a second quotient Möbius coefficient depending on the progression variable.

2. **Fouvry--Radziwiłł, _Level of distribution of unbalanced convolutions_.**  Local source `literature/fouvry_radziwill_1811.08672/FouvryRadzi7.tex`, SHA-256 `6206814742ed079d75742556d0a214f3e8db97419aa813d4c0cb4e6acb052cb7`, was inspected at the definition of the Siegel--Walfisz condition and Corollary 1.1.  Its object is an outer-modulus average of AP discrepancies of a product convolution `alpha_m beta_n`, with one factor Siegel--Walfisz.  The strongest tiny-factor range reaches level `X^{1/2+1/66-epsilon}`; this is not a fixed-target additive quotient correlation.

3. **Wright 2026, _Trilinear Kloosterman fractions I: partially fixed moduli and unbalanced convolutions_.**  Local source `literature/wright_2604.25177/b-c_with_fixed_R_4.tex`, SHA-256 `c6a06c2815985f94bb9eafdac9cd02242aced193cf3dd6fa7073bd679db28d7f`, was inspected at its introduction and improved unbalanced-convolution corollary.  It improves the allowable short-factor range (for example to about `X^{1/56-epsilon'}` when the outer modulus is just beyond square root) and gives a wider `Q<=X^{45/89-epsilon}` regime, but the theorem remains an AP-discrepancy theorem for multiplicative convolutions.

4. **Matomäki--Radziwiłł--Tao, _An averaged form of Chowla's conjecture_.**  Local primary source `outputs/G112/sources/mrt_chowla/Chowla.tex`, SHA-256 `b2149e24446e3dc653bb646b25d44e2c7c955fd8b3ba1a9b720fa9166ca95c6e`, was inspected at Theorems 1.1/1.6.  The averaging variables are additive shifts `h_j`; the quantitative Elliott theorem likewise keeps the affine coefficients fixed and averages additive translations.

5. **Matomäki--Zuniga-Alterman, _Weighted sieves with switching_.**  Cached primary text `outputs/G128/matomaki_zuniga_2405.19063.txt` was checked at Definition 2.4/Lemma 2.5.  The linear-sieve lower function satisfies `f(s)=0` for `s<=2`.  This is consistent with G236's distinction: beta sieve can approximate an unsigned rough indicator far from the parity endpoint, but does not remove a surviving Möbius sign.

6. **Supplementary current-literature check.**  A search of primary arXiv records also checked Frantzikinakis, _An averaged Chowla and Elliott conjecture along independent polynomials_ (arXiv:1606.08420).  Its polynomial parameters enter as additive shifts of a base variable (and its principal statement is an averaged/limit assertion), not as the bilinear fixed-target form `N-kd`.  No theorem matching an average over the growing slopes `k` in the present every-target problem was identified.

7. **Latest cached Kloosterman/large-sieve source.**  `literature/blomer_pascadi_2607.24311/main.tex` was inspected for a possible newer unbalanced interface.  Its main statements concern bilinear Kloosterman forms and spectral large-sieve bounds; no direct fixed-target two-Möbius quotient estimate matching G255 was found.

## Exact selector-preserving algebra

For every nonzero retained term, `mu(y) != 0`, so `y` is squarefree.  Put
\[
s=s_R(y)=\prod_{p\mid y,\ p\le R}p,
\qquad u=y/s.
\]
Then uniquely
\[
s\le R,\qquad P^-(u)>R,\qquad (s,u)=1,
\qquad \mu(y)=\mu(s)\mu(u).
\]
Thus a dyadic block `k~K` is exactly
\[
T_K=
\sum_{s\le R}\mu(s)
\sum_{k\sim K}(\log k)
\sum_{\substack{d>D_0,\ u\ge1\\kd+su=N\\P^-(u)>R}}
\mu(d)\mu(u).
\tag{T1}
\]
(Zero Möbius values make an explicit squarefree restriction on `s` unnecessary.)

For fixed `(s,k)`, let `g=(s,k)`.  If `g` does not divide `N` the cell is empty.  Otherwise
\[
\frac{s}{g}u\equiv \frac Ng\pmod {k/g},
\]
so the actual progression modulus for `u` is
\[
A_{s,k}=\frac{k}{(k,s)}.
\tag{T2}
\]
If `K=N^kappa` with any fixed `kappa<1/2`, then since `s<=R=N^{o(1)}`,
\[
A_{s,k}\le N^\kappa
\ll (N/s)^{1/2}(\log N)^{-C}
\]
for every fixed `C` and all sufficiently large `N`.  Hence **the modulus size itself is not the obstruction anywhere in a fixed-power corridor below `1/2`**.

The obstruction is the remaining coefficient
\[
\mu(d)=\mu\!\left(\frac{N-su}{k}\right).
\tag{T3}
\]
Murty--Vatwani controls sums of `mu(u)` over the progression (T2), not the two-sign sum with (T3).  Replacing (T3) by its absolute value erases exactly the cancellation needed and leaves essentially a squarefree count rather than a Möbius progression.

The Route118 coefficient expansion gives the same no-free-lunch statement in the other exact coordinate.  Since `nu_R=c_R*mu`, on a retained additive share `y` Route121 proves that every nonzero `q>1` correction coefficient is absent.  Thus there is no hidden selector `q` or gcd factor on the same retained share that can make the second sign disappear; `q=1` is coefficientwise isolated there.

## Proper-divisor switch: what it does and does not buy

For `d>1`, exactly
\[
\mu(d)=-\sum_{rt=d,\ t\ge2}\mu(r).
\]
Substitution into (T1) gives
\[
T_K=-\sum_{s\le R}\mu(s)
\sum_{k\sim K}(\log k)
\sum_r\mu(r)
\sum_{\substack{t\ge2,u\\krt+su=N\\rt>D_0\\P^-(u)>R}}
\mu(u).
\tag{T4}
\]
Before the rough restriction is expanded, the congruence obtained by varying `t` has actual modulus
\[
A_{s,k,r}=\frac{kr}{(kr,s)}
\tag{T5}
\]
for `u`.  Since `(kr,s)<=s<=R=N^{o(1)}`, selector gcds can change this threshold only by a subpower factor.  This is the selector-aware analogue of Route117's already-certified one-sided divisor switch; it does not create a new fixed exponent of distribution.

If the rough coefficient `mu(u)1_{P^-(u)>R}` is further written using the exact G236 identity `a_R=h_R*mu`, the progression modulus becomes `kr/(kr,sh)` after fixing the smooth factor `h`.  Nontrivial `h` terms are the completion enforcing rough support; on an actual R-rough retained share the `h=1` atom is the genuine same-share term.  Therefore a theorem uniform under ordinary `h` localization would again have to control the `h=1` two-sign cell.  G236's beta-sieve fundamental-lemma approximation is legal for the **indicator** of roughness but leaves both Möbius signs in the main term.

## Fixed k=2 hostile diagnostic with the selector kept exactly

Let `N=2M` and take the exact retained small-radical class
\[
k=2,\qquad s_R(y)=2.
\]
Then `y=2u` with `P^-(u)>R` (hence `u` odd for large `R`) and
\[
2d+2u=2M,\qquad \mu(2u)=-\mu(u).
\]
The corresponding sub-slice is exactly
\[
-(\log2)
\sum_{\substack{D_0<d<M\\P^-(M-d)>R}}
\mu(d)\mu(M-d).
\tag{T6}
\]
This is a fixed-target additive two-Möbius correlation with an R-rough restriction on the reflected variable.  Beta-sieving the rough indicator only replaces that indicator by divisor weights (plus a tiny absolute approximation error); it does not remove either Möbius sign.

This diagnostic is **not** a lower bound and does not prove the whole `k` aggregate is large.  It does show that any proposed theorem which is stable under localization to a fixed `k` and a fixed retained selector class contains a presently unaudited affine-Chowla-type problem.

## Why an average over k is still not supplied by current theorems

A genuinely nonlocal cancellation over many `k` remains logically possible.  The point of G255 is narrower: the currently audited average theorems do not have the right variable.

Define the dyadic truncated divisor coefficient
\[
F_K(x)=\sum_{\substack{kd=x\\k\sim K}}\mu(d)\log k
\]
(up to the inherited `d>D_0` cutoff).  This is an unbalanced multiplicative convolution when `K` is short.  Fouvry--Radziwiłł/Wright can give strong AP distribution for suitable product convolutions, but G255 needs the additive fixed-target correlation
\[
\sum_x F_K(x)\nu_R(N-x).
\]
After `nu_R=c_R*mu`, this becomes
\[
\sum_q c_R(q)\sum_m\mu(m)F_K(N-qm),
\]
and the inner quotient sign `mu(m)` is still present.  In the retained `q=1` atom there is not even an outer AP modulus to average.  Thus good AP distribution of `F_K` is not the missing statement.

MRT averages additive shifts in correlations such as `mu(n)mu(n+h)`.  Frantzikinakis' polynomial extension averages polynomial *shifts* of a base variable.  By contrast, varying `k` in `mu(d)mu(N-kd)` changes a coefficient/slope and creates a bilinear term in `(d,k)` while the target `N` is fixed.  No checked theorem converts this slope average into the available shift average uniformly for every target `N`.

## Exact surviving exponent/length region

For a dyadic block `K=N^kappa` (logs suppressed only in this exponent display), the inherited constraints are
\[
0\le\kappa\le\frac12+o(1),
\qquad
N^{1/2-o(1)}<d\le N/K=N^{1-\kappa+o(1)}.
\tag{T7}
\]
For every fixed `epsilon>0`, the whole corridor
\[
2\le k\le N^{1/2-\epsilon}
\tag{T8}
\]
remains unresolved by the audited methods in this child.  In that corridor the selector-factorized progression modulus (T2) is already below the classical square-root BV threshold; the failure is entirely the second quotient Möbius sign, not a modulus-length inequality.

The transition strip
\[
N^{1/2-\epsilon}<k<N^{1/2}(\log N)^{B_0}
\]
is also unresolved and approaches the original square-root boundary.  Thus no positive fixed exponent `theta<1/2` was deleted by complementary-`k` shortness alone.

## Finite sanity check (not proof)

A dependency-free in-memory check at `N=10000`, `R=30`, `D=60`, `k=2` verified the common-coordinate support statement: among all retained shares `s_R(y)<=R`, the number having a divisor `q>R` with `P^+(q)<=R` and `rad(q)>R` was exactly zero.  The retained `k=2` sum was nonzero in this toy instance, with multiple small-radical classes including `s=2`.  This was used only to test coordinate bookkeeping; it is not evidence about asymptotic size.

## Research decision

No genuine fixed-power `k` deletion beyond Routes111/118 was obtained.  The result is a **precise no-free-lunch barrier**:

- short `k` makes the *geometric* Möbius progression modulus small enough for BV for every fixed `theta<1/2`;
- the exact selector does not remove the second Möbius sign on retained shares;
- beta sieve can enforce roughness but preserves the two-sign main term;
- modern unbalanced-convolution theorems average AP moduli of product convolutions, not this fixed-target quotient sign;
- known averaged-Chowla theorems average shifts, not the growing slope `k` in `N-kd`;
- a future successful `k`-average theorem must therefore be genuinely nonlocal in `k` and directly control the bilinear fixed-target two-sign aggregate, rather than be stable under arbitrary `k` localization.

Goldbach remains OPEN.
