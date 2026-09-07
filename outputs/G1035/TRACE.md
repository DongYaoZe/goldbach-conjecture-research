# G1035 TRACE

Date: 2026-09-03
Task: `G1035 - Outer determinant/one-count covariance theorem for A0`
Logical Local Shell session: `s_bd2fce3fd9df293dc24e6679`

## 1. Protocol and scope

Read before substantive work:

- `00_RESEARCH_PROTOCOL.md`
- `tasks/G1035.md`

Task G1035 is not STRICT BLIND. The child write scope is only `outputs/G1035`. No Lean/lake command was run. No push was performed.

A new durable Local Shell logical session was started for G1035 and a five-step Goal plan was maintained through evidence gating, exact reconstruction, covariance attack, writing, and sealing.

LWS durable-child lookup was performed at closeout against the active supervisor registry. No existing child/task record containing `G1035` was present in `child_dispatches`, `tasks`, or `worker_protocol_tasks`. Therefore no synthetic LWS child id was invented and no `child-bind-session` / `child-complete` mutation was attempted. Closeout is performed through the Local Shell logical session plus the required filesystem hash/freeze protocol.

## 2. Provenance hashes

Protocol/task:

- `00_RESEARCH_PROTOCOL.md`: `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`
- `tasks/G1035.md`: `e2f232456232d03dd4ddcc3fd24d4f78f1529cbfd3a61ad038bf22a44bb09abd`

Frozen/hash-valid project inputs used positively:

- G628: `ce135378d3e58026e3fbc154896fce87ae906166b6c1cf237b00bfdfb19b2773`
- G917: `4e52a483670fe19f71d3daf0fd205dff35663a9dae828f9ff742f834ecd2c6d5`
- G919: `2fa0624219a34d52103900431b7a78c30800d42eb1822131bf06410bf377b7da`
- G974: `3e025ea0dfd9508dc4530f0e25ff1b74fca7151eb1ffcecb767673954135430d`
- G983: `b6be3ceb68b55534c8dcdb04304331747acf30de120358cb4bfcdca995858e45`
- G1033: `323430a793a431fc8d9c29c67bea797c863ee198fb38b61c06ff76b6ce19078e`
- G1034: `fd31b84a8c1a3462df9c14b1393af0c3291c071eefd794c6396b003caef5f8c0`

Each listed RESULT was independently checked read-only with a matching SHA sidecar before positive use.

G975, G976, and G977 were inspected for context only and remained writable / incompletely sealed at the evidence gate. They were not promoted as positive premises.

## 3. Exact A0 interface reconstructed

At one fixed sufficiently large adversarial even target `N`, on one maintained strict prime-residual U1 equality cell, retain

`Q0=N^(1/2)`, `P=N^beta`, `H=P/Q0`, `R=H^2`, `G=Q0/R`, with `9/16<beta<7/12`.

The literal nonzero determinant packet is

`h2*q1-h1*q2=k*n`, with `0<|k|=O(1)`, `n~P` prime, `q_i=r_i p_i`, `r_i~R` prime, `p_i~G` prime.

With `e=(h1,h2)`, `h_i=e*a_i`, `(a1,a2)=1`, `k=e*c`, exact gcd descent gives

`a2*q1-a1*q2=c*n`.

Frozen G917 supplies the literal physical A0 scalar, with actual Poisson coefficients

`C_i(h;q)=(F_i/q) * hat W_i(h F_i/q)`,

exact one-count determinant-shell measure, and reciprocal phase

`e(-N e c/(q1 q2))`.

Frozen G1034 gives the finite principal-resonance basis and proves that the final direct A0 target is one O(1)-dimensional real scalar, not separate fibrewise bounds.

## 4. Finite outer-layer no-log lemma

The physical `e`, bounded nonzero `c`, smooth cell `j`, and G1034 divisor-resonance index sets all have O(1) cardinality on a fixed compact cell.

A bounded invertible change of coordinates on an O(1)-dimensional vector can change norms only by constants independent of `N`. Therefore finite basis changes, finite covariance matrices, Hermitian `c <-> -c` pairing, or bounded-layer orthogonality cannot by themselves turn a scale `S_N` into `S_N (log N)^(-delta)`.

This is a structural no-free-log lemma only. It does not rule out genuine arithmetic cancellation in the resulting finite scalar.

## 5. Stage-A kernel no-log gate

Frozen G974 normalizes

`a_i=H*x_i`, `r_i=R*y_i`, `p_i=G*z_i`, `n=P*u`.

The exact identities

`H R G=P`, `R^2 G^2=N`

reduce the determinant, physical Poisson factor, reciprocal phase, and delta-shell to fixed compact normalized functions.

Consequently Stage A contains no N-growing determinant frequency, cusp parameter, or long oscillatory coordinate. The reciprocal exponent becomes

`-e*c/(y1*y2*z1*z2)`,

which has only O(1) variation on a fixed compact box.

Thus no coefficient-blind Stage-A Fourier/spectral/finite-layer argument can be credited with the missing logarithm.

## 6. Atomic material fibre after outer semiprimes are frozen

Frozen G628 proves `(q1,q2)=1` on the live prime-residual nonzero packet and the h-fibre rigidity lemma.

For fixed `q1,q2,n,k`, two material solutions differ by

`q1*Delta h2=q2*Delta h1`.

Coprimality forces

`(Delta h1,Delta h2)=(q1*t,q2*t)`.

But the physical material box has `|h_i| <= H (log N)^B` and

`H (log N)^B / Q0 = N^(beta-1) (log N)^B -> 0`.

Hence for sufficiently large `N` the box contains at most one material pair. There is no long h-progression left for a second Poisson/BDH/large-sieve saving after outer semiprimes are fixed.

## 7. Reverse determinant order and the new exact long coordinate

Fix `(a1,a2,n,c)` instead. Since `(a1,a2)=1`, all integer solutions of

`a2*q1-a1*q2=c*n`

are

`q1=q1^(0)+a1*t`, `q2=q2^(0)+a2*t`, `t in Z`.

The physical boxes `q_i~Q0` and `|a_i|~H` give an interval of length

`T ~ Q0/H = N/P`.

This is the only genuinely long outer coordinate exposed by the legal reversals considered in G1035.

The live packet has unequal slopes. If `a1=a2`, coprimality forces `a1=a2=+/-1`; then the determinant left side is O(Q0), whereas `c*n~P=H Q0` and `H` is a positive power of `N`, contradiction for large `N`.

Therefore every live long packet has

`a1 != a2`.

The one-count now requires simultaneously

`L1(t)=q1^(0)+a1*t=r1*p1`,
`L2(t)=q2^(0)+a2*t=r2*p2`,

with `r_i~R` prime, `p_i~G` prime, plus the exact local/projective and smooth physical restrictions.

Thus the unresolved outer theorem is a fixed-target correlation of two restricted-E2 values on growing unequal affine slopes.

## 8. Why the natural scale stops at four logarithms

One restricted semiprime `r*p` contributes one prime-density logarithm from `r` and one from `p`, hence theorem-facing density L^-2. Two such simultaneous restrictions naturally give L^-4.

That is already the maintained G628/G917/G1034 borderline scale. An additional positive sieve recount merely reproduces the same density. The requested extra `L^-delta` is therefore a relative covariance saving against the exact principal/uniform prediction, not another prime-density factor.

## 9. Principal-term chronology

Frozen G919 gives the gauge identity

`I-V=(I-MV)+(M-1)V`.

At A0, choosing the constant material projection `M=A_E(c)` only redistributes the same principal resonance. If the outer theorem first replaces the resonant states by their uniform density and then estimates that principal term separately by positivity, A0 has already been reconstructed.

Therefore any successful outer covariance theorem must retain the exact principal/uniform term signed inside the same fixed-target covariance until the logarithmic saving is obtained.

No residual physical Mobius, kappa, root-number, or orientation sign is reused after the chronology in frozen G917/G1033/G1034.

## 10. Literature audit

The comparison source checked on 2026-09-03 was Natalie Evans, `Correlations of almost primes`, Mathematical Proceedings of the Cambridge Philosophical Society 174 (2023), 301-344, DOI `10.1017/S0305004122000251`, first published online 9 June 2022; arXiv `2102.12297`.

The Cambridge publication page and arXiv record state an asymptotic for correlations of restricted products of two primes for almost all additive shifts in a growing shift interval. The Cambridge article's Theorem 1.3 gives a general E2 correlation asymptotic for all but `O(H log^{-B} X)` shifts in a growing range.

This does not attach to G1035 because the current theorem must handle one fixed adversarial Goldbach target, growing unequal slopes, determinant coupling to the hard prime `n`, and inherited Poisson/one-count/projector coefficients.

Targeted searches for E2/almost-prime correlations, semiprimes in linear forms, and correction/withdrawal notices did not locate a theorem with all required features. The Goldston-Graham-Pintz-Yildirim small-gap/E2-linear-form literature found in that search concerns existence/sieve results for E2 values in admissible linear-form tuples and is not an asymptotic fixed-target unequal-slope covariance theorem of the required form; its 2009 paper also has a published corrigendum, so it was not used positively.

No external analytic theorem is used positively in G1035. The Evans theorem is comparison evidence only. No corrigendum, withdrawal, or replacement of the Evans article surfaced in the Cambridge page, arXiv record, or targeted correction/withdrawal searches.

## 11. Successor theorem identified

The logically weakest direct target remains the one scalar G1034 A0 estimate.

The sharper earlier-stage analytic target is the G1035 fixed-target unequal-slope restricted-E2 outer covariance theorem: retain one target, exact determinant parametrization, exact one-count/local states, actual Poisson factors, reciprocal phase, and the exact principal/uniform term in one signed aggregate; prove a fixed `L^-delta` improvement over the natural L^-4 scale.

No current certified argument proves this theorem.

## 12. Diagnostics

Created `outputs/G1035/CHECKER.py` and ran it with the system Python. It performs finite exact algebra only.

Final output:

```text
G1035 CHECKER PASS
scale_checks 12
affine_checks 2460
fibre_grid_checks 19683
equal_slope_checks 6
phase_corner_checks 320
max_normalized_phase_span 44.0143012345679
finite checks are diagnostic only
```

Diagnostic hashes before sealing:

- `CHECKER.py`: `ceb2f7a6d6f6cff0c64eccaeef1302e55629cf2ff7ad834757911fc09629ca6a`
- `checker.txt`: `abb0bfec935e4aafe322979d9bdfd9fe7078e20415e796f3284c46d124f6071e`

The diagnostics check exponent identities, affine determinant invariance, atomic homogeneous h-fibre behavior in a box shorter than q, the positive exponent separating P from Q0 in the equal-slope contradiction, and N-independent normalized reciprocal-phase variation.

They are not evidence for the infinite covariance estimate.

## 13. Final classification before sealing

- finite outer-layer orthogonality alone gives a fixed log: **NO**
- Stage-A determinant/phase geometry alone gives a fixed log: **NO**
- material h-fibre is long after fixing outer semiprimes: **NO; at most one point**
- reverse determinant exposes a long variable: **YES; t ~ N/P**
- long packet geometry: **two growing unequal-slope restricted-E2 affine forms**
- natural positive density scale: **L^-4**
- source-legal theorem giving the needed extra fixed log found: **NO**
- G1035.OUT: **OPEN**
- A0: **OPEN**
- U1: **OPEN**
- binary Goldbach: **OPEN**

## 14. Sealing checklist

At final sealing perform and record:

- rerun `CHECKER.py`;
- scan trailing whitespace;
- run `git diff --check -- outputs/G1035`;
- confirm write scope contains only `outputs/G1035` changes from this child;
- run Local Shell secret scan on `outputs/G1035/**`;
- set `RESULT.md` read-only;
- compute final SHA-256 from frozen bytes and write `RESULT.sha256`;
- recheck read-only and sidecar match;
- finish Goal plan and Local Shell logical session.

## 15. Final sealing record

Pre-freeze validation completed successfully:

- `CHECKER.py`: PASS;
- trailing whitespace: 0 findings;
- `git diff --check -- outputs/G1035`: clean;
- Git scope view: only `?? outputs/G1035/` for this child directory;
- Local Shell secret scan on `outputs/G1035/**`: 0 findings;
- UTF-8 integrity: no U+FFFD replacement characters and no mojibake markers in RESULT/TRACE.

`RESULT.md` was then set read-only and hashed from the frozen bytes.

Final RESULT SHA-256:

`8916c2e67e5b72a08deb81c7cf4aad1f6aa858eb8d89d5eec17229d33b722bb3`

`RESULT.sha256` records the same hash against `outputs/G1035/RESULT.md`.

The active LWS supervisor registry contained no pre-existing G1035 durable child record, so no synthetic `child-complete` record was created. The Local Shell Goal/session is the durable execution record for this run.
