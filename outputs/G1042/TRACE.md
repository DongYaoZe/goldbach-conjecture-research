# G1042 TRACE

Date: 2026-09-03

Durable child: `goldbach-g1042-260901`

Logical session: `s_4bdeeee128c5d41a4af9437a`

## 1. Task intake and durable-session recovery

Task packet: `tasks/G1042.md`.

Objective: start from G980's exact reciprocal-to-complete-Kloosterman completion, replace coefficient-uniform positive restoration by a theorem exploiting the actual prime Fourier vector, and seek any nonempty fixed `beta>4/7` interval.

Hashes recorded before final writing:

- task: `1989baad08e6f9f79f34c637d10203f7ea39a4d47bccd1be902407b969c86285`;
- protocol: `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- G980 RESULT: `e601acafdb44158e260c5610a0f593462c029705011e8893e0625f14c8d6e616`.

No STRICT BLIND fence appears in G1042.

Operational note: on the 2026-09-03 continuation, an accidental fresh Local Shell logical session `s_0b8d306f0020ae16a849cfbb` was started before the existing LWS child binding was discovered.  LWS correctly rejected rebinding because `goldbach-g1042-260901` was already bound to `s_4bdeeee128c5d41a4af9437a`.  The accidental session was cancelled without workspace mutation, and the already-bound session `s_4bdeeee128c5d41a4af9437a` was resumed with takeover.  Durable continuity was therefore preserved.

The resumed Goal plan showed the source-reading step already completed and the analysis step active.  No prior G1042 output files existed, so no draft was overwritten.

## 2. Project inputs

Read directly:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G1042.md`;
- `outputs/G980/RESULT.md` and its trace during predecessor reconstruction.

G980 supplies the exact packet:

- `Q=N^(1/2)`, `P=N^beta`, `H=P/Q`, `R=H^2`, `4/7<beta<7/12`;
- physical `q=rp~Q`, residual squarefree `Omega(r)=7`, unique giant prime in this strip;
- exact reciprocity cancellation and full completion
  `sum_n a_n e_q(Nh inv(n)) = q^(-1) sum_k Ahat_q(k) S(Nh,k;q)`;
- safe prime Fourier norm `||Ahat_q||_2 << P N^o(1)`;
- zero mode globally `O(PN^o(1))`;
- neutral positive-q-restored scale `N H^(1/2)`;
- current coefficient-uniform Blomer–Pascadi full-vector/block restoration does not give a post-4/7 interval;
- a successful successor must exploit actual vector/kernel covariance or a signed cross-modulus mechanism.

G1042 did not alter G980's algebraic completion.

## 3. Primary prime-Kloosterman source audit

Primary source read directly during the original G1042 durable run:

M. A. Korolev and M. E. Changa, *New Estimate for Kloosterman Sums with Primes*, Mat. Zametki 108:1 (2020), 94–101; Math. Notes 108:1 (2020), 87–93; DOI `10.4213/mzm12693` / `10.1134/S0001434620070081`.

The current MathNet record was checked.  No correction/withdrawal notice invalidating the inspected theorem was found.

Theorem 1 applies for arbitrary modulus `q`, `(a,q)=1`, and `q^(1/2+epsilon) <= X <= q^(3/2)`.  In its long branch `q^(12/13) <= X <= q^(3/2)` it gives

`T_q(X) << X^(15/16) q^o(1)`

for the homogeneous prime reciprocal/Kloosterman sum with von Mangoldt coefficient.

Physical substitution:

- `X=P`;
- `P=q^(2 beta)`;
- `2 beta in (8/7,7/6)`, entirely inside the long branch;
- `a=Nh` on the clean primitive face `(Nh,q)=1`.

After legal Abel/Stieltjes localization, this yields

`T_q(h) << P^(15/16) N^o(1)`.

Older Korolev composite-modulus results were inspected as source triage.  They were not used decisively because this 2020 Korolev–Changa theorem is a stronger and more literal homogeneous match in the required range.

## 4. Direct prime-pointwise exponent ledger

With positive restoration of the physical `h` interval,

`sum_h c_h T_q(h) << H P^(15/16) N^o(1)`.

After the packet's `1/H` normalization, one fixed modulus costs `P^(15/16)`.

Positive restoration of at most `Q=N^(1/2)` moduli therefore gives

`Q P^(15/16) = N^(1/2 + 15 beta/16 + o(1))`.

Exact endpoint exponents:

- beta=4/7: `29/28`;
- beta=7/12: `67/64`.

Both exceed 1.  Direct pointwise prime cancellation alone has EMPTY target interval.

## 5. Exact complete-h energy

For

`T_q(h)=sum_x^* A_q(x)e_q(N h inv(x))`,

with `(N,q)=1`, complete `h mod q` orthogonality gives exactly

`sum_{h mod q} |T_q(h)|^2 = q sum_x^* |A_q(x)|^2`.

Since `P/q=H`, each residue class contains `O(H)` hard integers.  The G980 safe coefficient bounds give

- `max_x |A_q(x)| << H N^o(1)`;
- `sum_x |A_q(x)| << P N^o(1)`.

Therefore

`q sum_x |A_q(x)|^2 << q H P N^o(1)=P^2 N^o(1)`,

so

`||T_q||_2 << P N^o(1)`.

On the physical `h` interval, Cauchy with `||c||_2 << H^(1/2)N^o(1)` gives

`sum_h c_h T_q(h) << P H^(1/2)N^o(1)`.

After `1/H` and positive q restoration, this is `N H^(1/2)`, exactly the G980 neutral scale.

## 6. Exact comparison and interpolation obstruction

Compare prime-pointwise restoration `H P^(15/16)` with neutral vector restoration `P H^(1/2)`.

Ratio:

`H^(1/2) P^(-1/16) = N^((7 beta - 4)/16)`.

Thus:

- beta=4/7: exact tie;
- every beta>4/7: pointwise prime route is strictly worse by a fixed power.

This clarifies a numerical coincidence.  The scalar prime theorem saves

`P^(-1/16)=q^(-beta/8)`.

At beta=4/7 its q-exponent is `1/14`, the same number that appears as G980's missing full-vector exponent.  It is not an extra `1/14` on top of the neutral estimate: the pointwise theorem has first thrown away the complete-h square-root energy.  At 4/7, its prime saving is exactly spent replacing that energy benefit, leaving the same supercritical `29/28` global exponent.

For a robust interpolation test, combine

`||T_q||_2 << P`

and

`||T_q||_infty << P^(15/16)`.

For `2 <= p <= infinity`,

`||T_q||_p << P^(15/16 + 1/(8p)) N^o(1)`.

Then

`|sum_h c_h T_q(h)| << H^(1-1/p) P^(15/16 + 1/(8p)) N^o(1)`.

Relative to `P H^(1/2)`, the exact N-exponent is

`((p-2)/(16p))*(7 beta-4)`.

It is nonnegative for beta>=4/7 and strictly positive for beta>4/7, p>2.  Thus every estimate generated only by Hölder interpolation of the current prime L-infinity theorem and exact complete energy is non-improving beyond the wall.

Classification: proved algebraic/exponent obstruction conditional only on the cited prime theorem as literature input.

## 7. Current Pascadi 2026 source audit

Primary/current source read during the original durable run:

Alexandru Pascadi, *Non-Abelian Amplification and Bilinear Forms with Kloosterman Sums*, Geometric and Functional Analysis, published 21 August 2026, DOI `10.1007/s00039-026-00746-0`, arXiv `2511.08445`.

Current publisher/arXiv records were checked; no correction/withdrawal marker invalidating the inspected statements was found.

Relevant interfaces inspected include the main bilinear theorem, the near-prime corollary, and the later bounded-coefficient theorem.

Near-prime physical substitution:

- modulus `c=q=rp`;
- giant factor is prime;
- residual factor has size `r=H^2`;
- one bilinear variable is physical `h` of length `H`.

The near-prime normalized term `r/sqrt(N_short)` is at least `H^(3/2)` if the other block has length >=H, and worse if the other block is shorter.  Therefore this interface is losing here.

The bounded-coefficient theorem contains

`c^((1-delta)/4) / Ntilde^(1/2)`, `0<=delta<=1/24`.

Because `Ntilde <= H <= c^(1/6)`, even the most favorable exponent is

`(1-1/24)/4 - 1/12 = 5/32 > 0`.

So this current theorem is also power-losing in the very short-h geometry.

A modulus-average corollary was not used positively: G1042 did not verify an interface accepting the exact q-dependent prime Fourier vector and the signed physical one-count without coefficient-uniform envelope restoration.

## 8. Sharp successor theorem derived

A sufficient fixed-q theorem is

`B_q := sum_{h~H} c_h sum_{n~P} Lambda(n)W(n/P)e_q(Nh inv(n)) << P H^(-theta) N^o(1)`

for some fixed theta>0 on a nonempty compact beta interval, with all fixed-target gcd descendants and bounded-variation restoration included.

After G980 completion, equivalently

`sum_h c_h q^(-1) sum_{k != 0} Ahat_q(k)S(Nh,k;q) << P H^(-theta)N^o(1)`.

The complete physical restoration is

`(Q/H) * P H^(-theta) = N H^(-theta)`,

because `P=QH` and `Q^2=N`.

Hence any fixed theta>0 is sufficient for fixed-power deletion.  This target must detect joint prime/h covariance; interpolation of known scalar endpoints cannot supply it.

A signed joint `(h,k,q)` theorem before modulus positivity is an alternative stronger interface.

## 9. Exact checker

Created `outputs/G1042/CHECKER.py` using `fractions.Fraction` only.

It verifies:

- neutral global endpoint powers: `29/28`, `25/24`;
- direct Korolev–Changa endpoint powers: `29/28`, `67/64`;
- prime-pointwise/neutral ratio exponent: `0` at beta=4/7 and `1/192` at beta=7/12;
- scalar prime q-saving exponent values `1/14`, `7/96`;
- G980 extra-neutral threshold values `1/14`, `1/12` (recorded only as a numerical comparison, not as additive savings);
- all sampled exact interpolation exponents nonnegative;
- favorable Pascadi short-variable lower exponent `5/32`;
- final certified interval `EMPTY`.

`CHECKER.txt` records the exact output.

## 10. Mathematical verdict before freeze

- exact G980 completion: retained;
- literal current prime-specific theorem: found and matched;
- direct prime theorem: no post-4/7 closure;
- exact complete-h energy: recovers G980 neutral scale;
- all L2/Linfinity interpolations of the two known endpoints: non-improving for beta>4/7;
- current Pascadi near-prime/short-variable interfaces: losing;
- certified interval: EMPTY;
- sharp successor: joint prime/h full-vector covariance with `B_q << P H^(-theta)` or an equivalent signed aggregate theorem.

Goldbach remains OPEN.

## 11. Completion/validation log

Pre-freeze validation completed on 2026-09-03:

- `python outputs/G1042/CHECKER.py`: PASS, ending with `certified_post_4_7_interval=EMPTY`;
- `python -m py_compile outputs/G1042/CHECKER.py`: PASS; transient `__pycache__` removed;
- UTF-8 decode and U+FFFD scan on `RESULT.md` and `TRACE.md`: PASS;
- placeholder / explicit Goldbach-overclaim scan: PASS after this completion log replaced the temporary marker;
- task-scoped secret-pattern scan: zero findings;
- `git diff --check -- outputs/G1042`: PASS;
- scoped Git status: only `?? outputs/G1042/` for this child.

The final freeze step computes `RESULT.md` SHA-256, writes `RESULT.sha256`, sets `RESULT.md` read-only, rechecks the hash and scope, then marks durable child `goldbach-g1042-260901` complete if the LWS registry accepts the completion.

No Lean/lake command has been used.  No push has been performed.

Final RESULT freeze:

- SHA-256: `ff68b8b9bef7f9f741cf6bd5e136f3bb488fffbdcf1ae680312f01f8e2ba1420`;
- `RESULT.sha256` contains the same hash with `RESULT.md`;
- `RESULT.md` attributes after freeze: `ReadOnly, Archive`.

LWS durable completion returned:

- child task id: `goldbach-g1042-260901`;
- durable task status: `completed`;
- completion ref: `sha256:ff68b8b9bef7f9f741cf6bd5e136f3bb488fffbdcf1ae680312f01f8e2ba1420`;
- legacy task state: `COMPLETED`.
