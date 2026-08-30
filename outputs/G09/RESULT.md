# G09 RESULT — dense-model/transference approaches to binary Goldbach

Date: 2026-08-28

Overall status: **open**. This note does **not** prove Goldbach. It identifies a precise structural failure of standard transference at two summands, proves several abstract lemmas explaining the failure, and formulates a pair-specific extra hypothesis that would restore pointwise two-sum coverage.

## 1. Executive conclusion

1. **[literature] Three-sum transference has an exponent window that two-sum transference lacks.** In Xuancheng Shao's ternary transference proof, the sparse/uniform Fourier error is small in L-infinity and all factors satisfy an L^q restriction bound with `2<q<3`. Lemma 3.5 obtains a pointwise triple-convolution error of size `O(epsilon^(3-q))`. The positive power `3-q` is the crucial room.

2. **[proved_lemma] General factor-count principle.** For a k-fold Fourier product, one small L-infinity factor plus L^q bounds gives a positive power of the small quantity exactly in the window `k-1<q<k`. Hence k=3 is compatible with prime restriction theory (`q>2`), while k=2 would require `q<2`.

3. **[proved_lemma] The desired individual sub-2 restriction is impossible at sparse-prime scale.** If `f=rho^{-1}1_A` has mean 1 and `rho -> 0`, Parseval gives `||hat f||_2=rho^{-1/2}`. Any bounded dense model `g` leaves `||hat(f-g)||_r >= rho^{-1/2}-O(1)` for every `r<2`. For prime density `rho ~ 1/log N` this is at least order `sqrt(log N)`. So the missing binary estimate cannot be supplied by simply extending ordinary one-function restriction across the p=2 endpoint.

4. **[literature] The newest directly relevant binary transference theorem is almost-all, not pointwise.** Ali Alsetri and Xuancheng Shao, Proposition 3.1, use `2<p<4`. Their Lemma 3.3 gives a positive convolution for **every** target in the bounded dense model, but Lemma 3.4 transfers this back to the sparse functions only outside an exceptional set. The proof pairs the error with the exceptional-set indicator and uses Plancherel/Cauchy-Schwarz, i.e. an averaging step replaces the missing third arithmetic factor.

5. **[literature] Global density is independently insufficient.** Alsetri-Shao Theorem 1.1 constructs, for every `epsilon>0`, a subset of the primes of relative density `>1-epsilon` whose two-sum set misses a positive proportion of even integers. Theorem 2.1 explains this by sharp local residue-class obstructions. Thus no theorem based only on global relative density can force binary coverage.

6. **[conditional] Best candidate extra hypothesis found:** a **uniform bilinear minor-spectrum cancellation condition**, denoted below by `BR2(Gamma,T)`. It controls the oscillatory Fourier product of the dense-model error with the partner prime weight outside a structured frequency set. Together with ordinary Fourier L-infinity dense-model closeness, ordinary `q>2` restriction on the structured spectrum, and a positive dense-model convolution, it rigorously forces two-sum coverage on every target in `T`.

7. **[open] The arithmetic blocker is proving this bilinear tail estimate for the primes uniformly in every admissible even target.** This is substantially stronger than current almost-all transference and is close in spirit to the uniform minor-arc estimate missing from binary Goldbach. I found no existing theorem that supplies it. Therefore this is a useful reduction/target, not a claimed breakthrough.

## 2. Normalization

For clarity, use a finite cyclic group `G=Z/NZ` with probability measure on the physical side and counting measure on the dual:

`hat f(r) = E_x f(x) exp(-2 pi i r x/N)`.

Normalized convolution is

`(f*g)(n) = E_x f(x) g(n-x)`.

Then

`(f*g)(n) = sum_r hat f(r) hat g(r) exp(2 pi i r n/N)`

and Parseval is

`sum_r |hat f(r)|^2 = E_x |f(x)|^2`.

All abstract lemmas below are exact in this normalization.

## 3. Why three factors work: the exponent-window lemma

### Lemma A — factor-count interpolation

**[proved_lemma]** Let `F_1,...,F_k` be functions on a probability space. Suppose all satisfy `||F_i||_q<infinity`, one factor additionally satisfies `||F_k||_infinity<=epsilon`, and

`k-1 < q < k`.

Then

`integral product_i |F_i|`

is at most

`epsilon^(k-q) * ||F_k||_q^(q-k+1) * product_{i<k} ||F_i||_q`.

**Proof.** Write

`|F_k| = |F_k|^(k-q) |F_k|^(q-k+1)`.

Take the first factor in L-infinity. Apply Holder to the other `k-1` functions with exponent `q` and to `|F_k|^(q-k+1)` with exponent `q/(q-k+1)`. The reciprocal exponents sum to

`(k-1)/q + (q-k+1)/q = 1`.

This proves the claim.

### Consequence for ternary transference

For `k=3`, the allowed window is `2<q<3`. This is exactly the range used in Shao's ternary transference. In Shao's Lemma 3.5 the uniform part has Fourier L-infinity `O(epsilon N)` while restriction bounds control L^q; the resulting pointwise triple-convolution error has a factor `epsilon^(3-q)`.

### Consequence for binary transference

For `k=2`, the same mechanism needs `1<q<2`. Standard Selberg-sieve restriction goes in the opposite direction: Green-Tao prove the useful bounds for `p>2`. At `q=2`, the small factor has exponent `2-q=0`, so the Fourier L-infinity pseudorandomness no longer buys any pointwise saving.

This is the cleanest analytic reason standard transference is naturally ternary rather than binary.

## 4. Why crossing p=2 is not a realistic repair

### Lemma B — sparse bounded-model obstruction

**[proved_lemma]** Let `A subset Z/NZ` have density `rho`, set `f=rho^{-1}1_A`, and let `g` satisfy `||g||_infinity<=C`. Then for every `0<r<2`,

`||hat(f-g)||_r >= rho^(-1/2) - C`.

**Proof.** We have `||f||_2=rho^(-1/2)` and `||g||_2<=C`, hence by the reverse triangle inequality

`||f-g||_2 >= rho^(-1/2)-C`.

Parseval gives the same lower bound for `||hat(f-g)||_2`. On the frequency side the norms use counting measure, so for `r<2`, `||v||_r>=||v||_2`. QED.

**Implication.** For a prime-scale sparse set with `rho` comparable to `1/log N`, any bounded dense-model error has sub-2 Fourier norm at least order `sqrt(log N)`. Thus a hypothesis such as `||hat(f-g)||_r=o(1)` for `r<2`, although abstractly sufficient by Holder, is **[refuted]** as a realistic sparse-prime transference hypothesis.

The same calculation shows the endpoint `||hat f||_2=O(1)` itself is impossible for a normalized sparse indicator.

## 5. What the binary almost-all theorem actually does

Ali Alsetri and Xuancheng Shao provide a particularly informative comparison.

### Proposition 3.1 and Lemmas 3.2–3.4

**[literature]** In Proposition 3.1, for functions `f_i<=nu_i` on `Z/NZ`, they assume:

- means `delta_1+delta_2 >= 1+delta`;
- a Fourier mean-value/restriction estimate `||hat f_i||_p<=M` for some `2<p<4`;
- Fourier decay/pseudorandomness of the majorants `nu_i`.

They conclude `f_1*f_2(n)` has a positive quantitative lower bound for all but at most `eta N` targets.

**[literature]** Lemma 3.2 produces bounded approximants `g_i` with the same means, `||g_i||_infinity<=1+delta/10`, Fourier L-infinity closeness to `f_i`, and preserved L^p control.

**[literature]** Lemma 3.3 proves `g_1*g_2(n)>=delta^3/200` for **every** `n`. The core is the dense pigeonhole inequality

`|A_1 intersect (n-A_2)| >= |A_1|+|A_2|-N`,

which is positive because the total dense mean exceeds 1.

**[literature]** Lemma 3.4 is where pointwise coverage is lost. Let `E` be the bad-target set. They pair the convolution error with `1_E`, then use Plancherel and Cauchy-Schwarz. The Fourier-product error has an L-infinity small bound and an `L^(p/2)` bound; interpolation to L^2 is possible because `p<4`. This controls `|E|/N`, but not the error at each individual target.

### Structural interpretation

**[proved_lemma/interpretation]** The almost-all argument has acquired an extra averaging object, `1_E`. In a pointwise ternary convolution there are already three arithmetic Fourier factors, which provide exponent room. In an almost-all binary theorem, the exceptional-set test and L^2 averaging play the role of the missing room. In a pointwise binary theorem there are only two factors and no such averaging is permissible.

This is why changing constants inside the same transference architecture does not appear sufficient.

## 6. Independent combinatorial/local obstruction

The harmonic obstruction above is not the only issue for arbitrary dense prime subsets.

**[literature] Alsetri-Shao Theorem 1.1.** For every `epsilon>0`, there is a subset `A` of the primes with global relative lower density `>1-epsilon` for which `A+A` misses a positive proportion of even integers.

**[literature] Alsetri-Shao Theorem 2.1.** For odd squarefree `m` and `A,B subset (Z/mZ)^*`, full coverage follows from

`|A|+|B| > phi(m) * (2 - product_{p|m} (p-2)/(p-1))`,

and this threshold is sharp. The product can tend to zero as more prime factors enter `m`, so reduced-residue subsets of density arbitrarily close to 1 can still omit a residue from their sumset.

**[literature] Alsetri-Shao Theorem 1.2.** If the relative density of a prime subset exceeds `1/2` in **every** reduced residue class, then almost all even integers are covered; the `1/2` is sharp.

Therefore:

- global density alone is **[refuted]** as a sufficient binary transference hypothesis;
- local congruence coverage must be built into any all-target statement;
- even after local obstructions are removed, the known sparse-to-dense transfer remains almost-all.

For the full set of primes, the first density obstruction is not the main issue; Alsetri-Shao already recover the classical almost-all phenomenon. The remaining target is the uniform pointwise transfer.

## 7. A sufficient extra hypothesis: BR2(Gamma,T)

The failed sub-2 idea suggests that the new input should control the **pair** rather than either sparse factor separately.

Let

`f_i = g_i + h_i`,

where `g_i` are bounded dense approximants and `h_i` are the Fourier-uniform errors. Assume the standard information

`||hat h_i||_infinity <= epsilon`,

and

`||hat f_i||_q, ||hat g_i||_q <= M`

for some `q>2`.

Let `Gamma` be a structured/major spectrum of cardinality `K`, and let `T` be the set of admissible target residues.

### BR2 tail hypothesis

Assume

`sup_{n in T} |sum_{r notin Gamma} hat h_1(r) hat f_2(r) e(rn/N)| <= tau`

and

`sup_{n in T} |sum_{r notin Gamma} hat g_1(r) hat h_2(r) e(rn/N)| <= tau`.

This is a **phase-sensitive bilinear minor-spectrum cancellation** condition. It does not take absolute values term-by-term.

### Lemma C — BR2 forces pointwise transfer

**[proved_lemma]** Under the assumptions above,

`sup_{n in T} |f_1*f_2(n)-g_1*g_2(n)|`

is at most

`2 * (epsilon K^(1-1/q) M + tau)`.

**Proof.** Use the exact identity

`f_1*f_2-g_1*g_2 = h_1*f_2 + g_1*h_2`.

For the first term, Fourier inversion and the split `Gamma union Gamma^c` give a structured contribution bounded by

`epsilon * sum_{r in Gamma}|hat f_2(r)| <= epsilon K^(1-1/q)||hat f_2||_q <= epsilon K^(1-1/q)M`

by Holder, while BR2 bounds the tail by `tau`. The second term is identical with `g_1,h_2`. QED.

### Coverage corollary

**[conditional]** If in addition

`g_1*g_2(n) >= c > 0` for every `n in T`

and

`2(epsilon K^(1-1/q)M+tau) < c`,

then `f_1*f_2(n)>0` for every `n in T`. If `f_i` are nonnegative weights supported on primes, every target in `T` has a two-prime representation.

This is the strongest useful abstract conclusion of G09.

## 8. Why BR2 is not merely another impossible norm assumption

The new condition differs from the failed sub-2 proposal in two ways.

1. It controls a **specific product** `hat h_1 * hat f_2` (and its counterpart), rather than forcing an impossible small Fourier norm on `h_i` itself.
2. It keeps the oscillatory phase depending on the target. The cancellation is allowed to occur between frequencies.

An absolute Wiener-product replacement is too strong.

### Lemma D — absolute product L1 is incompatible with sparse/bounded models

**[proved_lemma/refutation]** For real `f,g`,

`sum_r |hat f(r)^2-hat g(r)^2| >= |E|f|^2-E|g|^2|`.

Indeed `|a^2-b^2|>=||a|^2-|b|^2|`, then sum and use Parseval. If `f=rho^{-1}1_A` and `g` is uniformly bounded, the right side is `rho^{-1}-O(1)`. Hence a scale-free hypothesis `||hat f^2-hat g^2||_1=o(1)` is **[refuted]** for sparse prime-like functions.

Therefore the oscillatory nature of BR2 is essential rather than cosmetic.

## 9. Relation to Green-Tao finite-complexity theory

**[literature]** Ben Green and Terence Tao's `Linear equations in primes` explicitly assumes that no two affine-linear forms are affinely related, and their abstract says this excludes the important binary cases such as twin primes or Goldbach.

For a fixed Goldbach target `n`, the two one-variable forms are

`x` and `n-x`,

which are affinely related. Thus the standard finite-complexity linear-forms pseudorandomness machine breaks at exactly the same binary degeneration. BR2 can be viewed as asking for the missing pair-specific reflection correlation that generic finite-complexity pseudorandomness deliberately avoids.

## 10. Additive-combinatorial version of the same asymmetry

**[literature]** Shao's ternary proof develops a popular-sums theorem. Two dense sets create a large set of sums having many representations; the third set then intersects this popular-sum set. This allows the ternary argument to tolerate densities below the naive `1/2` barrier in his Selberg-majorant implementation.

Binary Goldbach has no third set. It asks whether one prescribed target is in the two-sum set. A large set of popular sums, or a positive-density sumset as in Matomaki's theorem, cannot by itself guarantee that particular target.

This is the combinatorial counterpart of the Fourier factor-count obstruction.

## 11. Stress tests required before any Goldbach claim

The candidate was checked against the protocol's failure modes.

- **Hidden averaging:** BR2 is explicitly a supremum over every target in `T`; an exceptional-set or mean-square estimate is insufficient. This is precisely the currently open upgrade.
- **Parity:** no parity barrier has been solved here. Shao's particular Selberg-majorant ternary construction has a parity-induced density issue; BR2 does not magically remove sieve parity. For the full-prime binary problem, the principal conclusion here is about pointwise transference, not a claim that parity has disappeared.
- **Uniformity:** `epsilon`, `tau`, `K`, `M`, and the dense lower bound `c` must be arranged so the inequality remains strict uniformly as `N` grows and uniformly over all admissible even targets.
- **Sign:** the dense-model errors `h_i` are sign-changing. All transfer estimates above use absolute values of the total error, so no unproved sign positivity is used.
- **Convergence/scales:** a proof for primes would need a consistent limiting regime in which the major/structured spectrum is chosen, the standard discrepancy tends to zero, and the BR2 tail is smaller than the positive main term. No such prime estimate is proved here.
- **Local congruences:** `T` must exclude genuinely inadmissible residue classes in intermediate W-tricked/cyclic models; the final Goldbach target set consists of admissible even integers. Alsetri-Shao shows local conditions cannot be ignored.
- **Cyclic wrap-around:** the finite-group lemma is exact, but an integer Goldbach application must choose support/cutoffs so modular representations correspond to integer representations, as in established transference arguments.
- **Finite exceptions:** even a successful asymptotic pointwise theorem for all sufficiently large even integers would still require a separate rigorous finite verification below its threshold. G09 performed no large Goldbach computation.

## 12. Unresolved blockers

1. **[open] Prove BR2 for actual prime weights.** No current theorem found gives the required uniform-in-target oscillatory bilinear minor-spectrum bound.
2. **[open] Obtain a positive dense/major-arc baseline with compatible parameters in the exact prime setup used for BR2.** Existing almost-all transference supplies the dense positivity but not the pointwise sparse comparison.
3. **[open] Integrate local W-trick/residue conditions and interval support without losing uniformity.** This is standard in spirit but must be done quantitatively for any real proof attempt.
4. **[open] Show that BR2 is materially easier than binary Goldbach itself.** At present it looks like a clean reformulation of the missing pointwise minor-arc/bilinear cancellation, not an independently available theorem.

No `candidate_breakthrough` status is assigned. The reduction is useful because it rules out several tempting but impossible norm upgrades and isolates the type of new input required.

## 13. Primary literature and provenance

1. **Xuancheng Shao**, *A New Proof of Vinogradov's Three Primes Theorem*, arXiv:1303.2276, submitted 2013-03-09, https://arxiv.org/abs/1303.2276. Published under the title *An L-function-free proof of Vinogradov's three primes theorem*, Forum of Mathematics, Sigma 2 (2014), e27, DOI `10.1017/fms.2014.27`. Relevant items: Theorems 1.1 and 1.3, Definition 3.1, Lemmas 3.4 and 3.5, and the popular-sums results in Section 2.

2. **Ben Green and Terence Tao**, *Restriction theory of the Selberg sieve, with applications*, arXiv:math/0405581, submitted 2004-05-30, Journal de theorie des nombres de Bordeaux 18 (2006), 147-182, DOI `10.5802/jtnb.538`, https://www.numdam.org/articles/10.5802/jtnb.538/. Core result: Selberg-sieve L^2-L^p restriction for `p>2`.

3. **Ben Green**, *Roth's theorem in the primes*, arXiv:math/0302311, submitted 2003-02-25, Annals of Mathematics 161 (2005), 1609-1636, DOI `10.4007/annals.2005.161.1609`, https://arxiv.org/abs/math/0302311. Historical dense-model/restriction source.

4. **Ali Alsetri and Xuancheng Shao**, *Density versions of the binary Goldbach problem*, arXiv:2405.18576, initial submission 2024-05-28; v2 2024-09-19, https://arxiv.org/abs/2405.18576. Acta Arithmetica 218 (2025), 285-295, DOI `10.4064/aa240615-19-9`, published online 2025-01-13. Relevant items: Theorems 1.1, 1.2, 2.1; Proposition 3.1; Lemmas 3.2-3.4.

5. **Ben Green and Terence Tao**, *Linear equations in primes*, arXiv:math/0606088, submitted 2006-06-04, https://arxiv.org/abs/math/0606088. Annals of Mathematics 171 (2010), 1753-1850, DOI `10.4007/annals.2010.171.1753`. The abstract explicitly excludes affinely-related binary cases such as Goldbach.

6. **Kaisa Matomaki**, *Sums of positive density subsets of the primes*, Acta Arithmetica 159 (2013), 201-225, DOI `10.4064/aa159-3-1`. Theorem 1.1 gives a quantitative positive lower density for `A+B`, illustrating the natural sumset-density output in the binary setting.

7. **Sean Prendiville**, *Four variants of the Fourier-analytic transference principle*, arXiv:1509.09200, submitted 2015-09-30, https://arxiv.org/abs/1509.09200. Online Journal of Analytic Combinatorics 12 (2017), paper #5, DOI `10.61091/ojac-1205`. Survey of Fourier dense-model variants.

8. **Lasse Grimmelt and Gautami Bhowmik**, *The exceptional set of the Goldbach problem*, arXiv:2607.27282, submitted 2026-07-29, https://arxiv.org/abs/2607.27282. Current 2026 overview/new work framed in terms of exceptional sets.

9. **Lasse Grimmelt and Joni Teravainen**, *The Exceptional Set in Goldbach's Problem with two Chen Primes*, arXiv:2508.16400, submitted 2025-08-22, https://arxiv.org/abs/2508.16400. Uses nonnegative/model approximation to obtain a power-saving exceptional set, again showing the natural current model output is exceptional-set control rather than all-target coverage.

## 14. Final research decision

**[open]** Do not pursue an individual `p<2` restriction upgrade: sparsity/Parseval rules it out at the needed scale.

**[open]** Do not pursue global-density-only transference: sharp local constructions rule it out even at density arbitrarily close to 1.

**[conditional]** If this route is continued, concentrate on a target-uniform, phase-sensitive **bilinear reflection/minor-spectrum estimate** of BR2 type, ideally one that can be proved using additional arithmetic cancellation without first proving the full Goldbach convolution asymptotic. That is the clearest additional pseudorandomness hypothesis found which genuinely upgrades almost-all binary transference to pointwise two-sum coverage.

## 15. LSM / Goal checkpoint

Durable logical session: `s_13ee4f98b886165900505f11`.

Active run during research: `r_931a895905af909404b35986`.

Goal plan: `e0357704468b482e85837ed66c1e254c`.

At the time this result was finalized, the research/read/literature/derivation/experiment steps were complete; only completion bookkeeping (final hash, Goal/session finish, and LWS child-complete registration) remained. No local Lean compilation was run and no push was performed.
