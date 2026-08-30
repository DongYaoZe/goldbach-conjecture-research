# G25 RESULT — pseudorandom majorants, restriction estimates, and 2-fold convolution positivity

## Bottom line

**[open] Goldbach is not proved here.** The standard prime transference package — a pseudorandom/Fourier-decaying majorant, a bounded dense model, Fourier-sup approximation, and an `ell^p` restriction estimate for some `p>2` — has a genuine endpoint mismatch for a **binary** convolution. It is strong enough to prove an almost-all result, but not pointwise positivity for every sufficiently large even target.

**[proved_lemma] Minimal target-uniform transfer principle.** On a finite abelian group `G`, use normalized convolution

`(f_1*f_2)(t) = E_x f_1(x) f_2(t-x)`

and normalized Fourier transform. Suppose nonnegative dense models `g_i` satisfy

- `0 <= g_i <= 1+rho`,
- `E g_1 + E g_2 >= 1+delta`, with `0 <= rho < delta`.

Then for every `t`,

`(g_1*g_2)(t) >= c_0 := (1+rho)(delta-rho) > 0`.

Indeed, with `u_i=g_i/(1+rho)`, `0<=u_i<=1` and `u_1(x)u_2(t-x) >= u_1(x)+u_2(t-x)-1`; averaging proves the bound.

Consequently, if the sparse prime weights `f_i` satisfy the **target-uniform signed bilinear discrepancy estimate**

`sup_{t in T} |(f_1*f_2)(t)-(g_1*g_2)(t)| < c_0`,

then `(f_1*f_2)(t)>0` for every `t in T`.

Equivalently, writing

`D(chi)=fhat_1(chi)fhat_2(chi)-ghat_1(chi)ghat_2(chi)`,

the needed endpoint condition is

`sup_{t in T} |sum_chi D(chi) chi(t)| < c_0`.

This phase-sensitive inverse-Fourier `L^infinity` estimate is the clean minimal transfer condition found here. It is weaker and more realistic than demanding the absolute Wiener norm `sum_chi |D(chi)|` to be small.

## Prime-specific sufficient package

**[conditional]** The following package would imply that every sufficiently large even integer is a sum of two primes. For every sufficiently large target scale, perform the usual `W`-trick and use a cyclic embedding/support cutoff that prevents wrap-around. For every even target choose locally admissible reduced residue classes `b_1,b_2` whose sum matches the target modulo `W`, and let `f_i` be positive normalized weights supported exactly on primes in the two classes.

1. **Majorant and dense-model input.** `0<=f_i<=nu_i`; the `nu_i` have sufficiently strong Fourier decay/pseudorandomness, and the `f_i` obey a uniform restriction estimate `||fhat_i||_p=O(1)` for some fixed `p>2`, enough to construct nonnegative models `g_i` with `||g_i||_infinity<=1+rho` and preserved means.
2. **Local density margin.** Uniformly, `E g_1+E g_2>=1+delta` for fixed `delta>rho>=0`. Hence the preceding lemma gives `g_1*g_2(t)>=c_0=(1+rho)(delta-rho)` at every target.
3. **Binary endpoint input.** Uniformly for every admissible target,
   `|(f_1*f_2)(t)-(g_1*g_2)(t)| <= c_0/2`.
   Equivalently, the signed Fourier product discrepancy has inverse transform bounded by `c_0/2` on the target set.

Then `(f_1*f_2)(t)>=c_0/2>0`, so the target has a prime-prime representation. Uniform validity of this package on all sufficiently large scales gives strong Goldbach above a finite threshold.

**Status:** item 1 is represented by established prime restriction/majorant technology in suitable W-tricked settings; item 2 is a standard local-density requirement and is not the obstruction for the full prime set; **item 3 is open** and is the substantive missing input.

A useful frequency-split version of item 3 is: identify structured/major frequencies whose signed contribution has an explicit positive main term, and prove

`sup_{t in T} |sum_{chi in minor} fhat_1(chi) fhat_2(chi) chi(t)| = o(1)`.

That is essentially the transference-language form of the missing pointwise binary minor-arc estimate.

## Why the familiar `p>2` restriction package stops at “almost all”

**[proved_lemma]** Standard dense-model arguments give

`||fhat_i-ghat_i||_infinity <= epsilon`

and `ell^p` bounds `||fhat_i||_p, ||ghat_i||_p <= M`. With

`D = fhat_1 fhat_2 - ghat_1 ghat_2`,

one gets

`||D||_infinity = O(epsilon)`, and `||D||_{p/2}=O(M^2)`.

For an **almost-all** conclusion, it suffices to make `||D||_2` small, because Plancherel plus Cauchy–Schwarz controls the size of the physical exceptional set. Interpolation works when `p/2<2`, i.e. `p<4`; hence the useful range `2<p<4`.

For a cancellation-free **pointwise** conclusion one might try to make `||D||_1` small. The same interpolation mechanism would require `p/2<1`, i.e. `p<2`. At `p=2` there is no positive smallness exponent, and for `p>2` the target exponent 1 lies below the controlled exponent `p/2`.

This exactly explains the binary endpoint: the third Fourier factor present in ternary/3-term problems is absent.

## Why `p<2` is not an available repair for primes

**[proved_lemma]** A uniform below-2 restriction moment for the naturally normalized prime weight is incompatible with Parseval. Such a weight has mean `O(1)` but is about `log N` on a set of density about `1/log N`, so

`E |f|^2 asymp log N`.

Hence `sum_chi |fhat(chi)|^2 asymp log N`. Since the Fourier coefficients are uniformly `O(1)`, an `ell^p` moment with fixed `p<2` cannot stay uniformly bounded while the `ell^2` energy diverges.

This is consistent with Green–Tao's explicit remark that the prime/sieve restriction estimate is expected to fail logarithmically at the endpoint `p=2`.

## Two counterexamples showing ordinary Fourier pseudorandomness is insufficient

### 1. Sup Fourier closeness + `ell^q`, `q>2`, does not control a 2-fold convolution

**[proved_lemma]** Let `G=Z/MZ`, `g=1`, and

`h(x)=A(1_{x=0}-1/M)`, with `A=M^(1-1/q)` and fixed `q>2`; put `f=g+h`.

For large `M`, `f>=0`. For every nontrivial character,

`hhat(chi)=A/M=M^(-1/q) -> 0`,

and `sum |hhat|^q=O(1)`. Nevertheless

`(f*f)(0)-(g*g)(0)=(h*h)(0) asymp M^(1-2/q)`,

which grows. Thus `q>2` restriction plus Fourier-sup approximation does not even bound the pointwise binary convolution error.

### 2. Near-density `1/2`, excellent Fourier uniformity, but one sum is completely missing

**[proved_lemma]** In an odd cyclic group and for a fixed target `t`, partition all nonfixed points into pairs `{x,t-x}`. Choose exactly one element from each pair and omit the unique fixed point. The resulting set `A` has density `(M-1)/(2M)` and

`(1_A*1_A)(t)=0` exactly.

Choosing the representative in each pair randomly and applying Hoeffding plus a union bound shows there exist such `A` with

`max_{chi != 0} |1_Ahat(chi)| = O(sqrt(log M/M))`.

By Parseval, for every fixed `q>2`, the nonzero-spectrum `ell^q` mass tends to zero. Thus very small nontrivial Fourier coefficients and excellent `q>2` moments can coexist with an exactly absent binary sum. The dense threshold `>1/2` is therefore sharp, and ordinary Fourier uniformity does not repair the endpoint.

## Why absolute Fourier-product `ell^1` is also the wrong “minimal” demand

**[proved_lemma]** Although `||D||_1<c_0` is a sufficient pointwise transfer condition, it can be impossible for natural sparse prime self-convolution.

If `f` is a normalized prime-type weight with `E|f|^2 -> infinity` and `g` is any uniformly bounded dense model, set

`D(chi)=fhat(chi)^2-ghat(chi)^2`.

Then

`||D||_1 >= sum_chi (|fhat(chi)|^2-|ghat(chi)|^2) = E|f|^2-E|g|^2 -> infinity`.

So one must preserve and exploit Fourier phases; taking absolute values of every spectral contribution throws away the cancellation needed in a sparse binary problem.

**[refuted]** For the same Parseval reason, demanding ordinary `L^2`/`ell^2` closeness between the sparse prime weight and a uniformly bounded dense model cannot work: `||f-g||_2 >= ||f||_2-||g||_2 asymp sqrt(log N)`.

## Direct comparison with the primary literature

### Alsetri–Shao 2025 — the closest existing transference result checked

**[literature]** Ali Alsetri and Xuancheng Shao, *Density versions of the binary Goldbach problem*.

- arXiv: `2405.18576`, v2 19 Sep 2024, https://arxiv.org/abs/2405.18576
- Acta Arithmetica 218 (2025), no. 3, 285–295; published online 13 Jan 2025.
- DOI: `10.4064/aa240615-19-9`
- Journal page: https://www.impan.pl/en/publishing-house/journals-and-series/acta-arithmetica/online/115837/density-versions-of-the-binary-goldbach-problem

Relevant exact statements:

- **Theorem 1.1:** for every `epsilon>0` there is a subset of the primes of relative density `>1-epsilon` whose sumset misses a positive proportion of even integers.
- **Theorem 1.2:** local relative density `>1/2` in every reduced residue class implies representation of **almost all** even integers; the threshold is sharp.
- **Proposition 3.1:** a binary transference theorem assuming mean sum `>1`, `ell^p` restriction with `p in (2,4)`, and Fourier-decaying majorants; conclusion is positivity outside at most `eta N` targets.
- **Lemma 3.2:** constructs essentially 1-bounded dense approximants with Fourier-sup closeness.
- **Lemma 3.3:** the dense-model convolution is positive for **every** target.
- **Lemma 3.4:** the sparse-to-dense error is controlled only in `ell^2` after interpolating `ell^infinity` and `ell^{p/2}`; this yields the exceptional-set bound.

Thus their proof isolates precisely the same endpoint: dense positivity is pointwise, while sparse-to-dense transfer is only almost-all.

### Green 2005

**[literature]** Ben Green, *Roth's theorem in the primes*.

- arXiv: `math/0302311` (v3 7 Sep 2004), https://arxiv.org/abs/math/0302311
- Annals of Mathematics 161 (2005), no. 3, 1609–1636.
- DOI: `10.4007/annals.2005.161.1609`

Relevant statements:

- **Theorem 2.1 (Bourgain):** restriction theorem for the weighted primes for every `p>2`.
- **Lemma 6.2:** W-tricked prime measure has uniformly small nonzero Fourier coefficients, with explicit bound `2 log log W / W` in the paper's setup.
- **Lemma 6.6:** discrete majorant property `sum_r |ahat(r)|^p <= C(p)` for every `p>2`.

This is the archetypal “Fourier-sup pseudorandomness + `p>2` restriction” package.

### Green–Tao 2006

**[literature]** Ben Green and Terence Tao, *Restriction theory of the Selberg sieve, with applications*.

- arXiv: `math/0405581`, submitted 30 May 2004, https://arxiv.org/abs/math/0405581
- Journal de Théorie des Nombres de Bordeaux 18 (2006), no. 1, 147–182.
- DOI: `10.5802/jtnb.538`
- Publisher: https://jtnb.centre-mersenne.org/articles/10.5802/jtnb.538/

Relevant statement: **Theorem 1.1** gives the expected-order restriction estimate for prime-`k`-tuple exponential sums for every `p>2`; the immediately following remark explains that the endpoint `p=2` is expected to fail logarithmically by Parseval. The proof uses an enveloping Selberg sieve, and Propositions 4.1/4.2 give the associated restriction/extension estimates.

## Unresolved blockers

1. **[open] Pointwise signed bilinear error.** No primary theorem checked here supplies the uniform estimate
   `sup_t |f_1*f_2(t)-g_1*g_2(t)|=o(1)`
   for the relevant W-tricked prime weights. This is the main blocker.
2. **[open] Uniform minor-spectrum cancellation.** A promising equivalent formulation is a target-uniform signed minor-frequency bound after the structured frequencies are evaluated. Proving it is essentially the binary minor-arc difficulty, not a consequence of ordinary restriction theory.
3. **[open] Uniform target/residue bookkeeping.** Any theorem intended to cover every sufficiently large even integer must make the W-trick, residue-pair choice, support cutoff/no-wrap embedding, and error constants uniform across all target scales.
4. **[refuted] Upgrade Alsetri–Shao by the same interpolation.** Their `p in (2,4)` argument targets `ell^2`; changing “almost all” to “all” via the same mechanism would require below-2 restriction, which conflicts with prime Parseval energy.
5. **[refuted] Replace the missing estimate by absolute `ell^1` product closeness or ordinary `L^2` dense-model closeness.** Both can be structurally impossible for natural sparse prime weights.

## Assessment

**[proved_lemma]** The mathematically useful conclusion of G25 is an endpoint diagnosis: the minimal genuinely relevant extra hypothesis is not “more of the same” pseudorandomness. It is a **phase-sensitive, target-uniform bilinear/reflection-correlation estimate** for the two prime weights (or an equivalent uniform signed minor-spectrum estimate). Once that is supplied, the dense transference step is elementary and robust.

**[open]** Establishing that endpoint estimate for primes remains essentially as hard as the missing pointwise binary Goldbach analysis. The current transference/restriction technology checked here reaches almost-all binary positivity but not positivity for every sufficiently large even target.

## Session / Goal checkpoint at file creation

- LSM logical session: `s_32dbfd2cb5c6508916eac7e0`
- Active run while this file was written: `r_fa3cfb42b378d8d31c416270`
- LWS child: `goldbach-g25-260828` (bound successfully)
- Goal plan: `f1e2706ec9e345f6acadb9af2a42ea48`
- Goal status at this checkpoint: steps 1–4 completed; step 5 (save/hash/finalize) active.
- Local Lean compilation: not run.
- Write scope used: `outputs/G25/` only.
