# G902 TRACE — parity-sensitive signed perturbation of the repaired sieve

Date: 2026-09-01  
Task: `tasks/G902.md`  
Durable logical session: `s_942838079490a8d7ce3b0de0`  
Write scope: `outputs/G902` only.  
Goldbach status throughout: OPEN.

## 1. Protocol intake

Read directly:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G902.md`;
- `tasks/BATCH_27_G893_G956_MANIFEST.md`.

Enforced:

- one fixed adversarial sufficiently large even `N`;
- no target averaging promoted to a fixed-target theorem;
- exact one-count with canonical semiprime orientation `r<=q`;
- no reuse of physical Möbius/kappa/root-number signs after positivity or an absolute theorem boundary;
- exact algebra, frozen project inputs, candidate reasoning and diagnostics kept distinct;
- no Lean/lake, no push, no writes outside `outputs/G902`.

The immediate same-wave tasks `G899`, `G900`, `G901` had no output directories at the dependency gate and were not used.

## 2. Frozen dependency gate

The following completed project outputs were independently re-hashed and checked read-only before positive use:

- `G762/RESULT.md`: `f3add781918f91585b729176bdf9ba8e2ffb16bd021fea0adf3919b3ef7f446c`;
- `G767/RESULT.md`: `96b38a0b38b23e55d5b91465697f3bb432f8908effa6799b3b071cfecff6d8e3`;
- `G811/RESULT.md`: `e1c6781ac2bb6e3ce213925d573324dc639f99d29f5eae05ef4b0ecf3990c62b`;
- `G856/RESULT.md`: `a1db4be693bfca3c0415b50025757d42c9120470f53b9b906a92ada6ba89f8e5`.

Their roles:

- G762: exact pre-positive prime/semiprime perturbation algebra in Li--Liu;
- G767: exact residual selector and direct well-factorable support wall;
- G811: branch-labelled residual contrast and nested-shell/top-shell locking;
- G856: repaired fixed-target bad-semiprime upper theorem on full legal transfer support, including the threshold wall `a>50/29` and the interval-certified value `K(1.752)<1.9641848641430192048`.

No new external theorem is invoked positively by G902. Every new G902 statement is exact algebra or a consequence of the frozen theorem interfaces above.

## 3. First construction attempt — perturb the repaired total count

Start from the physical repaired count

`D^*_{1,2}=P+S`,

where `P` is the prime-complement branch and `S` is the one-count canonical semiprime branch. For each fixed `a>50/29`, define the physical bad-semiprime subset

`B_a = #{N=p+rq : r,q prime, r<=q, r>q^(a-1)}`.

Frozen G856 gives

`B_a <= (K(a)+o_a(1)) C(N) N/log^2 N`,

while the repaired Runbo interface gives

`D^*_{1,2} >= (1.9728-o(1)) C(N) N/log^2 N`.

For legal thresholds `a_j` and coefficients `t_j>=0`, form

`F = D^*_{1,2} - sum_j t_j B_{a_j}`.

Because each `B_a` is a nonnegative physical count with an upper bound, multiplication by `-t_j` reverses the inequality once in the legal direction. Thus

`F >= [1.9728-sum_j t_j K(a_j)-o(1)] C(N)N/log^2N`.

No internal sign of the proof of the `B_a` theorem is reused.

## 4. Exact branch coefficient

For a canonical semiprime `rq`, put

`eta=log r/log q`.

Then

`rq in B_a` iff `eta>a-1`.

Therefore the exact physical coefficient in the perturbation is

`c(eta)=1-sum_{j: eta>a_j-1} t_j`,

while a prime complement keeps coefficient `1`.

This proves that the repaired sieve has a genuine signed perturbation cone. It is stronger than merely writing a formal Möbius sign: the signed coefficient is backed by a fixed-target lower theorem.

Diagnostic arithmetic from frozen G856:

- `K(1.752)<1.9641848641430192048`;
- with `t=1/2`, remaining main coefficient is
  `1.9728 - K(1.752)/2 > 0.9907075679284903976`.

This is an explicit nontrivial negative correction on the `1.752`-bad branch.

## 5. Search for full semiprime separation

The next question was whether many legal thresholds, possibly with fractional coefficients, can eventually reduce every semiprime coefficient below the prime coefficient.

The legal repaired transfer requires

`a>50/29`,

hence every legal threshold satisfies

`a-1>21/29`.

If a semiprime satisfies

`r<=q^(21/29)`, equivalently `eta<=21/29`, then it lies in no legal `B_a`. Hence every bad-set indicator is zero and every perturbation generated from the current repaired rows has coefficient exactly `1` on that semiprime.

This yields the exact blind-core theorem:

- prime coefficient = 1;
- every core semiprime `r<=q^(21/29)` coefficient = 1;
- arbitrary finite iteration or positive-measure iteration of current repaired rows cannot change this equality.

## 6. Exact exponent conversion

For a semiprime `m=rq`, let

`rho=log r/log m`.

Then

`r<=q^(21/29)`

iff

`29 log r <= 21 log q`

iff

`50 log r <= 21 log(rq)`

iff

`rho<=21/50`.

Thus the repaired source cone is blind on the whole fixed-width inner semiprime band `rho<=21/50`. This is not an endpoint or finite-size issue.

## 7. Source-cone/Farkas obstruction

Normalize any lower certificate generated from the Runbo total-count lower row and nonnegative combinations of repaired bad-count upper rows so the prime coefficient is `1`.

On every blind-core state the generated coefficient is forced to equal `1`.

Therefore a target detector with coefficient `<=1-epsilon` on every semiprime cannot be coefficientwise dominated by the current source cone: on a blind-core state it would require `1-epsilon>=1`.

Classification: exact source-cone obstruction for the current repaired theorem family, not an impossibility theorem for future methods.

## 8. Compare with the exact parity selector

The algebraic full separator still exists. On the canonical residual label set `{1} union {primes}`, define

`lambda_r=+1` at `r=1` and `-1` at residual primes.

Then

`J=P-S`.

Consequently

`P+theta S = ((1+theta)/2) D^*_{1,2} + ((1-theta)/2) J`.

For any `theta<1`, obtaining a useful lower theorem requires a genuinely signed fixed-target estimate for `J`. The repaired bad-count rows cannot supply it because they are identically blind on the core.

No claim was made that an existing positive norm estimates `J`.

## 9. Direct well-factorable selector diagnostic

Frozen G767 proves that a divisor selector satisfying `K(1)=1`, `K(p)=0` on residual primes forces coefficient `a(p)=-1`, and a direct well-factorable realization reaching primes up to `R` needs level at least `R^2`.

To penetrate the full repaired blind core one must reach

`R=N^(21/50-o(1))`,

so the literal selector needs

`Q>=N^(21/25-o(1))=N^(0.84-o(1))`.

Relative to the Li--Liu displayed well-factorable ceiling `3/5`, the exact exponent gap is

`21/25-3/5=6/25=0.24`.

Relative to Runbo's displayed `19101/32000`, the gap is

`7779/32000=0.24309375`.

This blocks only the literal direct selector insertion; it does not rule out a different signed dispersion/spectral/switching organization.

## 10. Distinguish the two barriers

Frozen G856 gives the coefficient crossing

`1.7510558011<a_*<1.7510558012`.

This is a quantitative barrier for subtracting the full outer bad shell with coefficient `1` while retaining a positive main. G902 observed that fractional multipliers can still put a rigorous negative correction on shells below that crossing, down to the legal support wall.

The structural barrier is instead

`rho=21/50`.

No optimization of `K(a)` on the same legal support can cross it because every current row is identically zero on the core.

## 11. Final theorem target

A successor must provide new information on a positive-width subband of

`r<=q^(21/29)` / `rho<=21/50`

before positivity. Candidate theorem shapes include:

- a fixed-target residual-parity correlation for the coupled prime/core-semiprime packet;
- a source-legal upper bound for a nontrivial core shell;
- an extension of the repaired switching/distribution theorem below `rho=21/50`;
- a nonlocal cross-shell signed identity estimated before residual parity is erased.

Another optimization confined to the existing outer support cannot alter the blind-core coefficient.

## 12. Claim status at closeout

Proved from frozen inputs / exact algebra:

- signed perturbation family and lower bound;
- explicit `a=1.752,t=1/2` negative correction;
- blind-core theorem `r<=q^(21/29)`;
- exact equivalent wall `rho<=21/50`;
- source-cone/Farkas obstruction;
- full algebraic residual parity selector;
- direct-selector level `N^(21/25-o(1))` by applying frozen G767's support theorem to the core endpoint.

Open:

- a useful fixed-target signed estimate for the full residual parity functional;
- any new theorem penetrating the blind core;
- binary Goldbach.

No Lean/lake and no push were used. Goldbach remains OPEN.

## 13. Freeze and closeout receipt

Pre-freeze validation found zero UTF-8 replacement characters in RESULT/TRACE. The only trailing spaces were intentional Markdown hard-break markers. Scoped `git diff --check -- outputs/G902` produced no error. `secret_scan` over the task-owned directory returned zero findings.

`RESULT.md` was then frozen Windows read-only. Final SHA-256:

`ba8852ca0285e9e0ee40897bbc1b33ba16919f9b10b084052381f951b9a1d5f5`

`RESULT.sha256` stores the standard `hash  RESULT.md` line. Post-freeze verification is performed after this receipt. No mathematical statement in RESULT was changed during closeout.

Post-freeze verification result: `HASH_MATCH=True`, `RESULT_READONLY=True`; task-owned directory contains exactly `RESULT.md`, `RESULT.sha256`, `TRACE.md`; UTF-8 replacement-character counts are zero; scoped diff check is clean; final secret scan has zero findings.
