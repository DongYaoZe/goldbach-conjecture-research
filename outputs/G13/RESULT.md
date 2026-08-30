# G13 RESULT — Conditional sufficiency map for binary Goldbach

Date: 2026-08-28

Research status: completed child analysis. **No unconditional proof or candidate breakthrough is claimed.**

Target: strong/binary Goldbach — every even integer `N>=4` is a sum of two primes.

## 1. Executive conclusion

The audit gives a sharp separation between standard distribution/zero hypotheses and hypotheses that actually cross the binary parity barrier.

1. **[literature][conditional] A verified sufficient route exists:** Huang–Li prove that ordinary Elliott–Halberstam at level `theta` together with a **Möbius-twisted, target-dependent Elliott–Halberstam hypothesis** at complementary level `1-theta` implies Goldbach for all sufficiently large even integers. Equivalently, if the two available distribution levels sum to more than `1`, one can reduce them to complementary levels and apply their theorem. In particular, ordinary Bombieri–Vinogradov plus twisted level `theta'>1/2` suffices.
2. **[open] GRH alone is not known to imply binary Goldbach.** The classical consequence is an exceptional-set bound `|E(X)| <<_eps X^(1/2+eps)`, not elimination of every exception. A 2026 current survey explicitly still treats binary Goldbach as unresolved.
3. **[open] Standard EH alone is not known to imply binary Goldbach.** The naive reflected linear sieve remains exactly at/below the parity endpoint. Current 2026 weighted-sieve work with a near-level-one weighted EH hypothesis reaches a stronger almost-prime theorem `(1+1.4)`, not `(1+1)`.
4. **[open] Standard Polymath-style GEH alone is not known to imply binary Goldbach.** Its definition controls arithmetic-progression discrepancies for multiplicative Dirichlet convolutions `alpha*beta`, not the additive reflected signed sequence `Lambda(n)mu(N-n)`. Polymath8b obtains `H_1<=6` and a twin-prime/near-Goldbach disjunction, not binary Goldbach.
5. **[open] Montgomery-type pair correlation, even in the strong Languasco–Perelli `GMC(1/2)` form (which assumes GRH), is not known to imply binary Goldbach.** Its endpoint consequence is only `E(X)<<_eps X^eps`; this may still grow without bound.
6. **[open] Ordinary twin-prime/fixed-difference prime-pair conjectures do not by themselves supply the fixed-sum correlation needed for Goldbach.** The difference `h=q-p` varies with the summation variable on the Goldbach diagonal `p+q=N`.
7. **[conditional][proved_lemma] A target-uniform Hardy–Littlewood Goldbach asymptotic**
   `sum_{n<N} Lambda(n)Lambda(N-n) = S(N)N + o(N)`
   for every even `N->infinity` does imply Goldbach for all sufficiently large even integers, but this is essentially the desired binary prime correlation itself rather than an easier fixed-shift prime-pair conjecture.

No item above yields the full all-`N` Goldbach conjecture without a separate finite-range closure. Existing rigorous computation verifies the conjecture through `4*10^18`, but none of the asymptotic conditional thresholds audited here is shown effectively to lie below that bound.

## 2. Basic representation function and a positivity lemma

Define

`R_Lambda(N) := sum_{1<=n<N} Lambda(n)Lambda(N-n)`.

For even `N`, the Hardy–Littlewood singular series is

`S(N) = 2 prod_{p>2}(1-1/(p-1)^2) prod_{p|N,p>2}(1+1/(p-2))`.

### [proved_lemma] Uniform positivity and convergence

The base Euler product converges to a positive constant because `sum_p 1/(p-1)^2<infinity`; every factor depending on `N` is at least `1`. Hence there is an absolute `c0>0` with `S(N)>=c0` for every even `N`.

### [proved_lemma] Weighted positivity of polynomial size forces a genuine prime pair

The number of proper prime powers `p^k<=N`, `k>=2`, is `O(sqrt(N))`. A term of `R_Lambda(N)` is at most `(log N)^2`. Therefore all terms in which at least one summand is a proper prime power contribute

`O(sqrt(N)(log N)^2)`.

Consequently, any lower bound

`R_Lambda(N) >> N/(log N)^B`

with fixed `B` forces a representation by two actual primes for all sufficiently large `N`. This rules out a hidden “the weighted count is positive only because of prime powers” problem in the positive conditional routes below.

## 3. Route A — GRH

### Status: [literature][open]

GRH for Dirichlet `L`-functions is immensely useful for the major arcs and for primes in arithmetic progressions, but the audited literature does **not** give a theorem “GRH => binary Goldbach”.

Bhowmik–Grimmelt’s current 2026 survey records the classical Hardy–Littlewood consequence

`|E(X)| <<_eps X^(1/2+eps)`

under GRH, where `E(X)` counts even exceptions. Languasco–Perelli also explicitly state this classical bound. It still permits infinitely many exceptions.

Balasubramanian–Mozzochi make the structural issue especially clear: in a circle-method route, GRH would still have to be supplemented by a certain estimate for the minor-arc integral; they then show that the GRH part of that setup can be weakened to the nonexistence of Siegel zeros. Thus moving all zeros to the critical line is not the missing pointwise minor-arc sign/cancellation estimate.

### Exact missing uniformity

For fixed `N`, write schematically

`R_Lambda(N) = Major(N) + Minor(N)`.

GRH can make `Major(N)` precise and gives strong averaged information, but a binary Goldbach proof needs a bound of the form

`Minor(N) = o(S(N)N)`

**uniformly for each prescribed even `N`**, or another pointwise argument that forces the same positivity. Current GRH exceptional-set arguments average enough to bound how many `N` fail; they do not control every Fourier coefficient.

### Decision

“GRH alone proves binary Goldbach” is **refuted as a literature claim**. The stronger logical assertion “GRH cannot imply Goldbach by any possible argument” is not established and is therefore not made.

## 4. Route B — ordinary Elliott–Halberstam (EH)

### Status: [open]; naive sieve shortcut [refuted]

Ordinary EH controls the discrepancy of primes in arithmetic progressions on average over moduli up to `N^theta` for every fixed `theta<1`. This is stronger than GRH in this particular average-distribution direction, but it does not encode the parity of the complementary number `N-p`.

### [proved_lemma] Why the most direct reflected lower sieve still dies at parity

Fix even `N` and sieve the sequence of complements `N-p`, `p` prime. To infer primality merely from absence of small prime divisors, one must sieve through `z>=sqrt(N)`. If available distribution has level `D=N^theta`, the one-dimensional linear-sieve parameter satisfies

`s = log D/log z <= 2theta`.

EH gives only fixed `theta<1`, hence `s<2`; even a hypothetical endpoint `D=N` gives `s=2`. The lower linear-sieve function is zero for `s<=2`. Thus the argument

> “EH gives level almost one, so the lower sieve sees a prime complement”

fails exactly at the parity endpoint.

This does **not** prove logical nonimplication of EH. It identifies why ordinary AP distribution, used through the standard lower sieve, cannot by itself distinguish one prime factor from two.

### Current 2026 boundary

Li–Liu, arXiv:2606.05224 (current manuscript dated 12 Aug 2026), prove an unconditional `(1+1.9)` theorem and, in Theorem 1.3, obtain `(1+1.4)` under the near-level-one weighted hypothesis `WEH(0.999)`. Their endpoint `(1+1)` is binary Goldbach. This is current evidence that very strong distribution input within modern weighted-sieve technology still leaves a real parity gap. It is not a theorem of nonimplication.

## 5. Route C — standard generalized Elliott–Halberstam (GEH)

### Status: [literature][open]

Use the Polymath8b definition, Claim 2.6 of arXiv:1407.4897 / *Res. Math. Sci.* 1:12 (2014). `GEH[theta]` controls arithmetic-progression discrepancies of **Dirichlet convolutions** `alpha*beta`, where `alpha,beta` live on two power-sized multiplicative scales and satisfy divisor/Siegel–Walfisz conditions. Proposition 2.7 implies ordinary EH.

### [refuted] “GEH contains Huang–Li’s Möbius twist by definition”

Huang–Li require distribution of

`f_N(n)=Lambda(n)mu(N-n)`,

which is an additive reflection depending on the target `N`, not a Dirichlet convolution in `n`.

The trivial convolution identity `f_N=delta_1*f_N` does not fit Claim 2.6 because the `delta_1` factor is supported at scale `1`, whereas both GEH factors must occupy power-sized scales away from the endpoints. Taking `f_N` itself as one GEH factor would also require essentially the unproved target-dependent distribution property one is trying to obtain. No standard definitional implication `GEH => EH_mu` results.

### Best directly relevant Polymath8b consequence found

Under full GEH, Theorem 1.4(xii) gives `H_1<=6`. Theorem 1.5 gives a **disjunction**:

- twin primes hold; or
- for every sufficiently large multiple of six, at least one of `n,n-2` is a sum of two primes (similarly for `n+2`), hence every sufficiently large even lies within `2` of a Goldbach number; or both.

Proposition 9.1 is the sieve statement behind this. This is deliberately a near-miss, not a theorem that every even integer is Goldbach.

### Decision

Standard GEH should be recorded as **not presently verified sufficient** for binary Goldbach. Its stronger convolutional distribution still lacks the specific reflected parity correlation supplied by Huang–Li’s separate hypothesis.

## 6. Route D — the Huang–Li Möbius-twisted EH hypothesis

### Status: [literature][conditional] — **verified sufficient for all sufficiently large even integers**

This is the clean positive route located by G13.

Let ordinary EH at level `theta` mean, schematically,

`sum_{q<=N^theta log^C N} max_{y<=N} max_(a,q)=1 | sum_{n<=y,n=a(q)} Lambda(n)-y/phi(q) | <<_A N/log^A N`.

Huang–Li define the target-dependent Möbius-twisted analogue

`EH_mu(N^eta):`

`sum_{q<=N^eta} max_{y<N} max_(a,q)=1 |
  sum_{n<=y,n=a(q)} Lambda(n)mu(N-n)
  - phi(q)^(-1) sum_{n<=y} Lambda(n)mu(N-n)
| <<_A N/log^A N`.

### Exact theorem

Huang–Li, Theorem 1.1: for fixed `0<theta<1`, ordinary

`EH(N^theta (log N)^(2A+8))`

plus

`EH_mu(N^(1-theta))`

gives

`R_Lambda(N) >= S(N)(1-A(N))N + O(N/log^A N)`,

where

`A(N)=prod_{p not|N,p>2}(1-1/(p(p-1)))`.

Their Corollary 1 takes `A=2+epsilon/2`, proves

`1-A(N) >> 1/(log N)^2`, `S(N)>>1`,

and concludes `R_Lambda(N)>0` strongly enough to give a prime+prime representation for every sufficiently large even `N`.

They explicitly note that for the proof it is enough to assume the needed equidistribution in the **single residue class**

`n ≡ N (mod q)`

rather than taking a maximum over all reduced residues.

### Exact missing uniformity / parity information

The extra hypothesis is not “more distribution of primes”. It is distribution of the **signed, reflected sequence**

`Lambda(n)mu(N-n)`

through moduli up to the complementary level, while **holding the target `N` fixed**. This is precisely the kind of parity-sensitive information absent from ordinary EH/GEH.

The averaging is over moduli `q`, not over Goldbach targets. Thus this route does not hide an “almost all `N`” step.

### Levels-summing-to-more-than-one formulation

If ordinary EH is available to level `theta_1` and twisted EH to level `theta_2` with

`theta_1+theta_2>1`,

choose a slightly smaller ordinary level `theta<theta_1` for which `1-theta<theta_2`. Both hypotheses are monotone under lowering their modulus ranges, so Theorem 1.1 applies.

Consequences:

- **BV + twisted EH above `1/2`**: sufficient; this is explicitly stated in Corollary 1.
- **Full ordinary EH + any fixed positive twisted level `eta>0`**: sufficient, by choosing ordinary `theta>1-eta`.
- **BV plus exactly twisted level `1/2`**: the stated theorem/corollary does not cross the strict complementary-level boundary; one must not claim the endpoint for free.

### Additional theorem nuance

Under the same EH + twisted-EH assumptions, Huang–Li show that the full Hardy–Littlewood asymptotic

`R_Lambda(N) ~ S(N)N`

is equivalent to the global Möbius correlation

`sum_{n<N} Lambda(n)mu(N-n)=o(N)`.

That additional global cancellation is **not needed merely for positivity**: their weaker lower bound already proves eventual Goldbach under the two distribution hypotheses.

## 7. Route E — Montgomery-type pair correlation

### Status: [literature][open]

Languasco–Perelli formulate a generalized Montgomery condition `GMC(theta)` for pair correlations of zeros of Dirichlet `L`-functions, assuming GRH, uniformly for

`q<=X^theta`, `X^(1-theta)/q <= T <= X`, `0<theta<=1/2`.

Their Theorems 2–3 and Corollary 1 yield

`E(X,X^(2theta)) <<_eps X^eps`,

and globally

`E(X) <<_eps X^(1-2theta+eps)`.

At the endpoint `theta=1/2`, this is

`E(X) <<_eps X^eps`.

### [proved_lemma] The epsilon trap

For every fixed `epsilon>0`, a function such as

`exp(sqrt(log X))`

is `O_epsilon(X^epsilon)` but tends to infinity. Therefore `E(X)<<_eps X^eps` for every fixed epsilon does not imply `E(X)=O(1)` or `0`. One may not set `epsilon=1/log X` because the theorem’s implied constant depends on the fixed epsilon.

Since `E(X)` is integer-valued, a sufficient output-level strengthening would be any bound `E(X)=o(1)` (or simply `<1`) on all sufficiently large scales. Standard `GMC(1/2)` is far from this despite its “arbitrarily small exponent”.

### Ordinary Montgomery pair correlation

Languasco’s 1998 theorem under RH plus a pair-correlation bound guarantees the existence of **a Goldbach number in a short interval** `[X,X+H]` with polylogarithmic `H`. This is a density/local-existence statement and does not represent every prescribed even target.

### Exact missing uniformity

The zero-correlation hypotheses feed second-moment/exceptional-set estimates. Binary Goldbach needs either:

- a pointwise bound for the minor-arc Fourier coefficient attached to each `N`; or
- a strengthened exceptional-set estimate that actually falls below `1`.

The Languasco–Perelli theorem explicitly restricts `theta<=1/2`; formally extrapolating the exponent `1-2theta` to `theta>1/2` is not licensed.

## 8. Route F — prime-pair, twin-prime, Dickson/Hardy–Littlewood formulations

### 8.1 Fixed-difference prime pairs / twin primes

Status: [open] as a route to Goldbach.

A fixed-shift prime-pair conjecture concerns

`sum_{n<=x} Lambda(n)Lambda(n+h)`

for a fixed even translation `h`. Goldbach concerns

`sum_{n<N} Lambda(n)Lambda(N-n)`.

Along the Goldbach line `n+(N-n)=N`, the difference is `h=N-2n`, which changes with `n`. A theorem giving many pairs at each fixed difference does not localize a pair at the particular point whose sum is the prescribed `N`. Twin primes are therefore not a substitute for a fixed-sum correlation.

Murty–Vatwani’s 2017 twin-prime parity theorem reinforces the distinction: their extra Möbius-equidistribution conjecture is formulated for a **fixed** even shift `h`; Huang–Li have to formulate a target-dependent reflected version for Goldbach.

### 8.2 Ordinary fixed-form Dickson/Schinzel hypotheses

Status: [open/not directly applicable].

With `N` frozen, the one-variable forms `t` and `N-t` do not both remain positive as `t->infinity`, so an ordinary fixed-form infinitude conjecture is not directly a Goldbach theorem. One needs a parameter-uniform finite-box statement as `N` itself grows.

### 8.3 Direct target-uniform Hardy–Littlewood Goldbach asymptotic

Status: [conditional][proved_lemma] — sufficient.

Assume uniformly over even `N->infinity`

`R_Lambda(N)=S(N)N+o(N)`.

Since `S(N)>=c0>0`, this gives `R_Lambda(N)>=c0 N/2` for large `N`. Proper-prime-power terms are `O(sqrt(N)log^2 N)=o(N)`, so at least one genuine prime-prime representation remains.

This is a valid conditional proof of eventual Goldbach, but it is essentially the Hardy–Littlewood binary Goldbach conjecture itself. Calling it merely “the prime-pair conjecture” can hide how much target-uniform information has been assumed.

## 9. Route G — generic pointwise minor-arc strengthening

### Status: [conditional][proved_lemma]

Let

`S_N(alpha)=sum_{n<N} Lambda(n)e(alpha n)`.

Then

`R_Lambda(N)=int_0^1 S_N(alpha)^2 e(-N alpha) d alpha`.

Any circle-method hypothesis that, uniformly for every large even `N`, gives

1. a major-arc formula `Major(N)=S(N)N+o(N)`, and
2. a **pointwise-in-target Fourier coefficient** estimate `Minor(N)=o(N)`,

implies eventual Goldbach by the positivity/prime-power lemma above.

This formulation is useful only as a target specification. GRH, ordinary EH, and standard pair-correlation estimates do not currently supply item 2 for every fixed `N`.

## 10. Stress-test matrix

| Potential hidden issue | Result of audit |
|---|---|
| Hidden average over Goldbach targets | Huang–Li: **no**; `N` is fixed and only moduli are averaged. Pair-correlation/exceptional-set routes: **yes**, this is precisely why they stop short. |
| Parity | Ordinary EH/GEH do not directly encode the sign/parity of `N-p`; Huang–Li’s `mu(N-n)` twist is the explicit parity-breaking input. |
| Uniformity in a growing target | Fixed-shift twin/prime-pair conjectures do not provide it. Huang–Li formulate the shift with the actual `N`; direct HL Goldbach asymptotic assumes it. |
| Sign of main term | For even `N`, `S(N)>c0>0`. Huang–Li additionally prove `1-A(N)>>log^-2 N`, so their lower main term beats the error. |
| Euler-product convergence | `S(N)` and `A(N)` products converge absolutely in the required correction factors; no hidden divergence found. |
| Prime-power contamination in `Lambda` weights | `O(sqrt(N)log^2 N)`, negligible versus all positive main terms used here. |
| Endpoint epsilon trick | Invalid for `E(X)<<_eps X^eps`; constants depend on fixed epsilon. |
| Finite exceptions | Every asymptotic “sufficiently large” route needs independent finite closure; current verification to `4*10^18` cannot be spliced without controlling the conditional threshold. |

## 11. Route classification

| Hypothesis / route | Claim status | Verified consequence audited | Binary Goldbach consequence |
|---|---|---|---|
| GRH for Dirichlet L-functions | `literature`, sufficiency `open` | `E(X)<<X^(1/2+eps)` | **Not known sufficient** |
| Ordinary EH (all `theta<1`) | sufficiency `open`; naive sieve `refuted` | near-level-one prime AP distribution; bounded-gap consequences | **Not known sufficient** |
| Polymath GEH (all `theta<1`) | `literature`, sufficiency `open` | `H_1<=6`; Theorem 1.5 disjunction/near-miss | **Not known sufficient** |
| GRH + Languasco–Perelli `GMC(1/2)` | `literature`, sufficiency `open` | `E(X)<<_eps X^eps` | **Not known sufficient** |
| RH + ordinary Montgomery pair correlation | `literature`, sufficiency `open` | Goldbach numbers in polylog short intervals | **Not known sufficient for each N** |
| Fixed-difference/twin-prime Hardy–Littlewood conjecture | route `open` | many translated prime pairs | **No verified implication to each fixed sum** |
| Ordinary fixed-form Dickson/Schinzel | route `open` | fixed-form prime patterns | **Not directly applicable to `t,N-t` with moving N** |
| EH + Huang–Li `EH_mu`, levels sum `>1` | `literature`, `conditional` | Corollary 1 | **YES for all sufficiently large even N** |
| Bombieri–Vinogradov + `EH_mu(theta')`, `theta'>1/2` | `literature`, `conditional` | explicit special case of Corollary 1 | **YES for all sufficiently large even N** |
| Full ordinary EH + any fixed positive `EH_mu` level | `conditional`, derived from Huang–Li | choose complementary lower levels | **YES for all sufficiently large even N** |
| Direct uniform HL Goldbach asymptotic | `conditional`, implication `proved_lemma` | positive main term for every N | **YES for all sufficiently large even N** |
| Pointwise uniform major/minor-arc asymptotic | `conditional`, implication `proved_lemma` | `R_Lambda(N)=S(N)N+o(N)` | **YES for all sufficiently large even N** |

## 12. Unresolved blockers

1. **[open] Prove any positive level of the Huang–Li target-dependent twisted hypothesis `EH_mu` under full ordinary EH/GEH, or prove twisted level `>1/2` unconditionally.** Standard GEH does not contain it by definition.
2. **[open] Replace exceptional-set averaging by pointwise fixed-`N` minor-arc control.** This is the common obstruction seen in GRH and pair-correlation routes.
3. **[open] Find a parity-sensitive bilinear/reflected distribution theorem strong enough for the Type-II object identified by G10/G11, uniformly in the moving target `N`.**
4. **[open] If an asymptotic conditional theorem is to imply the literal all-`N` Goldbach conjecture, obtain an effective threshold and certify the remaining finite range.**

No `candidate_breakthrough` is reported by G13. The main positive result is a literature-backed conditional route (Huang–Li), and the main negative contribution is a careful separation of it from standard GRH/EH/GEH/pair-correlation/fixed-shift conjectures.

## 13. Primary/current literature audited

1. **Jing-Jing Huang; Huixi Li.** “On the connection between the Goldbach conjecture and the Elliott-Halberstam conjecture.” arXiv:2005.03811v2, v1 submitted 8 May 2020; v2 28 Aug 2022. Published in *Combinatorial and Additive Number Theory IV* (2021), pp. 323–346. DOI: `10.1007/978-3-030-67996-5_17`. arXiv DOI: `10.48550/arXiv.2005.03811`. URL: https://arxiv.org/abs/2005.03811 . Relevant: Theorem 1.1, Corollary 1, definitions of `EH` and `EH_mu`, fixed-residue remark after Corollary 1.
2. **D. H. J. Polymath.** “Variants of the Selberg sieve, and bounded intervals containing many primes.” *Research in the Mathematical Sciences* 1, article 12 (2014), published 17 Oct 2014. arXiv:1407.4897v4 (22 Dec 2014). DOI: `10.1186/s40687-014-0012-7`. URL: https://arxiv.org/abs/1407.4897 . Relevant: Claim 2.6 (GEH), Proposition 2.7, Theorem 1.4(xii), Theorem 1.5, Proposition 9.1, parity discussion §8.
3. **Gautami Bhowmik; Lasse Grimmelt.** “The exceptional set of the Goldbach problem.” arXiv:2607.27282v2, v1 29 Jul 2026; v2 13 Aug 2026; to appear in *Analysis Mathematica*. arXiv DOI: `10.48550/arXiv.2607.27282`. URL: https://arxiv.org/abs/2607.27282 . Relevant: current unresolved status; introduction’s GRH exceptional-set bound and computational boundary.
4. **A. Languasco; A. Perelli.** “A pair correlation hypothesis and the exceptional set in Goldbach’s problem.” *Mathematika* 43 (1996), 349–361. DOI: `10.1112/S0025579300011827`. Repository URL: https://hdl.handle.net/11577/122141 . Relevant: `GMC(theta)`, Theorems 2–3, Corollary 1.
5. **A. Languasco.** “A conditional result on Goldbach numbers in short intervals.” *Acta Arithmetica* 83(2) (1998), 93–103. DOI: `10.4064/aa-83-2-93-103`. Repository URL: https://hdl.handle.net/11577/122138 . Relevant: RH + Montgomery-type pair correlation gives a Goldbach number in sufficiently short intervals, not every target.
6. **R. Balasubramanian; C. J. Mozzochi.** “Siegel zeros and the Goldbach problem.” *Journal of Number Theory* 16(3) (June 1983), 311–332. DOI: `10.1016/0022-314X(83)90060-4`. Relevant: GRH/no-Siegel-zero role separated from an additional minor-arc integral estimate.
7. **Jiamin Li; Jianya Liu.** “Theorem `(1+1.9)` on the Goldbach Conjecture.” arXiv:2606.05224, current manuscript dated 12 Aug 2026. URL: https://arxiv.org/abs/2606.05224 . Relevant: Theorem 1.1 `(1+1.9)` unconditionally; Theorem 1.3 `WEH(0.999) => (1+1.4)`.
8. **M. Ram Murty; Akshaa Vatwani.** “Twin primes and the parity problem.” *Journal of Number Theory* 180 (2017), 643–659. DOI: `10.1016/j.jnt.2017.05.011`. Relevant: EH plus Möbius equidistribution over shifted primes for fixed even `h` crosses the twin-prime parity barrier.
9. **G. H. Hardy; J. E. Littlewood.** “Some problems of ‘Partitio numerorum’; III: On the expression of a number as a sum of primes.” *Acta Mathematica* 44(1) (1923), 1–70. DOI: `10.1007/BF02403921`. Relevant: the binary Hardy–Littlewood asymptotic/singular series.
10. **Tomás Oliveira e Silva; Siegfried Herzog; Silvio Pardi.** “Empirical verification of the even Goldbach conjecture and computation of prime gaps up to `4·10^18`.” *Mathematics of Computation* 83(288) (2014), 2033–2060; electronically published 18 Nov 2013. DOI: `10.1090/S0025-5718-2013-02787-1`. Relevant: rigorous finite verification through `4·10^18`.

## 14. Bottom line for parent synthesis

The safest concise statement is:

> **Standard GRH, ordinary EH, Polymath GEH, and currently standard Montgomery-type pair-correlation hypotheses should not be cited as proofs of binary Goldbach.** Their known consequences leave exceptional targets or the sieve parity barrier. A precise published sufficient strengthening is Huang–Li’s target-dependent Möbius-twisted EH: ordinary and twisted distribution levels whose sum exceeds `1` imply Goldbach for all sufficiently large even integers. The exact extra information is arithmetic-progression equidistribution of `Lambda(n)mu(N-n)` for a fixed moving target `N`, not merely more distribution of `Lambda` itself.

Full strong Goldbach remains open because none of these parity-sensitive hypotheses is proved, and the asymptotic conditional results still require a finite-range closure to become an all-integer theorem.

