# G25 TRACE — pseudorandom majorants / restriction / 2-fold transference

## 2026-08-28 19:36 +08:00 — initialization

- Durable LSM session started: `s_32dbfd2cb5c6508916eac7e0`; active run `r_fa3cfb42b378d8d31c416270`.
- Bound to LWS child `goldbach-g25-260828` successfully from the LWS repo.
- Goal mode started with five steps: protocol/task read; abstract two-fold criterion; literature check; comparison/blockers; final result/hash/completion.
- Read `00_RESEARCH_PROTOCOL.md` (SHA-256 `c5f248859d06d27b894996620f9a01c2ef03cf235cf47780801d059bee1fe662`) and `tasks/G25.md` (SHA-256 `297ca3e90143d1d9a75c4a2e8f7af210afc711c719a11d698a370694d5bc055b`).
- Write scope is strictly `outputs/G25/`. The shared protocol requests a shared audit entry, but the user explicitly forbids editing the audit log or other shared files; therefore this child records all substantive work here only.
- Local Lean compilation is forbidden and will not be run.

### Research target decomposed

We need an abstract statement of the form: for functions modeling primes in residue classes after the W-trick, identify hypotheses on a majorant `nu`, a dense model / bounded component, and Fourier/restriction control that force `(f*f)(N)>0` (or the corresponding cyclic-group convolution at the target residue) pointwise, not merely on average.

The key danger is that standard transference arguments for 3-term additive problems tolerate an `L^p` Fourier error because a 3-fold convolution gains enough integrability; the binary problem is an endpoint problem. We must quantify exactly what norm/error would be sufficient for a 2-fold convolution and compare it with what prime restriction estimates actually deliver.

Initial candidate sufficient packages to test:
1. A dense-model `g` with a pointwise lower bound `(g*g)(x) >= c>0` for every admissible target, plus an approximation `||\hat f-\hat g||_q <= epsilon` strong enough that convolution error is `o(1)` pointwise.
2. Direct Fourier uniformity: decompose `f = g+h`, where `g` has robust additive density and `h` has very small Fourier norm; determine whether `L^2`, `L^p (p>2)`, or `L^infty` is minimally enough.
3. Majorant/restriction alone without a structural lower bound may be insufficient; search for explicit model counterexamples showing pseudorandomness plus density does not force pointwise two-sum coverage.

No mathematical conclusion claimed yet.

## 2026-08-28 19:41 +08:00 — abstract endpoint calculation

Adopt a finite abelian group `G` of size `M`, normalized averages `E_x`, normalized Fourier transform `fhat(chi)=E_x f(x) conjugate(chi(x))`, and normalized convolution `(f*g)(t)=E_x f(x)g(t-x)`. Then
`(f*g)(t)=sum_chi fhat(chi) ghat(chi) chi(t)`.

Suppose a dense-model argument gives `f=g+h` and uniform Fourier closeness `sup_chi |hhat(chi)| <= eta`. For a `k`-fold convolution comparison, the standard restriction argument uses a uniform `ell^q` bound on Fourier coefficients with `k-1 <= q < k`; schematically
`sum_chi |fhat(chi)^k-ghat(chi)^k| <= C_q eta^(k-q)`.
Reason: `|a^k-b^k| <= k|a-b|max(|a|,|b|)^(k-1)` and, when `q>=k-1`, one can spend `k-q` powers of the small difference and the remaining powers on the `q`-moment. This is the familiar reason a `q in (2,3)` restriction estimate is enough for 3-fold convolution transference.

For `k=2`, the same mechanism would require `1 <= q < 2`. Prime restriction estimates used in transference are on the `q>2` side, so the exponent window disappears exactly at the binary endpoint. Moreover a uniform `q<2` restriction bound for the normalized prime weight is impossible: if `f` has mean about 1 and value about `log N` on a set of density about `1/log N`, then Parseval gives `sum |fhat|^2 = E|f|^2 asymp log N`; since `|fhat| <= E|f|=O(1)`, for `q<2` one has `sum |fhat|^q >= sum |fhat|^2`, hence it diverges.

### Explicit failure of `q>2` restriction + Fourier sup-closeness to control 2-fold convolution

This is not merely a failure of the above proof. Let `G=Z/MZ`, `g=1`, and define the mean-zero spike
`h(x)=A(1_{x=0}-1/M)` with `A=M^(1-1/q)` for fixed `q>2`; set `f=g+h`.
For large `M`, `f>=0` (off the origin `f=1-M^(-1/q)>0`). Its Fourier difference satisfies `hhat(0)=0` and `hhat(chi)=A/M=M^(-1/q)=eta` for every nontrivial character. Thus `||fhat-ghat||_infty=eta->0`, while `sum |hhat|^q=(M-1)/M ->1`, so the `ell^q` restriction size is uniformly bounded. But
`(f*f)(0)-(g*g)(0)=(h*h)(0)=sum_{chi != 0} hhat(chi)^2 asymp M^(1-2/q)`, which grows because `q>2`.
Status: **proved_lemma** as a finite-group calculation. Conclusion: `q>2` restriction plus Fourier `ell^infty` closeness alone cannot even give bounded error for pointwise 2-fold convolution.

## 2026-08-28 19:45 +08:00 — sharp density threshold and a stronger anti-sum counterexample

For any `0<=g<=1` on a finite group with mean `delta`, the elementary inequality `ab >= a+b-1` gives, for every target `t`,
`(g*g)(t)=E_x g(x)g(t-x) >= E_x[g(x)+g(t-x)-1] = 2delta-1`.
Hence density `delta>1/2` forces a **uniform positive lower bound** for every target. This threshold is sharp.
Status: **proved_lemma**.

Sharpness can coexist with excellent Fourier uniformity. Take an odd cyclic group `G=Z/MZ` and fix a target `t`. The involution `x -> t-x` has one fixed point and `(M-1)/2` two-element orbits. Choose exactly one element from each two-element orbit and omit the fixed point; call the resulting set `A`. Then `|A|=(M-1)/2` and, deterministically, `1_A(x)1_A(t-x)=0` for every `x`, so `(1_A*1_A)(t)=0`.

Choose the representative in each pair independently at random. For every nontrivial character, the normalized Fourier coefficient is a sum of `(M-1)/2` independent bounded random variables divided by `M`, with mean `O(1/M)` and variance `O(1/M)`. Hoeffding plus a union bound over the `M-1` nontrivial characters gives existence of choices with
`max_{chi != 0} |1_Ahat(chi)| = O(sqrt(log M / M))`.
For every fixed `q>2`, this implies
`sum_{chi != 0}|1_Ahat(chi)|^q <= max^{q-2} sum|1_Ahat|^2 = o(1)`
by Parseval (`sum|1_Ahat|^2=E 1_A^2<1`). Thus there are bounded functions with density tending to `1/2`, vanishing nontrivial Fourier sup norm, uniformly bounded (indeed asymptotically trivial nonzero-spectrum) `ell^q` restriction mass for every `q>2`, yet one prescribed two-fold convolution value is exactly zero.
Status: **proved_lemma** by the probabilistic method (the concentration constants are not optimized).

Decision: a viable binary transference theorem must add something qualitatively beyond ordinary `q>2` restriction + `U^2`/Fourier-sup pseudorandomness. Two natural sufficient additions are (i) density strictly above `1/2` at the bounded-model level **and** an endpoint-safe way to transfer the bilinear correlation, or (ii) a direct target-uniform bilinear/reflection-correlation condition controlling `E h(x)h(t-x)` (or equivalently the signed Fourier square sum), which is much closer to the binary Goldbach difficulty itself.

## 2026-08-28 19:52 +08:00 — primary literature check: restriction/majorants

### Green–Tao, Selberg-sieve restriction

Primary source checked:
- Ben Green and Terence Tao, **“Restriction theory of the Selberg sieve, with applications”**.
- arXiv `math/0405581`, submitted 30 May 2004: https://arxiv.org/abs/math/0405581
- Journal de Théorie des Nombres de Bordeaux 18 (2006), no. 1, 147–182.
- DOI `10.5802/jtnb.538`; publisher: https://jtnb.centre-mersenne.org/articles/10.5802/jtnb.538/ ; PDF: https://www.numdam.org/item/10.5802/jtnb.538.pdf

Exact relevant statement: **Theorem 1.1** gives the expected-order `L^p(T)` upper bound for exponential sums over prime `k`-tuples for every `2<p<infinity`, using an enveloping Selberg sieve. The remark immediately following Theorem 1.1 says the theorem is expected to fail logarithmically at the endpoint `p=2`, by Parseval plus the Hardy–Littlewood prime `k`-tuple heuristic. The paper also develops the corresponding restriction/extension estimates for the enveloping sieve (Propositions 4.1/4.2).
Status: **literature**.

Interpretation for G25: the useful prime/sieve restriction range lies strictly above 2. That is exactly the wrong side of the exponent needed to convert Fourier-sup closeness into a uniform bound for a **two-fold** convolution. The endpoint obstruction is not an artifact of a loose proof: Parseval predicts/forces extra logarithmic `L^2` energy for sparse prime weights.

### Green, restriction theorem and W-trick Fourier decay

Primary source checked:
- Ben Green, **“Roth’s theorem in the primes”**.
- arXiv `math/0302311`, v3 dated 7 Sep 2004: https://arxiv.org/abs/math/0302311
- Annals of Mathematics 161 (2005), no. 3, 1609–1636; DOI `10.4007/annals.2005.161.1609`.
- PDF: https://arxiv.org/pdf/math/0302311

Exact relevant statements:
- **Theorem 2.1 (Bourgain)**: a restriction theorem for the weighted primes for every real `p>2`.
- **Lemma 6.2**: after the `W`-trick, the normalized prime measure `mu` has nonzero Fourier coefficients bounded by `2 log log W / W` for sufficiently large parameters.
- **Lemma 6.6 (Discrete majorant property)**: for every `p>2`, the discrete Fourier coefficients of the relevant function `a` satisfy `sum_r |ahat(r)|^p <= C(p)`, uniformly in `a` under the paper’s normalization.
- Green explicitly applies the machinery with `p=5/2` in the 3-term progression argument.
Status: **literature**.

Interpretation: the classical prime transference toolkit supplies precisely the pair “Fourier sup pseudorandomness + `ell^p`, `p>2`, restriction control” that works for trilinear patterns. It does not supply an endpoint `p<2` estimate.

## 2026-08-28 20:00 +08:00 — directly relevant 2025 binary-Goldbach transference paper

Primary source checked:
- Ali Alsetri and Xuancheng Shao, **“Density versions of the binary Goldbach problem”**.
- arXiv `2405.18576`, v2 dated 19 Sep 2024: https://arxiv.org/abs/2405.18576 ; PDF https://arxiv.org/pdf/2405.18576
- Acta Arithmetica 218 (2025), no. 3, 285–295; published online 13 Jan 2025.
- DOI `10.4064/aa240615-19-9`; journal page: https://www.impan.pl/en/publishing-house/journals-and-series/acta-arithmetica/online/115837/density-versions-of-the-binary-goldbach-problem

Exact relevant results:
- **Theorem 1.1**: for every `epsilon>0` there is a subset `A` of the primes of relative density `>1-epsilon` for which a positive proportion of even integers are not in `A+A`. Thus global relative density alone is insufficient even for an almost-all binary conclusion.
- **Theorem 1.2**: if `A` has relative density strictly greater than `1/2` in every reduced residue class, then **almost all** even positive integers lie in `A+A`; the `1/2` threshold is sharp.
- **Proposition 3.1**: on `Z_N`, if `0<=f_i<=nu_i`, the means satisfy `delta_1+delta_2>=1+delta`, `||fhat_i||_p<=M` for some `p in (2,4)`, and the majorants have sufficiently small Fourier decay `||nuhat_i-1||_infinity`, then `f_1*f_2(n)>=delta^3/1000` for all but at most `eta N` targets.
- **Lemma 3.2** constructs dense approximants `g_i` with the same means, `||g_i||_infinity<=1+delta/10`, Fourier-sup closeness to `f_i`, and the same `ell^p` bound.
- **Lemma 3.3** proves the dense-model convolution lower bound `g_1*g_2(n)>=delta^3/200` for **every** target `n`.
- **Lemma 3.4** is where “every” degrades to “almost all”: with `D(r)=ghat_1(r)ghat_2(r)-fhat_1(r)fhat_2(r)`, they have `||D||_infinity<=4epsilon` and `||D||_{p/2}<=2M^2`. Since `p in (2,4)`, `p/2 in (1,2)`, interpolation gives small `||D||_2`, and Plancherel/Cauchy–Schwarz bounds the density of the exceptional set. In Section 4 they cite Green’s **Lemma 6.6** with exponent `p=3` and **Lemma 6.2** for the required restriction/Fourier-decay input.
Status: **literature**.

This paper provides an unusually clean stress test for G25: its dense model already has a pointwise lower bound at every target; the sole loss is the norm in which the sparse-to-dense convolution error can be controlled.

## 2026-08-28 20:07 +08:00 — exact endpoint norm calculation

Let
`D(chi)=fhat_1(chi)fhat_2(chi)-ghat_1(chi)ghat_2(chi)`.
Fourier inversion gives exactly
`(f_1*f_2-g_1*g_2)(t)=sum_chi D(chi)chi(t)`.
Therefore a target-uniform comparison is implied by the Wiener-algebra bound
`||D||_{ell^1} = sum_chi |D(chi)| = o(1)`.
More precisely, if `g_1*g_2(t)>=c_0>0` on all admissible targets and `||D||_1<c_0`, then `f_1*f_2(t)>0` on all those targets.
Status: **proved_lemma** (one-line Fourier inversion + triangle inequality).

There are two levels of a “minimal package”:
1. **Exact target-uniform condition:** `||F^{-1}D||_infinity < c_0`. This is exactly what is needed to transfer the dense lower bound, and allows cancellation among Fourier modes.
2. **Clean norm-sufficient Fourier condition:** `||D||_{ell^1}<c_0`. This is stronger than logically necessary but is the natural cancellation-free Fourier package.

Now suppose, as in standard dense-model arguments, `||fhat_i-ghat_i||_infinity<=epsilon`, all individual Fourier coefficients are `O(1)`, and `||fhat_i||_p,||ghat_i||_p<=M`. Hölder gives `||D||_{p/2}=O(M^2)`, while pointwise `||D||_infinity=O(epsilon)`.

- For almost-all control, target `ell^2`: interpolation succeeds whenever `p/2<2`, i.e. `p<4`, producing the Alsetri–Shao range `2<p<4`.
- For all-target control, target `ell^1`: the same calculation would require `p/2<1`, i.e. **`p<2`**. If `p<2`, writing `r=p/2<1`,
  `sum |D| <= ||D||_infinity^(1-r) sum |D|^r = O_M(epsilon^(1-p/2))`,
  so the error is uniformly `o(1)`.
- At `p=2`, the smallness exponent vanishes. For `p>2`, `ell^1` lies below the controlled exponent `p/2`, so no interpolation from `ell^infinity` plus `ell^{p/2}` can yield small `ell^1` uniformly in group size.
Status: **proved_lemma**.

This is the quantitative binary endpoint obstruction: the standard transference scheme would need a restriction moment below `2`, while prime weights intrinsically have too much Parseval energy for a uniform below-2 moment bound.

## 2026-08-28 20:12 +08:00 — candidate minimal package for sufficiently large even N

Abstract finite-group package, for each sufficiently large target scale and each locally admissible residue pair after a `W`-trick:

**(A) Dense-model positivity.** Construct bounded `g_1,g_2` with preserved means and a uniform lower bound `g_1*g_2(t)>=c_0(delta)>0` on the target set. A sufficient elementary condition in the exactly 1-bounded case is `0<=g_i<=1` and `E g_1+E g_2 >= 1+delta`, which directly gives `g_1*g_2(t)>=delta` for every `t`. The Alsetri–Shao Bohr smoothing supplies a slightly weaker explicit `delta^3/200` lower bound when `||g_i||_infinity<=1+delta/10`.

**(B) Majorant/dense-model input.** Have `0<=f_i<=nu_i`, `nuhat_i` close enough to the Fourier transform of `1` to construct those bounded models, and enough `p>2` restriction control to keep the large spectrum finite/controlled. This part is available for the `W`-tricked primes in the classical literature.

**(C) New binary endpoint input.** In addition to (B), require either the exact uniform bilinear error
`sup_t |(f_1*f_2-g_1*g_2)(t)| = o_delta(1)`,
or the checkable sufficient spectral condition
`sum_chi |fhat_1(chi)fhat_2(chi)-ghat_1(chi)ghat_2(chi)| = o_delta(1)`.
Then positivity transfers to every target once the error is `<c_0(delta)`.

This is the weakest clean package found in this task. Condition (C), not the construction of the dense model, is the missing ingredient for binary Goldbach. Ordinary prime restriction/Fourier-decay estimates do not imply it.
Status: (A)+(C) implication **proved_lemma**; availability of (B) **literature**; availability of (C) for primes **open**.

## 2026-08-28 20:18 +08:00 — stress tests and rejected shortcuts

1. **Hidden averaging:** rejected. An `ell^2` spectral error controls mean-square physical error and hence an exceptional set, exactly as in Alsetri–Shao Lemma 3.4. It does not control the maximum target error. Any claim upgrading their argument to every target without a new norm/input is invalid.
2. **Parity/local congruence:** a `W`-trick must choose reduced residues `b_1,b_2` with `b_1+b_2 congruent N (mod W)`. Local density assumptions must hold in the relevant residue classes. The dense threshold `delta_1+delta_2>1` is sharp at the model level; Alsetri–Shao Theorem 1.1 shows severe global-density counterexamples caused by local residue obstructions.
3. **Sign/cancellation:** `D(chi)` is complex and the inverse Fourier sum can cancel. The `ell^1` package deliberately makes no unproved sign/cancellation assumption. Any weaker spectral package would need a genuinely target-uniform cancellation theorem for the signed Fourier product.
4. **Uniformity in N:** “for all sufficiently large even N” requires the majorant/model/error constants to be uniform over the relevant scale and residue choices. An `eta N` exceptional-set bound with fixed or decaying `eta` is insufficient unless it is eventually `<1`, which the standard transference constants do not supply in the required manner and would in effect need pointwise-strength input.
5. **Convergence:** all core derivations are exact finite-group identities; there is no interchange of infinite sums.
6. **Finite exceptions:** this task only formulates a package implying sufficiently-large Goldbach. Even if (C) were proved, full Goldbach would additionally require finite verification below the resulting threshold.
7. **Parseval endpoint:** attempts to replace `p>2` by a uniform `p<2` restriction estimate for normalized prime weights are rejected: sparse prime weights have divergent `ell^2` Fourier energy (of logarithmic scale under the natural normalization), and for coefficients bounded by `O(1)`, a uniform below-2 moment would contradict that energy growth.
8. **Pseudorandomness alone:** rejected by the anti-sum construction above. Small nontrivial Fourier coefficients plus good `q>2` moments can coexist with an exactly missing prescribed sum at density tending to `1/2`.

No proof of Goldbach is claimed. The new output is an endpoint diagnosis and a precise sufficient package; the crucial endpoint product/uniform-bilinear control for primes remains open.

## 2026-08-28 20:23 +08:00 — correction: absolute `ell^1` is sufficient but too strong for natural prime self-convolution

The previous `ell^1` product-error condition is a useful cancellation-free sufficient condition, but it should **not** be advertised as the minimal plausible prime package. There is a Parseval obstruction to it in the natural self-convolution setting.

Let `f` be a normalized sparse prime-type weight with `E f = O(1)` and `E|f|^2 -> infinity` (for the standard logarithmically weighted prime measure, the latter is of order `log N`). Let `g` be any uniformly bounded dense model, so `E|g|^2=O(1)`. For self-convolution set
`D(chi)=fhat(chi)^2-ghat(chi)^2`.
Then, character by character,
`|fhat(chi)^2-ghat(chi)^2| >= ||fhat(chi)|^2-|ghat(chi)|^2| >= |fhat(chi)|^2-|ghat(chi)|^2`.
Summing and using Parseval,
`||D||_1 >= E|f|^2-E|g|^2 -> infinity`.
Thus absolute `ell^1` closeness of the Fourier products to a bounded dense model is impossible in this natural self-convolution case.
Status: **proved_lemma**.

This exposes the real issue: the large Fourier energy of a sparse prime weight is not itself fatal because the terms in
`sum_chi fhat(chi)^2 chi(t)`
carry phases and may cancel. Goldbach requires showing the resulting **signed** Fourier sum stays above the negative of the dense main term at each target. Throwing away all phases with an absolute `ell^1` norm destroys exactly the cancellation one would have to exploit.

Revised hierarchy of endpoint packages:

1. **Exact/minimal transfer condition (pair-specific):** if a bounded model has `g_1*g_2(t)>=c_0` for every admissible `t`, it is enough and essentially tautologically exact to know
   `sup_{t in T} |sum_chi D(chi)chi(t)| = ||f_1*f_2-g_1*g_2||_{L^infinity(T)} < c_0`.
   This preserves Fourier phases.
2. **Absolute Wiener condition:** `||D||_1<c_0` implies (1), but can be impossible for natural sparse self-convolution and is therefore not the desired prime endpoint theorem.
3. **Standard restriction + Fourier-sup closeness:** `p>2` gives only enough integrability to deduce averaged/exceptional-set control, not (1). A hypothetical `p<2` estimate would imply the absolute Wiener condition, but such an individual prime restriction estimate is ruled out by Parseval energy.

Decision: the genuinely meaningful “minimal new package” for primes is a **target-uniform signed bilinear Fourier estimate**, not an absolute spectral norm estimate.

## 2026-08-28 20:28 +08:00 — a sharper dense lower bound and prime-specific endpoint formulation

A useful simplification of the dense-model step: if `0<=g_i<=1+rho`, means `delta_i`, and `delta_1+delta_2>=1+delta` with `rho<delta`, rescale `u_i=g_i/(1+rho)`. Since `0<=u_i<=1` and `u_1u_2>=u_1+u_2-1`, for every target
`g_1*g_2(t) >= (1+rho)(delta-rho)`.
For `rho=0` this is the sharp `delta_1+delta_2-1` lower bound. In particular, the dense-model positivity is not the hard part once a model with means summing past 1 is available.
Status: **proved_lemma**.

A prime-specific sufficient package can therefore be phrased as follows. For all sufficiently large even target scales, after a standard `W`-trick and a no-wrap cyclic embedding, select locally admissible reduced residue classes `b_1,b_2` adding to the target residue. Let `f_{i,N}` be normalized positive weights supported exactly on primes in those classes in the relevant interval.

- **P1 (majorant/model):** `0<=f_i<=nu_i`; the majorants have enough Fourier decay, and a restriction estimate `||fhat_i||_p=O(1)` for some fixed `p>2`, to construct nonnegative dense models `g_i` with `||g_i||_infinity<=1+rho`, `rho<delta`, and preserved means.
- **P2 (local density):** `E g_1+E g_2>=1+delta` uniformly. Then the previous lemma gives a pointwise dense lower bound `c_0=(1+rho)(delta-rho)>0`.
- **P3 (binary endpoint / signed bilinear uniformity):** uniformly in every admissible target `t`,
  `|(f_1*f_2)(t)-(g_1*g_2)(t)| <= c_0/2`.
  In Fourier language this is
  `|sum_chi [fhat_1(chi)fhat_2(chi)-ghat_1(chi)ghat_2(chi)] chi(t)| <= c_0/2`.

Then `(f_1*f_2)(t)>=c_0/2>0`, and because the `f_i` are positive exactly on primes, the target has a prime-prime representation. If P1–P3 hold uniformly for every sufficiently large even target (with the embedding arranged to avoid wrap-around), all sufficiently large even integers satisfy Goldbach.
Status of implication: **proved_lemma**. Status of P1 in appropriate W-tricked settings: **literature**. Status of P2 for the full prime set: available from prime number theorem in fixed/suitably controlled residue classes in the standard setup, but quantitative uniformity depends on how `W` varies; treated here as part of the package rather than re-proved. Status of P3 for primes: **open**.

### Why P3 is not a disguised consequence of P1

Green’s Lemmas 6.2 and 6.6 exhibit the striking situation that W-tricked prime measures can have every individual nonzero Fourier coefficient small while retaining large total Parseval energy. The missing binary estimate must therefore exploit the phases in the product `fhat_1 fhat_2` uniformly in the target. For three variables an extra Fourier factor converts small sup norm plus `p>2` restriction into summable error; for two variables there is no spare factor.

Equivalently, after splitting into structured/major frequencies and minor frequencies, a sufficient non-tautological replacement for P3 is a **uniform signed minor-spectrum estimate**
`sup_{t in T} |sum_{chi in minor} fhat_1(chi)fhat_2(chi)chi(t)| = o(1)`
together with an explicit structured-frequency main term bounded below. This is the transference-language analogue of the pointwise minor-arc estimate missing from the classical binary circle method.
Status: **conditional** as a package; establishing the minor-spectrum estimate for primes is **open**.

## 2026-08-28 20:33 +08:00 — rejected `L^2` dense-model shortcut

Could one bypass the failure of `p<2` by demanding strong `L^2` closeness `||fhat-ghat||_2=o(1)` and use Cauchy–Schwarz on the Fourier product? No for natural prime weights. By Parseval and the triangle inequality,
`||fhat-ghat||_2 = ||f-g||_2 >= ||f||_2-||g||_2`.
For a normalized prime weight `||f||_2 asymp sqrt(log N)` while a uniformly bounded dense model has `||g||_2=O(1)`, so the error itself is large.
Status: **refuted** shortcut.

A weighted/pair-specific bilinear estimate can still be small despite large individual `L^2` norms because it may use arithmetic phase cancellation. That is precisely why the remaining blocker is genuinely bilinear rather than a stronger ordinary dense-model norm approximation.

## 2026-08-28 20:39 +08:00 — finalization checkpoint

- `RESULT.md` saved successfully in the G25 output directory; Local Shell reported initial file SHA-256 `1b5d1c1f2e695aa0f10c5c8de067e8340de3e8b92140052082895564cfd3d302`.
- First attempt to query `python -m lws child-complete --help` failed because `PYTHONPATH=src` was omitted (`No module named lws`). This did not alter any research files. Decision: rerun from the LWS repo with the same `PYTHONPATH` convention used for binding.
- Corrected help lookup confirmed syntax `lws child-complete child_task_id --completion-ref COMPLETION_REF`.
- Independently recomputed `RESULT.md` with PowerShell `Get-FileHash -Algorithm SHA256`; digest confirmed as `1b5d1c1f2e695aa0f10c5c8de067e8340de3e8b92140052082895564cfd3d302`.
- Marked LWS child `goldbach-g25-260828` complete with completion ref `sha256:1b5d1c1f2e695aa0f10c5c8de067e8340de3e8b92140052082895564cfd3d302`. LWS returned `durable_task_status=completed`, `legacy_task_state=COMPLETED`, generation 1, protocol revision 4.
- Goal plan `f1e2706ec9e345f6acadb9af2a42ea48` finished successfully with all five steps completed; Goal mode is now off. The durable LSM session remains active only long enough to record the final report and then will be finished.
