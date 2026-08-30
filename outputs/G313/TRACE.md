# G313 TRACE — selected-residue fixed-fiber theorem from KKL/MTW machinery

Date: 2026-08-30
Durable child: `goldbach-g313-260830`
Logical session: `s_b14ae0e317b033628ac1aec4`

## T0. Task and guardrails

Task: starting from G258 / Parent Route122, formulate the weakest fixed-fiber generalized-von-Neumann / box-norm theorem sufficient for the post-Bombieri–Vinogradov Route111 residual, then inspect the proofs of KKL 2026, MTW 2026, and MRTTZ to decide whether quantitative concatenation plus Möbius Gowers uniformity proves that theorem in any anisotropic dyadic region. The Goldbach target `N` is fixed and adversarial.

Hard guardrails used throughout:

- no averaging over `N` unless a cited theorem explicitly has every-target uniformity;
- no ordinary `b` or `q` localization as a hidden shortcut; Route121/126 says such localization exposes the `b=2` / `q=1` atom;
- no Cauchy/BDH conclusion is counted as progress unless its diagonal and off-diagonal losses are restored;
- all gcd and nonprimitive residue classes remain present unless a theorem removes them; the present Gowers/box theorems have no primitive-character hypothesis at all;
- no Poisson transform is used here, so there is no zero-frequency term to suppress; endpoint collars are inherited from Route117 and are put into deterministic cutoff weights;
- signs are preserved except for the explicitly analyzed one-Cauchy long-fiber experiment.

No Lean/lake and no push are used.

## T1. Exact Route111 starting object

Parent Route111 gives, after the certified maximal Möbius-BV collar,

\[
Q_{\rm BV}=N^{1/2}L^{-B_0},\qquad L=\log N,
\]

and the exact residual

\[
\mathcal R(N)
=
\sum_{2\le b\le N^{1/2}L^{B_0}}(\log b)
\sum_{Q_{\rm BV}<a<(N-R)/b}
\mu(a)\mu(N-ab),
\tag{T1.1}
\]

where `R=exp((log log(3N))^3)`. Route117 permits central endpoint collars to be inserted at arbitrary logarithmic precision. Route126 warns that a theorem stable under ordinary `b` localization contains the fixed `b=2` pointwise two-Möbius problem.

A smooth dyadic block has the model

\[
S_{A,B}(N;W)=
\sum_{a\asymp A}\sum_{b\asymp B}
\mu(a)\mu(N-ab)W(a,b),
\tag{T1.2}
\]

where `W` is predetermined, independent of the Möbius signs, incorporates central/end-point constraints, and

\[
A\gtrsim N^{1/2}L^{-B_0},\qquad AB\lesssim N.
\tag{T1.3}
\]

There are `O(L)` dyadic choices of `A`, `O(L)` of `B`, hence `O(L^2)` boxes. The physical `log b` costs at most one extra power of `L`.

If a normalized dyadic theorem gives

\[
\left|\mathbb E_{a\asymp A,b\asymp B}
\mu(a)\mu(N-ab)W(a,b)\right|\ll L^{-J},
\tag{T1.4}
\]

then a block contributes at most `N L^{1-J}` after restoring `log b`, and all boxes contribute `O(N L^{3-J})`. Thus `J>4` suffices for `o(N/L)`; any additional fixed polylog smoothing/partition loss is absorbed by asking for the corresponding spare powers. This is the full family-count ledger.

## T2. G258 one-CS hyperbolic fiber and its exact limitation

G258 defined

\[
\|g\|_{\mathrm{Hyp}_{N;A,B}(W)}^2
=
\mathbb E_{a\asymp A}
\left|\mathbb E_{b\asymp B}g(N-ab)W(a,b)\right|^2.
\tag{T2.1}
\]

Since `|mu(a)|<=1`, one Cauchy-Schwarz gives

\[
\left|\mathbb E_{a,b}\mu(a)g(N-ab)W(a,b)\right|
\le \|g\|_{\mathrm{Hyp}}.
\tag{T2.2}
\]

Expanding the square gives

\[
\mathbb E_{a,b_0,b_1}
 g(N-ab_0)\overline{g(N-ab_1)}\Omega(a,b_0,b_1),
\tag{T2.3}
\]

and the polynomial difference is exactly

\[
(N-ab_1)-(N-ab_0)=-a(b_1-b_0).
\tag{T2.4}
\]

The diagonal `b_0=b_1` has normalized size `asymp 1/B`. Consequently the direct second-moment target

\[
\sum_{a\asymp A}
\left|\sum_{b\asymp B}\mu(N-ab)W(a,b)\right|^2
\ll_J AB+A B^2L^{-2J}
\tag{T2.5}
\]

gives

\[
|S_{A,B}(N;W)|\ll N(B^{-1/2}+L^{-J})
\tag{T2.6}
\]

when `AB~N`.

This diagonal is genuine. Therefore a positive one-CS/box-norm architecture cannot be a full Route111 theorem: for bounded `B`, especially `b=2`, `B^{-1/2}` is order one. This is exactly the Route121/126 atom guardrail, now visible quantitatively in the G258 norm itself.

If the total reassembly loss outside (T2.6) is bounded by `L^F`, the diagonal is harmless only when

\[
B\gg L^{2(F+1)+\varepsilon}.
\tag{T2.7}
\]

For the simple ledger `F=3` (two dyadic family counts plus `log b`), a safe sufficient threshold is

\[
B\gg L^{8+\varepsilon}.
\tag{T2.8}
\]

Thus (T2.5) is a meaningful long-fiber target, not a theorem for the whole residual.

## T3. Weakest full-route fixed-fiber GVN interface

Because ordinary dyadic/localizer uniformity would isolate `b=2`, the genuinely weakest theorem suggested by Route126 is not a theorem for every `b` box. It is a theorem for the **single canonical signed post-BV aggregate**, keeping the outer Möbius sign.

Let `w_N(a,b)` denote the exact deterministic Route111 post-BV weight: it contains the inequalities in (T1.1), any already-certified central endpoint collars, and the normalized factor `(log b)/L`. It is fixed before seeing Möbius signs and is **not** allowed an arbitrary `b` localizer. Define

\[
\mathcal T_N(g)
:=\frac1N
\sum_{a,b}\mu(a)g(N-ab)w_N(a,b).
\tag{T3.1}
\]

A sufficient fixed-fiber GVN proposition is:

> **FF-GVN(J).** For every fixed `J>0` there exist fixed `s,c,C>0` such that for every sufficiently large fixed even `N` and every 1-bounded `g` supported on the relevant interval,
> \[
> |\mathcal T_N(g)|
> \ll L^C\|g\|_{U^s([1,N])}^{c}+L^{-J}.
> \tag{T3.2}
> \]
> The constants are uniform in the fixed target `N`; all gcd/nonprimitive fibers are included; the only weight is the canonical nonlocalizable Route111 weight.

MTW Proposition 4.1 gives, for every fixed `s,M`,

\[
\|\mu\|_{U^s([1,N])}\ll_M L^{-M}.
\tag{T3.3}
\]

Taking `g=mu` and `M` large relative to `(J+C)/c` makes (T3.2) arbitrarily logarithmically small. Since `w_N` includes `(log b)/L`, `T_N(mu)=o(L^{-2})` already implies `R(N)=o(N/L)`; with any box decomposition one asks for the spare powers from T1.

Why this is weaker than an ordinary dyadic GVN theorem: it does not allow insertion of a smooth cutoff selecting `b=2` or a single dyadic `b` box. If a proposed proof is uniform under such localizers, Route126 says it has silently strengthened (T3.2) to the fixed-slope two-Möbius theorem.

For the long-fiber sector alone, the stronger positive target (T2.5) remains natural. The exact missing full-route theorem is (T3.2) or an equivalent sign-preserving nonlocalizable statement.

## T4. Geometry of the selected fiber

For fixed `a`, the reflected arguments

\[
x=N-ab,\qquad b\asymp B,
\tag{T4.1}
\]

run along one selected residue class

\[
x\equiv N\pmod a.
\tag{T4.2}
\]

In the one-CS expansion, for each `a` the local box is more precisely a **pointed** degree-one box based at the single target `N`:

\[
\left|\mathbb E_{b\asymp B}g(N-ab)W(a,b)\right|^2.
\tag{T4.3}
\]

A standard box norm instead averages the basepoint `x`:

\[
\sum_x\mathbb E_{h,h'}g(x+ah)\overline{g(x+ah')}.
\tag{T4.4}
\]

These are not the same measure. Equivalently, after pushing (T4.3) to the argument variable, one sees one progression of density about `1/A`, and the residue class itself depends on the same varying `a`. This is the exact “selected-residue fixed-fiber” issue.

## T5. KKL 2026 primary-source audit

Primary source: N. Kravitz, B. Kuca, J. Leng, *Quantitative concatenation for polynomial box norms*, Advances in Mathematics 489 (2026), 110820; arXiv:2407.08636.
Cached source archive SHA-256:
`1ac0b040d42e3067e6e0a147cc44e7bb5306841f1f4e229fec9e12fb4a7295fc`.

### T5.1 Theorem 1.1, pp. 4–5

KKL Theorem 1.1 controls a dense ambient counting operator

\[
\sum_{\mathbf x\in\mathbb Z^D}\mathbb E_{z\in[N^{1/d}]}
 f_0(\mathbf x)\prod_j f_j(\mathbf x+\mathbf p_j(z))
\tag{T5.1}
\]

by a single global box norm, with polynomial losses in the density parameter `delta`. The functions are 1-bounded and supported on `[N]^D`. There is no arithmetic primitive/nonprimitive condition because this is an additive-combinatorial theorem.

### T5.2 Theorem 1.6, p. 6: growing coefficients

The more relevant growing-coefficient theorem assumes

\[
C\delta^{-C}\le K\le T(N_0/V)^{1/d},
\tag{T5.2}
\]

for polynomial coefficients bounded by `V`, ambient side length `N_0`, and scalar parameter length `K`; a large dense ambient count then implies a global box norm in the leading-coefficient directions.

Crucial positive check: coefficient size / anisotropy is **not** the fundamental obstruction here. For a frozen direction `a~A`, the linear polynomial `P(b)=-ab` has `d=1`, `V~A`; taking ambient scale `N_0~AB` and parameter length `K~B`, the upper condition is

\[
B\lesssim N_0/A\asymp B.
\tag{T5.3}
\]

So the hyperbolic scaling exactly saturates KKL's allowed growing-coefficient scale.

### T5.3 Theorem 1.10, p. 7: quantitative concatenation

KKL Theorem 1.10 is the key concatenation input. It assumes

\[
C\delta^{-C}\le H\le M,
\qquad H^d M V\le N_0,
\tag{T5.4}
\]

and converts an average over parameter `h` of **global** local box norms

\[
\mathbb E_h\|f\|_{C_1(h)[\pm M],\ldots,C_s(h)[\pm M]}^{2^s}
\tag{T5.5}
\]

into one global box norm. Again every local box norm includes a sum over the ambient basepoint.

### T5.4 Proof-level mismatch

KKL's PET proof (source Section 4, around source lines 977 onward) repeatedly applies Cauchy-Schwarz / van der Corput and shifts the dense ambient variable `x`. The concatenation proof (model proof beginning around source line 1640) expands global box norms, shifts `x`, duplicates differencing variables, and uses equidistribution after averaging the basepoint.

Route111 after one CS instead supplies pointed boxes (T4.3) at the prescribed `N`. KKL Theorem 1.10 has no pointed-basepoint analogue. Two attempted encodings make the missing quantifier explicit:

1. **Pointed-box encoding.** Insert a basepoint weight selecting `x=N` into the global box expansion. Its relative ambient density is `O(1/N_0)`, so the hypothesis size `delta` collapses correspondingly; this is far below the uniform dense regime used by the theorem.
2. **Residue-class encoding.** Reparameterize the arguments `x=N-ab`. For fixed `a`, the set has density `~1/A`, but its residue indicator `1_{x congruent N (mod a)}` depends on the same parameter `a` whose directions one wants to concatenate. KKL Theorem 1.10 requires one fixed function `f` while averaging `h`; it does not permit the ambient cutoff itself to depend on `h=a`. Freezing `a` removes exactly the cross-`a` concatenation one hoped to use.

If one nevertheless freezes `a` and pays a density `delta~1/A`, Theorem 1.6's lower quantitative condition becomes schematically `B >= C A^C`. The published theorem supplies only an unspecified polynomial loss and therefore yields no certified near-square-root post-BV region, where `A` and `B` differ by at most logarithmic powers at the root and then `A` dominates farther out. This is secondary to the structural parameter-dependent-residue mismatch, but confirms the exponent ledger.

Conclusion: KKL solves the **direction concatenation** scale that Route111 would like, but not the **selected-basepoint/residue transference**.

## T6. MTW 2026 primary-source audit

Primary source: L. Matthiesen, J. Teräväinen, M. Wang, *Quantitative asymptotics for polynomial patterns in the primes*, Mathematika 72 (2026), e70103; arXiv:2405.12190.
Cached source archive SHA-256:
`49ee006a06881898376e03f111ed1bc708bb25448087a5369cf04f93e25b39e9`.

### T6.1 Theorem 1.2, pp. 2–3

For fixed **univariate** integer polynomials `P_i`, with the stated top-degree separation condition, MTW prove

\[
\frac1{M^{d+1}}
\sum_{n\le M^d}\sum_{m\le M}
\prod_i\mu(n+P_i(m))
\ll_A(\log M)^{-A}.
\tag{T6.1}
\]

The theorem retains a macroscopic common translate `n` and averages it. No Dirichlet-character primitiveness condition occurs.

The authors explicitly remark (paper p. 2; source line 163) that Tao–Ziegler works for multivariate polynomials and that an extension of their Proposition 3.1 to multivariate polynomials would be needed for the analogous quantitative extension.

### T6.2 Proposition 3.1, pp. 6–9

MTW's quantitative generalized von Neumann proposition treats univariate `P_i(y)`, supports functions on a dense interval, allows an arbitrary 1-bounded parameter weight `theta(m)`, and gives

\[
|\text{dense average}|
\ll |c_k|^K\big(M^{-1}+\|f_k\|_{U^s}\big)^{1/K},
\tag{T6.2}
\]

with the leading coefficient satisfying

\[
|c_k|\le M^{\eta},
\tag{T6.3}
\]

for `eta>0` sufficiently small in terms of degree.

A direct freeze-`a` attempt with `P(b)=-ab` has parameter length `M~B` and coefficient `|c_k|~A`, so it requires

\[
A\le B^{\eta}.
\tag{T6.4}
\]

This is impossible throughout the Route111 post-BV square-root corridor for sufficiently large `N`: there `A` is at least square-root up to logarithms and `B` is at most square-root up to logarithms, while `eta` is a fixed small constant. Thus MTW Proposition 3.1 fails the anisotropic coefficient ledger even before the fixed-target quantifier is addressed.

### T6.3 Proposition 4.1, p. 9

For every fixed `k,A`,

\[
\|\mu\|_{U^k[M]}\ll_A(\log M)^{-A}.
\tag{T6.5}
\]

This is exactly the strong number-theoretic input desired by (T3.2). The issue is transferring it to the selected fiber.

### T6.4 Theorem 1.3 and the “almost all” quantifier

MTW also control single polynomial averages only after averaging the other variable in absolute value. Their Corollary 1.4 is explicitly an almost-all-`n` statement; the Bateman-Horn prediction would require all `n`. Therefore the paper itself distinguishes its averaged result from every-fiber uniformity. A prescribed Goldbach target may lie in the exceptional set.

### T6.5 Proof architecture

The proof of Proposition 3.1 first uses Cauchy-Schwarz to remove the parameter weight, then applies Peluse-type box norm control to a dense `n` sum and Fourier-expands box cutoffs before applying global Gowers-Cauchy-Schwarz. The proof of the Möbius theorem (paper p. 14; source lines 622–638) is simply: Proposition 3.1 + Proposition 4.1. There is no hidden step upgrading dense-average Gowers uniformity to a selected fixed residue.

Conclusion: MTW provides the needed arbitrary-log Möbius `U^s` input, but its published GVN has both the wrong coefficient range for `P(b)=-ab` and the wrong dense-common-shift quantifier.

## T7. MRTTZ primary-source audit

Primary source: K. Matomäki, M. Radziwiłł, T. Tao, J. Teräväinen, T. Ziegler, *Higher uniformity of bounded multiplicative functions in short intervals on average*, Annals of Mathematics (2023); arXiv:2007.15644.
Cached source archive SHA-256:
`f906c17cfefba942a46df1e7f6ae76a5a21ce09cae63eccce088fc9d3a2bf677`.

### T7.1 Theorem 1.10, p. 10

For multivariate polynomial parameters `m in [X^epsilon]^r`, pairwise nonconstant polynomial differences, MRTTZ prove for Liouville

\[
\mathbb E_{\mathbf m\in[X^\varepsilon]^r}
\left|
\mathbb E_{n\le X}
\prod_i\lambda(n+P_i(\mathbf m))
\right|=o(1).
\tag{T7.1}
\]

This is genuinely multivariate in the polynomial parameters, but the common translation `n` remains macroscopically averaged. Page 11 explicitly notes that taking the short shift bounded in the associated Chowla corollary would amount to settling Chowla.

For G313 this theorem is used as proof architecture; its displayed theorem is stated for Liouville. MTW supplies the explicit quantitative Möbius theorem/Gowers input.

### T7.2 Section 7 proof: where the basepoint average is used

The proof rewrites the pattern average with an arbitrary unimodular parameter weight `c_X(m)` but still keeps `E_n`. Tao–Ziegler box norm control yields averaged box norms; concatenation reduces them to Gowers norms. After expanding, the proof arrives at an average over short-interval basepoints of the form

\[
\sup_M\mathbb E_{n\le N-M}
\|f\|_{U^s[n,n+M]}=o(1),
\tag{T7.2}
\]

and then applies the paper's short-interval Gowers uniformity theorem, which is explicitly **on average over the basepoint**.

Thus the proof itself identifies the absent input for Route111: a pointwise/selected-fiber version at the prescribed target. Markov or “almost all basepoints” cannot be specialized to adversarial fixed even `N`.

Conclusion: MRTTZ's multivariate parameter technology does not remove the common-shift averaging quantifier.

## T8. Can KKL + MTW/MRTTZ prove any new post-BV anisotropic region?

No region is certified by the published statements/proofs.

The strongest favorable facts are:

1. after one CS the algebraic difference is only the bilinear direction `a h`;
2. KKL's Theorem 1.6 can accommodate coefficient scale `A` and parameter scale `B` at `AB~N`;
3. KKL's Theorem 1.10 is designed to concatenate variable multilinear directions such as `a h`;
4. MTW Proposition 4.1 gives arbitrary-log global Möbius Gowers uniformity.

But the bridge needed between 3 and 4 is not in the literature:

\[
\boxed{
\text{average of pointed/selected-residue boxes at fixed }N
\quad\Longrightarrow\quad
\text{global additive }U^s\text{ control}
}
\tag{T8.1}
\]

with quantitative losses small enough for the Route111 ledger.

KKL concatenates global basepoint-averaged box norms, MTW controls dense translation patterns, and MRTTZ ultimately averages short-interval basepoints. None supplies (T8.1) uniformly for a prescribed target.

There is therefore no legitimate exponent inequality to optimize into a positive post-BV polygon: the theorem application fails at the measure/quantifier interface before the KKL exponent conditions become decisive.

## T9. Exact missing propositions

### T9.1 Long-fiber pointed box transference

For `B` large enough that the diagonal is harmless, a clean missing proposition is:

> **SRBC(J) — selected-residue box concatenation.** For fixed `J`, there exist fixed `s,c,C` such that, uniformly for every fixed even `N`, every post-BV dyadic `A,B` and every predetermined smooth dyadic weight `W`,
> \[
> \mathbb E_{a\asymp A}
> \left|\mathbb E_{b\asymp B}g(N-ab)W(a,b)\right|^2
> \ll B^{-1}+L^C\|g\|_{U^s([1,N])}^{c}+L^{-2J}.
> \tag{T9.1}
> \]
> All residue classes, including nonprimitive ones, are included.

With `g=mu` and MTW Proposition 4.1, this proves the G258 second moment in all boxes where `B` exceeds the polylog threshold required by the diagonal/family ledger. This is a precise relative/pointed analogue of what KKL concatenation would need to supply.

T9.1 is not asserted true for arbitrary adversarial `g`; it is the exact transference proposition one would have to prove (possibly under a pseudorandomness hypothesis stronger than ordinary global `U^s`). The existing KKL theorem does not imply it.

### T9.2 Full-route nonlocalizable fixed-fiber GVN

Because T9.1 cannot cover bounded `B`, the weakest full Route111 interface remains FF-GVN(J), (T3.2): a sign-preserving theorem for the one canonical aggregate, with no ordinary `b`-localizer uniformity.

Any theorem advertised as both sufficient for all Route111 boxes and stable under arbitrary dyadic/smooth `b` localizers must in particular prove the fixed `b=2` two-Möbius atom. That is not a consequence of KKL/MTW/MRTTZ and is exactly the Route126 no-free-lunch warning.

## T10. Final classification

- Route111 post-BV residual and collar setup: **imported proved/exact parent reduction**.
- One-CS hyperbolic fiber inequality: **proved elementary**.
- One-CS diagonal obstruction for bounded `B`: **exact**.
- KKL coefficient scale `V~A`, parameter scale `K~B` at `AB~N`: **compatible with Theorem 1.6 upper scale**.
- KKL supplies selected-residue/pointed box concatenation: **NO**.
- MTW Proposition 3.1 applies after freezing `a~A` in post-BV range: **NO; `A<=B^eta` fails**.
- MTW supplies arbitrary-log global Möbius Gowers uniformity: **YES, Proposition 4.1**.
- MRTTZ multivariate theorem removes the common dense shift/basepoint average: **NO**.
- Published KKL + MTW/MRTTZ yields a new post-BV anisotropic dyadic region for fixed adversarial `N`: **NO REGION FOUND / theorem interface fails before exponent optimization**.
- Exact missing long-fiber proposition: **SRBC(J), (T9.1)**.
- Exact weakest full-route proposition respecting Route126 localization guardrail: **FF-GVN(J), (T3.2)**.
- Goldbach conjecture: **OPEN**.

## T11. Source hashes / pre-write scope baseline

Project/task hashes recorded before writing G313:

- `00_RESEARCH_PROTOCOL.md`: `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`
- `tasks/G313.md`: `43344cde03c428615846a7e41e11f74cfc628264594fa83eaafc8b41d1975722`
- `PARENT_ROUTE_111...`: `fd13a3e30755e0222c2b477323a76a60b358bceda04ff275ae018334fa1e85ea`
- `PARENT_ROUTE_122...`: `1370455d5a8841fde8fab1c2cb4c6e11b13185162fd34378752960187f20c801`
- `PARENT_ROUTE_126...`: `41caade004bc47cdfbe41436e2476382cc5d2db4f47a066aac678aaab6f59229`

Primary archive hashes are recorded in T5–T7.

Before the first G313 write, `outputs/G313` was absent and `git status --porcelain -- outputs/G313` was empty.

## T12. Finalization evidence

- `RESULT.md` was frozen after substantive review and was not edited after the digest below.
- Frozen RESULT SHA-256: `1045da97f30c8b40335a30f1e2c991c7f28f97bce76c2425cb435767108ed9f1`.
- RESULT structure verified: Verdict; Route111/family ledger; one-CS diagonal guardrail; weakest full-route bridge; selected-fiber geometry; KKL, MTW and MRTTZ primary-source audits; exact missing proposition; source ledger; Goldbach OPEN.
- Pre-write baseline: `outputs/G313` did not exist and scope-restricted git status was empty.
- Post-write scope check: `git status --porcelain -- outputs/G313` reports only `?? outputs/G313/`; recursive file count is exactly 2 (`RESULT.md`, `TRACE.md`).
- Local Shell tool history contains no workspace write outside `outputs/G313`; all other Goldbach-workspace operations were reads, searches, PDF/source inspection, hashes, or status checks. The required LWS bind/completion operations mutate only LWS durable state in the separate LWS repo.
- No Lean/lake and no push were run.
