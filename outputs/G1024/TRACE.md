# G1024 TRACE

## Task

`tasks/G1024.md` — independent end-to-end gate for `a=1.75105467531`.

Objective: independently rebuild the fixed-`N` theorem after rechecking the source-shrunk three-prime action; carry deweighting, survivor cleanup, one-count, singular-series normalization and Runbo Li comparison; do not assume G962's final theorem statement.

Protocol: fixed adversarial sufficiently large even `N`; no target averaging; preserve physical sign chronology; no sign reuse after positivity/absolute norms; distinguish source theorem / frozen input / proof / candidate / diagnostic; no Lean/lake; no push; write only under `outputs/G1024`; freeze/hash RESULT and durable-complete when possible.

## Session chronology

### 1. Initial task and evidence inspection

- Read `tasks/G1024.md` and `00_RESEARCH_PROTOCOL.md`.
- Confirmed task is not marked STRICT BLIND, so frozen/project files could be opened with explicit status/provenance.
- Existing `outputs/G1024` initially contained no final result; during the mathematical phase `CHECKER.py` and `CHECKER.out` were created.
- G1021--G1023 were unavailable as useful completed dependencies at the original gate, so this branch was treated independently rather than inheriting sibling conclusions.

### 2. Promoted two-Buchstab baseline

Read the promoted parent/two-prime state, in particular:

- `outputs/G960/RESULT.md` — frozen/read-only, SHA-256
  `988b1620eac3984d4b6335545f518d1c3655785b21f79851dc7edd86d1557d52`.
- `synthesis/PARENT_ROUTE_426_promoted_two_Buchstab_1p7510548.md` — SHA-256
  `87feb55d255e410d2ef988c36e41457c90d4dc38e01090ef8ea262f736d551e9`.

The promoted two-Buchstab route supplies a safe source-shrunk saving strictly above `1.0247342540627665e-5`. G1024 later takes a strict downward rational truncation instead of the full computed value.

The three-Buchstab parent file `PARENT_ROUTE_427_candidate_third_Buchstab_1p75105467531.md` remained candidate status and was not used as theorem evidence.

### 3. G962 treated only as provisional coordinates

G962 was inspected to learn the proposed rational box and candidate mechanism, but its final theorem statement was explicitly not used as a positive theorem input.

Provisional box extracted:

- `s in [223/2000, 9/80]`;
- `v in [997/10000, 1001/10000]`;
- `w in [947/10000, 951/10000]`.

The rest of the gate was rederived from source/frozen inputs.

### 4. Primary Lichtman source audit

Read directly from

`literature/lichtman_2309.08522_source.tar`

SHA-256

`a9ddb5eb9b402aa9b934dfdf5cf8f347bea64dbd2c82b6dd58299ac144a8425f`.

The TeX source confirms:

1. the triply well-factorable `Q1 Q2 Q3` dispersion architecture;
2. `MainProp` with literal epsilon losses in its strict inequalities;
3. anatomy function
   `vartheta(t)=min((1+t)/2,(32-34t)/39,57/64-3t/2)` at `theta=7/32, alpha=1`;
4. Proposition `piecewiseeta` with the complete top-three-prime formula, including two greedy `w(...)` terms and two gated nonconsecutive-pair terms.

The current source-status check at the G1024 gate found no correction/withdrawal affecting these used interfaces.

### 5. Maynard architecture audit

Read primary local text

`outputs/G38/maynard_2006.07088.txt`

SHA-256

`2e0df5ebe4d469cb8261ab9e167f46faa655ebfa81de7d88d48efb03614b2e48`.

Verified the triply well-factorable `Q1 Q2 Q3` structure inherited by Lichtman's refinement. Current publication status was checked at the gate; no correction affecting the interface was found.

### 6. Complete source-formula winner

Independently implemented the complete source formula in `CHECKER.py`, not merely the `3^3=27` raw assignments.

On all eight corners of the rational box the unique winner is

`psi(vartheta(v+w),2s+v+w)=vartheta(v+w)`.

Exact winner gap:

`127/8000`.

Block interpretation: `Q2 = p q`; exposed `ell` belongs to `Q1` or `Q3` according to the source's complementary subranges.

### 7. Literal source shrink

Fixed

`epsilon = 1e-10`, `vartheta_*(t)=vartheta(t)-20 epsilon`.

Using the same source-exponent parametrization as the promoted repair,

`A=nu-2epsilon`, `C=Theta-t-nu+2epsilon`,

verified positive literal source reserves:

- `28 epsilon`;
- `22 epsilon`;
- `(247/8) epsilon`.

Thus the principal source comparison is not an equality-limit heuristic.

### 8. Old level covers all physical third primes

Set

`Theta2*=vartheta(s+v)-20epsilon`.

For old `Q2=ell p`, covering every physical third prime `0<w<v` is implied by the endpoint inequality `Theta2*>s+3v`.

Exact principal margin:

`6357/40000`.

After shrink:

`79462499/500000000 > 0`.

This proves the old second-layer upper coefficient can be completely reconstructed before inserting a favorable third-prime replacement; this prevents sign cheating.

No-medium reserve:

`2/3-max_B vartheta(v+w)=259/3750 > 0`.

### 9. Stronger third-prime level

Set

`Theta3*=vartheta(v+w)-20epsilon`, with `Q2=pq`.

Exact source gate after shrink:

`Theta3*-(2s+v+w) >= 88699999/500000000 > 0`.

Level gain:

`Theta3*-Theta2* >= 187/8000 > 0`.

Thus the third-prime action is a genuine fixed source-legal gain.

### 10. Moving-cutoff freeze

For the physical third prime, partition into multiplicative packets

`Y<q<=Y(1+eta_B)`, `eta_B=(log x)^(-B)`.

Use the exact identity

`S(A_{ell p q},q)=S(A_{ell p q},Y)-sum_{Y<=r<q} S(A_{ell p q r},r)`.

For a lower bound on the left side, lower-sieve the frozen first term and upper-bound the positive correction sum. This direction is unfavorable and therefore sign-safe.

Packet error bound has exponent `s+v+2w`; exact box maximum:

`1007/2500 < 1`.

The analogous second-cutoff `+1` exponent is

`3127/10000 < 1`.

Hence both packet-freezing losses are arbitrary-logarithmically small after choosing `B` large.

### 11. Physical sign chronology

Verified the only favorable live Buchstab chronology used for the new correction is

`-S_ell + S_{ell p} - S_{ell p q}`.

No Mobius, Heath--Brown, spectral/kappa or root-number sign is reused after an absolute discrepancy norm.

### 12. One-count

After the third cutoff freeze, every source modulus has support

`ell p q d`, with `P^+(d)<q<p<ell`.

The largest three prime factors uniquely recover `ell,p,q`, so

`(ell,p,q,d) -> ell p q d`

is injective. No factor `2`, `3`, or `3!` is introduced.

### 13. Disjointness from promoted G960 core

G960 retained core obeys `v<=mu-s`, with `mu=25/128`.

The G1024 box begins above the wall by exact gap

`v0+s0-mu = 1271/80000 > 0`.

Therefore the two-Buchstab promoted physical saving and the G1024 third-prime saving are disjoint; their safe constants can be added with no double counting.

### 14. Linear-sieve coefficient source

Read primary local text

`outputs/G128/matomaki_zuniga_2405.19063.txt`

SHA-256

`17a05ccb05624c8e81461c5a172cf12f3616c35c2c692ef7f54dd6c8a13cc407`.

It states the standard differential system and, for `2<=u<=4`,

`f(u)/(2e^gamma)=log(u-1)/u`.

G1024 analytically proves this normalized `h(u)` is increasing on `[2,4]` using

`h'(u)=[u/(u-1)-log(u-1)]/u^2`

and `1+1/t-log t > 0` on `1<=t<=3`.

### 15. Third-core interval certificate

`CHECKER.py` uses exact rational arithmetic for source/support comparisons and outward `mpmath.iv` arithmetic only for elementary logarithms in the explicit monotone lower envelope.

The source-shrunk third correction interval is

`[3.0973591954777532721746525998704265939875378741979176391268810937209819e-8,`
` 3.0973591954777532721746525998704265939875378741979176391268810937210745e-8]`.

Safe rational truncation:

`S3 = 3097359195477/10^20 = 3.097359195477e-8`.

### 16. Safe promoted two-prime truncation

Take

`S2 = 25618356351569/2500000000000000000`

`= 1.02473425406276e-5`,

strictly below the frozen G960 lower endpoint.

Exact total:

`S2+S3 = 1027831613258237/10^20`

`= 1.027831613258237e-5`.

### 17. Independent Route417 target sign

Imported only frozen G959's independent interval engine

`outputs/G959/interval_certificate.py`

SHA-256

`31670b1f943300a6131ea18e6e7ff49f480e8611b335f51dd35e13b8525ac171`.

Did **not** call or rely on G962's root output.

At

`a=1.75105467531`,

G959 Route417 old excess over `1.9728` is

`[0.0000102782736166089817096740052399617299386699001664693989931254995410073278,`
` 0.0000102782736465106603552660456583950219686807193138675577769618532687015033]`.

After subtracting `S2+S3`:

`[-4.2515973388290325994760038270061330099833530601006874500458992672232034e-11,`
` -4.2486071709644733954341604978031319280686132442223038146731298496718560e-11]`.

Thus the improved bad coefficient is below `1.9728` by at least `4.2486071709e-11`.

Support margins at the target are all strict:

- `1/a < 29/50`;
- `2/a-1 > 147/1280`;
- `a < 160/89`.

### 18. Deweighting and terminal cleanup

Read frozen G854 as positive cleanup input. Its fixed-target results used here:

- proper analytic prime powers after Abel/partial summation contribute `o_A(N log^{-A}N)` for all fixed `A`;
- equality `uv=N` is treated separately, not hidden in divisor support;
- physical square semiprimes `r=q` are retained and counted once;
- `N-P=1` costs at most one;
- terminal `N-rq=1` costs `O(1)`;
- every positive composite terminal false survivor lies in `{r|N} union {q|N}` and is power-negligible on the transferred range.

All are pointwise in the fixed target `N`.

### 19. Singular series and Runbo Li comparison

Read published local Li PDF

`outputs/G806/sources/li_2026_published.pdf`

SHA-256

`bb1acc7e2720360337ffd3e93c56aa4c76289dbe542cc29f72ec8eb6845e8a0e`.

Current publication listing remained live at the G1024 gate; no correction/retraction affecting the fixed-target `1.9728` theorem was found.

Use Li's theorem

`D_{1,2}(N) >= (1233/625) C(N) N/log^2 N`.

The singular factor `C(N)` is uniformly bounded below by its positive base Euler product, so every `o(N/log^2N)` error is also `o(C(N)N/log^2N)`.

Canonical bad population:

`B_a(N)=#{(P,r,q):N=P+rq, P,r,q prime, r<=q, r>q^(a-1)}`.

Every semiprime complement has a unique canonical factorization `r<=q`; squares `r=q` count once. Prime complements correspond to `r=1`. Therefore `B_a<D^*_{1,2}` implies Proposition `(1+a)` without an ordered/unordered factor.

The fixed positive coefficient gap `>4.2486e-11` absorbs all normalized `o(1)` errors and the `O(1)` endpoint for sufficiently large fixed `N`.

### 20. Checker execution history

The first draft checker run stopped before the interval stage because of a mechanical Python variable-name typo (`u0` versus `nu0`). All source assertions reached before that line had passed. A subsequent PowerShell text replacement itself had a display/index syntax error and did not change any mathematical assertion. The variable name was corrected and the full checker was rerun.

Final successful output ends with:

```text
ORDER s0-1/9 7/18000 s0-v1 57/5000 v0-w1 23/5000
BALANCE mu-(v1+w1) 9/80000 s0+v0-mu 1271/80000
SOURCE_FORMULA_WINNER_GAP 127/8000
OLD_ALL_THIRD_PRIMES_MARGIN 79462499/500000000
NEW_Q2_PQ_MARGIN 88699999/500000000
MAINPROP_RESERVES 7/2500000000 11/5000000000 247/80000000000
NO_MEDIUM_RESERVE 259/3750
G960_CORE_DISJOINT_GAP 1271/80000
FREEZE_EXPONENTS 3127/10000 1007/2500
LEVEL_GAIN 187/8000
U_RANGES 132012499/47550000 133962499/47350000 144949999/47550000 145649999/47350000
S3_SAFE 3097359195477/100000000000000000000 3.097359195477e-08
S2_SAFE 25618356351569/2500000000000000000 1.02473425406276e-05 TOTAL_SAFE 1027831613258237/100000000000000000000 1.027831613258237e-05
TARGET 175105467531/100000000000 1.75105467531
FINAL_EXCESS_AFTER_S2_S3 [-4.2515973...e-11, -4.2486071...e-11]
G1024_DIAGNOSTICS_PASS
finite/interval computations certify constants only; infinite theorem uses analytic source and cleanup arguments
```

### 21. Final theorem status before mechanical closeout

Mathematical verdict:

**PASS** for Proposition `(1+1.75105467531)` as a literature-dependent project theorem for every sufficiently large fixed even `N`.

Binary Goldbach remains OPEN.

## Final mechanical closeout ledger

Completed after final RESULT writing:

- `CHECKER.py` rerun under Anaconda Python: **PASS**, terminating with `G1024_DIAGNOSTICS_PASS`.
- Ten recorded dependency/source SHA-256 values rechecked byte-for-byte: **PASS**.
- Placeholder scan of `RESULT.md`/`TRACE.md`: **PASS** (`TODO`, `TBD`, `PLACEHOLDER`, `FIXME`, `XXX` absent).
- Local Shell secret scan over `outputs/G1024/**/*`: **PASS**, zero findings.
- Git scope for this child: `?? outputs/G1024/`; no G1024 write outside its assigned output directory.
- `RESULT.md` frozen read-only: **PASS**.
- Frozen RESULT SHA-256:
  `62ec7b7f48081885ceff7a64079ac4bfa63933cc749c27d885e7472ab240faf8`.
- `RESULT.sha256` contains exactly the same hash and was reverified against the frozen bytes: **PASS**.
- Final output inventory: `CHECKER.py`, `CHECKER.out`, `RESULT.md`, `RESULT.sha256`, `TRACE.md`.
- No Lean/lake command was run. No push was performed.
- Durable registry continuity check: `goldbach-g1024-260901` was already bound to the original G1024 logical session; an attempted rebind to the finalize session was correctly rejected by the continuity fence.
- Direct durable completion succeeded with receipt:

```json
{
  "child_task_id": "goldbach-g1024-260901",
  "durable_task_status": "completed",
  "completion_ref": "sha256:62ec7b7f48081885ceff7a64079ac4bfa63933cc749c27d885e7472ab240faf8",
  "generation": 0,
  "protocol_revision": 1,
  "legacy_task_state": "COMPLETED"
}
```

G1024 is therefore mechanically and durably complete.
