# G20 TRACE — partition-count-experiments

Chronological research trace. All computations are finite experiments only; none can prove the infinite Goldbach conjecture.

## 2026-08-28 19:31 +08:00 — durable session and scope

- Started new Local Shell MCP durable logical session `s_8fcb69e22a2d65cd2d7c407c`, active run `r_434a06ed6ba66aea5109f1ff`, label `goldbach-g20-260828`.
- Started Goal mode with six steps: bind, read, experiment, literature, synthesize, verify.
- Bound the session to LWS child `goldbach-g20-260828` from the LWS repository using the required `python -m lws child-bind-session ...` command.
- Read `00_RESEARCH_PROTOCOL.md` and `tasks/G20.md`. Resolved an apparent protocol tension in favor of the child-specific hard rule: this child will NOT edit shared `audit/ACTIVITY.jsonl`; all substantive trace is confined to `outputs/G20/TRACE.md`.
- Write scope is strictly `outputs/G20/`. Local Lean compilation is forbidden and will not be invoked.

## 2026-08-28 19:33 +08:00 — counting conventions to be tested

Define for even `N >= 4`:

- `R(N) = #{p prime : N-p is prime}`, an ordered-by-first-coordinate count. Except for the diagonal representation `N=2p`, each unordered pair contributes two to `R(N)`.
- `G(N) = #{p <= N-p : p and N-p prime}`, the usual unordered Goldbach partition count.
- For the Hardy–Littlewood singular-series factor, provisionally use
  `F(N) = product_{q|N, q>2} (q-1)/(q-2)`.
- Let `C2 = product_{q>2 prime} q(q-2)/(q-1)^2` (the twin-prime constant, approximately 0.6601618...). The standard heuristic normalization expected for the ordered count is provisionally
  `H_R(N) = 2*C2*N/log(N)^2 * F(N)`,
  and for unordered count `H_G(N)=H_R(N)/2` up to the negligible diagonal convention.

Decision: before treating this normalization as literature-backed, verify it against a primary or authoritative paper/source and record exact bibliographic metadata. Experiments will report both conventions so a factor-of-two normalization mistake is easy to detect.

## 2026-08-28 19:35 +08:00 — exact full scan through 200,000

Method decision: avoid floating-point FFT entirely. `experiment_goldbach.py` uses an exact Eratosthenes sieve and a Python-big-integer bitset correlation identity. For fixed `X=200000`, let `B` have bit `p` iff `p` is prime and let `Brev` have bit `X-q` iff `q` is prime. Then for each `N<=X`,
`R(N) = bit_count(B & (Brev >> (X-N)))`.
This is an exact integer identity, not a numerical approximation. Exact direct enumeration was used to cross-check every even `N<=5000` and selected larger values through 200000; all checks agreed. The scan covered all 99,999 even integers from 4 through 200,000 in about 3.2 seconds; the sieve contained 17,984 primes.

Finite minima of the provisional simple Hardy–Littlewood ratio `rho(N)=R(N)/H_R(N)`:
- all `N>=4`: minimum at `N=6`, rho ≈ 0.202627 (small-number regime, not analytically meaningful);
- `N>=100`: `N=128`, `R=6`, rho ≈ 0.835811;
- `N>=1000`: `N=2672`, `R=56`, rho ≈ 0.982348;
- `N>=5000`: `N=9602`, `R=153`, rho ≈ 1.014546;
- `N>=10000`: `N=13892=4*23*151`, `R=230`, `G=115`, `F≈1.054650`, rho ≈ 1.081898;
- `N>=50000`: `N=58354=2*163*179`, `R=716`, rho ≈ 1.106059;
- `N>=100000`: `N=144128=2^?*563` (distinct odd factor 563), `R=1502`, rho ≈ 1.111700.

Residue/factorization observation: before dividing by `F(N)`, divisibility by small odd primes causes large mean shifts. For `N>=10000`, modulo 3 the mean raw scaled value `R log^2(N)/(2 C2 N)` is ≈2.7567 for `N≡0 mod 3` versus ≈1.3896 and ≈1.3687 for residues 1 and 2. After division by `F(N)`, mean ratios are much closer: ≈1.2133, 1.2232, 1.2048. Similar flattening occurs mod 5,7,11,13. This strongly confirms that the local factor `F(N)` captures the dominant residue/factorization effect in this finite range.

Grouping by number `omega_odd(N)` of distinct odd prime factors gives the same story: for `N>=10000`, mean raw scaled values rise from ≈1.2199 (`omega=1`) to ≈1.6697 (`omega=2`), ≈2.3158 (`omega=3`), ≈3.1829 (`omega=4`), ≈4.2231 (`omega=5`); normalized means remain tightly clustered and slowly decreasing from ≈1.2158 to ≈1.2040. The `omega=0` class has only four powers of two in this range and is too sparse for inference.

Candidate-inequality test: the data support only a FINITE statement, not a theorem: `rho(N)>1` for every even `5000<=N<=200000`, with finite minimum ≈1.014546 at N=9602. A stronger-looking empirical bound such as `rho(N)>=1.08` for `N>=10000` survives this range, minimum ≈1.081898 at 13892. These are deliberately recorded as finite observations only; extrapolating either to all large N would be an unjustified hidden uniformity assumption.

Failed monotonicity idea: the lower envelope by 10,000-wide bins is not monotone. E.g. the bin minimum rises from ≈1.10448 on [30000,39999] to ≈1.10791 on [40000,49999], drops to ≈1.10606 on [50000,59999], later rises and drops repeatedly (e.g. ≈1.13626 on [100000,109999] then ≈1.12068 on [110000,119999], ≈1.13333 on [130000,139999] then ≈1.11170 on [140000,149999]). Thus any lemma based on a monotone empirical lower envelope is refuted by the finite data.

Artifacts written inside the allowed directory: `experiment_goldbach.py`, `summary.json`, `lowest30.csv`, `bin_envelopes.csv`.

## 2026-08-28 19:39 +08:00 — literature normalization check

Current primary/source-backed normalization was checked against:

1. Gautami Bhowmik and Lasse Grimmelt, **“The exceptional set of the Goldbach problem”**, arXiv:2607.27282v2 [math.NT], submitted 29 Jul 2026, v2 dated 13 Aug 2026, to appear in *Analysis Mathematica*. ArXiv URL: https://arxiv.org/abs/2607.27282 ; arXiv DataCite DOI: https://doi.org/10.48550/arXiv.2607.27282 . In §2.1, equation (2.10) defines the singular series
   `S(N)=prod_p(1+c_p(N)/(p-1)^2)` and for even N rewrites it as a factor 2 times the local Euler factors. **Conjecture 2.1 (Hardy–Littlewood)** states `r_2'(N) ~ S(N) N/(log N)^2`, where `r_2'(N)=sum_{p1+p2=N}1` is the ordered representation count. Algebraically this equals our provisional `2*C2*F(N)*N/log^2 N`. Thus the factor-of-two and local-factor conventions used in the experiment are confirmed. The same paper explicitly states in its introduction that binary Goldbach remains unanswered and notes empirical verification through `4*10^18`.

2. G. H. Hardy and J. E. Littlewood, **“Some problems of ‘Partitio numerorum’; III: On the expression of a number as a sum of primes”**, *Acta Mathematica* 44, 1–70 (bibliographically 1923; original issue imprint 1922), DOI: https://doi.org/10.1007/BF02403921 . Section 4, p.32 contains **Conjecture A** for the number of representations of a large even number as two odd primes. The source itself explicitly says their method fails to prove the `r=2` case. This is the historical origin of the asymptotic being tested, not a theorem.

3. Tomás Oliveira e Silva, Siegfried Herzog, Silvio Pardi, **“Empirical verification of the even Goldbach conjecture and computation of prime gaps up to 4·10^18”**, *Mathematics of Computation* 83(288), 2033–2060 (2014), electronically published 18 Nov 2013, DOI: https://doi.org/10.1090/S0025-5718-2013-02787-1 . The paper reports verification through `4*10^18`, describes segmented Eratosthenes methods, and stresses independent/double checking. This is a finite computation, not an infinite proof.

A modern 2026 source therefore supports exactly the singular-series normalization used here. No theorem in these sources supplies a pointwise positive lower bound for every even N; the tested asymptotic remains conjectural in the binary case.

## 2026-08-28 19:43 +08:00 — finite-size integral correction test

Motivation: the simple asymptotic denominator `N/log^2 N` is known to have substantial finite-scale bias. I tested a classical finite-size variant replacing it by `I2(N)=integral_2^N dx/log^2 x`, computed by composite Simpson quadrature with unit mesh in `finite_correction.py`. This correction is only a diagnostic approximation; it is NOT promoted to a proved Goldbach formula.

Result: it explains most of the ≈20% mean upward bias of the simple ratio. For 10,000-wide bins from 10,000 to 199,999, the mean simple ratio decreases from ≈1.2521 to ≈1.1982, whereas the mean integral-corrected ratio moves from ≈0.9281 to ≈0.9727, much closer to 1. At N=200000, `I2/(N/log^2 N)≈1.23113`, simple rho≈1.19923, and integral-corrected rho≈0.97409.

Important failure/caution: the integral-corrected ratio is NOT a pointwise lower-bound surrogate. Its minimum for N>=10000 in the scan is ≈0.79985 at N=13892, and for N>=100000 is ≈0.89565 at N=144128. Thus replacing the asymptotic by a more accurate average finite-size density does not remove pointwise fluctuations and does not by itself approach a proof of positivity.

## 2026-08-28 19:46 +08:00 — exact stress test extended through 500,000

`scan_500k.py` repeated the exact bitset method for every even `4<=N<=500000` (41,538 primes in the sieve), with selected large-N direct-enumeration cross-checks at 200000, 250000, 333332, 400000, 499998, 500000; all agreed exactly. Runtime was about 15.0 seconds, within the resource budget.

The finite candidate `rho_simple(N) >= 1.08 for even N>=10000` was NOT falsified through 500,000. The global minimum over `10000<=N<=500000` remains at `N=13892`, rho≈1.081897744. However, the slightly stronger candidate `rho>=1.082` is explicitly refuted by the same N=13892. Likewise `rho>=1.10` is refuted already at N=13562 where rho≈1.09701254.

For higher cutoffs, exact finite minima are:
- N>=200000: minimum at N=285368, R=2692, F≈1.00002804, rho≈1.12736002 (odd factor 35671);
- N>=300000: minimum at N=479132, R=4172, F≈1.00000835, rho≈1.12824327 (odd factor 119783);
- N>=400000: the same N=479132 remains minimum through 500000.

Factorization pattern at several low-ratio points: many minima have `F(N)` extremely close to 1, i.e. their odd prime factors are large (examples 285368=8*35671 and 479132=4*119783). This is unsurprising after singular-series normalization: numbers lacking small odd prime divisors receive little local-factor boost and are natural candidates for lower raw representation counts. But the lowest normalized point in the whole N>=10000 scan, N=13892, has two moderate odd factors 23 and 151, showing that `F≈1` alone does not determine the normalized minima.

Decision: retain `rho>=1.08 for N>=10000` only as a finite_verified observation through 500000, not as an analytic conjecture of high confidence. The data provide no mechanism controlling pointwise fluctuations uniformly in N, so extrapolation would hide exactly the uniformity issue that makes binary Goldbach difficult.

Additional artifacts: `finite_correction.py`, `finite_correction.json`, `scan_500k.py`, `scan_500k.json`.

## 2026-08-28 19:49 +08:00 — quantitative local-factor check

To test whether the factor `(p-1)/(p-2)` is merely qualitatively correct or quantitatively visible, I compared, over even N>=10000 through 200000, the mean unnormalized scaled count among `N≡0 mod p` with the weighted mean over nonzero residues. The observed divisible/nondivisible boost versus the Hardy–Littlewood predicted factor was:

- p=3: observed 1.99881043 vs predicted 2.00000000; observed/predicted ≈0.9994052.
- p=5: observed 1.33283473 vs predicted 1.33333333; relative ≈0.9996260.
- p=7: observed 1.19956734 vs predicted 1.20000000; relative ≈0.9996395.
- p=11: observed 1.11086083 vs predicted 1.11111111; relative ≈0.9997747.
- p=13: observed 1.09060564 vs predicted 1.09090909; relative ≈0.9997218.

Finite-data conclusion: the small-prime divisibility boosts agree with the singular-series local factors at roughly the 0.02–0.06% level in these broad averages. This is strong empirical confirmation that the dominant residue/factorization effect is local and multiplicative. It does NOT yield a pointwise lower bound, because normalized individual ratios still fluctuate substantially.

## 2026-08-28 19:47:28 +08:00 — final synthesis and pre-completion verification

- Wrote `RESULT.md` as the self-contained synthesis, with explicit statuses `[literature]`, `[proved_lemma]`, `[finite_verified]`, `[refuted]`, `[heuristic]`, `[open]`, and `[candidate_breakthrough]` (the last explicitly records that no breakthrough was found).
- Stress-tested proof implications explicitly: averaging remains non-pointwise; the sieve parity obstruction is untouched; no uniform pointwise error bound is available; an approximation error of uncontrolled sign cannot imply `R(N)>0`; convergence/positivity of `C2` and the finite local product is not the missing issue; and finite exceptions still require an effective analytic threshold.
- Unresolved blockers: (1) no uniform pointwise Hardy–Littlewood lower/error bound for all sufficiently large even N; (2) parity obstruction untouched; (3) residue/factorization evidence is averaged and cannot be promoted to individual N; (4) finite `rho>=1.08` through 500,000 has no justified extrapolation; (5) no effective analytic threshold was obtained to splice to a finite verification.
- Verified the output directory contains only this child's artifacts created under `outputs/G20/`: `TRACE.md`, `RESULT.md`, three Python experiment scripts, three JSON outputs, and two CSV summaries. No shared project file was edited by this child; no push was performed; no Lean command was run.
- Computed `RESULT.md` SHA-256 directly from disk using `Get-FileHash -Algorithm SHA256`:
  `6280730a3434c4404ed0b217a457be0f1a238302362866078f255d3d3d1d926f`.
- Durable LSM session status before LWS child completion: session `s_8fcb69e22a2d65cd2d7c407c` / run `r_434a06ed6ba66aea5109f1ff` is active. Goal plan `e5194d84c8944f1698b6c0b1c002e53e` has bind/read/experiment/literature/synthesize completed; final verify step is active pending the required LWS completion mutation and terminal session close.

## 2026-08-28 19:48:23 +08:00 — LWS completion accepted

Ran the verified LWS completion command only after `RESULT.md` existed and its hash had been computed. LWS returned:
- child task: `goldbach-g20-260828`
- durable task status: `completed`
- legacy task state: `COMPLETED`
- generation: 1
- protocol revision: 4
- completion ref: `sha256:6280730a3434c4404ed0b217a457be0f1a238302362866078f255d3d3d1d926f`

This completion ref is the SHA-256 of `RESULT.md`; adding this final entry to `TRACE.md` does not alter `RESULT.md` or its completion hash.

Goal plan `e5194d84c8944f1698b6c0b1c002e53e` was then finished successfully with all six steps completed and Goal mode disabled. The durable session remains active only long enough to record this checkpoint and will be closed immediately afterward.
