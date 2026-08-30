# G350 RESULT — Route138 complement contains a robust giant-prime/cofactor H5 survivor

Date: 2026-08-30  
Durable child: `goldbach-g350-260830`  
Logical session: `s_8305f0c7194279387d5e4c0b`

## Verdict

**[proved anatomy lemma + negative theorem audit]**

Conditionally grant only Route138's Maynard estimate on the factorable squarefree reduced-modulus subsector of the post-Route135 H5 packet

\[
A\asymp N^{1/2},\qquad M=N^\beta,
\qquad F=N^{1-\beta},
\qquad \frac{10}{19}<\beta<\frac35.
\]

The complementary anatomy is **not** a negligible exceptional set. At the square-root modulus scale, Maynard's exact Proposition 5.3 factor window is

\[
\boxed{
N^{\beta-1/2+o(1)}<r<N^{1/10-o(1)},
\qquad r\mid a.
}
\tag{G350.1}
\]

Consequently every squarefree modulus

\[
\boxed{
a=pc,\qquad p=P^+(a),\qquad
1<c<N^{\beta-1/2-\eta}}
\tag{G350.2}
\]

for fixed `eta>0` is **exactly nonfactorable** for Route138: divisors contained in `c` are too small, while every divisor containing `p` is much larger than `N^{1/10}`. Prime moduli are the `c=1` atom of the same obstruction.

This giant-prime/cofactor family has positive counting density among squarefree `a~N^{1/2}`. For any fixed

\[
0<\sigma_0<\sigma_1<\beta-1/2-\eta,
\]

\[
\boxed{
\#\{a=pc\asymp N^{1/2}:
N^{\sigma_0}<c\le N^{\sigma_1},\ c\text{ squarefree},\ p\text{ prime}\}
\sim
\frac6{\pi^2}N^{1/2}
\log\frac{1/2-\sigma_0}{1/2-\sigma_1}.}
\tag{G350.3}
\]

Relative to all squarefree moduli, the limiting lower-density constant as the compact band fills the available cofactor range is

\[
\boxed{
\delta_{\rm sf}(\beta)=
\log\frac{1/2}{1-\beta}.}
\tag{G350.4}
\]

It ranges from `log(19/18)=0.054067...` at the H5 entrance toward `log(5/4)=0.223143...` as `beta->3/5`.

More importantly, there is a fixed-sign primitive subfamily: take `c=q` prime in any compact exponent interval below `beta-1/2-eta`. Then `a=pq` is semiprime with `mu(a)=+1`, `(a,N)=1` after a negligible fixed-target exclusion, and

\[
\boxed{
\#\{a=pq\}\asymp \frac{N^{1/2}}{\log N}.}
\tag{G350.5}
\]

Since the product progression has `MF\asymp N`, its unweighted principal/lattice mass over this subfamily is `asymp N/log N`, exactly the theorem scale before the built-in logarithmic amplitude. Thus “prime/semiprime moduli are sparse” is not a legal deletion argument.

No tested existing theorem completes an open portion of this robust survivor after all family counts are restored:

- Maynard Propositions 5.1, 5.2 and 5.3 all fail on (G350.2) by the same exact lower sequence-length condition; Proposition 5.4 has the wrong one-small-arbitrary-plus-three-smooth coefficient geometry.
- Wright Theorem 2.1 can save a **single fixed cofactor** in a superficial overlap, but its theorem keeps that cofactor fixed. Restoring the full cofactor family makes the binding exponent `>1`; even an optimistic square-root outer-family gain misses throughout `beta>10/19`.
- Baker Theorem 2 requires a prime reciprocal variable and `x<=2Q`; Route125 has reciprocal coefficient `kappa=mu*mu` and length `M>N^{1/2}`, so it does not attach.
- Yang Theorem 1.2 / BFI-style well-factorable technology has the wrong product coefficient and modulus-weight architecture; Yang's theorem additionally has a fixed-residue implied constant, not the required uniformity in the growing Goldbach target.
- Route106/113 factor-moving cannot complete the giant-prime cutoff at modulus exponent `1/2`; every positive cofactor restores the omitted correction faces.

Therefore the post-Route138 H5 complement retains a **robust, theorem-scale giant-prime/cofactor survivor**. No completion of H5 is proved.

**Goldbach remains OPEN.**

## 1. Exact disjoint squarefree anatomy

Write uniquely on squarefree support

\[
a=p c,\qquad p=P^+(a).
\]

For a fixed margin `eta>0`, partition `a~N^{1/2}` into:

1. **Maynard-factorable `M_beta`:** some `r|a` satisfies
   \[
   N^{\beta-1/2+\eta}<r<N^{1/10-\eta};
   \]
2. **prime atom `P`:** `c=1`;
3. **giant-prime/small-cofactor `G_beta`:**
   \[
   1<c\le N^{\beta-1/2-\eta};
   \]
4. **other nonfactorable `O_beta`:** all remaining squarefree composite moduli with no divisor in the Maynard window.

This is disjoint and exhaustive after fixing the margin convention. Route138 is conditionally granted only on class 1.

For `a in G_beta`, put `c=N^{sigma+o(1)}`. If `r|a` omits `p`, then

\[
r\le c<N^{\beta-1/2-\eta}.
\]

If `p|r`, then

\[
r\ge p\asymp N^{1/2-\sigma}
>N^{1-\beta+\eta}>N^{2/5+\eta}.
\]

Hence no divisor can lie between `N^{beta-1/2+eta}` and `N^{1/10-eta}`. This proves the nonfactorability claim without any analytic estimate.

## 2. Why the Maynard window is exactly (G350.1)

Maynard's primary **Proposition 5.3**, *Type II estimate near* `x^{1/2}`, is printed on p. 9 of arXiv:2006.08250v1. It has

\[
Q_1Q_2=x^{1/2+\delta},\qquad NM\asymp x,
\]

\[
Q_1^7Q_2^{12}<x^{4-10\varepsilon},
\qquad
x^{2\delta+\varepsilon}Q_1<N<\frac{x^{1-\varepsilon}}{Q_1},
\]
for divisor-bounded coefficients with one Siegel–Walfisz sequence, uniformly in the displayed residue classes.

At Route138's `A=x^{1/2}` put `delta=0`, assign the Siegel–Walfisz factor the Route125 length

\[
N_{\rm May}=F=x^{1-\beta},
\]

and write

\[
Q_1=x^\rho,\qquad Q_2=x^{1/2-\rho}.
\]

Then

\[
7\rho+12(1/2-\rho)<4
\iff \rho>2/5,
\]
while the lower length condition requires

\[
\rho<1-\beta.
\]

For the complementary divisor exponent `sigma=1/2-rho`, this is precisely

\[
\beta-1/2<\sigma<1/10
\]
up to fixed epsilon/log margins.

The same lower edge explains the failure of Maynard's other relevant propositions on `G_beta`:

- **Proposition 5.1, p. 8:** with `R=c`, `Q=p`, its condition `Q(log x)^C<N_May` requires `sigma>beta-1/2`;
- **Proposition 5.2, p. 9:** the giant prime must occupy the large factor `Q1`, and its lower length condition again requires `sigma>beta-1/2`;
- **Proposition 5.3, p. 9:** `Q1=p,Q2=c` satisfies its polynomial constraint when `sigma<1/10`, but fails the sequence-length constraint; reversing them fails the polynomial constraint.

Maynard **Proposition 5.4, p. 10** concerns one small arbitrary coefficient factor plus three smooth factors. Route125's long coefficient is

\[
\kappa(m)=(\mu*\mu)(m),\qquad m\asymp N^\beta,
\]
and opening `kappa` gives two signed arithmetic factors, not the Proposition 5.4 architecture.

## 3. Quantitative density and weight ledger

For a compact cofactor band as in (G350.3), PNT and

\[
\sum_{n\le z}\frac{\mu^2(n)}n
=\frac6{\pi^2}\log z+O(1)
\]
prove (G350.3). Since `sigma1<1/10`, the prime factor satisfies `p>c` for large `N`, so the representation uses the unique largest prime.

The broad family has changing `mu(c)` sign, so its positive density is **not** a signed lower bound for the H5 correlation. It certifies only that the complement is not a negligible counting set.

For a fixed-sign witness choose `c=q` prime. PNT in both prime variables gives

\[
\#\{a=pq\}
\sim \frac{N^{1/2}}{\log N}
\int_{\sigma_0}^{\sigma_1}
\frac{d\sigma}{\sigma(1/2-\sigma)}.
\tag{G350.6}
\]

Every such modulus has `mu(a)=+1`. For a prescribed even target `N`, deleting `(a,N)>1` removes only a negligible fraction because `N` has `O_{sigma0}(1)` prime divisors of size at least `N^{sigma0}` and at most two prime divisors above `N^{0.4}`.

On this family

\[
\sum_a\frac1{\varphi(a)}\asymp \frac1{\log N}.
\tag{G350.7}
\]

The product variables satisfy `MF\asymp N`, so (G350.7) corresponds to an unweighted principal progression mass `asymp N/log N`. The actual H5 coefficient also carries a logarithmic amplitude. Therefore neither the prime atom nor the semiprime/giant-cofactor complement can be dropped by cardinality or harmonic-weight considerations.

For the positive-density broad family one even has

\[
\sum_{a\in G_\beta}\frac{|\mu(a)|}{\varphi(a)}\gg 1
\]
on every fixed compact cofactor band.

## 4. Wright fixed-cofactor test and the restored-family obstruction

Wright 2026 **Theorem 2.1, p. 4**, for

\[
\mathcal B(M,N,A;R)
=\sum_{a,m,n\atop(m,nR)=1}
\alpha_m\beta_n\nu_a
 e\!\left(\vartheta\frac{a\bar m}{nR}\right),
\]
allows arbitrary dyadic coefficients, assumes `M<<N^2` and polynomially bounded **fixed** `R`, and gives a five-term trilinear bound. Its dependence on the nonzero phase `vartheta` is explicit, so a fixed Goldbach target causes no target-average problem.

On a primitive `a=pc` row with fixed `c=N^sigma`, Route125 Poisson gives the favorable map

\[
R=c,\qquad N_{\rm th}=p=N^{1/2-\sigma},
\]

\[
M_{\rm th}=N^\beta,\qquad
A_{\rm th}=H=N^{\beta-1/2},\qquad
\vartheta=N.
\]

After restoring the Poisson prefactor, coefficient `L^2` norms, `R^{1/4}`, and the explicit conductor factor, the five power exponents are

\[
E_1=\beta+\frac7{16}-\frac{3\sigma}{8},
\qquad
E_2=\frac{3\beta}{4}+\frac9{16}-\frac\sigma2,
\]

\[
\boxed{E_3=\frac{21\beta}{20}+\frac9{20}-\frac\sigma2,}
\]

\[
E_4=\frac{13}{20}(\beta+1-\sigma),
\qquad
E_5=\frac\beta2+\frac{11}{16}-\frac{7\sigma}{8}.
\tag{G350.8}
\]

For one fixed `c`, the third term saves if

\[
\sigma>\frac{21\beta-11}{10},
\]
which superficially overlaps `G_beta` for `beta<6/11`.

But `R` is fixed in Wright's theorem. A dyadic anatomy band contains `asymp N^sigma` possible cofactors. The **third Wright term alone**, after triangle restoration of that family, has exponent

\[
\boxed{
E_{3,\rm tri}
=\frac{21\beta}{20}+\frac9{20}+\frac\sigma2>1.}
\tag{G350.9}
\]

Even a hypothetical square-root cancellation over cofactors — not supplied by Wright — only lowers this to

\[
\frac{21\beta}{20}+\frac9{20}.
\]

That expression equals one at `beta=11/21`, strictly below H5 because

\[
\frac{10}{19}>\frac{11}{21}.
\]

At the H5 entrance it is already `381/380`. Hence the apparent fixed-cofactor overlap is a family-count mirage, not a legal completion region.

## 5. Baker, Yang/BFI, and Route106 tests

### Baker

Roger C. Baker, *Kloosterman sums with prime variable*, Acta Arith. 156 (2012), **Theorem 2, p. 352**, proves

\[
\sum_{q\sim Q}\max_{(a,q)=1}|S_q(a;x)|
\ll_\varepsilon
(Q^{11/10}x^{4/5}+Qx^{11/12})Q^\varepsilon
\]
for `Q^{1/2}<=x<=2Q`, with `S_q` summed over **prime** reciprocal variable.

Route125 instead has reciprocal variable `m` weighted by `kappa(m)=mu*mu`. Even restricting diagnostically to prime `m` gives `x=M=N^beta>N^{1/2}\asymp Q` throughout H5, violating `x<=2Q` by a fixed power. No Baker completion results.

### Yang / BFI-style well-factorability

Zhiyuan Yang, arXiv:2608.13299, **Theorem 1.2, p. 4**, treats

\[
\ell p\equiv a\pmod{dq}
\]
with a prime variable `p`, an unweighted `ell`-sum, arbitrary divisor-bounded `d~x^theta`, and a well-factorable `q` weight, requiring

\[
0<\theta<\nu-\varepsilon.
\]

The H5 product `mf` has the signed `kappa(m)` coefficient and no prime variable, so it is outside that direct interface. Exposing a prime through the logarithm leaves `kappa(m)` inside the complementary product coefficient, whereas Yang's `ell`-sum is unweighted.

The exact selected modulus coefficient `mu(a)` on prime/giant-prime anatomy is also not supplied as a general well-factorable weight on the **full** square-root modulus: Yang's definition requires a bounded convolution factorization for **every** split of the advertised level, while a one-time decomposition `a=pc` is not that hypothesis. One could instead try to place the giant prime `p` in Yang's arbitrary `d`-slot and only the small cofactor `c` in the well-factorable `q`-slot; for sufficiently small `c` the latter support issue is no longer decisive. But that rearrangement still leaves the theorem-facing product variable with the `kappa(m)` weight rather than Yang's unweighted `ell`-sum, so it is not a direct coefficient-preserving map.

Finally the theorem is stated with implied constant depending on a fixed residue `a`; the Goldbach residue here is the growing target `N`. Thus no pointwise fixed-`N` import is licensed.

No separate BFI theorem is used in G350; the same factorability warning applies to BFI-style modulus-weight inputs.

### Route106 / Route113

The exact giant-prime factor-moving coefficient is a truncated largest-prime convolution

\[
F_p(z)=\sum_{mb=z\atop P^+(m)<p}\mu(m)\log b.
\]

At modulus exponent `1/2`, the Route113 cutoff-inactive criterion would require a cofactor exponent below `0`. Every composite `G_beta` row has positive cofactor exponent. Completing to an unrestricted `Lambda` convolution therefore restores the omitted correction faces rather than deleting them. The prime atom merely returns a prime-modulus version of the original fixed-target hard face.

## 6. Fixed-N and sign audit

- `N` is fixed throughout; no average over Goldbach targets is introduced.
- Maynard's used diagnostic propositions are residue-uniform; Baker maximizes over residues; Wright has explicit phase dependence. Yang fails, among other reasons, because its residue dependence is not uniform in the growing target.
- The `mu(a)` and `kappa(m)` signs are preserved. The broad density calculation is not converted into a signed lower bound.
- The semiprime witness has fixed modulus sign `mu(a)=+1`; its unresolved cancellation is exactly the remaining `kappa(m)` problem.
- Route128/133's certified **global** zero-mode deletion is left untouched. No principal/zero term is deleted sectorwise.
- No positive Cauchy/BDH shortcut is used. The hypothetical square-root cofactor gain in the Wright ledger is only a stronger negative test: even that would miss.

## Primary-source ledger

1. **James Maynard**, *Primes in arithmetic progressions to large moduli III: Uniform residue classes*, arXiv:2006.08250v1; Memoirs AMS 306 (2025), no. 1544. Primary TeX SHA-256 `e7c53eaf47783ec05f6a589a677038831cfd131e17de91e9b8ab81ad87133de1`.
   - Proposition 5.1, printed p. 8: Type II estimate with `QR=x^{1/2+delta}`, factor `R` near/below `x^{1/10}`, one Siegel–Walfisz coefficient, arbitrary divisor-bounded partner, residue supremum.
   - Proposition 5.2, printed p. 9: three-factor variant near the `x^{2/5}` side.
   - Proposition 5.3, printed p. 9: Zhang-style Type II estimate near `x^{1/2}`, exact conditions used to derive (G350.1).
   - Proposition 5.4, printed p. 10: one small arbitrary factor plus three smooth factors; audited but not invoked positively.
   - Averaging variable: modulus-factor families; residue classes are uniform as stated. No average over Goldbach targets.

2. **Thomas Wright**, *Trilinear Kloosterman fractions I: partially fixed moduli and unbalanced convolutions*, arXiv:2604.25177, **Theorem 2.1, printed p. 4**. Primary TeX SHA-256 `c6a06c2815985f94bb9eafdac9cd02242aced193cf3dd6fa7073bd679db28d7f`.
   - Arbitrary dyadic complex coefficients; coprimality `(m,nR)=1`; fixed nonzero phase with explicit conductor factor; fixed polynomially bounded `R`; `M<<N^2`.
   - Used only for the negative fixed-cofactor exponent ledger (G350.8)–(G350.9).

3. **Roger C. Baker**, *Kloosterman sums with prime variable*, Acta Arith. 156.4 (2012), 351–372, **Theorem 2, p. 352**, DOI 10.4064/aa156-4-4. Primary local text SHA-256 `a5a1b4b338a9645dc2b15bd02b1c9b914f7657fa737376d13ba3b0fb5fcbf8f6`.
   - Prime reciprocal variable; average over `q~Q`; residue maximum; range `Q^{1/2}<=x<=2Q`.
   - Audited only to certify the coefficient/range mismatch.

4. **Zhiyuan Yang**, *Convolution-type Bombieri-Vinogradov theorem with well-factorable Weights, and its applications*, arXiv:2608.13299 (2026), **Theorem 1.2, printed p. 4**; well-factorability definition in the introduction. Primary TeX SHA-256 `9bb792063f09f3537455c657e1d8bbdf909d3b1dac479ecd71be6acd09b5c86a`.
   - Prime variable, unweighted complementary product variable, divisor-bounded `d`, well-factorable `q`; `0<theta<nu-epsilon`; implied constant depends on fixed residue.
   - Audited only for a negative interface test; not imported as an H5 estimate.

No external theorem beyond these primary-source audited inputs is used in a positive G350 estimate.

## Reusable statement

### Giant-prime H5 anatomy barrier lemma

Fix

\[
\frac{10}{19}<\beta<\frac35
\]
and `eta>0` small enough that

\[
\beta-1/2+\eta<1/10-\eta.
\]

Let `a~N^{1/2}` be squarefree and write `a=pc` with `p=P^+(a)`. Then every modulus satisfying

\[
1<c\le N^{\beta-1/2-\eta}
\]

has no divisor in the Maynard Route138 factor window

\[
(N^{\beta-1/2+\eta},N^{1/10-\eta}).
\]

Moreover, every compact cofactor exponent band inside `(0,beta-1/2-eta)` contains a positive-density broad squarefree family of such moduli, and contains a primitive fixed-sign semiprime family of cardinality `asymp N^{1/2}/log N`. That semiprime family has unweighted progression/principal mass `asymp N/log N` in the Route125 H5 product geometry.

Therefore **a theorem only for the Maynard-factorable Route138 subsector cannot complete H5 by a sparsity argument**. A completion requires a new signed theorem for the nonfactorable giant-prime/cofactor modulus family, or a recombination which handles that family jointly with the omitted principal/correction terms before sectorwise absolute values.

A natural missing theorem would have to average the varying cofactor itself — schematically a signed variable-`c` reciprocal/discrepancy estimate for `a=pc` — rather than apply a fixed-`R` theorem separately and sum afterward.

## Goldbach

**OPEN.** G350 certifies a robust surviving anatomy and no current completion theorem for it; it does not prove a lower bound for the signed H5 correlation and does not close Goldbach.
