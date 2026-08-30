# G04 RESULT — quantitative linear/beta-sieve analysis of `A_N={N-p}`

## Executive conclusion

**[open] Goldbach is not proved by this route.** The calculation identifies a sharp classical obstruction rather than a breakthrough.

**[proved_lemma] Exact plain-sieve feasibility rule.** Suppose the shifted-prime sequence has a usable dimension-one distribution level
`D=N^(theta-o(1))` and is sifted to `z=N^alpha`. The linear/beta lower sieve has a positive limiting main term only for

` s = log D/log z > 2`, equivalently `alpha < theta/2`.

Roughness alone guarantees that a survivor `<N` is `P_r` once `alpha>=1/(r+1)`. Hence the *plain lower-sieve + roughness* route can force `P_r` iff there is an alpha satisfying

`1/(r+1) <= alpha < theta/2`, equivalently `r+1 > 2/theta`.

With Bombieri–Vinogradov `theta=1/2`, the first possible `r` is **4**. Thus the ordinary one-dimensional lower sieve reaches `prime + P_4`, not `prime + P_2`.

**[refuted] Correction to `session001`.** Its `s` arithmetic is correct, but the inference
`z=N^(1/4-epsilon) -> N-p=P_2`
is false. Such roughness can still allow four prime factors. An explicit finite witness is recorded below.

**[literature] Standard Richert weighting improves P4 to P3.** For the exact Goldbach sequence, Heath-Brown's Theorem 6.2 gives the threshold `gamma>1/Lambda_r`, with

`Lambda_r=r+1-log(4/(1+3^(-r)))/log 3`.

Numerically,
- `1/Lambda_3 = 0.360848806715 < 1/2`, so Bombieri–Vinogradov suffices for `P_3`;
- `1/Lambda_2 = 0.545243258592 > 1/2`, so this Richert variant does not reach `P_2` from Bombieri–Vinogradov alone.

**[literature] Chen's `P_2` result is not merely a better choice of the same local weights.** Chen uses weighted sieve terms plus reversal of roles/switching to a new structured sequence and an additional distribution theorem. Modern literature also records non-switching `P_2` approaches that use deeper Kloosterman-sum distribution. These import arithmetic information beyond the local divisor-count data of the original sequence.

**[proved_lemma] The prime (`P_1`) obstruction survives even an ideal full level.** Prime detection requires `z>=N^(1/2)`. Even a hypothetical natural full level `D=N^(1-o(1))` gives `s=2-o(1)`, and exact exponent 1 gives `s=2`, where the optimized dimension-one lower function is zero. Selberg's Liouville parity examples show why local sieve data cannot distinguish the needed parity of `Omega(n)`. Merely changing ordinary linear/Selberg/beta sieve coefficients cannot repair this.

---

## 1. Clean sieve model

For an even `N`, use the standard sequence

`A={N-p : p prime, 3<=p<=N-3}`

and sifting primes

`P={q prime : q does not divide N}`.

This removes the otherwise exceptional case `q|N` and `q|N-p`, which forces `p=q`. Removing those finitely many `p|N` terms is harmless and makes the local model exact.

For squarefree `d` with `(d,N)=1`,

`#A_d = pi(N-3; d,N) = Li(N)/phi(d) + R_d + O(1)`.

In standard notation `#A_d = X omega(d)/d + R_d`, take `X=Li(N)` and

`omega(q)=q/(q-1)` for `q∤N`, `omega(q)=0` for `q|N`.

Thus a prime `q∤N` deletes density

`omega(q)/q = 1/(q-1)`.

**[proved_lemma]** This is a dimension-one sieve. Its sifting product is

`V_N(z)=prod_{q<z,q∤N}(1-1/(q-1))`.

Writing

`C2* = prod_{q>2}(1-1/(q-1)^2) > 0`, 

one has, with the usual local-factor convention,

`V_N(z) ~ (2 e^(-EulerGamma) C2*/log z) prod_{q|N,q>2}(q-1)/(q-2)`

(the omitted factors with `q|N` but `q>z` differ from 1 by `o(1)` in the present power-scale regime). The correction product converges absolutely; there is no local sign obstruction.

---

## 2. Exact lower-bound threshold

**[literature]** The one-dimensional Rosser–Iwaniec/linear sieve functions satisfy

`f(s)=0` for `0<s<=2`,

and for `2<=s<=4`,

`f(s)=2 e^EulerGamma log(s-1)/s`.

Heath-Brown, Corollary 5.1, gives the lower estimate in the form

`S(A,P;z) >= X V_N(z) {f(s)+error} - remainder`,

with `s=log D/log z`. Matomäki–Zuniga-Alterman, Lemma 2.5, gives a modern formulation with lower factor `f(s)+O((log x)^(-1/6))`.

Therefore:

**[proved_lemma]** the limiting lower main term is strictly positive exactly for `s>2`, i.e. `D>z^2`. At `s=2` it is zero.

If `D=N^(theta-o(1))`, `z=N^alpha`, then `s=theta/alpha+o(1)`; for a fixed positive margin the condition is

`alpha<theta/2`.

Bombieri–Vinogradov supplies `D=N^(1/2)/(log N)^B`, so every fixed `theta<1/2` is admissible. Consequently the unweighted lower sieve works at every fixed `alpha<1/4`, but not at `alpha=1/4` after the logarithmic loss.

For `2<theta/alpha<4`, multiplying the explicit `f` and `V_N` factors gives the quantitative main term

`S(A,N^alpha) >= { (4 C2*/theta) L(N) log(theta/alpha-1) + o(1) } N/(log N)^2`,

where `L(N)=prod_{q|N,q>2}(q-1)/(q-2)`, subject to the stated remainder hypothesis and fixed-margin choice of parameters. At the formal BV exponent `theta=1/2`, the coefficient is

`8 C2* L(N) log(1/(2alpha)-1)`,

which tends to zero as `alpha -> 1/4-`. A rigorous BV application takes `theta<1/2` fixed (or tracks the logarithmic loss) rather than pretending the endpoint is attained.

**[proved_lemma] Near-threshold caveat.** If `s=2+eta(N)` approaches 2, `f(s)~e^EulerGamma eta`; one must also dominate the finite-`N` sieve error. Thus “`s>2`” is the limiting threshold, not an automatic uniform statement for arbitrarily tiny positive `eta(N)`.

---

## 3. What plain roughness actually proves

If `a<N` has no prime factor below `N^alpha`, then `Omega(a)>=r+1` would imply

`a >= N^(alpha(r+1))`.

Hence `alpha>=1/(r+1)` guarantees `a=P_r` (prime factors counted with multiplicity).

Combining with `alpha<theta/2` gives the exact feasibility interval

`1/(r+1) <= alpha < theta/2`.

At the Bombieri–Vinogradov exponent `theta=1/2`:

- `P_4`: choose `1/5 <= alpha < 1/4` — feasible;
- `P_3`: requires `alpha>=1/4`, exactly where the lower sieve reaches `s<=2` — infeasible by the plain lower sieve;
- `P_2`: requires `alpha>=1/3` — farther out;
- prime/P1: requires `alpha>=1/2` — the Goldbach detection cutoff.

**[literature]** Heath-Brown's §5 Example 3 gives the same conclusion for the shifted-prime/twin-prime model: Bombieri–Vinogradov plus Rosser–Iwaniec permits every fixed `alpha<1/4` and yields growing numbers of `P_4` values. This directly validates the threshold calculation.

### Explicit refutation of the session001 `P_2` jump

**[refuted]** Take `N=10^12`, `epsilon=0.01`, `z=N^0.24=758.5775750291835`. The four primes

`761, 769, 773, 787`

are all greater than `z`, while

`761*769*773*787 = 356012480359 < 10^12`.

Thus an `N^(1/4-epsilon)`-rough integer below `N` can have `Omega=4`. The reproducer is `outputs/G04/check_thresholds.py`; output and Python version (`3.11.15`) are saved in `outputs/G04/thresholds.txt`.

Therefore the session001 statements have the following statuses:

- **[proved_lemma]** `z=N^(1/2)`, `D=N^(1/2-o(1))` gives `s≈1` — correct.
- **[literature]** linear lower function vanishes for `s<=2` — correct.
- **[proved_lemma]** fixed `epsilon>0`, `z=N^(1/4-epsilon)` gives `s>2` asymptotically — correct.
- **[refuted]** this roughness therefore gives `P_2` — false; plain sieve gives at best `P_4` at BV level.

---

## 4. Do standard weighted sieve variants change the obstruction?

### 4.1 Richert logarithmic weights

**[literature]** Heath-Brown §6, Theorem 6.2, gives

`Lambda_r = r+1 - log(4/(1+3^(-r)))/log 3`

and obtains `P_r` when the level `gamma` satisfies `gamma>1/Lambda_r` under the theorem's dimension-one, square-factor, and remainder assumptions. Its Example 2 is exactly the Goldbach sequence `A={N-p}` and states that Bombieri–Vinogradov gives every `gamma<1/2`.

The numerical thresholds are:

| target | `Lambda_r` | required `gamma>1/Lambda_r` | BV (`gamma<1/2`) |
|---|---:|---:|---|
| `P_2` | 1.834043767146 | 0.545243258592 | fails |
| `P_3` | 2.771243749161 | 0.360848806715 | succeeds |
| `P_4` | 3.749309212448 | 0.266715798388 | succeeds |

**[proved_lemma]** This standard weighting changes the unweighted `P_4` output to `P_3`, so weights materially improve the almost-prime result. It still does not reach `P_2` at the BV level, and it does not identify primality.

### 4.2 Stronger weights: scope of the conclusion

**[open]** One must not turn the Richert threshold into a universal theorem that every conceivable weighted almost-prime sieve using BV fails at `P_2`. Heath-Brown explicitly notes that the optimal choice of such weights is not known. Greaves developed stronger weighted linear sieves, and later variants can gain especially when bilinear remainder information is available.

What *is* justified is narrower:

- **[literature]** Richert's standard theorem: BV gives `P_3`, not `P_2`.
- **[literature]** Chen's `P_2` theorem uses extra structure beyond the original local divisor counts.
- **[open]** no universal no-go for every possible `P_2`-oriented weight was established here.
- **[literature]** the `P_1` parity obstruction is a genuine no-go for methods restricted to the ordinary local sieve data.

### 4.3 Chen switching / reversal of roles

**[literature]** In Heath-Brown's sketch of Chen's theorem, the first terms are weighted lower/upper sieve terms. The dangerous three-prime contribution is then rewritten using the precise structure of `A` as a new sequence roughly

`B={N-p1 p2 p3}`,

and a Bombieri–Vinogradov-type distribution estimate is established for `B`; an upper-bound sieve on `B` controls that contribution. Heath-Brown explicitly contrasts this with the prior use only of

`#A_d = X omega(d)/d + R_d`

and describes the extra step as reversal of roles / Chen's twist.

Matomäki–Zuniga-Alterman (2025) independently summarize the same mechanism: Chen first creates a `P_3` lower bound and removes the three-prime contribution via switching. They also note that Fouvry–Grupp obtained `P_2` without switching only by using a better level of distribution from deep Kloosterman-sum estimates.

**[proved_lemma] Interpretation:** `P_2` can be reached by weighted-sieve frameworks when *additional structured distribution information* is supplied. This does not contradict the parity barrier, because `P_2` allows both `Omega=1` and `Omega=2`; it does not force the parity class needed for primality.

---

## 5. Why better distribution alone still does not prove Goldbach

Prime detection for an integer `<N` requires sifting at least to `z≈sqrt(N)`, so `alpha=1/2`.

- Under BV `theta=1/2`, `s≈1`.
- Under hypothetical Elliott–Halberstam/full exponent `theta=1`, `s≈2`.
- The optimized dimension-one lower function satisfies `f(2)=0`.

**[proved_lemma]** Therefore even a full natural level of distribution does not make the ordinary lower linear/beta sieve positive at the Goldbach prime cutoff. It would require formally `theta>1`, i.e. `D>N` on this scale.

**[literature]** Heath-Brown §4 explains the structural reason using Selberg's Liouville-parity extremal sequences. Two sequences have the same sieve inputs (`X`, local density, remainder size) but opposite parity support; the lower-bound sequence has essentially no sifted primes beyond the square-root cutoff. The Rosser–Iwaniec functions reproduce this extremality, including `f(s)=0` for `s<=2`. D. H. J. Polymath's 2014 paper gives a modern parity-barrier discussion in a different prime-pattern context and likewise emphasizes limits of purely sieve-theoretic data even under strong distribution assumptions.

This is the exact obstruction relevant to G04: **ordinary local divisor-count data do not contain enough information to distinguish `Omega(N-p)` odd from even, hence cannot force `Omega(N-p)=1`.**

---

## 6. Adversarial stress tests

- **Averaging — passed.** Bombieri–Vinogradov is used through a summed/maximal remainder estimate over moduli, matching the sieve remainder requirement; no pointwise-in-modulus conclusion is inferred from an average theorem.
- **Parity — blocker confirmed.** No `P_2` or `P_3` conclusion is promoted to primality. Full level 1 still reaches the zero endpoint `s=2` for prime detection.
- **Uniformity in N — handled at the stated level.** The residue class `N mod d` is reduced when `(d,N)=1`, and the max-over-residue formulation controls it; primes dividing `N` are explicitly omitted/treated as exceptional.
- **Sign — passed.** Positive lower conclusions are made only with fixed `s>2` and error smaller than the positive `f(s)` main term.
- **Convergence — passed.** The singular correction product differs from 1 by `O(1/q^2)` and converges absolutely; all admissible local factors are positive.
- **Finite exceptions — explicit.** All imported sieve/Chen statements are “sufficiently large N.” No finite verification was used to close an infinite gap.
- **Boundary conventions — handled.** `<z` versus `<=sqrt(N)` and the exceptional `p|N` cases can be removed/checkpointed separately and do not change the exponent threshold.

---

## 7. Literature ledger

1. **D. R. Heath-Brown**, “Lectures on sieves.” arXiv:math/0209360v1, submitted 25 September 2002. DOI: `10.48550/arXiv.math/0209360`. URL: `https://arxiv.org/abs/math/0209360` / `https://arxiv.org/html/math/0209360v1`.
   - §4, Theorem 4.1: Selberg parity extremal sequences and `F,f`.
   - §5, Theorem 5.1 (Iwaniec), Corollary 5.1: Rosser–Iwaniec linear sieve.
   - §5 Example 3: shifted primes + BV -> `alpha<1/4` -> `P_4`.
   - §6, Theorems 6.1–6.2 and Example 2: Richert weighted sieve applied to Goldbach, giving `P_3` at BV level and missing `P_2` by the stated threshold.
   - §6 Chen theorem/sketch: switching/reversal of roles and extra sequence information.

2. **Henryk Iwaniec**, “Rosser's sieve.” *Acta Arithmetica* 36 (1980), 171–202. DOI: `10.4064/aa-36-2-171-202`. URL: `https://www.impan.pl/en/publishing-house/journals-and-series/acta-arithmetica/all/en/publishing-house/journals-and-series/acta-arithmetica/all/36/2/102606/rosser-s-sieve`.

3. **Jing-Run Chen**, “On the representation of a larger even integer as the sum of a prime and the product of at most two primes.” *Scientia Sinica* 16 (1973), 157–176, issue 2; bibliographic metadata gives 20 February 1973. DOI metadata: `10.1360/YA1973-16-2-157`. Chen's theorem is imported as literature, not reproved here.

4. **Kaisa Matomäki and Sebastian Zuniga-Alterman**, “Weighted sieves with switching.” arXiv:2405.19063, submitted 29 May 2024; *Mathematical Proceedings of the Cambridge Philosophical Society* 179 (2025), 351–372; first published online 28 May 2025. DOI: `10.1017/S0305004125000258`. URL: `https://arxiv.org/abs/2405.19063`.
   - Lemma 2.5: modern linear sieve formulation and exact `f(s)` threshold.
   - Introduction/§3: switching mechanism and weighted variants.

5. **G. Greaves**, “The weighted linear sieve and Selberg's lambda^2-method.” *Acta Arithmetica* 47 (1986), 71–96. DOI: `10.4064/aa-47-1-71-96`. Used only to delimit the claim about stronger weighted variants; no theorem from it was needed for the main numerical conclusion.

6. **D. H. J. Polymath**, “Variants of the Selberg sieve, and bounded intervals containing many primes.” arXiv:1407.4897, submitted 18 July 2014. URL: `https://arxiv.org/abs/1407.4897`. Used only as modern conceptual corroboration of the parity limitation, not as a Goldbach theorem.

---

## 8. Unresolved blockers

**[open] Primary blocker:** obtain information about `N-p` that is genuinely sensitive to parity/primality and uniform for each even `N`, beyond Type-I/local divisor counts and ordinary sieve weights. Neither stronger constants nor a full level-of-distribution exponent 1 for the same linear data suffices.

**[open] Weighted-optimization subquestion:** the optimal general almost-prime weights are not known. This study establishes the Richert thresholds and identifies stronger Greaves/switching directions, but does not prove a universal `P_2` impossibility theorem for every imaginable weighting scheme under BV-type inputs.

**[open] Chen-to-Goldbach gap:** Chen-style switching reaches `P_2` because the target tolerates either one or two prime factors. A further step to `P_1` would need parity-sensitive cancellation/structure of a qualitatively stronger kind; no such step was found.

No `candidate_breakthrough` is claimed.

---

## 9. Reproducibility / task artifacts

- Chronological trace: `outputs/G04/TRACE.md`
- Threshold/counterexample script: `outputs/G04/check_thresholds.py`
- Script output: `outputs/G04/thresholds.txt`
- This result: `outputs/G04/RESULT.md`
- Local Lean compilation: **not run**.
- Shared files: **not modified**.
- Git push: **not performed**.

Durable LSM session: `s_1b0c799e79f1ccff2ddab8f8`; Goal plan: `0e0af8798faa41c083c88133dd773ff1`.

