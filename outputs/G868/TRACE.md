# G868 TRACE

Date: 2026-09-01 (+08:00)
Durable child: `goldbach-g868-260901`
Logical session: `s_21ae097b58cf0e7d61c45b02`

## T0 — assignment, protocol and durable session

Read `tasks/G868.md` and `00_RESEARCH_PROTOCOL.md` first.

Task: hostile-audit G825 beyond the fixed-power calculation.  Restore tensor/Mellin cells, lift/conductor families, prime densities, divisor splits, endpoint masks, fixed logs and exact descendants; decide whether G825 already contains a spare logarithm or only reaches the M2 log wall.

Started a new Local Shell logical session.  The Goal-plan call exposed a deployment schema mismatch: the backend required a `session_id` field not exposed by the current tool schema.  Semantic progress was therefore persisted through `session_manage report` instead.  This is an operational issue only and did not alter the mathematical work.

Bound the durable child with

`python -m lws child-bind-session goldbach-g868-260901 --session-id s_21ae097b58cf0e7d61c45b02`.

No Lean/lake.  No push/reset/rebase/clean.

## T1 — dependency gate: G824 admitted, G830 excluded

The task singled out G824 and G830 as unfinished at dispatch.

At the G868 dependency gate:

- G824 had become frozen/hash-valid: `RESULT.sha256` matches the actual `RESULT.md` hash
  `728d4ac9eed486b5eaafb108ea69fe9577a28405186248b08361e3f6df35e045`, and `RESULT.md` is read-only.  It is admissible.
- G830 had a writable `RESULT.md` but no `RESULT.sha256` and no `TRACE.md`.  It remained provisional and was excluded from positive use.

Also checked G826–G829.  All four were frozen/hash-valid.  G826 is the important exact bridge for the descendant audit.

## T2 — controlling frozen packet

Read G825 RESULT/TRACE in full.  The local theorem is

`|S_d| <= sqrt(d) ||a||_2 ||b1||_2 ||b2||_2`

for `d>C_*HP`, obtained by one Cauchy in `p2`, distinct inverse samples, and complete additive Parseval.  On M2

`P=Q^beta`, `H=Q^(2beta-1)`, `P^2=QH`, `4/7<beta<7/12`.

G825's small divisor shell is

`P^2 Q^(5beta-3+o(1))`

relative to one fixed `(r,s)`, hence at worst `Q^(-1/12+o(1))` below the desired fixed-`r` scale.

Read the controlling log/interface material in G418, G679, G790, G794, G491, G571, G718, G742, G789 and G826.

Key inherited facts:

- G418 certifies tensor/Fourier/Mellin separation with fixed `L^C` total norm and arbitrary-power tail.
- G418 explicitly identifies the physical Route125 coefficient `(log b log f)/log(mf) ~ L` as consuming the one prime-density logarithm.
- G794 certifies the pre-Poisson physical restoration `H^-1 sum_s phi(s)^-1 sum_r ...` and warns not to multiply post-Poisson descendants on top of the same packet.
- G571/G789 give the exact target/numerator/coprimality descendant weights and fixed-log/absolute summability after Poisson.
- G826 proves the exact G790/G789 bridge: coherent divisor `d` is the true incidence modulus `D`; post-Poisson active divisors are a reparameterization, not a new independent family.
- G679 independently benchmarks the prime-conductor slice at a true spare-log boundary, but also states that the full near-primitive squarefree conductor family is not prime-sparse.

No new external theorem was imported positively in G868.

## T3 — clean prime-density ledger

For bounded normalized prime-indicator localizers,

`||a||_2 << H^(1/2)`,
`||b_i||_2^2 << P/log P`.

Therefore the G825 large-divisor bound sharpens, before fixed tensor/localizer seminorms, to

`|S_d| << P sqrt(Hd)/log P`.

Important hostile point: the two physical prime variables contribute **one** negative logarithm in total, not two, because both prime `L^2` norms are square-rooted.

## T4 — new divisor-shell sharpening

G825 used the safe inequality

`sum_{d|r} sqrt(d)/phi(r/d) <= sqrt(r) r/phi(r)`.

For squarefree physical `r`, set `e=r/d`.  Exact multiplicativity gives

`sum_{d|r} sqrt(d)/phi(r/d)`
`= sqrt(r) sum_{e|r} 1/(sqrt(e) phi(e))`
`= sqrt(r) prod_{p|r}(1+1/(sqrt(p)(p-1)))`.

The full prime Euler product converges because

`sum_p 1/(sqrt(p)(p-1)) <= const * sum_n n^(-3/2) < infinity`.

Hence the entire large divisor coefficient restoration is `O(sqrt(r))` uniformly.  No `r/phi(r)` or `log log r` factor is needed.

This gives

`E_large(r,s) << P sqrt(Hr)/log P`.

With `r~Q/s` and `P^2=QH`,

`E_large(r,s) << P^2/(sqrt(s) log P)`.

Classification: new proved elementary sharpening.

## T5 — lift/conductor restoration

Use the exact pre-Poisson restoration

`H^-1 sum_{s<=L^B} phi(s)^-1 sum_{r~Q/s} mu(r) E_{r,s}`.

There are at most `O(Q/s)` possible `r`.  After triangle only at this final stage,

`B_large_clean`
`<< H^-1 sum_s phi(s)^-1 (Q/s) P^2/(sqrt(s)logP)`
`= Q^2/logP * sum_s 1/(s^(3/2)phi(s))`.

The lift series is absolutely convergent even from the trivial `phi(s)>=1`, so

`B_large_clean << Q^2/logP`.

Thus the lift family costs no fixed logarithm.  Retaining `(h,s)=1` can only shrink `||a||_2`.

## T6 — physical Route125 logarithm

G418 gives on the macroscopic support

`W_125=(log b log f)/log(mf) ~ L`, where `L=log N`.

On M2, `Q=N^(1/2)` and `P=Q^beta`, so

`log P=(beta/2)L` and `L/logP=2/beta`.

Therefore restoring the physical Route125 weight converts

`Q^2/logP`

to

`Q^2 * L/logP ~ Q^2`.

This is the exact clean logarithmic wall.  The prime-density log is fully spent; no `L^-delta` remains.

## T7 — tensor/Mellin/endpoints

G418 only certifies the nonseparable transformed physical weight through an `L^C`-controlled tensor Fourier/Mellin expansion.  Abel summation handles sharp endpoints.  These are fixed **positive** bookkeeping/seminorm budgets and give no negative log.

Thus the current rigorous whole-packet theorem is only

`Q^2 L^O(1)`.

Even if a future direct nonseparable Parseval argument removed this fixed tensor budget entirely, the existing clean arithmetic factors would still land at `Q^2`, not below it.

## T8 — small divisors

Rechecked G825's exponent:

`5beta-3` runs from `-1/7` at `beta=4/7` to `-1/12` at `beta=7/12`.

Hence fixed tensor/lift/Route125 logarithms cannot destroy the power gap.  Small divisors are arbitrary-log negligible and are not the log wall.

## T9 — descendant no-double-count audit

G794 and G826 resolve the potentially dangerous “full descendant restoration” language.

G825 is pre-`h`-Poisson.  The G571/G718/G789 variables `(A,t,c,v,g,w,D,x,y,...)` arise after exact Poisson/centering and parameterize the **same** physical packet.  They are not an additional family to multiply on top of the pre-Poisson `r,s` restoration.

Two legal ledgers exist:

1. stay pre-Poisson and sum the original lift/target/numerator/tensor cells once; or
2. transport the whole coherent shell through G826 and use the post-Poisson state weights once.

Stacking both would double count.

If post-Poisson absolute budgets are inspected separately, G789 shows `v,g,w` are absolutely summable and `A,t,c` are at worst fixed harmonic logs.  These are costs, never spare negative logs.

## T10 — endpoint masks and sign chronology

- fixed adversarial `N` throughout;
- exact `(h,s)=1` retained;
- prime unit masks only delete support;
- one Cauchy only in one physical prime;
- inner phases/signs are spent in the resulting positive norm once;
- outer `mu(r)` is not used for the H gain;
- divisor shells restored only after the Parseval estimate;
- post-Poisson Ramanujan `mu(w)` is not inserted back into the pre-Poisson ledger;
- symmetric `p1`/`p2` versions are alternatives, not additive gains.

No sign is recreated after positivity.

## T11 — sparse conductor slice

Frozen G679 provides an independent benchmark that a prime-conductor subfamily has an extra literal `1/logQ` sparsity factor.  Combined with the prime-density `1/logP`, the physical `+L` leaves a spare negative log on that restricted slice.

G868 does not promote that slice to the whole G825 packet.  The G825 near-primitive restoration is over all squarefree primitive conductors and contains no global prime-sparsity factor.  Any gain from the surviving `mu(r)` sign would require a new cross-conductor theorem.

Conclusion:

`spare log on sparse prime-conductor slice = YES`,
`spare log in full G825 packet = NO`.

## T12 — G824/G830 comparison

G824 was admissible at this gate.  Its direct Bettin--Chandee/Wright branch keeps `h` joint with both primes but still leaves a fixed-power top-shell excess.  It therefore does not supply an extra logarithm to the G825 top packet.

G830 remained provisional and was not used.

## T13 — diagnostics

Created `outputs/G868/CHECKER.py` only under the child-owned directory.

Output:

```text
PASS small-divisor exponent: 5 beta - 3 <= -1/12 on the closed M2 endpoint interval
PASS clean log ledger: (log N)/(log P)=2/beta is a bounded constant on M2
PASS divisor Euler partial product <=3.2 through 200000: 3.070753065586
PASS lift-series partial sum through 100000: 1.639507248359
ALL_G868_DIAGNOSTICS_PASSED
```

Finite diagnostics are not proof.  The Euler-product and lift-series convergence are proved analytically in RESULT.

## T14 — final classification before freeze

Promote:

- G825 full-H repair: PASS;
- exact one-prime-Cauchy prime-density ledger: one `1/logP`;
- divisor-shell restoration `O(sqrt(r))`: new proved sharpening;
- lift family absolute convergence with the `s^-1/2` scale retained;
- clean physical log exponent: exactly zero after Route125 `+L`;
- no double counting of pre-/post-Poisson descendants;
- no certified global spare log.

Do not promote:

- `Q^2L^-delta` for the unrestricted packet;
- cancellation from `mu(r)`;
- removal of all tensor/localizer logs;
- full corrected hard-collar deletion;
- M2 deletion;
- Goldbach.

Final hash/freeze/scope/secret/durable completion evidence follows after this trace entry.
