# G24 RESULT — Goldbach in Cramér / Hardy–Littlewood random models

Date: 2026-08-28

Overall status: **open** for the actual Goldbach conjecture. The random-model statements below are rigorous within their stated models; the transfer to real primes is not proved.

## 1. Main conclusions

1. **`proved_lemma` — independent Cramér model has exponentially small zero probability.**  
   Let `X_n` (`n>=3`) be jointly independent Bernoulli variables with `P(X_n=1)=1/log n`. For every sufficiently large even `N`,
   \[
   \Pr(N\text{ has no model Goldbach representation})
   \le \exp\!\left(-\frac{N/2-3}{\log^2N}\right).
   \]
   Consequently there are absolute constants `c,C>0` such that for all large `L`,
   \[
   \Pr(\exists\text{ even }N\ge L\text{ with no model representation})
   \le C L\exp\!\left(-c\frac{L}{\log^2L}\right).
   \]
   In particular, for every fixed `A>0`, choosing
   \[
   L\ge C_A\log X(\log\log X)^2
   \]
   gives probability at least `1-X^{-A}` that **every even `N>=L`** is represented. Almost surely the model has only finitely many zero targets.

2. **`proved_lemma` — parity correction strengthens the exponent but does not change the mechanism.**  
   If even integers `>2` are excluded and odd `n` are independently selected with probability `2/log n`, then
   \[
   \Pr(N\text{ has no representation})
   \le \exp\!\left(-\frac{N+O(1)}{\log^2N}\right)
   \]
   for even `N`. Thus the raw Cramér parity defect changes constants substantially but is not responsible for the model's no-zero phenomenon.

3. **`proved_lemma` — a finite-`W` Granville/Hardy–Littlewood-corrected independent model reproduces the Goldbach singular factor and still has an exponential no-zero tail.**  
   Let `W` be even and squarefree, `kappa_W=W/phi(W)`, and independently select integers coprime to `W` with probability `kappa_W/log n`, selecting no integers sharing a factor with `W`. For fixed even `N`, the number of admissible residue classes for a complementary pair is
   \[
   A_W(N)=\prod_{\substack{p\mid W\\p\mid N}}(p-1)
          \prod_{\substack{p\mid W\\p\nmid N}}(p-2).
   \]
   Hence the unordered-pair exponent has main coefficient
   \[
   \frac{\kappa_W^2A_W(N)}{2W}.
   \]
   If `W=prod_{p<=z}p`, this equals the truncated unordered binary Goldbach factor
   \[
   \mathfrak S^u_z(N)=
   \prod_{3\le p\le z}\left(1-\frac1{(p-1)^2}\right)
   \prod_{\substack{3\le p\le z\\p\mid N}}\frac{p-1}{p-2}.
   \]
   Its uniform baseline tends to the twin-prime constant
   \[
   C_2=\prod_{p>2}\left(1-\frac1{(p-1)^2}\right)\approx0.6601618.
   \]
   On dyadic targets `N~X`, when `W=X^{o(1)}` so the period-counting error is negligible,
   \[
   \Pr(N\text{ is zero})
   \le \exp\!\left(-(C_2-o(1))\frac{N}{\log^2N}\right)
   \]
   uniformly over even `N`, and therefore
   \[
   \Pr(\exists\text{ zero in }[X,2X])
   \le X\exp\!\left(-(C_2-o(1))\frac{X}{\log^2X}\right),
   \]
   smaller than every power of `X`.

4. **`refuted` — the same elementary finite-period proof cannot be pushed unchanged to polylogarithmic target sizes while simultaneously taking a Granville primorial modulus much larger than those targets.**  
   The residue count has a periodic error; if `W` exceeds the target scale, there need not be a complete residue period. The clean `log X (log log X)^2` lower-end theorem therefore belongs to the global independent Cramér realization, whereas the strongly locally corrected Granville model is naturally stated on dyadic target scales with `W<<X`.

5. **`open` — the shared-residue Banks–Ford–Tao random-sieve model is not covered by the independent-pair proof.**  
   In that model, one random residue class is removed modulo each small prime, coupling membership of many integers. For `N=2t`, the pair `t-h,t+h` survives a prime sieve iff the translated random residue avoids both `+h` and `-h`; the problem becomes a symmetric dimension-two random sieve. Banks–Ford–Tao Theorem 1.3 concerns fixed-shift tuples as the base point varies and cannot simply be reinterpreted as a fixed-sum theorem. A sufficiently strong high-moment/concentration theorem for this symmetric survivor count remains to be proved if one wants the same all-target statement for that more coupled model.

## 2. Why the independent fixed-target bound is so strong

For even `N`, restrict to `3<=a<N/2` and define
\[
Y_{a,N}=X_aX_{N-a}.
\]
Different unordered complementary pairs `{a,N-a}` are disjoint, so the `Y_{a,N}` are mutually independent. Thus
\[
\Pr(\text{no representation})
=\prod_{3\le a<N/2}\left(1-\frac1{\log a\log(N-a)}\right)
\le \exp\!\left(-\sum_{a<N/2}\frac1{\log a\log(N-a)}\right).
\]
The elementary lower bound `1/(log a log(N-a))>=1/log^2N` gives the estimate in Conclusion 1. The midpoint `N/2+N/2` and the pair involving `2` were deliberately omitted, so no hidden favorable contribution is used.

The first finite-range union bound gives the valid but loose threshold `L~log^3X`. Summing the fixed-target probabilities over the whole infinite tail instead gives
\[
\sum_{N\ge L}e^{-cN/\log^2N}
\ll L e^{-c'L/\log^2L},
\]
which improves the confidence threshold to `L~_A log X (log log X)^2` for failure probability `X^{-A}`.

## 3. Quantitative transfer target for the real primes

Let `r` be a nonnegative logarithmically weighted local model and let
\[
R_Ng(n)=g(N-n).
\]
The exact identity imported from the parent fixed-reflection route is
\[
(\Lambda*\Lambda)(N)-(r*r)(N)
=\langle \Lambda-r,R_N(\Lambda+r)\rangle.
\]
Assume a uniform model baseline `(r*r)(N)>=c_0N` and second moments of order `O(N log N)`. Then a sufficient pointwise condition is
\[
\rho_N(r):=
\frac{|\langle\Lambda-r,R_N(\Lambda+r)\rangle|}
{\|\Lambda-r\|_2\|\Lambda+r\|_2}
\le \frac{c_1}{\log N}
\]
for every sufficiently large even `N`, with `c_1` small enough. The stronger uniform `rho_N=o(1/log N)` is certainly sufficient. This is a **`proved_lemma` reduction**, but the corresponding arithmetic estimate is **`open`**.

In the logarithmically weighted independent Cramér model `A_n=(log n)X_n` with comparison `r=1`, Bernstein concentration after grouping complementary pairs gives, on `N~X`,
\[
|(A*A)(N)-(1*1)(N)|
=O_A(\sqrt X\,\log X\sqrt{\log X})
\]
simultaneously for all targets with probability `1-X^{-A}` after adjusting constants. Meanwhile
\[
\|A-1\|_2\|A+1\|_2=\Theta(X\log X)
\]
with overwhelming probability. Therefore
\[
\rho_N=O_A\!\left(\sqrt{\frac{\log X}{X}}\right).
\]
Thus the random model beats the sufficient deterministic `1/log X` correlation scale by roughly a factor `sqrt(X)/log^{3/2}X`. The missing real-prime input is enormous compared with random fluctuations.

## 4. Exact exceptional-set / moment threshold

**`proved_lemma`.** Let `T_X` contain `O(X)` even targets `N~X`. Suppose a model main term satisfies `M_N>=cX` in logarithmic weights, and the real-prime value is `M_N+E_N`. If
\[
\sum_{N\in T_X}|E_N|^{2k}
\le C X(\sigma_XX)^{2k},
\]
then every bad target has `|E_N|>=cX`, so Markov gives
\[
\#\{N\in T_X:\text{bad}\}
\le C X\left(\frac{\sigma_X}{c}\right)^{2k}.
\]
Therefore the exact requirement for an averaged-moment route to eliminate all targets is
\[
X\left(\frac{\sigma_X}{c}\right)^{2k}=o(1).
\]
If only a fixed relative saving `sigma_X/c=theta<1` is available, this needs `k=Omega(log X)`. If `sigma_X` itself has a power saving `X^{-beta}`, a sufficiently large fixed moment can in principle suffice. Thus “all targets” needs either a direct fixed-target estimate or a tail/moment theorem strong enough to force the integer exceptional count below one; a generic power-saving exceptional-set bound is qualitatively insufficient.

## 5. A deterministic sensitivity obstruction

**`proved_lemma`.** For a fixed even `N` and any set `A`, the unordered representation pairs `{a,N-a}` are vertex-disjoint. Hence the minimum number of elements of `A` that must be deleted to destroy every representation of this one `N` is exactly the number `R_N^u(A)` of unordered representations (with the midpoint counted once).

At the Hardy–Littlewood scale,
\[
|A\cap[1,N]|\asymp \frac N{\log N},\qquad
R_N^u(A)\asymp \mathfrak S_N^u\frac N{\log^2N}.
\]
Thus a chosen target can be destroyed by changing only an `asymp 1/log N` fraction of a prime-scale set. This does **not** construct a set preserving all prime statistics; it shows quantitatively why a coarse `o(1)` relative-density approximation is not automatically stable enough for a pointwise binary additive statement.

This sensitivity is consistent with the rigorous density theorem of Alsetri–Shao: even subsets of the primes with relative density arbitrarily close to `1` can have `A+A` miss a positive proportion of even integers. Density and residue-class density alone are therefore not pointwise Goldbach transference principles.

## 6. What current prime technology supplies, and what it does not

### `literature` — local models and random-model uniformity
William Banks, Kevin Ford, Terence Tao, **“Large prime gaps and probabilistic models”**, *Inventiones mathematicae* 233 (2023), 1471–1518, published 14 Jun 2023, DOI `10.1007/s00222-023-01199-0`, https://link.springer.com/article/10.1007/s00222-023-01199-0 .
- Sec. 1.1: Cramér's independent model.
- Sec. 1.2: Granville's residue-sieved independent refinement.
- Sec. 1.3: shared-residue random-sieve model.
- Theorem 1.3: an almost-sure uniform Hardy–Littlewood analogue for that random model over a growing family of fixed-shift tuples.
- Theorems 1.5–1.6: strong uniform/averaged Hardy–Littlewood hypotheses have deterministic consequences.

### `literature` — power-saving Fourier approximation still allows target exceptions
Lasse Grimmelt, Joni Teräväinen, **“The exceptional set in Goldbach’s problem with two Chen primes”**, arXiv:2508.16400v2 [math.NT], 29 Jul 2026, DOI `10.48550/arXiv.2508.16400`, https://arxiv.org/html/2508.16400v2 .
- Theorem 1.2: a simplified power-saving Fourier approximation of primes by the rough-number Cramér model; the displayed Fourier error is `<< N R^{-1/3}` under `exp((log N)^{1/2})<=R^40<=P<=N^{1/5}` plus an exceptional-zero condition/correction.
- Theorem 7.9: full version.
- Definition 2.4: the approximation relation explicitly permits at most `N^{1-(delta_1/10)^4}` exceptional target sums.
- Lemma 4.2: Fourier closeness is converted into precisely such an exceptional-target statement.
Because `R<=N^{1/200}`, the displayed `NR^{-1/3}` term cannot be pushed below about `N^{599/600}` within that theorem's parameter range. This is far above the crude direct pointwise Fourier threshold `o(sqrt(N/log N))`; their method instead exploits exceptional-set averaging and extra sieve structure.

### `literature` — actual Goldbach exceptional sets remain polynomial
Gautami Bhowmik, Lasse Grimmelt, **“The exceptional set of the Goldbach problem”**, arXiv:2607.27282v2 [math.NT], revised 13 Aug 2026, DOI `10.48550/arXiv.2607.27282`, https://arxiv.org/abs/2607.27282 . Their survey presents Pintz's explicit `delta=0.28`, corresponding to exponent `0.72`, in its historical state-of-the-art discussion.

Genheng Zhao, **“The exceptional set of Goldbach problem and Linnik's constant”**, arXiv:2511.05631v2 [math.NT], revised 23 Jan 2026, DOI `10.48550/arXiv.2511.05631`, https://arxiv.org/abs/2511.05631 . The current v2 abstract/Theorem 1.1 claims the stronger preprint bound
\[
E(X)=O(X^{7/10})
\]
with ineffective constant. Because the later Aug-2026 Bhowmik–Grimmelt survey still presents Pintz's `0.72` benchmark, this note does not label Zhao's `0.7` claim an uncontested settled record. Either exponent is still polynomially large compared with the random-model tail `X exp(-cX/log^2X)`.

### `literature` — density is insufficient for pointwise transfer
Ali Alsetri, Xuancheng Shao, **“Density versions of the binary Goldbach problem”**, arXiv:2405.18576 (2024), *Acta Arithmetica* 218 (2025), 285–295, DOI `10.4064/aa240615-19-9`, published online 13 Jan 2025. They prove an almost-all theorem for subsets of primes of relative density `>1/2` in every reduced residue class, and construct for every fixed `eps>0` a subset of primes of relative density at least `1-eps` whose sumset misses a positive proportion of even integers.

## 7. Quantitative missing properties for real-prime transfer

The transfer gap can be stated as a hierarchy.

| Layer | Random/local model supplies | What is needed for actual primes |
|---|---|---|
| one-point density | `P(n selected)~1/log n` | PNT-level density is known but insufficient |
| small-modulus structure | parity and singular-series factors | major-arc/local factors are understood well enough to predict a positive main term |
| fixed-sum correlation | independent pair events give exponential concentration | **open:** target-specific cancellation in `\langle\Lambda-r,R_N(\Lambda+r)\rangle` of size `< main term`, uniformly in every even `N` |
| uniformity over targets | tail `exp(-cN/log^2N)` is summable | current methods generally leave a power-saving exceptional set; need pointwise control or moments/tails with exceptional count `<1` |
| finite completion | model almost surely has finite random exceptions | a real proof needs a sufficiently-large theorem whose threshold can be joined to rigorous finite verification |

The central missing statement is therefore not “the primes should look random” in a one-point sense. It is a quantitatively strong **phase-sensitive two-point correlation at the fixed reflection `n -> N-n`, after local congruence structure has been removed, uniform in every target**. The independent models make that correlation tiny automatically; present prime technology does not.

## 8. Adversarial checks

- **Hidden averaging:** fixed-`N` Cramér and finite-`W` zero bounds are pointwise probability statements. Averaging appears only where explicitly used to obtain a range/tail or an exceptional-set estimate. No almost-all prime theorem is silently upgraded to all targets.
- **Parity:** raw Cramér's parity error is explicit; the parity-corrected and finite-`W` models show the no-zero mechanism survives local correction.
- **Uniformity:** every transference criterion is explicitly required uniformly in even `N`, or else accompanied by an exceptional-set threshold that must fall below one.
- **Sign:** all model representation counts are nonnegative. The deterministic real-prime error is controlled in absolute value; no favorable sign is assumed.
- **Convergence:** the all-tail Cramér probability follows from a convergent dyadic/exponential series; Borel–Cantelli uses only summability, not independence across targets.
- **Prime powers:** the parent fixed-reflection route records that a linear-size `Lambda*Lambda` lower bound dominates the `O(sqrt N log^2N)` contribution involving higher prime powers, so positivity at that scale yields genuine prime pairs for all large `N`.
- **Finite exceptions:** model almost-sure finiteness is not a proof for the real primes. Any real sufficiently-large theorem must be connected to a verified finite range.
- **Shared-residue model dependence:** Banks–Ford–Tao's coupled random-sieve model is explicitly left open here; the independent-pair factorization is not reused there.
- **Lean:** no `lean`, `lake`, `lake build`, `lake env lean`, or other local Lean compilation was run.

## 9. Unresolved blockers

1. **`open`** Prove the fixed-reflection estimate
   \[
   |\langle\Lambda-r,R_N(\Lambda+r)\rangle|< (r*r)(N)
   \]
   (or the normalized `rho_N=O(1/log N)` with a sufficiently small constant) uniformly for every sufficiently large even `N`, for a tractable positive local model `r`.
2. **`open`** Alternatively, prove target-averaged moments/tails strong enough to satisfy
   \[
   X(\sigma_X/c)^{2k}=o(1),
   \]
   so the exceptional count is eventually zero rather than merely `X^theta`.
3. **`open`** Obtain an analogous all-target no-zero concentration theorem in the more coupled Banks–Ford–Tao shared-residue random-sieve model, if that model is desired rather than the independent Granville model.
4. **`open`** Resolve the arithmetic effects of exceptional zeros with enough pointwise uniformity; existing model-approximation results can include structured correction terms but still work in an exceptional-set framework.
5. **`open`** Make any eventual sufficiently-large theorem effective enough, or otherwise bridge its threshold rigorously to finite verification.

## 10. Final claim status

- `proved_lemma`: strong all-tail no-zero theorem in the independent Cramér model; parity-corrected analogue; dyadic exponentially small zero probability in the finite-`W` Granville/HL-corrected model; moment criterion; deletion/hitting-set sensitivity; random-model fixed-reflection concentration scale.
- `literature`: Banks–Ford–Tao random models and uniform HL theorem; Grimmelt–Teräväinen Fourier approximation/exceptions; Bhowmik–Grimmelt exceptional-set survey; Zhao preprint bound; Alsetri–Shao density obstruction.
- `refuted`: naive reuse of a large primorial period down to polylogarithmic targets; naive inference of fixed-sum Goldbach directly from Banks–Ford–Tao's fixed-shift Theorem 1.3.
- `open`: the real-prime fixed-reflection correlation/uniformity step; all-target theorem for the coupled shared-residue random sieve; effectivity/finite bridge.
- `candidate_breakthrough`: **none**. No proof of the Goldbach conjecture is claimed.

## 11. Durable execution provenance

- LSM logical session: `s_909024d6e93eb5aac2a8e27f`
- Active run used for this work: `r_bf217f7b0d5f7d717713a195`
- Goal mode: enabled; finalization/completion step to be closed after hashing this file and publishing the LWS completion reference.
- LWS child: `goldbach-g24-260828`, successfully bound to the above logical session before research began.
- Write scope respected: only `outputs/G24/` was modified by this child.
