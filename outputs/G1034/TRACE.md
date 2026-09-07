# G1034 TRACE — hostile audit of Wave37 A0 reductions

Date: 2026-09-01
Durable child: `goldbach-g1034-260901`
Logical session: `s_d931220413a7b0a54bea40f0`

## T00 — protocol, task, durable bind

Read first:

- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- `tasks/G1034.md`, SHA-256 `cf634a4f4ab6f526c6cd9ee7007b226dabdcf82aae7eb4acb4207ecfcaa2d1b8`.

The task has no STRICT BLIND fence. It asks for a joint hostile audit of G975/G976/G977/G983, specifically zero-shift diagonalization, bounded-c resonance compression, actual Poisson/Mellin structure, no-go chronology, and one canonical A0 theorem target.

Started a new Local Shell logical session and Goal plan. Bound

`goldbach-g1034-260901`

to session `s_d931220413a7b0a54bea40f0`.

No Lean/lake. No push. Writes confined to `outputs/G1034`.

## T01 — sibling status gate

At the G1034 gate:

- G975 RESULT SHA `f79000edfff02925b535dc14628ff5d6c7db838188955aec64238e05f57dfbc7`, writable, no `RESULT.sha256`;
- G976 RESULT SHA `ee12242f4e99da5096673b89a164338aba649719a5fe11f8f445ed9abe4341f8`, writable, no `RESULT.sha256`;
- G977 RESULT SHA `42996d8deb8df6a6e3544e7dc465ec7bef8860f0655a4167074372e0f70ee3e5`, writable, no `RESULT.sha256`;
- G983 RESULT SHA `b6be3ceb68b55534c8dcdb04304331747acf30de120358cb4bfcdca995858e45`, read-only with matching sidecar.

Therefore G975/G976/G977 were read only as provisional planning evidence. Their exact subclaims promoted by G1034 were independently rebuilt from frozen ancestry. G983 was eligible as frozen positive evidence.

## T02 — frozen positive evidence gate

The following RESULT files were rehashed, found read-only, and matched their sidecars:

```text
6c99d57d7eeb1eb3a689a5eb508e13ea616acd435f92117d6c034875c983de1b  G583
4a875f7ad34a827c2451436e2abb7c22d1a8d25c1ea1e0c0dc94b078bc5e92f8  G703
4d5c8df2df3c075d5d605baad0d9c049ef6354c077aebaa74fba211da971e3f9  G819
09978d9eea25ba27de7dc1d2341d5ee3bd897ef0753dadae709b69cfb25a57fc  G820
41872d4e61b528732a67d4e585391f08aa72355f0ac96e10e726205477811028  G864
d597b9a3e2638f5a46bf08ef5c869e7d6b9977cfe46a353c6dc309fcc0e6f68f  G916
4e52a483670fe19f71d3daf0fd205dff35663a9dae828f9ff742f834ecd2c6d5  G917
073759980203f95656d3b1057ae08c170b79d8ef4a98c52ab7dd9a62ad7f2ad2  G918
2fa0624219a34d52103900431b7a78c30800d42eb1822131bf06410bf377b7da  G919
acb3adfe2179229c8f45fcd5327e8ae8a42aff401cd8d57a6c6a49208561f3e8  G924
3e025ea0dfd9508dc4530f0e25ff1b74fca7151eb1ffcecb767673954135430d  G974
b6be3ceb68b55534c8dcdb04304331747acf30de120358cb4bfcdca995858e45  G983
```

No new external analytic theorem was needed for G1034's positive synthesis. In particular, the provisional G975 comparison with recent Kloosterman bilinear literature was intentionally excluded from the promoted core. Thus no fresh external theorem/current-version claim enters the proof of G1034.

## T03 — literal A0 baseline from G917

Frozen G917 is the canonical starting point.

On one fixed strict U1 equality cell:

`Q0=N^(1/2), P=N^beta, H=P/Q0, R=H^2, G=Q0/R`.

The prime-residual literal A0 packet has

`q_i=r_i p_i ~ Q0`, `r_i~R` prime, `p_i~G`, `n~P` prime,

and exact nonzero shift

`h2 q1 - h1 q2 = k n`, with `0<|k|=O(1)`.

Set `e=(h1,h2)`, `h_i=e a_i`, `(a1,a2)=1`, `k=e c`. Then

`a2 r1 p1 - a1 r2 p2 = c n`.

The literal physical coefficient is

`C_i(h;q)=(F_i/q) hat W_i(hF_i/q)`.

The surviving pair phase is

`e(-N e c/(r1 r2 p1 p2))`.

The physical sign ledger at this point is exhausted:

- Route125 `kappa(1)=1`;
- prime-residual Möbius pair is `+1`;
- root number has already reconstructed the reciprocal kernel and paired with its conjugate.

The exact layer scalar is G917's `X_{e,c}` and the exact A0 aggregate is

`A0=sum_{e,c}(A_E(c)-1) X_{e,c}`.

This is the object every later representation must preserve.

## T04 — audit of provisional G975 zero shift

Independently checked the arithmetic lemma.

If an earlier opened energy contains zero shift

`h2 r1 p1 = h1 r2 p2`,

then on the strict pre-7/12 prime-residual scale one has after a fixed polylog collar

`r_i>|h_j|` and `p_i>|h_j| r_k`.

Primality forces first `p1=p2`, then `r1=r2`, then `h1=h2`.

Thus zero shift is exactly diagonal.

Critical scope repair: literal G917 A0 already assumes `0<|k|=O(1)`. Therefore the zero-shift lemma cleans a reopened pre-A0 energy but does not diagonalize A0 itself. Any parent synthesis saying “A0 is diagonal” from this lemma is incorrect.

## T05 — audit of provisional G976 finite resonance compression

Frozen G703 gives the conditioned odd-prime means

`m_p(0)=p^2/(p^2-1)` when `p not| c`,

`m_p(1)=p/(p-1)` when `p|c`.

Exact ratio:

`m_p(1)/m_p(0)=1+1/p`.

Let `alpha_E` be the generic baseline and `rad_E(c)` the product of unconditioned odd primes dividing bounded `c`. Then exactly

`A_E(c)=alpha_E prod_{p|rad_E(c)}(1+1/p)=alpha_E sum_{d|rad_E(c)}1/d`.

Define

`M_d=sum_{(e,c), d|c} X_{e,c}`.

Finite interchange gives

`A0=(alpha_E-1)M_1+alpha_E sum_{d>1} M_d/d`.

This is exact and was independently tested on arbitrary signed rational sample masses.

Because physical `c=O(1)`, the resonance vector has O(1) dimension. There is no coefficient-free asymptotic gain from a finite basis change.

Frozen G916 closes centered A1 with a fixed power. Frozen G918 deletes genuinely nonprincipal low material modes. Frozen G703 gives summable relative variance `2/(p^2(p-1))`. Therefore no growing local-fluctuation reservoir remains inside A0.

## T06 — canonical actual Poisson resonance

Frozen G864 supplies the universal theorem-facing material form.

For one oriented side and a same-scale smooth cell test `U`,

`P_{sigma,e,W}[U](s)=int_0^infty hat W(sigma e x) U(x,s) dx`.

The divisor state `d|a` has leading mass `1/d` times this same operator.

This is the correct general canonical resonance. The full two-sided coefficient identity `sum_h hat W(h/H)=0` is a constant-test identity and does not imply this operator vanishes.

Frozen G918 gives the exact Ramanujan resonance criterion: after `d|a`, a unit frequency modulo `D` is power-small unless `D|d`; if `D|d`, it is principal and yields the same `1/d` Archimedean main. These resonant states reconstruct `A_E(c)`.

No second use of this mechanism is legal in A0.

## T07 — audit of frozen G983 Mellin witness

G983's bare-profile identity is correct:

`lambda sum_{d|a} hat W(e a lambda) = -i/(2 pi e d) int W(t)dt/t + O_W(lambda)`.

For G583's concrete dyadic profile `w=chi(x)-chi(2x)`, direct telescoping gives

`int w(t)dt/t=log 2`.

Thus the bare one-sided mean is `-i log2/(2 pi e)`.

Opening the primitive gcd projector on two bare symmetric copies gives

`3(log 2)^2/(2 pi^4 e^2) + O(lambda log(1/lambda))`.

This is an exact and valuable no-go witness against a universal material-only positive contraction.

Scope repair: a generic Stage-A cell carries a same-scale factor `U(a/H,s)`. Its canonical main is the U-dependent operator from T06, not universally `-i log2/(2 pi e)`. The log2 value is the concrete G583 bare-profile / U=1 witness. G1034 does not promote it to a universal full-cell constant or a lower bound for the complete A0 scalar.

## T08 — audit of provisional G977 central-dual representation

The coherent determinant-Fourier calculation is consistent with frozen G974 and ordinary Poisson summation.

Write

`B_i(h)=H_i^-1 phi_i(h/H_i)`, with `phi_i=hat W_i U_i`.

Opening the determinant delta before separating copies gives

`int_R S_1(-t q2) conj(S_2(-t q1)) e(-t e c n) dt`, where

`S_i(theta)=sum_m hat phi_i(H_i(m-theta))`.

At the unavoidable central window, only `m=0` survives. Since `H Q0=P`, the change `u=Pt` yields a fixed Archimedean kernel

`P^-1 int hat phi_1(lambda_1 u) conj(hat phi_2(lambda_2 u)) e(-ec nu u) du`,

with all normalized parameters O(1).

There is no growing frequency and no structural zero.

Parseval gives one-copy positive energy

`sum_h |B_i(h)|^2 ~ H_i^-1 ||phi_i||_2^2`.

That is the existing Poisson normalization; calling it another H^-1 gain double-counts the same resource.

Thus the central-dual representation is mathematically useful, but a positive coefficient-only large sieve does not supply the missing log.

## T09 — Stage-A fixed-scale cross-check from frozen G974

Frozen G974 independently proves exact scale identities

`H R G=P`, `R^2 G^2=N`, `H Q0=P`.

After natural normalization:

- determinant shell is fixed compact;
- reciprocal phase is fixed compact;
- actual Poisson coefficient is H^-1 times a fixed smooth normalized function;
- continuous determinant Fourier dual is fixed bandwidth.

So the G977 central-kernel picture is not an artifact of its provisional derivation. It is the explicit material-coordinate version of the frozen G974 Stage-A spectral-neutrality theorem.

## T10 — consolidated no-go chronology

1. G916 A1 BV dispersion controls deviation from the local main; A0 is the main.
2. G918 nonprincipal Ramanujan/Poisson modes are small; resonant modes reconstruct A_E(c).
3. Full two-sided Poisson zero mean is destroyed as a cancellation identity by orientation and same-scale U.
4. Auxiliary primitive-gcd mu(d) is exact algebra before positivity. If restored positively, its sign cannot be reused.
5. Physical prime-residual Möbius pair, Route125 kappa, and root number provide no remaining A0 sign.
6. c <-> -c gives Hermitian conjugation, not antisymmetry.
7. G919/G974 show standard circle/spectral minor/off-diagonal control leaves the principal/identity orbit, which is A0.
8. G924 reverse Poisson returns exactly to `qb+nf=N`; it is a reassembly, not another sparsity gain.
9. G975 zero-shift diagonal only cleans an earlier k=0 energy; the nonzero determinant family remains.

These are method no-gos, not lower bounds for the actual signed A0 scalar.

## T11 — one canonical theorem target

The weakest direct theorem is not a per-c, per-d, or per-cell absolute estimate. It is the one scalar

`|(alpha_E-1) M_1 + alpha_E sum_{d>1} M_d/d| << Q0 P L^(-4-delta)`

for some fixed delta>0, with every M_d retaining the literal G917 physical shell measure, actual Poisson factors, one-count, prime families, fixed target phase, and every still-legal signed projector before positivity.

This is exactly G917.A0 in the finite principal-resonance basis. It is the canonical target recommended by G1034.

Equivalent/stronger architectures:

- G919/G974: earlier signed resonant-major / relative-trace theorem before CRT identity-orbit collapse, plus minor control;
- G924: stronger pre-Cauchy H^-1/2 theorem bypassing A0 and reaching beta<7/12;
- G975: sparse determinant restriction is a candidate analytic language for that stronger bypass, not a certified A0 theorem.

## T12 — diagnostics

Created `outputs/G1034/checker.py`, standard library only.

Passing output:

```text
G1034 HOSTILE DIAGNOSTICS PASS
zero_shift_cases 729
local_ratio_checks 5
resonance_transform_checks 8
scale_identity_checks 9
bare_rank_one_constant 0.007398483172640793
finite checks are diagnostic only
```

Checks:

- zero-shift prime-residual diagonal under explicit size guardrails;
- local mean ratio `1+1/p`;
- exact finite resonance-moment transform on arbitrary signed rational masses;
- U1 scale identities;
- bare G983 primitive rank-one constant algebra.

Finite checks are diagnostic only.

## T13 — final classification before freeze

- zero-shift diagonalization: **PASS with scope repair**;
- finite bounded-c resonance compression: **PASS exact**;
- actual Poisson principal operator: **PASS**;
- G983 bare Mellin/log2 witness: **PASS, non-universal-cell scope**;
- primitive bare rank-one constant: **PASS as method witness**;
- joint central-dual fixed-scale representation: **PASS structurally**;
- extra positive large-sieve/Parseval gain: **NO**;
- local variance / finite c-basis free logarithm: **NO**;
- root/Möbius/kappa/orientation free sign: **NO**;
- standard circle/spectral off-diagonal theorem alone: **NO**;
- canonical direct theorem: **OPEN**;
- A0/U1/Goldbach: **OPEN**.

No Lean/lake. No push.

## Final delivery seal

- Seal time: 2026-09-02T22:25:56+08:00
- Frozen RESULT SHA-256: FD31B84A8C1A3462DF9C14B1393AF0C3291C071EEFD794C6396B003CAEF5F8C0
- RESULT.md set ReadOnly before durable completion.
- RESULT.sha256 written from the frozen RESULT hash.
- Final checker/scope/UTF-8/whitespace/secret scan and durable completion follow this ledger.
- No Lean/lake. No push.

## Durable completion

- durable child: goldbach-g1034-260901
- durable_task_status: completed
- completion_ref: sha256:FD31B84A8C1A3462DF9C14B1393AF0C3291C071EEFD794C6396B003CAEF5F8C0
- legacy_task_state: COMPLETED
