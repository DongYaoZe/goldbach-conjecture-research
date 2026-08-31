# G558 TRACE — blind structural replay of fixed-small-m top-dual localization

## T00 — task/session/blindness

Started new Goal session `s_3f8ffae8c9556f7892bee2bd`. Registry inspection showed G558 belongs to the 260831 batch; official binding `goldbach-g558-260831` succeeded. Before provisional freeze, G551 and Routes239/240 contents were not opened.

## T01 — blindness-safe source hashes

- `00_RESEARCH_PROTOCOL.md` — `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`
- `tasks/G558.md` — `16187b59126b5d72b1006848604cac2b44cdc10cc8d7321cd23d404b8f07daad`
- `outputs/G517/RESULT.md` — `7bd1deff406d08178a7c05e2ca2e05e0e2c15a023b3a2aa07bc14636200dc331`
- `outputs/G517/TRACE.md` — `70bd5edd3755a12aa1f81c58dc46995e7620c7a4ebb2db69d80b03cbb5bb656d`
- `outputs/G535/RESULT.md` — `2f10f721935c34274b86dc8959599b6ece4854da56f048fc72caf29bdc05eff8`
- `outputs/G535/TRACE.md` — `744fe7e72eba5f51a2eae1ea8a33f086ada313f31da8bd23c6e79f7141e140d6`
- `synthesis/PARENT_ROUTE_237_hostile_certified_repaired_M2_proper_projector_tail.md` — `ac150cd19145b040d05a7b84b2d8e4cc2771e58e88489815327dcc62d9fa4488`

## T02 — independent derivation

Accepted the hostile-certified fixed proper-quotient coordinate from G517/G535/Route237. For fixed squarefree `m0>1`, wrote `d=g dprime` after expanding `1_(h,d)=1` by Möbius inclusion. Squarefreeness gives `mu(d)mu(g)=mu(dprime)`. Cancelling `g` from the additive phase and applying Poisson to the `ell=h/g` sum gives dual congruence `k == N*(m0*u)^(-1) mod dprime`, equivalently `dprime | N-m0*k*u`, with transform argument `H*k/d`; hence the dual scale `d/H` is independent of the gcd branch.

For nonzero `F=N-m0*k*u`, divisor counting gives `tau(F)=N^o(1)`. Summing Poisson amplitudes `H/g` over `g<=H` costs `H N^o(1)`. Thus a dual set of size `K_*` costs `H*U*K_* N^o(1)`. Since `U=QH` and `K=Q/H`, the top band is exactly `Q^2H`, while `K_*<=K N^-eta` saves `N^-eta`.

The zero mode has only one `k`, hence `HU=QH^2`, a factor `H/Q=N^(beta-1)` below the critical scale. The equality resonance `F=0` has only `N^o(1)` semiprime divisors `u|N/m0`; summing unrestricted `(g,dprime)` costs `HD`, a factor `Q^-1` below `Q^2H`.

## T03 — checker

Ran `outputs/G558/checker.py`; `checker.txt` records 17,184 exact sign/congruence checks and four Gaussian Poisson sanity cases with max numerical error `3.517e-13`.

## T04 — provisional fence

`PROVISIONAL.md` contains the complete blind derivation and verdict above. It must be frozen read-only and hashed before any G551 or Route239/240 content is opened.

Frozen provisional SHA-256: `f7526be741b3402795cc87664b95ba9d80acafb11d005099ce3a45afe9a3854a`. `PROVISIONAL.md` is read-only and will not be modified after this point. Blindness fence is now lifted for comparison.

## T05 — unblinding and comparison

Only after the provisional freeze, opened G551 RESULT/TRACE and Routes239/240. Full hashes:

- `outputs/G551/RESULT.md` — `c90cceecc084ad4452212da6e273d0e92993efdebff8d84606eeff9de6352b22`
- `outputs/G551/TRACE.md` — `36798295a5b73c2fd23e03e9ee8380a94aed74f5452d39c8ee6db8819d52f911`
- `synthesis/PARENT_ROUTE_239_wave21_direct_attack_frontier.md` — `5d48e9b9ceb25998c5d3b66f643799fb53b82e032aa773f21b16cd88cd094ba3`
- `synthesis/PARENT_ROUTE_240_wave21_maintained_live_frontier.md` — `9ebdfca4af11ca473f3f73a139d58c92ae0e0b9d83867d90c1db5c9061ceb556`

Comparison verdict: **PASS**. G551 independently has the same exact gcd descent `d=g dprime`, the same dual length `D/H~Q/H`, the same incidence `dprime|N-m0*k*p1*p2`, the same fixed-power deletion of `K0<=K N^-eta`, and the same top-band criticality. G558 reaches the low-band estimate by fixing `(u,k)` and divisor-counting `dprime|F`; G551 instead fixes `(dprime,k)` and counts `u` in one residue class. These are genuinely different counting orientations and both return the same `Q^2H*(K0/K)` ledger.

G551 is stronger on two harmless modes: on the strict primitive-numerator layer its `k=0` mode is absent for `dprime>1`, whereas G558 blind-proved the weaker uniform power-saving `QH^2`; and after multiplicative detection G551 shows the principal `k` coefficient sums to zero by Poisson inversion. G558 rechecked the latter elementary Poisson-inversion argument post-unblinding; it is compatible with the blind additive result and is not needed for the localization theorem.

The G558 provisional hash remained `f7526be741b3402795cc87664b95ba9d80acafb11d005099ce3a45afe9a3854a` after unblinding.

## T06 — final freeze preparation

- `PROVISIONAL.md` remained read-only with SHA-256 `f7526be741b3402795cc87664b95ba9d80acafb11d005099ce3a45afe9a3854a`.
- Final checker rerun: PASS (17,184 exact sign/congruence checks; four Gaussian Poisson sanity cases; max numerical discrepancy `3.517e-13`).
- `RESULT.md` was frozen read-only.
- Frozen RESULT SHA-256: `2ad43398f6e02d9bd68677dc6e42528e69d4acdaed59bf6852b2e5c830f47a2b`.
- `RESULT.sha256` was written separately after freeze; an initial PowerShell `utf8NoBOM` sidecar-write attempt failed because this PowerShell version lacks that enum, but it did not alter the already frozen RESULT. Python then wrote the UTF-8 sidecar.
- Scoped high-signal secret scan before freeze had zero findings.
- `git diff --no-index --check` on each task-owned editable file returned only the normal no-index difference exit code `1`, with no whitespace-error diagnostics. Frozen files were not rewritten merely to normalize Markdown hard-break whitespace.

## T07 — durable completion

Final validation passed with exactly six task-owned files: `PROVISIONAL.md`, `RESULT.md`, `RESULT.sha256`, `TRACE.md`, `checker.py`, `checker.txt`. Both frozen Markdown artifacts are read-only; hashes and sidecar match; scoped secret scan has zero findings; final `git diff --check`/no-index checks report no whitespace errors.

LWS durable completion succeeded for `goldbach-g558-260831` with completion ref `file:outputs/G558/RESULT.md#sha256=2ad43398f6e02d9bd68677dc6e42528e69d4acdaed59bf6852b2e5c830f47a2b`, generation `0`, protocol revision `1`, legacy state `COMPLETED`. No Lean/lake command and no push were used.
