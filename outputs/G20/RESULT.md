# G20 RESULT — exact Goldbach partition-count experiments

## Scope and status

This child investigated finite Goldbach partition counts and Hardy–Littlewood-normalized ratios. It did **not** prove or disprove the strong Goldbach conjecture. All exhaustive statements below are restricted to the explicitly scanned finite ranges.

For even `N >= 4`, define

- `R(N) = #{p prime : N-p is prime}` (ordered representation count, i.e. the first prime is distinguished),
- `G(N) = #{p <= N-p : p and N-p are prime}` (unordered Goldbach partitions),
- `C2 = product_{p>2} p(p-2)/(p-1)^2 ≈ 0.6601618158468695739`,
- `F(N) = product_{p|N, p>2} (p-1)/(p-2)`, and
- `H(N) = 2 C2 F(N) N/(log N)^2`, `rho(N)=R(N)/H(N)`.

For a diagonal representation `N=2p`, `G(N)=(R(N)+1)/2`; otherwise `G(N)=R(N)/2`.

## Main conclusions

### [literature] The normalization used is the standard binary Hardy–Littlewood singular-series normalization

Gautami Bhowmik and Lasse Grimmelt, **“The exceptional set of the Goldbach problem”**, arXiv:2607.27282v2 [math.NT], submitted 29 July 2026, v2 dated 13 August 2026, to appear in *Analysis Mathematica*, https://arxiv.org/abs/2607.27282, DOI https://doi.org/10.48550/arXiv.2607.27282. In §2.1, equation (2.10) gives the Goldbach singular series, and **Conjecture 2.1 (Hardy–Littlewood)** states for the unweighted ordered prime-pair count `r'_2(N)` that

`r'_2(N) ~ S(N) N/(log N)^2`.

For even `N`, their `S(N)` is algebraically `2 C2 F(N)`, exactly the denominator convention used here. This also eliminates a possible factor-of-two ambiguity between ordered and unordered counts.

Historical source: G. H. Hardy and J. E. Littlewood, **“Some problems of ‘Partitio numerorum’; III: On the expression of a number as a sum of primes”**, *Acta Mathematica* 44, 1–70 (1923; original issue imprint 1922), DOI https://doi.org/10.1007/BF02403921. Section 4, p.32 gives **Conjecture A** and explicitly notes that their method does not prove the two-prime case.

### [proved_lemma] Exact bitset identity used for the finite computation

Fix a scan ceiling `X`. Let integer bitset `B` have bit `p` equal to 1 exactly when `p <= X` is prime, and let `Brev` have bit `X-q` equal to 1 exactly when `q <= X` is prime. For every `N <= X`,

`R(N) = bit_count(B & (Brev >> (X-N)))`.

Proof: bit position `p` survives the intersection iff `p` is prime and bit `p` of the shifted reverse bitset is 1. The latter is equivalent to `Brev` having bit `p+X-N`, hence to `X-(p+X-N)=N-p` being prime. Thus surviving bit positions are in bijection with ordered first coordinates `p` of representations `N=p+(N-p)`. No floating-point arithmetic is involved.

### [finite_verified] Exact exhaustive scan through 500,000

An Eratosthenes sieve plus the exact bitset identity computed `R(N)` for **every even `4 <= N <= 500,000`**. The `X=500,000` sieve contained 41,538 primes. Direct enumeration independently agreed at selected large values `N=200000, 250000, 333332, 400000, 499998, 500000`; the earlier `X=200,000` scan also directly cross-checked every even `N <= 5000` plus selected larger values.

Selected finite minima of `rho(N)` are:

| lower cutoff | minimizing N within scan | R(N) | F(N) | rho(N) |
|---:|---:|---:|---:|---:|
| 100 | 128 | 6 | 1 | 0.8358106224 |
| 1,000 | 2,672 | 56 | 1.0060606061 | 0.9823475505 |
| 5,000 | 9,602 | 153 | 1.0002083767 | 1.0145457314 |
| 10,000 | 13,892 | 230 | 1.0546500479 | **1.0818977440** |
| 50,000 | 58,354 | 716 | 1.0118959891 | 1.1060593869 |
| 100,000 | 144,128 | 1,502 | 1.0017825312 | 1.1117004635 |
| 200,000 | 285,368 | 2,692 | 1.0000280355 | 1.1273600154 |
| 300,000 | 479,132 | 4,172 | 1.0000083486 | 1.1282432717 |
| 400,000 | 479,132 | 4,172 | 1.0000083486 | 1.1282432717 |

Hence, purely as a finite fact, `rho(N) > 1` for every scanned even `5,000 <= N <= 500,000`, and `rho(N) >= 1.0818977440...` for every scanned even `10,000 <= N <= 500,000`.

These statements are computational facts about this finite interval only. They do not establish an eventual or global lower bound.

### [refuted] Several tempting stronger empirical inequalities fail

- The candidate `rho(N) >= 1.10` for all even `N >= 10,000` is refuted already at `N=13,562`, where `R=217`, `F≈1.0001475144`, and `rho≈1.0970125380`.
- The candidate `rho(N) >= 1.082` for all even `N >= 10,000` is refuted at `N=13,892`, where `rho≈1.0818977440`.
- A monotone empirical lower-envelope hypothesis is also refuted. Minima over consecutive 10,000-wide bins repeatedly decrease: for example the minimum moves from ≈1.1079061 on `[40,000,49,999]` down to ≈1.1060594 on `[50,000,59,999]`, and from ≈1.1362566 on `[100,000,109,999]` down to ≈1.1206842 on `[110,000,119,999]`.

Therefore no monotonicity shortcut is supported by these data.

### [finite_verified] Small-prime factorization effects match the Hardy–Littlewood local factors extremely closely in broad averages

For even `10,000 <= N <= 200,000`, before division by `F(N)` the mean scaled count `R(N) log^2(N)/(2 C2 N)` changes strongly with divisibility by small odd primes. For example, modulo 3 its mean is about 2.75669 on multiples of 3 versus about 1.38963 and 1.36870 in the other two residue classes. After dividing by `F(N)`, the corresponding means are about 1.21330, 1.22323, and 1.20476.

More quantitatively, compare the mean unnormalized scaled count for multiples of `p` with the weighted mean for nonmultiples. The observed boost and the Hardy–Littlewood local prediction `(p-1)/(p-2)` are:

| p | observed boost | predicted boost | observed / predicted |
|---:|---:|---:|---:|
| 3 | 1.998810425 | 2.000000000 | 0.999405213 |
| 5 | 1.332834733 | 1.333333333 | 0.999626050 |
| 7 | 1.199567341 | 1.200000000 | 0.999639451 |
| 11 | 1.110860830 | 1.111111111 | 0.999774747 |
| 13 | 1.090605644 | 1.090909091 | 0.999721840 |

The broad-average discrepancy is only about 0.02–0.06% for these primes in this range.

Grouping by the number of distinct odd prime factors produces the same effect: the mean unnormalized scaled count rises sharply as more odd factors are present, while the `F(N)`-normalized mean remains near 1.21 throughout the groups with one through five distinct odd factors.

### [heuristic] Interpretation of the factorization experiment

The local singular-series multiplier is not merely qualitatively correlated with the data; it accounts almost quantitatively for the dominant small-prime residue boosts in broad finite averages. This suggests that a useful analytic lower-bound lemma should normalize out `F(N)` before trying to control fluctuations.

However, this is an averaging observation. It supplies no pointwise lower bound on `rho(N)`. In particular, low normalized values still occur after the local factors have been removed.

### [heuristic] A logarithmic-integral finite-size correction explains much of the mean bias, but not pointwise minima

A diagnostic experiment replaced `N/log^2 N` by

`I2(N) = integral_2^N dx/log^2 x`.

The integral was numerically evaluated with composite Simpson quadrature on unit mesh; `R(N)` remained exact. Across 10,000-wide bins from 10,000 through 199,999, the mean simple ratio declines from about 1.2521 to 1.1982, whereas the mean integral-corrected ratio moves from about 0.9281 to 0.9727, substantially closer to 1. At `N=200,000`, `I2(N)/(N/log^2 N)≈1.23113`; the simple ratio is ≈1.19923 and the corrected ratio ≈0.97409.

But the corrected quantity is not a pointwise positivity surrogate: its minimum for `N>=10,000` in the 200,000 scan is ≈0.79985 at `N=13,892`. The experiment therefore explains a finite-size mean effect while leaving the core pointwise fluctuation problem intact.

### [literature] Large finite verification exists but does not bridge the infinite problem

Tomás Oliveira e Silva, Siegfried Herzog, and Silvio Pardi, **“Empirical verification of the even Goldbach conjecture and computation of prime gaps up to 4·10^18”**, *Mathematics of Computation* 83(288), 2033–2060 (2014), electronically published 18 November 2013, DOI https://doi.org/10.1090/S0025-5718-2013-02787-1, reports verification of the even Goldbach conjecture through `4*10^18` using segmented-sieve computation and independent consistency checks.

This enormously exceeds the modest G20 scan, but it is still a finite verification. Bhowmik–Grimmelt (2026) continues to treat binary Goldbach as unresolved.

## Stress test of possible proof implications

### [open] Averaging

The closest local-factor agreements above are averages over many integers/residue classes. An average asymptotic can coexist with exceptional individual `N`; replacing an average statement by a pointwise one would be an invalid hidden averaging step.

### [open] Parity

All scans concern even `N`, and the `p=2` local factor is handled by the standard singular series. None of the experiments bypasses the parity obstruction in sieve methods. A sieve estimate that merely detects almost-primes rather than primes would not suffice.

### [open] Uniformity and sign

To turn the observed main term into a Goldbach proof one would need, for all sufficiently large even `N`, a pointwise error estimate such as

`R(N) = 2 C2 F(N) N/log^2 N + E(N)`

with a **uniform** bound making the right side strictly positive, for example `|E(N)| < 2 C2 F(N) N/log^2 N`. G20 supplies no such theorem. The error can have either sign, so a good average fit cannot establish positivity.

### [open] Convergence versus effectiveness

`C2` is a positive convergent Euler product and `F(N)` is a finite positive product. Their positivity is not the missing step. The missing step is an effective pointwise approximation/lower bound for the prime-pair correlation itself.

### [open] Finite exceptions

Even a future theorem valid only for `N >= N0` would need its finite exceptions closed by computation. Existing literature verifies through `4*10^18`, so an analytic threshold at or below that range could in principle combine with that verification. G20 derives no such threshold.

## Candidate analytic lesson

### [heuristic] Normalize local structure first; target the residual pointwise error

The strongest useful experimental lesson is not the surviving finite inequality `rho>=1.08`. That numerical floor has no justified extrapolation. The more robust observation is that the factors `(p-1)/(p-2)` quantitatively remove almost all broad residue-class bias for small `p`. An analytic route should therefore regard `2 C2 F(N) N/log^2 N` as the natural local baseline and ask for a **uniform signed control of the residual**.

The exact experiments suggest where a falsification search should concentrate: even numbers with few/sufficiently large odd prime divisors often have `F(N)` near 1 and are natural low-count candidates, although the global normalized minimum in the scanned `N>=10,000` range (`N=13,892=4·23·151`) shows that factorization alone does not determine the residual minimum.

### [candidate_breakthrough] None

No step found here bridges the known pointwise/uniformity obstruction. In particular, the finite floor on `rho`, the excellent residue averages, and the finite-size correction are all insufficient to prove Goldbach.

## Reproducibility artifacts

All files are confined to `outputs/G20/`:

- `TRACE.md` — chronological research record;
- `experiment_goldbach.py` — exact scan through 200,000 and residue/factorization summaries;
- `summary.json` — its detailed output;
- `lowest30.csv`, `bin_envelopes.csv` — low ratios and bin extrema;
- `finite_correction.py`, `finite_correction.json` — finite-size integral diagnostic;
- `scan_500k.py`, `scan_500k.json` — exact extension through 500,000;
- `RESULT.md` — this synthesis.

No local Lean compilation was run. No shared project file was edited. No push was performed.

## Unresolved blockers

1. No rigorous pointwise Hardy–Littlewood asymptotic or lower bound uniform in every sufficiently large even `N` was obtained.
2. The parity obstruction remains untouched; local congruence agreement does not distinguish prime pairs with the strength needed for a binary Goldbach proof.
3. Residue and factorization results are broad averages and cannot be promoted to individual-N control.
4. The finite `rho>=1.08` floor through 500,000 has no justified infinite extrapolation and may fail later.
5. A future analytic threshold must be effective and compatible with a finite verified range; G20 supplies neither such a threshold nor the necessary error term.

Overall status: **finite experiments strongly validate the expected singular-series structure and falsify several naive candidate inequalities, but they do not resolve the infinite conjecture.**
