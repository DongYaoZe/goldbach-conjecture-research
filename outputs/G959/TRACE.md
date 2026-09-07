# G959 TRACE — independent interval certificate for G901 scalar gain

Date: 2026-09-01
Task: G959 — Independent interval certificate for the G901 gain.
Fixed target convention: one arbitrary adversarial sufficiently large even integer N. No target averaging is used.
Goldbach status: OPEN.

## T00 — protocol / durable session

- Read `tasks/G959.md` and `00_RESEARCH_PROTOCOL.md` before substantive work.
- Task is not STRICT BLIND.
- Durable logical session: `s_d11d3a65504b4ba558bc29ec`.
- Durable child: `goldbach-g959-260901`.
- Goal plan: `3d386bd1c26b43efa3cf16c5f092450d`.
- Bound the child to the logical session through LWS.
- No Lean/lake. No push. Writes only under `outputs/G959`.

## T01 — project inputs and provenance status

Read the following project material:

- `synthesis/PARENT_ROUTE_417_hostile_certified_repaired_threshold_1p7510558.md`, SHA-256 `557a90ecd99faf02f3a0fb20d11babed9d74206da97b1c0f3e519436901a9389`.
- `synthesis/PARENT_ROUTE_418_candidate_second_Buchstab_1p7510548.md`, SHA-256 `7696be77ab9397beec9e688a5e9daf5083bc5788adb3a83375fe7a4df2dbe7fc`.
- frozen/hash-valid `outputs/G896/RESULT.md`, SHA-256 `fab2e49c0e5f92512c08ffe985307e6fe06dbc92c6a1fba01645dc9d5e9a4dcf`; matching sidecar exists and RESULT is read-only.
- `outputs/G901/RESULT.md`, SHA-256 `3226480e5412589ee2bb5623fed8d0f000991e19207ad97185e66d3dc5403264`.

Important provenance fence: the current G901 RESULT is **not** frozen/read-only and has no RESULT sidecar. Therefore G959 treats G901 only as a **provisional candidate functional to be numerically audited**. No G901 source-geometry, one-count, or sign statement is promoted by this child. Those are separate hostile/end-to-end gates (tasks G958/G960).

## T02 — primary/current sources read positively

### Linear sieve

Read the local primary published text

`outputs/G900/sources/matomaki_zuniga_2405.19063.txt`

SHA-256 `17a05ccb05624c8e81461c5a172cf12f3616c35c2c692ef7f54dd6c8a13cc407`.

The paper prints the standard linear-sieve differential system

`(sF(s))' = f(s-1)` for `s>3`,
`(sf(s))' = F(s-1)` for `s>2`,

with

`f(s)=2 e^gamma log(s-1)/s` on `2<=s<=4`.

After normalizing

`phi=f/(2e^gamma)`, `Phi=F/(2e^gamma)`,

this gives on `3<=u<=5`

`Phi(u)=[1+integral_2^(u-1) log(t-1)/t dt]/u`.

A current Cambridge Core check on 2026-09-01 confirms *Weighted sieves with switching* as a published research article in Math. Proc. Camb. Phil. Soc. 179 (2025), 351–372, DOI 10.1017/S0305004125000258. No correction/withdrawal affecting this interface was surfaced.

### Runbo Li lower theorem

Read the primary published PDF

`outputs/G128/runbo_li_chen_2026.pdf`

SHA-256 `1c0b3b34e42f55f6dde4612def89316bf11c9555eefeac1a27827e12d3292e15`.

Theorem 1.1 states for sufficiently large even fixed N

`D_{1,2}(N) >= 1.9728 C(N) N/(log N)^2`.

The official IMAR / Mathematical Reports PDF remains live on 2026-09-01: Math. Reports 28(78) (2026), nos. 1–2, 39–61, DOI 10.59277/mrar.2026.28.78.1.2.39. No correction/retraction affecting the displayed theorem was surfaced.

G959 uses only the numerical comparison constant `1.9728` from this theorem. It does not redo the end-to-end conversion to a representation; G960 owns that gate.

## T03 — independent old Route417 scalar reconstruction

Starting from the frozen G896 exact reversal, independently reimplemented the six smooth one-dimensional integrals rather than importing G856/G901 code.

Let

`a=4377637/2500000=1.7510548`,
`U=1/a`, `b=2U-1`, `d=2-a`, `C=-log(a-1)`, `C3=C+d`.

The exact correction is `E=Eplus-Eminus` with

`Eplus = 8 I1 + 8 C I2 + 256 C I3`,
`Eminus = 4 J1 + 4 J2 + 4 C3 J3`,

where

`I1 = integral_(1/9)^b log((1-3s)/(2s))*log((1+s)/(1-s))/(s(1-s)) ds`,

`I2 = integral_b^(25/128) log((1-3s)/(2s))/(s(1-s)) ds`,

`I3 = integral_(25/128)^(19/96) log((57-224s)/(64s))/(s(57-160s)) ds`,

`g(s)=log((1-2s)/s)/(s(1-s))`,

`J1 = integral_(1/5)^(2/9) g(s)*(log((9s-1)/(1-s))-2+10s) ds`,

`J2 = integral_(2/9)^d g(s)*(s-log(1-s)) ds`,

`J3 = integral_d^(1/3) g(s) ds`.

Then

`K_417(a)=4(d+C)-E`.

This is the exact Route417/G896 scalar, implemented independently of G901's wrapper and G856's verifier.

## T04 — outward interval engine

Created `outputs/G959/interval_certificate.py`.

Final SHA-256:

`31670b1f943300a6131ea18e6e7ff49f480e8611b335f51dd35e13b8525ac171`.

Method:

- exact `Fraction` panel endpoints/midpoints;
- `mpmath.iv` outward interval arithmetic at 90 decimal digits;
- SymPy algebraic fourth derivatives;
- per-panel validated Simpson formula with explicit remainder

`|R| <= w^5 sup|f^(4)| / 2880`;

- the derivative supremum is interval-evaluated on the exact rational panel hull;
- no ordinary floating quadrature value is promoted to a proof bound.

The initial Workbuddy Python invocation failed because that environment lacks `mpmath`. This produced no mathematical output. The already-installed Anaconda Python at `D:\Program Files\anaconda\python.exe`, containing mpmath 1.3.0 and SymPy 1.14.0, was then used. No package installation or network mutation was performed.

Two early exact-boundary assertions in the new checker were too strict for rational endpoint cells; they were repaired after exact inspection. The final checker uses the correct half-open/source-face conventions and passes all load-bearing assertions.

## T05 — independent Phi monotonicity certificate

From the primary linear-sieve formula,

`Phi(u)=[1+J(u)]/u`,
`J(u)=integral_2^(u-1) log(t-1)/t dt`.

Hence

`Phi'(u)` has numerator

`u log(u-2)/(u-1) - (1+J(u))`.

The checker partitions `[4,5]` into 256 exact rational intervals, bounds the first term on the whole interval, and lower-bounds `J` at the left endpoint with validated Simpson.

Every numerator upper bound is negative. The reported worst certified numerator upper value is approximately

`-0.0304111257073076989692...`.

Thus `Phi` is rigorously strictly decreasing throughout the only interval needed by the core calculation.

Classification: finite_verified interval proof from a primary printed DDE.

## T06 — reconstruct the exact 8 x 8 G901 retained core

The candidate G901 core is the inscribed rational rectangle set inside

`s in [1/9,147/1280]`,
`v in [(1-s)/11,25/128-s]`.

G959 reconstructs the same 8 `s` strips and 8 `v` rectangles in each nonempty strip. It does not read G901's numerical output as an input.

On each rectangle:

- `W(s)=log((1+s)/(1-s))` is lower-bounded at the left `s` endpoint;
- `1/s` is lower-bounded at the right `s` endpoint;
- `1/v^2` is lower-bounded at the right `v` endpoint;
- `u0=(1-s-2v)/(2v)` decreases in both variables;
- `4<u0<=9/2` and `u0+1/2<=5` on the retained cells;
- because `Phi` is decreasing,

`Phi(u0)-Phi(u0+1/2) >= Phi(u_max)-Phi(u_min+1/2)`.

The exact retained area independently reproduces

`168259/31142707200`.

This area equality is asserted in code.

## T07 — certified two-prime core lower bound

The independently computed outward interval is

`E_core in`

`[9.7914805870159032553928296731e-6,`
` 9.7914887716898295500708292544e-6]`.

Therefore the clean rational statements

`E_core > 9.7912592109e-6`

and, much more sharply,

`E_core > 9.7914805870159e-6`

are both rigorously certified.

The first is deliberately below G901's quoted `9.791259210970012e-6` threshold and suffices to duplicate the advertised gain. The second extracts nearly all of the strength of exactly the same 64 rectangles; no extra polytope area is used.

Classification: finite_verified for the scalar core integral **conditional on the candidate G901 mapping of this nonnegative functional into the bad-count coefficient**. G959 does not certify that source mapping.

## T08 — old Route417 coefficient at a=1.7510548

At exact

`a=4377637/2500000=1.7510548`,

independent outward arithmetic gives

`K_417(a) in`

`[1.9728091399180113839732413293,`
` 1.9728091399180412859041058136]`.

Equivalently,

`K_417(a)-1.9728 in`

`[9.1399180113839732413293448733e-6,`
` 9.1399180412859041058135936355e-6]`.

Thus the hostile-certified old Route417 coefficient genuinely lies above `1.9728` at this point; a correction of slightly more than `9.1399180413e-6` is needed.

This interval lies inside the wider numerical enclosure reported by provisional G901, but G901's floating/interval output was not used to obtain it.

Classification: finite_verified.

## T09 — advertised G901 positive margin independently duplicated

Use the transparent rational lower bound

`S_G901_SAFE=97912592109/10^16=9.7912592109e-6`.

It is strictly below the independent `E_core` lower endpoint.

Then

`S_G901_SAFE-(K_417(a)-1.9728)` lies in

`[6.5134116961409589418640636446e-7,`
` 6.5134119951602675867065512670e-7]`.

Hence in particular

`1.9728-(K_417(a)-S_G901_SAFE) > 6.51341169614e-7 > 0`.

This independently confirms, with room, the provisional G901 claim that the candidate coefficient has positive margin greater than about `6.5134044394e-7`.

If the actual independently certified core interval is used directly, the sharpened scalar margin is

`E_core-(K_417(a)-1.9728) in`

`[6.5156254572999914957923603757e-7,`
` 6.5157076030585630874148438109e-7]`.

Thus the same explicit core certifies the stronger simple statement

`1.9728-K_candidate(1.7510548) > 6.51562545729e-7`,

where `K_candidate <= K_417-E_core` is understood conditionally on the G901 candidate sign/source interface.

## T10 — support checks at the target point

At `a=1.7510548`, exact arithmetic gives

`29/50 - 1/a = 1951473/218881850 > 0`,

and

`2/a - 1 - 147/1280 = 153112001/5603375360 > 0`.

Thus the entire old Route417 `L` interval stays strictly inside the repaired support wall and the outer break remains above the explicit two-prime core. No open endpoint is used by the scalar certificate.

## T11 — strongest safe point from the same explicit core

The task asks for the largest safely certified improvement available from the **same explicit core**.

To avoid using the outward endpoint itself as a decimal equality, define the rational lower bound

`S_TIGHT_SAFE=97914805870159/10^19=9.7914805870159e-6`.

This is strictly below the certified core lower endpoint.

Created `outputs/G959/refine_root.py`, SHA-256

`6b50ad7d8899363aac2172a95c109a5021296e09757cb9b391a24bd3777074fb`.

It evaluates only the independent old Route417 interval formula at two exact rational endpoints and compares the excess with `S_TIGHT_SAFE`.

At

`a_lo=1.7510547286309`,

`K_417(a_lo)-1.9728-S_TIGHT_SAFE` lies in

`[6.0036576637314155750180764162e-13,`
` 6.3026755287427630134607968596e-13] > 0`.

At

`a_hi=1.7510547286310`,

it lies in

`[-3.1258284025291967047041811450e-13,`
` -2.8268105375158264998282199427e-13] < 0`.

The old Route417 coefficient is strictly decreasing on the legal neighborhood: in its original integral representation the integrand is positive, since the repaired local correction obeys

`0 <= Delta(L) <= 75 log(3)/19 < 200/29 < 4/L`

for `1/2<=L<29/50`, while the lower endpoint `tau(a)` increases with `a`.

Therefore the constant-core upper coefficient

`K_417(a)-S_TIGHT_SAFE`

has a unique crossing in

`1.7510547286309 < a_core < 1.7510547286310`.

Consequently the explicit point

`a=1.751054728631`

is safely below the `1.9728` coefficient threshold, conditional only on the candidate G901 attachment of this already-certified scalar core.

This improves the advertised `1.7510548` point by exactly

`71369/10^12 = 7.1369e-8`.

Relative to the hostile-certified Route417 lower root bracket endpoint `1.7510558011`, the parameter decrease is at least

`1.072469e-6`.

The root bracket has width `1e-13`, so this is the certificate-level optimum of the same fixed 64 rectangles at `1e-13` resolution in `a`; G959 makes no claim that the full two-prime polytope cannot do better.

Exact support checks remain positive at both tight-root endpoints. For `a=1.751054728631`, for example,

`29/50-1/a = 780587130299/87552736431550 >0`,

`2/a-1-147/1280 = 61244902243563/2241350052647680 >0`.

## T12 — claim boundary / sign / one-count discipline

G959 certifies a scalar inequality, not the full G901 theorem interface.

What is certified here:

1. the old Route417 scalar coefficient at the target point;
2. the primary linear-sieve `Phi` formula and its needed monotonicity;
3. the numerical value of the exact 8 x 8 retained candidate functional;
4. the positive scalar margin after subtracting that candidate functional;
5. the maximal same-core coefficient threshold to `1e-13` resolution.

What is **not** certified here:

- that every retained `(s,v)` rectangle is source-legal under Lichtman's two-prime transfer;
- the Q1/Q2/Q3 assignment facets or no-medium fallback;
- physical one-count of exposed primes in the analytic source theorem;
- the full nested Buchstab sign chronology before the scalar functional is formed;
- deweighting, terminal survivor cleanup, singular-series normalization, or the final representation implication.

Those are deliberately not silently imported from unfinished G901. They are the tasks of G958/G960.

At the scalar level, no sign is reused after a positive norm: G959 merely evaluates a nonnegative candidate saving that, according to the G901 formula, is subtracted once from the old bad-count coefficient. No target average is introduced and no physical count is duplicated by the numerical calculation itself.

## T13 — persisted outputs and checks

Persisted:

- `interval_certificate.py` SHA-256 `31670b1f943300a6131ea18e6e7ff49f480e8611b335f51dd35e13b8525ac171`;
- `interval_certificate.txt` SHA-256 `116da8d3f55768b3be1b16903256f8a6159bca411769f01c6a4b08ae4d8c9f8c`;
- `refine_root.py` SHA-256 `6b50ad7d8899363aac2172a95c109a5021296e09757cb9b391a24bd3777074fb`;
- `refine_root.txt` SHA-256 `3be0e86c6985dc183469d6b640980cbf87bc5e2b5e7b01481b6bed0ea6ca482f`.

Main run ends with

`G959_INTERVAL_CERTIFICATE=PASS`.

Root refinement ends with

`G959_TIGHT_ROOT_BRACKET=PASS`.

Finite computation certifies only the explicit real-integral inequalities above; it is not a finite verification of Goldbach.

## T14 — pre-final verdict

**PASS for the requested independent scalar/interval certificate.**

The provisional G901 numerical margin is independently reproduced without trusting its diagnostics, and the same explicit 64-rectangle core actually certifies a slightly stronger saving. The strongest safe explicit point from exactly that core, at the current `1e-13` root resolution, is

`a=1.751054728631`.

This does not itself promote Proposition `(1+1.751054728631)` because G959 intentionally does not certify the source geometry or end-to-end fixed-N theorem gate.

Goldbach remains OPEN.

## T15 — finalization pending

RESULT drafting, text integrity, scope check, secret scan, read-only freeze, SHA-256 sidecar, durable completion, and session/plan finish follow this entry.

## T16 — pre-freeze validation

Final pre-freeze checks:

- all ordinary files under `outputs/G959` decode as UTF-8 (BOM allowed);
- zero NUL, form-feed, replacement characters, tabs, or trailing-whitespace lines;
- RESULT/TRACE display-math delimiters and code fences are balanced;
- scoped Git status is only `?? outputs/G959/`;
- child-owned ordinary-file set is exactly `interval_certificate.py`, `interval_certificate.txt`, `refine_root.py`, `refine_root.txt`, `RESULT.md`, `TRACE.md` before the checksum sidecar is created;
- Local Shell secret scan over `outputs/G959/**` returned zero findings.

RESULT will now be frozen read-only and hashed. It will not be modified after the freeze.

## T17 — freeze / durable completion

Frozen RESULT SHA-256:

`d8aa90ac9d0e78caa78bd653fbae34f8f42906129b7524408b46e7739124f0d4`.

`RESULT.sha256` contains the same digest followed by `RESULT.md`. `RESULT.md` is read-only and is not modified after this checkpoint.

LWS durable completion succeeded:

- child: `goldbach-g959-260901`;
- durable status: `completed`;
- completion ref: `sha256:d8aa90ac9d0e78caa78bd653fbae34f8f42906129b7524408b46e7739124f0d4`;
- legacy task state: `COMPLETED`.

Post-completion hash/scope/secret verification follows. Goldbach remains OPEN.

## T18 — post-completion verification

- RESULT hash re-verifies exactly against `RESULT.sha256`.
- RESULT remains read-only.
- Final UTF-8/control/whitespace/display-math integrity check: clean.
- Final scoped Git status: only `?? outputs/G959/`.
- Final child-owned ordinary-file set: `interval_certificate.py`, `interval_certificate.txt`, `refine_root.py`, `refine_root.txt`, `RESULT.md`, `RESULT.sha256`, `TRACE.md`.
- Post-completion Local Shell secret scan: zero findings.

G959 is complete.
