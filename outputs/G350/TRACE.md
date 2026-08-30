# G350 TRACE — anatomy after Route138: factorable versus prime/giant-prime moduli

Date: 2026-08-30  
Durable child: `goldbach-g350-260830`  
Logical session: `s_8305f0c7194279387d5e4c0b`  
Session run: `r_f61d4b8e8514705b550e1190`

## 0. Scope, independence, and sources

Task: conditionally grant only Route138's factorable reduced-modulus discrepancy in the post-Route135 H5 range

\[
A\asymp N^{1/2},\qquad M=N^\beta,\qquad F=N^{1-\beta},
\qquad \frac{10}{19}<\beta<\frac35,
\]

and anatomize the complementary squarefree modulus `a` without discarding signs, zero/principal terms, or fixed-target restrictions.

Read directly and independently:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G350.md`;
- parent Routes106, 125, 128, 133, 135, 136, 138;
- older theorem/anatomy maps Routes055, 097, 113, 114, 115, 119;
- `outputs/G197/RESULT.md` only as an older complement-density comparison;
- James Maynard, *Primes in arithmetic progressions to large moduli III: Uniform residue classes*, primary TeX `outputs/G127/sources/maynard_III/Uniform.tex`, SHA-256 `e7c53eaf47783ec05f6a589a677038831cfd131e17de91e9b8ab81ad87133de1`, and independently checked arXiv:2006.08250v1 PDF;
- Roger C. Baker, *Kloosterman sums with prime variable*, primary local text `outputs/G206/sources/baker_2012.txt`, SHA-256 `a5a1b4b338a9645dc2b15bd02b1c9b914f7657fa737376d13ba3b0fb5fcbf8f6`, and publisher PDF;
- Thomas Wright, *Trilinear Kloosterman fractions I: partially fixed moduli and unbalanced convolutions*, primary TeX `literature/wright_2604.25177/b-c_with_fixed_R_4.tex`, SHA-256 `c6a06c2815985f94bb9eafdac9cd02242aced193cf3dd6fa7073bd679db28d7f`, and arXiv:2604.25177 PDF;
- Zhiyuan Yang, *Convolution-type Bombieri-Vinogradov theorem with well-factorable Weights, and its applications*, primary TeX `outputs/G191/sources/recent2.tex`, SHA-256 `9bb792063f09f3537455c657e1d8bbdf909d3b1dac479ecd71be6acd09b5c86a`, and arXiv:2608.13299 PDF.

`outputs/G347`, `G348`, `G349` were not intentionally opened or read. During a later global grep for an independent Maynard page citation, the command returned only hit metadata/short snippets for G347/G348 among many results. Those snippets were ignored and are not used anywhere below. The page data used here was then independently recovered from the Maynard primary arXiv PDF. No G347–G349 mathematical conclusion is an input to G350.

No Lean/lake command was run. No push was performed.

## 1. Common H5 coordinate and signs

Route125's exact logarithmic lift is

\[
\mu(y)=-\frac1{\log y}\sum_{mf=y}(\mu*\mu)(m)\log f.
\]

Write

\[
\kappa:=\mu*\mu.
\]

A smooth H5 packet before Poisson therefore has the form

\[
\boxed{
\mathcal S_{A,M}(N)
=-\sum_{ab+mf=N}
\mu(a)\kappa(m)
\frac{\log b\log f}{\log(mf)}W(a,b,m,f),
}
\tag{1.1}
\]

with

\[
A\asymp N^{1/2},\qquad M=N^\beta,\qquad F=N^{1-\beta},
\qquad 10/19<\beta<3/5.
\]

The modulus coefficient is exactly `mu(a)` on squarefree support. It is not positive. The `m` coefficient is `kappa(m)`, also signed. Any anatomy partition must preserve those coefficients until a theorem explicitly accepts arbitrary complex coefficients.

Route128/133 have already certified the complete Poisson zero mode; G350 does not reopen it. The issue is the pre-Poisson nonzero/discrepancy H5 exterior left after Route135 and only conditionally deleted on Route138's factorable `a` class.

## 2. Exact Maynard factor window at A=N^{1/2}

Use Maynard Proposition 5.3, “Type II estimate near x^{1/2}”, printed p. 9 of arXiv:2006.08250v1. It assumes

\[
Q_1Q_2=x^{1/2+\delta},\qquad NM\asymp x,
\]

\[
Q_1^7Q_2^{12}<x^{4-10\varepsilon},
\qquad x^{2\delta+\varepsilon}Q_1<N<\frac{x^{1-\varepsilon}}{Q_1},
\]
with divisor-bounded coefficients and one Siegel–Walfisz coefficient; the theorem is uniform over the displayed residue classes.

For the Route138 square-root modulus set `delta=0` at power scale, take the Siegel–Walfisz side to have length

\[
N_{\rm May}=F=x^{1-\beta},
\]
and write the large modulus factor as

\[
Q_1=x^\rho,\qquad Q_2=x^{1/2-\rho}.
\]

The polynomial factorization inequality is

\[
7\rho+12(1/2-\rho)<4,
\]
that is

\[
\rho>2/5.
\]

The lower sequence-length condition is

\[
\rho<1-\beta.
\]

Writing the complementary small divisor exponent as

\[
\sigma:=1/2-\rho,
\]
we obtain the exact power-scale factor window

\[
\boxed{
\beta-\frac12<\sigma<\frac1{10},
}
\tag{2.1}
\]
with fixed logarithmic/epsilon margins in an actual application.

This is the cleanest description of Route138's factorability condition on the square-root H5 line.

## 3. Disjoint squarefree anatomy

For squarefree `a~A`, use the unique largest-prime decomposition

\[
a=p c,\qquad p=P^+(a).
\]

Fix a small margin `eta>0`, and define the following disjoint classes.

### M_beta: Maynard-factorable

`a` possesses a divisor `r|a` with

\[
N^{\beta-1/2+\eta}<r<N^{1/10-\eta}.
\]

Only this class is conditionally granted the Route138 centered discrepancy estimate.

### P: prime atom

\[
a=p,\qquad c=1.
\]

Here `mu(a)=-1` exactly.

### G_beta: giant-prime times too-small cofactor

\[
\boxed{
a=pc,\quad p=P^+(a),\quad
1<c\le N^{\beta-1/2-\eta}.}
\tag{3.1}
\]

### O_beta: residual nonfactorable anatomy

All remaining squarefree composite `a` with no divisor in the Maynard window. This includes subset-product obstructions not captured solely by the largest-prime/cofactor cut.

The union is disjoint and exhaustive on squarefree `a` after fixing the margin convention.

## 4. Exact robust survivor lemma for G_beta

Let

\[
\sigma=\log_N c<\beta-1/2-\eta.
\]

Every divisor of `a=pc` not containing `p` divides `c`, hence has exponent at most `sigma`, strictly below the lower edge of (2.1). Every divisor containing `p` is at least `p`, with exponent

\[
\frac12-\sigma>1-\beta+\eta>\frac25+\eta>\frac1{10}.
\]

Thus no divisor of `a` lies in the Maynard window. Therefore

\[
\boxed{G_\beta\cap M_\beta=\varnothing.}
\tag{4.1}
\]

This is an exact support statement, not a density heuristic.

For the prime atom the same conclusion is immediate. If one assigns `Q1=a`, then Maynard Proposition 5.3's lower condition would require `A<F`, impossible because `A=N^{1/2}` and `F=N^{1-beta}<N^{1/2}`. The reverse assignment `Q1=1,Q2=a` violates `Q1^7Q2^12<x^4` by giving exponent `6>4`.

## 5. G_beta is not sparse enough to discard

Fix

\[
0<\sigma_0<\sigma_1<\beta-1/2-\eta.
\]

Consider

\[
\mathcal G(\sigma_0,\sigma_1)
=\{a=pc\in[A,2A]:\ c\ \text{squarefree},\
N^{\sigma_0}<c\le N^{\sigma_1},\ p\ \text{prime}\}.
\]

Because `sigma1<1/10`, for large `N` one has `p>c`, so `p=P^+(a)` automatically.

PNT plus

\[
\sum_{n\le z}\frac{\mu^2(n)}n
=\frac6{\pi^2}\log z+O(1)
\]

gives

\[
\boxed{
\#\mathcal G(\sigma_0,\sigma_1)
\sim \frac6{\pi^2}A
\log\frac{1/2-\sigma_0}{1/2-\sigma_1}.
}
\tag{5.1}
\]

Hence `G_beta` contains a positive proportion of all squarefree `a~A` for every fixed compact cofactor band. Relative to the squarefree population, the limiting lower-density constant as `sigma0->0` and `sigma1->beta-1/2` is

\[
\boxed{
\delta_{\rm sf}(\beta)
=\log\frac{1/2}{1-\beta}.}
\tag{5.2}
\]

It grows from

\[
\log(19/18)=0.054067\ldots
\]
just above `beta=10/19`, toward

\[
\log(5/4)=0.223143\ldots
\]
as `beta->3/5`.

The broad family has varying `mu(c)` sign, so (5.1) is **not** a signed lower bound for the H5 sum. It is, however, an exact obstruction to a density deletion.

A fixed-sign subfamily removes that caveat. Restrict `c=q` to a prime in a compact exponent interval

\[
\sigma_0<\frac{\log q}{\log N}<\sigma_1<\beta-1/2-\eta.
\]

Then `a=pq` is squarefree semiprime and

\[
\mu(a)=+1.
\]

A two-PNT calculation gives

\[
\boxed{
\#\{a=pq\in[A,2A]:q\text{ in the band}\}
\sim \frac{A}{\log N}
\int_{\sigma_0}^{\sigma_1}
\frac{d\sigma}{\sigma(1/2-\sigma)}.
}
\tag{5.3}
\]

The fixed-N primitive restriction `(a,N)=1` does not change the order: a fixed `N` has only `O_{sigma0}(1)` prime divisors at least `N^{sigma0}` and at most two prime divisors above `N^{0.4}`; removing the corresponding rows is `o(A/log N)`.

Thus G_beta contains a primitive, fixed-sign semiprime family of size `asymp A/log N` for every fixed even target `N`.

The progression geometry has `MF\asymp N`. For one modulus `a~A`, the unweighted product lattice has expected size `MF/a\asymp A`. Across (5.3) this is `asymp N/log N`, already the Goldbach theorem scale before the logarithmic amplitude in (1.1). Equivalently,

\[
\sum_{a\in\mathcal G_{2}}\frac1{\varphi(a)}\asymp\frac1{\log N},
\]
so the sectorwise principal product mass is `asymp N/log N` before the built-in log weight. It is therefore illegal to discard this anatomy as “prime/semiprime sparse.”

For the broad positive-density family,

\[
\sum_{a\in\mathcal G(\sigma_0,\sigma_1)}
\frac{|\mu(a)|}{\varphi(a)}\gg 1,
\]
so its absolute harmonic modulus weight does not even tend to zero.

## 6. Maynard variants: exact failure on G_beta

### Proposition 5.1 (p. 8)

Maynard Proposition 5.1 has `QR=x^{1/2+delta}` and, at `delta=0`,

\[
R\le x^{1/10}/(\log x)^C,
\qquad Q(\log x)^C\le N_{\rm May}.
\]

On `a=pc` the favorable mapping is

\[
R=c=N^\sigma,\qquad Q=p=N^{1/2-\sigma},
\qquad N_{\rm May}=F=N^{1-\beta}.
\]

The lower length condition is precisely

\[
\sigma>\beta-1/2+o(1),
\]
so every `G_beta` row fails it.

### Proposition 5.2 (p. 9)

The two small theorem factors `Q2,Q3` are constrained below the `x^{1/10+o(1)}` scale. Since `G_beta` has one giant factor `p>N^{1-beta+eta}>N^{0.4}`, that factor must enter `Q1`. The lower sequence condition then again requires `Q1<F`, i.e.

\[
1/2-\sigma<1-\beta,
\]
which is false on `G_beta`.

### Proposition 5.3 (p. 9)

Taking `Q1=p,Q2=c` satisfies the polynomial condition exactly when `sigma<1/10`, but the same lower sequence-length condition fails. Reversing the two factors makes the polynomial condition fail. Thus the obstruction is not an unfortunate choice of orientation.

### Proposition 5.4

This theorem has one **small** arbitrary factor and three smooth factors. The Route125 H5 coefficient `kappa(m)=mu*mu` lives on the long `m~N^beta` variable; opening it produces two signed arithmetic factors, not the theorem's one small arbitrary factor plus three smooth factors. No direct Proposition 5.4 map is available.

## 7. Wright fixed-R: a per-cofactor mirage destroyed by family restoration

Wright 2026 Theorem 2.1, printed p. 4, bounds

\[
\mathcal B(M,N,A;R)
=\sum_{a,m,n\atop(m,nR)=1}
\alpha_m\beta_n\nu_a
 e\!\left(\vartheta\frac{a\bar m}{nR}\right)
\]
for arbitrary dyadic coefficients, with `M<<N^2` and polynomially bounded fixed `R`.

Grant the most favorable primitive slice `(m,a)=1` and fix one cofactor

\[
c=N^\sigma.
\]

After Route125 Poisson in `f`, map Wright variables by

\[
R=c,\qquad N_{\rm th}=p=N^{1/2-\sigma},
\qquad M_{\rm th}=N^\beta,
\]

\[
A_{\rm th}=H=N^{\beta-1/2},
\qquad \vartheta=N.
\]

Including the Poisson prefactor, all three coefficient `L^2` norms, the fixed-factor `R^{1/4}`, and the explicit conductor factor, Wright's five displayed terms give exponents

\[
E_1=\beta+\frac7{16}-\frac{3\sigma}{8},
\]
\[
E_2=\frac{3\beta}{4}+\frac9{16}-\frac\sigma2,
\]
\[
\boxed{E_3=\frac{21\beta}{20}+\frac9{20}-\frac\sigma2,}
\tag{7.1}
\]
\[
E_4=\frac{13}{20}(\beta+1-\sigma),
\qquad
E_5=\frac\beta2+\frac{11}{16}-\frac{7\sigma}{8}.
\]

For a single fixed cofactor, (7.1) can be power-saving when

\[
\sigma>\frac{21\beta-11}{10}.
\]

This looks like a small overlap with `G_beta` when `beta<6/11`. It is **not** a completed subregion, because Wright's theorem keeps `R` fixed. The G350 anatomy contains `asymp N^sigma` possible cofactors in a dyadic band. Restoring them by triangle makes the **third Wright term alone** have exponent

\[
\boxed{
E_{3,\rm restored}
=\frac{21\beta}{20}+\frac9{20}+\frac\sigma2>1
}
\tag{7.2}
\]
throughout H5.

Even granting an optimistic square-root gain in the outer `c` family — a theorem Wright does **not** provide — leaves

\[
\frac{21\beta}{20}+\frac9{20}.
\]

Its wall is `beta=11/21`, while

\[
\frac{10}{19}>\frac{11}{21}.
\]

At the H5 entrance `beta=10/19`, the exponent is already

\[
\frac{381}{380}>1.
\]

Therefore fixed-R Wright cannot legally complete any open G_beta exponent region after the full cofactor-family count is restored.

## 8. Baker prime-variable reciprocal theorem does not attach

Baker 2012 Theorem 2, printed p. 352, states

\[
\sum_{q\sim Q}\max_{(a,q)=1}|S_q(a;x)|
\ll_\varepsilon
(Q^{11/10}x^{4/5}+Qx^{11/12})Q^\varepsilon,
\]

for

\[
Q^{1/2}\le x\le2Q,
\]
where `S_q(a;x)` is a sum over **prime** reciprocal variable `p`.

The Route125 reciprocal variable is the long `m` carrying

\[
\kappa(m)=\mu*\mu,
\]
not a prime indicator. Thus the theorem has the wrong coefficient class.

Even if one illegally/restrictively kept only prime `m`, its length would be

\[
x=M=N^\beta>N^{1/2}\asymp Q
\]
by a fixed power for every H5 `beta>1/2`, violating Baker's upper range `x<=2Q`. Hence Baker does not close even that prime diagnostic in this coordinate.

## 9. Yang/BFI-style well-factorable distribution does not attach directly

Yang Theorem 1.2, printed p. 4 of arXiv:2608.13299, controls a convolution

\[
\ell p\equiv a\pmod{dq}
\]
with an **unweighted** `ell`-sum, a prime variable `p`, arbitrary divisor-bounded `d~x^theta`, and a well-factorable `q` coefficient, under

\[
0<\theta<\nu-\varepsilon.
\]

The actual H5 product `mf` has coefficient `kappa(m)` and neither factor is prime, so there is already no direct coefficient-preserving map to Yang's theorem. Expanding the logarithm to expose a prime factor leaves the `kappa(m)` weight inside the complementary product variable, while Yang's `ell` variable is unweighted.

There is a separate modulus issue. The exact `mu(a)` weight on the prime/giant-prime anatomy is not supplied as a well-factorable weight on the **full** square-root modulus. Yang defines well-factorability by requiring a bounded convolution factorization for **every** split of the advertised level; one selected decomposition `a=pc` is not that hypothesis. If one instead puts the giant prime `p` into Yang's arbitrary `d`-slot and only the small cofactor `c` into the well-factorable `q`-slot, then sufficiently small `c` may be support-compatible with well-factorability, so that support objection alone is not decisive. The direct map still fails earlier: the actual product variable carries `kappa(m)`, whereas Yang's `ell`-sum is unweighted.

Furthermore Yang's displayed bound is `<<_{epsilon,A,a}`, with implied constant depending on a fixed residue `a`, whereas the Goldbach residue here is the growing fixed target `N`. No uniformity in that growing residue is stated. Thus Yang cannot be imported as a pointwise fixed-Goldbach-target theorem even if the coefficient geometry were repaired.

No BFI theorem is used positively in G350; “BFI-style” here only denotes the same well-factorable modulus architecture.

## 10. Route106/113 factor-moving does not complete the cofactor band

Route113's exact fixed-giant-prime completion has the truncated identity

\[
F_p(z)=\sum_{mb=z\atop P^+(m)<p}\mu(m)\log b.
\]

It equals a complete `Lambda` convolution only when the largest-prime cutoff is inactive. In the symmetric modulus scale `a~N^{1/2}`, the Route113 condition for automatic inactivity would require the cofactor exponent

\[
\sigma<t-1/2=0.
\]

Every positive-cofactor row in `G_beta` violates this. Attempting to complete the truncated sum therefore restores the omitted correction faces instead of producing a new easy prime correlation. This is exactly the partial-anatomy bookkeeping guardrail: one cannot complete only the desired principal piece and discard the compensation terms.

For the prime atom `c=1`, completion simply returns a prime-modulus version of the original fixed-target hard face; no new average is created.

## 11. Fixed-N, signs, and principal-term audit

1. `N` remains fixed in every derivation. Maynard and Baker have residue-uniform/maximal statements, and Wright has explicit uniform dependence on the phase parameter. No target averaging is used.
2. The `mu(a)` signs are preserved. Broad G_beta density is used only to reject a counting-density deletion; no signed lower bound is inferred from it.
3. The semiprime witness has fixed sign `mu(a)=+1`, so the modulus sign cannot cancel internally in that subfamily. The remaining `kappa(m)` sign is exactly the unresolved H5 cancellation.
4. Principal/zero terms are not deleted sectorwise. The harmonic weight calculation shows why: the selected anatomy carries target-scale or larger principal envelope. Route128/133's **global** zero-mode theorem remains intact and is not redistributed across the anatomy.
5. Ordinary positive Cauchy/BDH is not used to claim a saving. The only mention of a square-root `c` family gain in §7 is explicitly an *optimistic hypothetical* used to show that even such a gain would miss the H5 scale.

## 12. First exact obstruction

The first exact obstruction after granting Route138 is the divisor gap

\[
\boxed{
P^+(a)=p,\quad a=pc,\quad c<N^{\beta-1/2-\eta}
\Longrightarrow
a\text{ has no divisor in }
(N^{\beta-1/2+\eta},N^{1/10-\eta}).
}
\tag{12.1}
\]

It produces a positive-density broad squarefree family and a fixed-sign primitive semiprime subfamily of theorem-scale progression mass. Maynard's other Type-II variants fail on the same lower sequence-length inequality; fixed-R Wright loses after restoring the cofactor family; Baker has the wrong reciprocal coefficient/range; Yang/BFI-style estimates have coefficient/factorability/fixed-residue mismatches; Route106 factor-moving restores the missing correction faces.

Thus no genuine completion subregion of the nonfactorable H5 complement is certified by the tested existing inputs.

Goldbach remains OPEN.
