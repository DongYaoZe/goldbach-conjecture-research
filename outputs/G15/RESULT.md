# G15 Result — What in Helfgott's ternary proof does not transfer to binary Goldbach?

## Executive conclusion

**Overall status: `open` (no proof of binary Goldbach).**

The technically strongest part of Helfgott's minor-arc work that bounds a **single prime exponential sum** does *not* fundamentally require a third Goldbach prime. Vaughan's identity, Type I/II decomposition, the prime-supported large sieve inside the Type-II estimate, Theorem 3.1.1, and the localized large-sieve statements of Chapter 12 are one-sum or one-sequence estimates and remain conceptually available in a binary problem.

The third **additive** prime variable becomes structurally essential later, when Helfgott integrates the minor arcs. Proposition 13.1.2 is designed for an integrand of the form

`|S1(alpha)|^2 |S2(alpha)|`.

Its `|S1|^2` factor accepts localized `L^2` / large-sieve information, while `|S2|` supplies a denominator-dependent pointwise minor-arc saving `g(r)`. Theorem 13.2.1 applies exactly this mechanism to

`Z_r0 = int_minor |S_eta*(alpha,x)| |S_eta+(alpha,x)|^2 d alpha`.

Thus two prime variables are spent to form a positive square and the third is spent as the decaying multiplier against the distribution of that square's Fourier energy. Removing the third additive factor leaves no analogous multiplier. This is the main obstruction found by G15.

The tests below indicate that fixed-shape smoothing, constant-factor asymmetry, or forcing one variable to a fixed prime do not restore the missing averaging. A genuinely new binary argument would have to exploit cancellation in the phase of the two-factor minor integral, average over the target integer, or introduce some other source of structure; Helfgott's successful absolute-value Part-III argument does not supply that step.

## 1. Primary-source anatomy

### 1.1 Single-sum minor-arc machinery

**Status: `literature`.**

H. A. Helfgott, *The ternary Goldbach problem*, arXiv:1501.05438v2 (submitted 22 Jan 2015; v2 27 Jan 2015), DOI 10.48550/arXiv.1501.05438, https://arxiv.org/abs/1501.05438, is the detailed source used here. It supersedes his three earlier preprints.

- Chapter 3, Theorem 3.1.1: pointwise minor-arc bounds for
  `S_eta(alpha,x)=sum_n Lambda(n)e(alpha n)eta(n/x)`.
- Chapters 4–6: Type I / Type II analysis after Vaughan-type identities.
- Section 5.2: a prime-supported large-sieve improvement inside the Type-II estimate.
- Chapter 11: adaptation of smoothing, including Mellin convolution.

These estimates concern **one** exponential sum. The internal bilinear variables created by Vaughan's identity are not Goldbach summands. They remain available if the outer additive problem has only two primes. Therefore:

**Claim G15-A — `proved_lemma` (logical classification).** The third Goldbach prime is *not* required merely to state or apply Helfgott's Theorem 3.1.1 to one binary-Goldbach exponential sum. Calling the Type-II variables the “third prime” would conflate an internal bilinear decomposition with an additive summand.

The earlier preprint giving this machinery is H. A. Helfgott, *Minor arcs for Goldbach's problem*, arXiv:1205.5252v4 (submitted 23 May 2012; v4 30 Dec 2013), DOI 10.48550/arXiv.1205.5252, https://arxiv.org/abs/1205.5252. Its abstract explicitly identifies the reductions in the cost of Vaughan's identity and the use of tails in the large sieve.

### 1.2 Localized `L^2` / large sieve

**Status: `literature`.**

Chapter 12, especially Propositions 12.1.1 and 12.1.2, bounds the `L^2` mass of a prime-supported sequence on unions of rational arcs. The proof ultimately compares a family of separated translates with the whole-circle Parseval mass `sum |a_n|^2`. The simplified consequence (12.42) has the shape

`int_{M_(delta0,Q0)} |S(alpha)|^2 d alpha`
` <= ((log(2Q0)+c_+) / (log(2Q)+c_E)) * sum |a_n|^2`

in its stated range.

This result also does not itself require three additive prime variables. What matters is how it is used afterward.

### 1.3 Where the third additive prime is actually consumed

**Status: `literature`.**

Helfgott says at the start of Chapter 13 that he must bound a triple-product minor-arc integral by combining an `L^infinity` estimate with an `L^2` estimate. Proposition 13.1.2 takes two inputs:

1. cumulative localized `L^2` control of `S1`, and
2. a non-increasing pointwise bound `g(r)` for `S2` outside progressively larger rational-arc sets.

It then estimates `int |S1|^2 |S2|`. Theorem 13.2.1 instantiates this with the two `eta+` factors squared and the `eta*` factor pointwise. In the final proof, equation (14.49) gives the resulting absolute minor-arc bound.

**Claim G15-B — `proved_lemma` (structural reading of cited formulas).** In Helfgott's Part-III minor-arc argument, the third additive prime is structurally used as the denominator-dependent pointwise factor that weights the localized `L^2` energy of the other two additive prime variables. This role cannot be deleted from Proposition 13.1.2 while leaving the same two-input inequality intact.

This is the precise sense in which the third prime is fundamental to the successful minor-arc integration, even though it is not fundamental to the pointwise one-sum estimates.

## 2. A binary fixed-major-arc energy barrier

### 2.1 Lemma

**Status: `proved_lemma`, conditional only on the standard prime number theorem asymptotic for `sum Lambda(n)^2` with a fixed smooth weight.**

Let `eta` be a fixed bounded compactly supported weight, nonzero on a positive-length interval in `(0,infinity)`, and define

`S(alpha,x)=sum_n Lambda(n) eta(n/x)e(alpha n)`.

Let `M_x` be a union of finitely many arcs whose total length is `O(1/x)`, as in a Helfgott major-arc system with fixed denominator cutoff `r0` and fixed `delta0`. Then

1. Parseval and the prime number theorem give
   `int_{R/Z} |S(alpha,x)|^2 d alpha = Theta_eta(x log x)`.
2. The trivial estimate `|S(alpha,x)|=O_eta(x)` and `meas(M_x)=O(1/x)` give
   `int_{M_x}|S(alpha,x)|^2 d alpha = O_eta,r0(x)`.
3. Therefore
   `int_{(R/Z)\M_x}|S(alpha,x)|^2 d alpha = Theta_eta(x log x)`.

For the symmetric binary convolution,

`R_2(N)=int S(alpha,x)^2 e(-N alpha)d alpha`,

taking absolute values on the minor arcs yields

`|R_{2,minor}(N)| <= int_minor |S(alpha,x)|^2 d alpha`,

whose natural scale is `x log x`, while the von-Mangoldt-weighted binary major term is of scale `x`.

This does **not** prove the actual signed minor integral is large. It proves that the direct absolute-value / energy estimate is too coarse by a logarithmic factor in this fixed-major-arc architecture.

Helfgott's final ternary proof indeed keeps a fixed initial major-arc cutoff `r0=150000`; equation (14.49) is stated for that value. Thus this lemma targets the architecture actually used in the completed ternary proof rather than an artificial simplification.

### 2.2 Why Chapter 12 alone does not remove the problem

**Status: `proved_lemma` as a consequence of the previous lemma plus the form of Proposition 12.1.2.**

The localized large sieve redistributes/controls the `L^2` energy by denominator shells, but it does not annihilate the Parseval diagonal mass. In the ternary proof, that shell-by-shell information becomes useful because it is multiplied by a decreasing `g(r)` from the third exponential sum. In a two-factor absolute minor integral there is no third `g(r)`.

This explains an initially tempting but failed transfer:

`binary: int_minor |S|^2`

is already the raw `L^2` mass that Chapter 12 is measuring. Knowing its distribution more finely is not, by itself, a smallness statement for its unweighted total.

## 3. Smoothing tests

### 3.1 Fixed-shape smoothing

**Status: `proved_lemma`.**

For binary archimedean weights `eta1, eta2` and fixed target ratio `rho`, their convolution factor is

`C_rho = int eta1(t) eta2(rho-t) dt`.

Cauchy-Schwarz gives

`|C_rho| <= ||eta1||_2 ||eta2||_2`.

Those same two `L^2` norms are the natural smoothing factors in the Parseval/Cauchy control of the two exponential sums. Rescaling either weight by a scalar multiplies the binary main term and the corresponding norm bound by the same scalar. Therefore fixed-shape smoothing can improve constants and analytic convenience, but it does not manufacture the missing third norm factor or remove the prime diagonal's logarithmic scale.

**Conclusion: `refuted` as a direct-transfer idea.** Merely choosing a better fixed binary smoothing does not reproduce Helfgott's three-factor `L^2 x L^2 x L^infinity` economy.

### 3.2 Helfgott's asymmetric smoothing is still a growing third variable

**Status: `literature`.**

In the introduction around equations (1.38)–(1.39), Helfgott explains that concentrating `eta*` helps maximize the ternary main term relative to `||eta+||_2^2 ||eta*||_1`. But in the final proof `kappa=49`, and

`x = N/(2 + 9/(196 sqrt(2 pi)))`.

Thus the `eta*` prime variable lives on a scale comparable to `x/kappa = Theta(N)`, not on a bounded set of primes. The asymmetry is a constant factor, while the third variable still supplies an entire growing exponential sum and hence a genuine pointwise minor-arc factor.

Helfgott's smoothing machinery comes from both *Major arcs for Goldbach's problem*, arXiv:1305.2897v4 (submitted 13 May 2013; v4 14 Apr 2014), DOI 10.48550/arXiv.1305.2897, https://arxiv.org/abs/1305.2897, and Chapters 8, 11 of arXiv:1501.05438.

## 4. Asymmetric-range test

**Status: `heuristic`, with a rigorous fixed-variable endpoint below.**

Suppose two additive prime ranges have length about `N` and the third has length `z`. A crude ternary norm pattern with a pointwise saving on one long factor has scale

`(minor sup on long factor) * sqrt(N log N) * sqrt(z log z)`,

whereas a von-Mangoldt-weighted ternary main term has scale roughly `N z` after the other long scale is fixed by the additive constraint. As `z/N -> 0`, the norm/main-term ratio develops a square-root loss like `sqrt(N/z)` before any detailed local improvements. Putting the pointwise estimate on the short factor instead leaves the two long factors' `L^2` product with its `N log N` diagonal scale.

This is not an impossibility theorem: a specially designed asymmetric local large sieve could change logarithms or constants, and a phase-sensitive argument could behave differently. It does show why shrinking Helfgott's third range continuously toward a fixed prime is not a neutral deformation of his proof. His successful `kappa=49` stays well away from that endpoint.

**Decision: `open`.** No asymmetric choice tested here yields a rigorous binary transfer; no theorem is claimed that all asymmetric strategies must fail.

## 5. Fixing or specially choosing the third variable

### 5.1 Fixing it to one prime

**Status: `refuted` as a preservation of Helfgott's minor-arc mechanism.**

If the third summand is forced to a fixed prime `p0`, its Fourier factor is

`Lambda(p0)e(alpha p0)`

(or simply `e(alpha p0)` with prime-indicator weights). Its modulus is constant. Hence the ternary absolute minor integral becomes a constant multiple of a two-factor binary minor integral. The denominator-dependent pointwise saving `g(r)` from the third factor has vanished.

Thus the proposal “take Helfgott's third prime to be 3” does not retain the argument's averaging; it degenerates to the binary problem.

### 5.2 Applying ternary Goldbach to `N+p0`

**Status: `refuted` as a logical implication.**

Ternary Goldbach gives

`N+p0 = p1+p2+p3`

for some `p3`; it does not force `p3=p0`. Subtracting a predetermined prime therefore gives no binary representation of `N` unless one can first force/localize the third prime to that predetermined value. Such a forcing theorem is itself a new, missing ingredient.

### 5.3 Averaging over a small auxiliary set

**Status: `open`.**

Allowing the third prime to range over a set `H` can restore some averaging, but positivity would then prove representations of shifted targets `N+h` or a three-term problem, not necessarily the single unshifted binary target. Projecting the average back to one prescribed `h` loses exactly the averaging one introduced. No positive kernel or forcing identity was found that avoids this.

## 6. Why binary exceptional-set methods do better than pointwise binary estimates

**Status: `literature`.**

Gautami Bhowmik and Lasse Grimmelt, *The exceptional set of the Goldbach problem*, arXiv:2607.27282v2 (submitted 29 Jul 2026; v2 13 Aug 2026), DOI 10.48550/arXiv.2607.27282, https://arxiv.org/abs/2607.27282, to appear in *Analysis Mathematica*, provides a current cross-check.

Their Proposition 4.1 records the Vinogradov–Vaughan pointwise minor-arc estimate. Lemma 4.2 then estimates the **mean square over target integers** by Parseval, reducing it to an `L^4` integral; Theorem 4.3 recovers the classical almost-all result. They explicitly combine an `L^infinity` minor-arc bound with global `L^2` Parseval.

This highlights an alternative source of averaging in the binary problem: average over `N`. It is exactly what an every-even-integer theorem is not allowed to do without an additional uniform argument.

**Claim G15-C — `literature`.** Current unconditional binary circle-method technology still converts these norm estimates naturally into exceptional-set/mean-square statements rather than a pointwise proof for every even target.

## 7. Finite sanity check

**Status: `finite_verified` (illustrative only).**

`experiment_energy.py` / `energy.tsv` compute, up to `10^6`, both the von-Mangoldt Parseval energy and individual ordered binary convolutions. For `N=10^4,10^5,10^6`, the ratios

`(sum_{n<=N} Lambda(n)^2) / (sum_{n<N} Lambda(n)Lambda(N-n))`

were approximately `4.851`, `5.947`, `7.289`. The unweighted ratios `pi(N)/(ordered Goldbach count at N)` were approximately `4.839`, `5.921`, `7.266`.

These finite numbers are compatible with the logarithmic density mismatch but prove nothing about an individual infinite minor-arc error, because the signed Fourier integral can cancel and singular-series fluctuations matter.

## 8. Stress tests and unresolved blockers

### Hidden averaging

**Status: `open`.** The ternary proof has an explicit third-factor averaging/supremum mechanism. Binary exceptional-set arguments replace it by averaging over targets. A pointwise binary proof needs another source of uniform cancellation or structure.

### Parity

**Status: `open`.** The obstruction isolated here should not be mislabeled simply as the sieve parity barrier. It is specifically a Fourier-energy/absolute-value obstruction in the attempted Helfgott transfer. Parity remains part of the wider binary Goldbach difficulty, but G15 did not derive a new parity-breaking mechanism.

### Uniformity

**Status: `open`.** Enlarging the major arcs with a denominator cutoff growing as a power of `N` changes the problem materially. Bhowmik–Grimmelt's survey explains why power-sized moduli demand zero-density and exceptional-zero technology. The fixed-arc energy lemma does not rule out all such reorganizations.

### Sign / phase cancellation

**Status: `open`, and the most important loophole.** The actual binary minor contribution is an oscillatory integral. It may be much smaller than `int_minor |S1 S2|`. Helfgott's ternary proof succeeds by an absolute-value bound; G15 only shows that this *same style* is insufficient after deleting the third additive factor. A new phase-sensitive estimate could in principle bypass the barrier.

### Convergence and smoothing limits

**Status: `proved_lemma` for the fixed smooth weights used above; `open` for x-dependent singular families.** Fixed bounded compactly supported weights pose no convergence problem. Letting the smoothing depend singularly on `x` could change norms and support, but no such family was found that improves the binary main/minor ratio without simultaneously losing main-term mass or recreating a third averaging parameter.

### Finite exceptions

**Status: `open` because no infinite binary theorem was obtained.** There is therefore no finite-exception reduction to verify in G15.

## 9. Bottom line

- **`literature`**: Helfgott's single-exponential-sum minor-arc bound (Thm. 3.1.1) and prime-supported localized large sieve (Props. 12.1.1–12.1.2) do not inherently need a third additive prime.
- **`proved_lemma`**: the third additive variable is consumed at the Part-III integration step (Prop. 13.1.2 / Thm. 13.2.1) as a pointwise denominator-dependent multiplier of the other two variables' localized `L^2` energy.
- **`proved_lemma`**: with fixed Helfgott-style major arcs, the binary two-factor absolute minor bound retains `Theta(x log x)` Parseval energy while the Lambda-weighted main term is only `Theta(x)`.
- **`refuted`**: fixed-shape smoothing alone, scalar renormalization, or fixing the third prime to `3` does not recover Helfgott's missing factor.
- **`heuristic`**: shrinking the third range below linear scale worsens the basic norm/main-term balance; Helfgott's actual `kappa=49` keeps the range linear in `N`.
- **`open`**: a phase-sensitive binary minor-arc estimate, a new uniform dispersion mechanism, or a different organization of growing major arcs could evade the specific no-transfer barrier identified here.
- **No `candidate_breakthrough` is claimed. Goldbach's binary conjecture remains open.**

## Bibliography / exact provenance

1. Harald Andres Helfgott, *The ternary Goldbach problem*, arXiv:1501.05438v2, submitted 2015-01-22, revised 2015-01-27. DOI: 10.48550/arXiv.1501.05438. https://arxiv.org/abs/1501.05438. Relevant: Theorem 3.1.1; Propositions 12.1.1, 12.1.2, 13.1.2; Theorem 13.2.1; equations (14.49)–(14.50).
2. H. A. Helfgott, *Minor arcs for Goldbach's problem*, arXiv:1205.5252v4, submitted 2012-05-23, revised 2013-12-30. DOI: 10.48550/arXiv.1205.5252. https://arxiv.org/abs/1205.5252.
3. H. A. Helfgott, *Major arcs for Goldbach's problem*, arXiv:1305.2897v4, submitted 2013-05-13, revised 2014-04-14. DOI: 10.48550/arXiv.1305.2897. https://arxiv.org/abs/1305.2897.
4. H. A. Helfgott, *The ternary Goldbach conjecture is true*, arXiv:1312.7748v2, submitted 2013-12-30, revised 2014-01-17. DOI: 10.48550/arXiv.1312.7748. https://arxiv.org/abs/1312.7748.
5. Gautami Bhowmik and Lasse Grimmelt, *The exceptional set of the Goldbach problem*, arXiv:2607.27282v2, submitted 2026-07-29, revised 2026-08-13; to appear in *Analysis Mathematica*. DOI: 10.48550/arXiv.2607.27282. https://arxiv.org/abs/2607.27282. Relevant: Proposition 4.1, Lemma 4.2, Theorem 4.3.
