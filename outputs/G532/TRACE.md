# G532 TRACE — M1 bilinear prime-product primitive-character mean value

Date: 2026-08-31  
Durable child: `goldbach-g532-260831`  
Logical session: `s_6c333621dee811dfafd23a62`  
Initial run: `r_d892673b38cee5c433b80bb5`

## T00 — session / Goal / binding / scope

Started a new Local Shell logical session in Goal mode before substantive work.

- logical session: `s_6c333621dee811dfafd23a62`;
- initial active run: `r_d892673b38cee5c433b80bb5`;
- Goal plan: `ef991ae5ad884c5897eca1549e7d8771`.

Read `00_RESEARCH_PROTOCOL.md` and decoded `tasks/G532.md` (UTF-8 BOM caused the generic file reader to initially label it binary).

The packet requests a mixed primitive-character theorem for the exact factorization `P_chi T1_chi`, retaining the induced `1/d` conductor weight, testing simultaneous large values, fourth/sixth moments, prime multiplicative energy, duality, amplification, and exceptional real characters. Required final protocol: only `outputs/G532`, preserve `TRACE.md+RESULT.md`, no Lean/lake, no push, freeze RESULT read-only, write `RESULT.sha256`, scope-validate, durable-complete.

The durable assignment was not yet printed by `child-status`, so I checked task creation date / current batch generation and bound the conventional current-generation ID:

```text
$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g532-260831 --session-id s_6c333621dee811dfafd23a62
```

which returned

```text
goldbach-g532-260831 session=s_6c333621dee811dfafd23a62
```

All writes made by G532 are under `outputs/G532/`.

## T01 — batch context and sibling separation

Read `tasks/BATCH_15_G522_G541_MANIFEST.md` and decoded the adjacent M1 packets G530, G531, G533.

The separation is important:

- G530: unary prime spectral variance;
- G531: exceptional-character projection inside the full covariance;
- **G532: positive bilinear prime-product character mean**;
- G533: signed determinant `ab-qr=N` route.

G532 therefore does not borrow a hypothetical G530 prime variance, does not declare the G531 exceptional projection solved, and does not use G533 signed determinant cancellation inside a positive square.

At two late checks, G530/G531/G533 had not yet returned RESULT files, so G532's verdict is independent of those siblings.

## T02 — project inputs read directly

Read in full:

- `synthesis/PARENT_ROUTE_224_M1_mesoscopic_conductor_and_determinant_frontier.md`;
- `synthesis/PARENT_ROUTE_207_M1_centered_covariance_critical_reduction.md`;
- G496 RESULT + TRACE;
- G511 RESULT;
- G512 RESULT + TRACE;
- G513 RESULT + TRACE;
- G514 RESULT + TRACE.

The relevant certified starting point is

\[
\mathcal E_{<K}
\asymp
\sum_{d<K}\frac{N^{o(1)}}d
\sum_{\chi\bmod d}^{*}
\left|\sum_{p,t_1}a_{p,t_1}\chi(pt_1)\right|^2,
\]
with exact induced local-coprimality corrections already proved lower order by G511/G512.

On one tensor packet,

\[
\sum_{p,t_1}a_{p,t_1}\chi(pt_1)=P_\chi T_\chi.
\]

The hostile limiting scale is

\[
Q=K^6,\quad P=K^4,\quad T_1=K^3,\quad X=K^7,
\]
with `K=N^(1/12-o(1))`.

## T03 — exact normalized theorem target

On a dyadic primitive conductor block `d~D`, set

\[
U_\chi=|P_\chi|/P,\qquad V_\chi=|T_\chi|/T_1.
\]

Because `X=PT1=QK`, the target

\[
\mathcal E_D\ll QX N^{o(1)}
\]
is equivalent to

\[
\sum_{d\sim D}\sum_{\chi}^{*}U_\chi^2V_\chi^2
\ll (D/K)N^{o(1)}.
\]

A single character contributes relative ratio

\[
(K/D)U_\chi^2V_\chi^2N^{o(1)}.
\]

Hence a necessary pointwise guardrail is

\[
U_\chi V_\chi\lesssim\sqrt{D/K}
\]
for every unprojected character at the N-power scale. Positive energy cannot cancel a bad character.

## T04 — direct large sieve and exact hostile gap

For `D=K^theta`, `0<theta<1`, the primitive large sieve on the semiprime coefficient gives

\[
\sum_{d\sim D}\sum_\chi^*|P_\chi T_\chi|^2
\ll (D^2+X)X N^{o(1)}
\ll X^2N^{o(1)}.
\]

After `1/D`, the ratio to `QX` is

\[
K/D=K^{1-\theta}=N^{(1-\theta)/12}.
\]

This is the exact all-separated wall to beat.

## T05 — fourth / sixth / fixed high moments

For fixed integer `r`, the r-fold prime product coefficient in `P_chi^r` has L2 energy

\[
\ll P^rN^{o(1)}
\]
by unique factorization / bounded permutation multiplicity. The primitive large sieve therefore gives

\[
\sum U_\chi^{2r}\ll N^{o(1)}.
\]
The same holds for `V_chi`.

At `r=2`, Cauchy between the two fourth moments gives exactly

\[
\sum|P_\chi|^2|T_\chi|^2\ll X^2N^{o(1)},
\]
so it reproduces the wall.

Sixth moments cannot improve it: Hölder either leaves a positive family-count exponent or interpolates back to lower moments. More generally no fixed separated moment carries a negative K-power. Prime multiplicative energy is already used at its diagonal N-power scale, so additional divisor-function refinements are only subpower/logarithmic.

## T06 — primary q-aspect large-values source

Independently inspected the current online draft

H. L. Montgomery and R. C. Vaughan, *Multiplicative Number Theory III*, Chapter 27, Theorem 27.15, equation (27.55).

The PDF was inspected both as extracted text and by page screenshot (printed pages 187--188). The theorem is genuinely q-aspect: it allows primitive characters of varying moduli `q_r<=Q` and gives

\[
\sum_{r\le R}|D(s_r,\chi_r)|^2
\ll NG+R^{2/3}N^{1/3}Q^{2/3}T^{1/3}G_2^{2/3}G^{1/3}\log QT.
\]

Their coefficient energies are defined in (27.38):

\[
G=\sum|a_n|^2,\qquad G_2=\sum d(n)|a_n|^2.
\]

For prime support both are the polynomial length up to `N^o(1)`. With one t-point per primitive character and constant t-range, a selected family with normalized size `w` satisfies

\[
R_L(w)\ll
\left(w^{-2}+D^2L^{-2}w^{-6}\right)N^{o(1)}.
\]

This derivation was checked directly from (27.55), not inferred from a secondary citation.

## T07 — why the Huxley sixth-power branch misses exactly the needed levels

A dangerous character has

\[
UV\gtrsim s:=\sqrt{D/K}=K^{(\theta-1)/2}.
\]
At power scale `U,V<=1`, so each factor is at least `s`.

For `P=K^4`, the ratio of the `w^-6` term to the `w^-2` term at `w=s` is

\[
(D^2/P^2)s^{-4}=K^{-6}.
\]
For `T1=K^3`, it is

\[
(D^2/T_1^2)s^{-4}=K^{-4}.
\]
These ratios decrease at larger levels.

Thus every dangerous level lies in the plain quadratic large-value branch. The q-aspect higher large-value term never activates where G532 needs a gain.

Only marginal bounds

\[
R_P(u)\ll u^{-2}N^{o(1)},\qquad R_T(v)\ll v^{-2}N^{o(1)}
\]
remain. The legal joint bound is their minimum, not their product. It lacks `D/K`.

## T08 — exact new simultaneous-large-values target

A dyadic `(u,v)` cell contributes

\[
(K/D)R_{P,T}(u,v)u^2v^2N^{o(1)}
\]
to the normalized energy. Therefore a clean sufficient theorem is

\[
R_{P,T}(u,v)
\ll (D/K)(uv)^{-2}N^{o(1)}
\]
on significant cells.

This identifies the missing input as a same-character **joint anti-bias theorem**. It is mathematically invalid to multiply marginal large-value counts as if `P_chi` and `T_chi` were independent random variables.

## T09 — duality and bilinear large-sieve test

Compressing `pt1` and dualizing simply recovers the semiprime large-sieve operator with norm `D^2+X`; its low-conductor term is the same `X^2/D`.

Standard bilinear character large-sieve forms give good L1 family bounds involving `(sqrt(P)+D)(sqrt(T1)+D)`, but converting an L1 bound to the positive square requires a supremum/second moment. Without a new pointwise prime-bias bound that conversion returns the same wall.

Thus duality is a coordinate change rather than a power saving for this positive object.

## T10 — power amplification and recent high-order-character sources

Checked:

- A. P. Mangerel, *Large sums of high-order characters*, JLMS 2024, DOI `10.1112/jlms.12841`;
- A. P. Mangerel and Y. You, *Large sums of high order characters II*, arXiv:2405.00544 (2024), especially Theorem 1.1.

Their results concern ordinary short character sums for one high-order character and averages over powers `chi^ell`, with order/iterated-log savings. They do not state a varying-conductor two-prime mixed theorem with fixed `D/K` power.

There is also a basic amplification obstruction: a polynomially small first Fourier coefficient of a distribution on roots of unity does not force higher Fourier coefficients to be large. The explicit unit-circle density `1+2u cos(theta)` has first coefficient `u<1/2` and higher coefficients zero. Thus `P_chi` being only polynomially biased does not algebraically force `P_{chi^j}` to be biased for many j. A number-theoretic theorem would be required.

The pretentious-large-sieve framework was also inspected. It removes a small exceptional list and gives gains in fixed logarithmic scale ratios. At the hostile fixed ratios `T1=d^3` and `P=d^4` (when `D=K`) these are fixed constants/logarithmic improvements, not `K^-eta`. The isolated exceptional characters remain live in a positive square.

## T11 — exceptional real character curve

For a primitive real character of conductor `d=K^theta` with real zero `beta=1-delta`, the explicit-formula worst bias gives

\[
U\asymp P^{-\delta}=K^{-4\delta},
\qquad
V\asymp T_1^{-\delta}=K^{-3\delta}.
\]
Thus

\[
\mathcal E_\chi/(QX)
\asymp K^{1-\theta-14\delta}N^{o(1)}.
\]
The single-character transition is exactly

\[
\delta=(1-\theta)/14.
\]

A classical nonexceptional zero-free width `delta~c/log D` changes the ratio only by `exp(-14c/theta)`, a constant. Landau--Page uniqueness concerns a much thinner very-near-one strip, so it cannot prove that every character dangerous for the G532 positive energy is the unique Page/Siegel character.

G532 therefore keeps the exceptional real direction explicit and refuses to detach it as a positive negligible error.

## T12 — conditional / stronger-input margins

At hostile top `D=K^theta`:

- G511 natural `T1` variance + trivial P gives ratio `K^(theta-2)`; at `theta=1` saves `K^-1=N^-1/12`.
- Natural P variance + trivial T1 gives ratio `K^(theta-3)`; at `theta=1` saves `K^-2=N^-1/6`.
- Under GRH on all relevant primitive L-functions, square-root prime twists on both factors give `E_D<<DX`, ratio `D/Q=K^(theta-6)`; at `theta=1` saves `K^-5=N^-5/12`.

These comparisons prove the desired scale is plausible but not supplied by current unconditional mixed inputs.

## T13 — exact arithmetic checker

Created only under task scope:

- `outputs/G532/checker.py`;
- `outputs/G532/checker.out`.

The checker uses exact `fractions.Fraction` arithmetic and verifies:

- wall exponent `1-theta`;
- Huxley higher-branch ratios `-6` and `-4`;
- unary variance margins `theta-2`, `theta-3`;
- GRH margin `theta-6`;
- real-zero threshold `(1-theta)/14`.

It ends with

```text
ALL G532 EXPONENT CHECKS PASSED
```

Finite calculation is corroboration only; all formulas are proved algebraically in RESULT.

## T14 — independent verdict before finalization

No unconditional theorem found among the requested mechanisms proves

\[
\sum_{d\sim D}\frac1d\sum_\chi^*|P_\chi T_\chi|^2
\ll QPT_1N^{o(1)}
\]
through the fixed-power region `D<K`.

The exact fixed-power deficit at hostile top is `K^(1-theta)`. The correct successor is a simultaneous same-character large-value/anti-pretentious theorem with an extra `D/K` factor, plus an explicit exceptional-real clause.

This is a theorem-interface sharpening, not a Goldbach proof and not a claim that the signed G514 determinant route fails.

## T15 — files before freeze

Before final freeze the G532-owned directory contains:

- `RESULT.md`;
- `TRACE.md`;
- `checker.py`;
- `checker.out`.

No Lean/lake command was run. No push was performed. No project file outside `outputs/G532/` was modified by this child.

## T16 — validation and RESULT freeze

The task-owned directory was scope-checked with `git status --short -- outputs/G532`; only the untracked G532 directory appears. Secret scan over `outputs/G532` returned no findings. The only whitespace matches were the deliberate Markdown two-space line breaks in RESULT/TRACE headers.

`checker.out` was normalized to UTF-8 and the exact-rational checker was rerun successfully.

The final RESULT was then hashed and frozen read-only:

```text
SHA-256 = 3E6221BC397B042CFAF39809DC36B0C996DBD464BBAA6DD0D887EF0E2585ED39
```

The required sidecar `outputs/G532/RESULT.sha256` contains

```text
3E6221BC397B042CFAF39809DC36B0C996DBD464BBAA6DD0D887EF0E2585ED39  RESULT.md
```

PowerShell reports `RESULT.md IsReadOnly=True`. RESULT.md is not modified after this freeze.

## T17 — durable completion

Ran LWS durable completion against the frozen RESULT reference. It returned:

```text
child_task_id: goldbach-g532-260831
durable_task_status: completed
generation: 0
protocol_revision: 1
legacy_task_state: COMPLETED
completion_ref: outputs/G532/RESULT.md#sha256=3E6221BC397B042CFAF39809DC36B0C996DBD464BBAA6DD0D887EF0E2585ED39
```

RESULT.md remained read-only and was not modified after the recorded hash. No Lean/lake command was run and no push was performed.

The Goal plan and logical session are completed after a final frozen-hash/scope check.
