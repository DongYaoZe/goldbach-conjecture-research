# G605 TRACE — hostile full-normalization audit of G597 prime-residual equality component

Date: 2026-08-31  
Durable child: `goldbach-g605-260831`  
Logical session: `s_f0933dbdc3adcb2c536352e6`

## T0 — durable setup

User continuation key: `G605`.

Task packet:

`tasks/G605.md`

SHA-256:

`78abc7cc7f04eaeeb58ef7cd60e0bd1a7878819573a102175dba4c725ae884b6`.

Protocol:

`00_RESEARCH_PROTOCOL.md`

SHA-256:

`67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.

Fresh logical session started and Goal plan created. Durable binding command:

```powershell
$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g605-260831 --session-id s_f0933dbdc3adcb2c536352e6
```

returned successfully.

Scope discipline fixed before mathematics:

- fixed adversarial even `N`;
- no target averaging;
- only writes under `outputs/G605`;
- no Lean/lake;
- no push;
- preserve physical signs/one-count structure until positivity;
- primary source reread for every external theorem used positively;
- final RESULT read-only + SHA-256 sidecar + secret scan + scope validation + durable completion.

## T1 — task interpretation

G605 is not another support-count task. It asks whether G597's raw prime-residual equality bound survives the **complete Route253 physical normalization**.

Required ledger explicitly separated into:

1. both residual-prime copies;
2. two giant-prime Selberg density logs;
3. bounded/polylog `k`;
4. `h/r` gcd layers;
5. zero-shift centering;
6. `n`-family restoration;
7. Gauss/root-number normalization;
8. Route125 lift;
9. smooth/material/Abel/dyadic restoration;
10. energy-to-linear square root.

The desired output was an exact weakest condition, not a slogan that `L^-4` is “more than `L^-2`.”

## T2 — G597 replay

Read directly:

- `outputs/G597/RESULT.md`, SHA `8e1d235a6b8aa27aa40972a5338ee6eab21d3745f18f9a0f7f5408060875983e`;
- `outputs/G597/TRACE.md`, SHA `7ddb2d0c64606999f9838998321e6399276d5e82d9049fe2fa8ee8a4fbeec9eb`.

Important internal tension found immediately:

- TRACE §3 says exact parent restoration logs remain a separate inherited normalization issue and no `L^{O(1)}` is silently erased;
- RESULT then promotes the raw `Q0 P L^-4+o(1)` scale directly to the fully normalized Route253 target.

This is precisely the gap G605 must adjudicate.

## T3 — controlling certified interfaces

Read:

- Route253, SHA `43e2a30fb44228aff8979aff6e4cc87e8f4a06928d5aa394546b524bb478c089`;
- Route262, SHA `2d568a8bd77426111b0bed8f6080c09d0d3f02fdf7bed5784b129677f67f723e`;
- G575, SHA `9b6fdc073149784138ba6c4bd7b173e239b06dba3daa07d27285d1ddbc524b43`;
- G584, SHA `90593ea070cb4295c16f359d6e54232490a39136c8a8d76b98a634c5203c3a44`;
- G590, SHA `11d181f22644922f59e59010e1d6b5e0e5f179dfc03c63a18c0d7e1b2fd5007e`;
- G591, SHA `5442ffed8ca0111cd1e8699f32968a9f980e473e4dbaf05897c0886bb8a381d0`.

Certified target:

`E_h^cent << Q0 P L^(-2-2 eta)`

after principal centering, complete proportional Gram separation/compensation, and **all fixed logs**.

Route262 explicitly labels `P/L^2` as raw/per-cell support and says global restoration remains open.

## T4 — equality energy normalization ancestry

Read:

- G550 RESULT/TRACE, SHA RESULT `f30c153f3f415b25da5eae0d28d3d073a5004c6164664f7fb74dc2c80585549e`;
- G562 RESULT, SHA `eb0855136ad881c54c71aa38f0ae4196523d912f14328a26c37e96c38496dfee`;
- G529 RESULT, SHA `d43d10e76f39a1ee8682da9e005960b54852c26732f836f9f200284bd52a1f26`.

Exact inherited conversion:

`|U| << (Q0/sqrt(H)) E^(1/2) * fixed linear logs`.

Power identity:

`Q0/sqrt(H) * sqrt(Q0 P) = N`.

Therefore any linear logarithm outside the energy becomes **two** logarithms when the successor target is restated at energy level.

This is the normalization fact that decides G605.

## T5 — hostile replay of prime-residual nonzero geometry

At equality:

`R=H^2`, `RG=Q0`, `HRG=P`.

Restrict `r1,r2~R` to primes. Route262 gives

`g=(h2 r1,h1 r2)|k`.

For bounded nonzero `k`, residual primes exceed `|k|`, so `r1!=r2` and `(r1,r2)=1`.

Because `R>>H polylog`, neither `r_i` divides either `h_j`. Therefore

`g=(h1,h2)=e|k`.

No macroscopic residual gcd family remains.

This independently confirms G597's simplification.

## T6 — primary Selberg source audit

Primary source reread from child-independent cached extraction:

`outputs/G597/sources/vaughan_selberg_sieve.txt`

SHA:

`b418ecb3c0908e2cd0f69e096177b7dab2af75403fcf0a03fe9cd72bdfae87cd`.

Source PDF SHA:

`8c4fbd674d0fe5daf8f9b88d8ded5dec530220b944daea10cb271095265b330a`.

Located and reread Vaughan's general “Theorem 1 (Selberg)” and the dimension-two/twin-prime discussion.

G591's source repair is accepted: arbitrary slopes are not justified merely by the Goldbach example; use the general Selberg theorem plus the actual local root-count calculation.

G590's exact local singular factor gives

`ell(N) << loglog N`.

No signed cancellation is imported from the sieve.

## T7 — raw support count

Per fixed prime `n~P`, fixed nonzero bounded `k`:

- two giant-prime linear forms: `L^-2`;
- residual prime family in copy 1: `R/L`;
- residual prime family in copy 2: `R/L`;
- h harmonic sum: power `H`;
- prime-form parameter prefactor: `G/R`.

Thus

`I_pr << L^-2 * (G/R) * (R/L)^2 * H * ell(N)`

and `GHR=P` gives

`I_pr << P L^-4 ell(N)`.

Verdict: PASS.

## T8 — zero shift

Route253 zero shift:

`p1=p2`, `h1=ad`, `h2=bd`, `r1=as`, `r2=bs`, `(a,b)=1`.

If prime `r_i~R` and `a,b<=H polylog`, then `a,b<r_i`.

`s=1` is impossible. For `s>1`, primality forces `a=b=1`.

Hence zero shift is literal diagonal:

`h1=h2`, `r1=r2`, `p1=p2`.

Structural verdict: PASS.

Hostile guardrail: a positive second moment does not lose its diagonal merely because it is diagonal. Route253 requires legal geometric separation/compensation. G597 proves the classification, not a physical compensation identity.

Diagonal support itself is `H*(R/L)*(G/L)=P/L^2`, so if not compensated it remains a critical floor.

## T9 — Gauss/root-number audit

For prime `n`, all nonprincipal characters are primitive and `|tau(chi)|=sqrt(n)`. After Fourier normalization the root-number multiplier has modulus one.

Therefore:

- positive L2 energy gets no root-number saving;
- there is no fixed logarithmic loss from the normalized nonprincipal factor;
- principal mode is exceptional and must be separated explicitly.

Budget: zero fixed log, zero saving.

## T10 — n-family audit

The equality character coordinate may use the exact hard-prime reassembly `B=A-Lambda`, with `A` fixed-power small.

For the hard `Lambda(n)` family, weighted Cauchy uses

`sum_{n~P} Lambda(n) << P`.

Thus no intrinsic fixed positive logarithm is necessary relative to the natural P-power scale. Proper prime powers are fixed-power smaller.

This is the most favorable legal n-family normalization.

If one instead keeps grouped eta_n, its known L2 norm costs positive logs; that can only worsen the deletion.

## T11 — k and gcd audit

Actual normalized factor-two support: `|k|=O(1)` -> O(1) states.

Polylog enlarged h support: `|k|<=L^B`. G591 proves one fixed such k has only iterated-log gcd overhead, but positive union over K shifts costs K unless a weighted/cancellative summation is proved.

Prime residuals reduce `h/r` gcd to `(h1,h2)|k`, so gcd itself is not a fixed-log obstruction.

For the exact weakest condition, any real shift-family restoration mass is carried symbolically inside `M_eq(N)`.

## T12 — smooth/material/dyadic comparison

Read:

- G557, SHA `609b082f485500efec97a84043afe0b09bbcb31d14c401f9174e3be84ba889c0`;
- G583, SHA `6c99d57d7eeb1eb3a689a5eb508e13ea616acd435f92117d6c034875c983de1b`;
- hostile-certified Route271, SHA `0a6d4a3e662e794945f9a3be61f56c306ff918d8b9e94ef5dffeb9f48c479f47`;
- candidate G598, SHA `6f5f967c7e185266d62c4d80923eef21f36dfa8112f15e8a988645b925a8b143`.

G557 originally left fixed logs symbolic. Later Route271 certifies one concrete C^12 direct-Abel implementation where per-cell smooth/material/gcd costs can be made zero fixed-log and global four-variable dyadic restoration is a positive `L^4` family.

G598 proposes only two global arithmetic dyads and a better grouped-Vaughan L2 norm, but was not yet duplicated in Route274 when G605 was assigned.

G605 does not rely on either global numerical constant: even granting **zero** cost for every item except the unavoidable Route125 lift, G597 deletion already fails.

## T13 — decisive lift calculation

Exact Route125 lift on macroscopic cells:

`(log b log f)/(log(mf))` has scalar size `~L`.

Direct Abel controls variation but not this scalar.

Therefore linear cost = `L^+1`; energy-equivalent cost = `L^+2`.

Insert G597 raw energy:

`E_raw << Q0 P L^-4 ell(N)`.

Charge lift at energy level:

`L^2 E_raw << Q0 P L^-2 ell(N)`.

Route253 requires `Q0 P L^(-2-2eta)` for some fixed eta>0.

No eta remains.

Linear calculation:

`|U_pr| << N * L * L^-2 * sqrt(ell)`

so

`|U_pr| << (N/L) sqrt(ell)`.

Even setting `ell=1` gives only O(N/L), not little-oh.

This is the fatal normalization error in G597's deletion paragraph.

## T14 — exact weakest condition

Define:

- `ell(N)` = raw singular/local positive loss, currently `<<loglog N`;
- `M_eq(N)` = all linear restoration mass **other than** the compulsory lift L;
- `S(N)` = genuinely new energy saving beyond G597, so

`E_raw <= Q0 P * ell / (L^4 S)`.

Then exact inherited conversion is

`|U_pr| << (N/L) M_eq sqrt(ell/S)`.

Thus this proof chain yields `o(N/L)` exactly when

`S/(ell M_eq^2) -> infinity`.

For `M_eq<=L^B`, any fixed `S>=L^(2B+delta)` suffices.

On one ideal fixed cell (`B=0`), any extra fixed raw-energy `L^-delta`, delta>0, suffices. G597 has delta=0.

For a fixed physical `N/L^(1+eta)` target on one ideal cell, raw energy must be `Q0 P L^(-4-2eta)` up to lower-order factors.

## T15 — centering-error condition

If the zero-shift compensation is not exact, denote its energy error by `E0_err`.

Paying lift L and other linear mass M_eq, deletion additionally needs

`E0_err = o(Q0 P /(L^4 M_eq^2))`.

G597 does not prove this; it proves only diagonal collapse.

Therefore physical deletion has two logically distinct missing gates:

1. legal exact/sufficiently accurate geometric compensation of the literal diagonal;
2. extra nonzero energy saving satisfying T14.

## T16 — classification

PASS:

- raw prime-residual geometry;
- two residual density logs at energy level;
- raw `P L^-4 ell` support;
- zero shift collapses to diagonal;
- bounded-k/gcd simplification.

REPAIR:

- G597 `Q0 P L^-4+o(1)` must be called **raw/pre-restoration centered energy**, not fully normalized Route253 energy;
- Vaughan source citation should follow G591: general Selberg theorem + dimension-two calculation + local root verification.

FAIL:

- G597's deduction that raw L^-4 already deletes the physical prime-residual equality component.

Reason: lift L at linear level = L^2 at energy level exactly consumes the extra two residual-prime energy logs after square root.

Route265 should remain unpromoted and be rephrased as a borderline component needing one more little-oh/fixed logarithmic gain plus legal diagonal compensation.

## T17 — sibling availability note

Task packets G602--G604 were inspected to understand the next duplicate wave, but their mathematical RESULTS were not present in the workspace at G605 audit time. No absent sibling conclusion was guessed or used.

## T18 — writes and completion

Child-owned mathematical writes:

- `outputs/G605/RESULT.md`;
- `outputs/G605/TRACE.md`;
- final `outputs/G605/RESULT.sha256` after immutable freeze.

No shared synthesis file is edited. No Lean/lake. No push.

Final RESULT hash, secret scan, scope check and durable LWS completion are appended after freeze.

## T19 — late sibling arrival and final-result re-freeze

After the first RESULT freeze, workspace scope inspection showed newly created sibling directories `G602`, `G603`, `G604`. At the earlier source-reading stage their final RESULTS were absent.

Before durable completion:

- `outputs/G603/RESULT.md` became available, SHA-256 `be2f902e0fb0f679a983375b9b856cdf2f73c3e13c788ff52b1b60439ab43044`;
- `outputs/G604/RESULT.md` became available, SHA-256 `07eb8188a77daf797e34bd1be23e517adcb4e2ad422703c8732f0130935b8484`;
- G602 still had no final RESULT and was not used.

G604 independently confirms the raw `P L^-4 loglog N` support and derives the abstract threshold `B_rest<2` for complete energy-level restoration. G603 independently confirms, in the G598 transition audit, that Route125 contributes one separate positive linear logarithm.

Combining this with the direct G605 equality normalization gives `B_rest>=2` from the lift alone. Thus the late siblings strengthen rather than alter the G605 verdict.

Because the first freeze occurred before these sibling RESULTS existed, it was transparently invalidated: RESULT was made writable, a late-cross-check section was appended, then RESULT was refrozen read-only and `RESULT.sha256` regenerated. The earlier digest `93A56204C11D1F3B8B922592E5C0C3AA203A357B1F15E4F98989915C0C5F12B1` is historical only and is **not** the durable completion hash.

Final refrozen RESULT SHA-256:

`840F54149A65FBDF4064B6088CFE3ED57F58AEE4168FA3312C88BEC74440B1A7`

## T20 — final pre-completion integrity checks

Final secret scan over `outputs/G605/*`: **0 findings**.

Final child directory contains exactly:

- `RESULT.md` — read-only;
- `RESULT.sha256`;
- `TRACE.md`.

Scoped `git status --short -- outputs/G605` reports only the new untracked G605 child directory. Other untracked sibling directories are external concurrent work and were not modified by G605.

Final RESULT hash recheck and sidecar agree exactly:

`840F54149A65FBDF4064B6088CFE3ED57F58AEE4168FA3312C88BEC74440B1A7`

No Lean/lake command was run. No push was performed.

## T21 — durable completion verification

LWS `child-complete` returned `durable_task_status=completed` for `goldbach-g605-260831`, generation `0`, with completion reference

`outputs/G605/RESULT.md#sha256=840F54149A65FBDF4064B6088CFE3ED57F58AEE4168FA3312C88BEC74440B1A7`.

The immutable RESULT was not modified after this completion reference was generated.
