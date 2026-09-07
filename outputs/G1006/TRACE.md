# G1006 TRACE — physical determinant-slice energy deficit for H4

Date: 2026-09-01  
Task: `tasks/G1006.md`  
Durable child: `goldbach-g1006-260901`  
Logical session: `s_d6e04e1ed94f2221cb6c9604`

## T01 — task/protocol gate and durable binding

Read `00_RESEARCH_PROTOCOL.md` and `tasks/G1006.md` first.

Retained guardrails:

- one fixed adversarial sufficiently large even Goldbach target;
- no target averaging as a substitute for a pointwise theorem;
- exact physical one-count and Möbius/kappa/root-number chronology;
- no sign reuse after positivity;
- distinguish exact algebra, frozen project input, literature, candidate reasoning and finite diagnostics;
- no Lean/lake;
- no push;
- write only under `outputs/G1006`;
- self-contained RESULT/TRACE, validation, hash, secret scan, durable completion.

Started logical session `s_d6e04e1ed94f2221cb6c9604`, installed a Goal plan, and bound

```text
goldbach-g1006-260901 -> s_d6e04e1ed94f2221cb6c9604
```

using the LWS child binding command.

## T02 — predecessor reconstruction

Read frozen G946 in full. Its exact physical normalization is

```text
M_h = sum_{slice h} |z_x|
C_h = sum_{slice h} z_x
Q_phys = sum_h |C_h|^2/M_h
|sum_x z_x|^2 <= M Q_phys
Q_phys <= M.
```

G946 proves that fixed C4 determinant is the one-dimensional physical slice `u=t+h`, removes the ambient coefficient-box Cauchy loss, and leaves the fixed-log estimate

```text
Q_phys << M (log N)^(-2 delta)
```

open. Its literal square contains eight Möbius signs off the diagonal.

Read the relevant frozen structural dependencies:

- G836: exact C4 swapped-target representation and affine forms;
- G647: exact physical Fourier-overlap kernel and fixed-target affine-correlation interface;
- G884: ambient normalization barrier/common-factor completion warning;
- G885: positive Gram geometry is not arithmetic cancellation.

Also inspected G943/G945/G947/G948 for branch context and only the **task packets** G999--G1005 for Wave37 partitioning. No unfinished G1003/G1004/G1005 RESULT was used.

## T03 — dependency hash gate

Current local hashes/read-only checks:

```text
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
523fb2b7e3110da79d6a047ad123ba4ffca43d600ca1bb001bb7d1bd6cb8a41d  tasks/G1006.md
7092ebf126929be91074d7061a58f717dcef5b1e0d154b4dd3d7bdb94bdb16f6  outputs/G946/RESULT.md  readonly, stored hash matched
584933a5d4bffcf3143151f40d6cc53a30b77f2a960fcdd92b5d9338c6764e61  outputs/G836/RESULT.md  readonly, stored hash matched
0ebdfd066249c817a8a0d604bc82edad2061eb19c4256133d3fcf8f1aa2a1b7b  outputs/G647/RESULT.md  readonly, stored hash matched
c7357c9ca7913102f26e1dcc4796ed1646c02e45d66518d7cb6dfaa37e789c49  outputs/G884/RESULT.md  readonly, stored hash matched
6dc6e32c27c72abc02fa7e762165662afc12f8b802ef39ddef6a3dfcc161b449  outputs/G885/RESULT.md  readonly, stored hash matched
```

A first PowerShell hash command failed only because `Join-Path` was given an empty parent path for the root protocol file; the corrected command completed the intended gate. No mathematical result depended on the failed command.

An attempted `rg` content search also failed because `rg` is not installed in the worker environment; a controlled Python text scan was used instead.

## T04 — exact actual-C4 notation

On one fixed cleaned C4 outer state, frozen G836 gives endpoint sequences

```text
F(t) = mu(A_t) mu(C_t)
G(u) = mu(B_u) mu(D_u)
```

with

```text
A_t = A0 + beta*q*t
C_t = C0 - alpha*p*t
B_u = B0 + beta*p*u
D_u = D0 - alpha*q*u
```

and fixed-target equations

```text
alpha*p*A_t + beta*q*C_t = c2
alpha*q*B_u + beta*p*D_u = c2.
```

The physical determinant slice is `u=t+h`. Write the literal slice contribution, with zero extension for illegal physical tuples, as

```text
C_h = sum_t F(t) G(t+h) K_h(t).
```

`K_h(t)` is not replaced by a free bounded sequence. It retains all exact physical support, one-count, kappa/root-number/orientation and Fourier/localizer coefficients.

## T05 — new shared-displacement identity

Expand

```text
Q_phys = sum_h 1/M_h sum_{t,t'} F(t)F(t')G(t+h)G(t'+h)
         * K_h(t) conjugate(K_h(t')).
```

Set

```text
r = t' - t
nu = t + h.
```

Then

```text
t' = t+r
u+r = t'+h
h = nu-t.
```

Therefore exactly

```text
Q_phys = sum_r sum_{t,nu} A_r(t) B_r(nu) W_r(t,nu)
A_r(t) = F(t)F(t+r)
B_r(nu) = G(nu)G(nu+r)
W_r(t,nu) = K_{nu-t}(t) conjugate(K_{nu-t}(t+r))/M_{nu-t}.
```

This is a bijective change of indices on the zero-extended physical lattice. No ambient coefficient set is introduced and the physical one-count is preserved.

Interpretation: the nominal eight-Möbius square is a common-displacement bilinear form between **two four-Möbius endpoint autocorrelation fields**. The same `r` drives both.

Status: `proved_lemma / new G1006 exact factorization`.

## T06 — actual weighted diagonal correction

The `r=0` term is

```text
D_phys = sum_h sum_t |K_h(t)|^2 / M_h.
```

Define

```text
nu_eff(h) = M_h^2 / sum_t |K_h(t)|^2.
```

Then exactly

```text
D_phys = sum_h M_h / nu_eff(h).
```

This exposed an important limitation of G946's unit-weight diagonal discussion. In a flat length-`J` slice, `nu_eff=J` and the diagonal is thin. In a slice concentrated on one coefficient, `nu_eff=1` and the diagonal equals the full slice mass.

This does **not** lower-bound `Q_phys` because signed off-diagonal terms can cancel the positive expansion diagonal inside `|C_h|^2`. It does mean that any proof taking absolute values of the off-diagonal, or applying a positive operator norm before sign cancellation, needs a physical diffuseness bound first.

Status: `proved_lemma / new actual-measure gate`.

## T07 — flat cyclic Fourier/U2 model

To understand the strongest favorable interpretation, considered the exact cyclic model on `Z/JZ` with

```text
K_h(t)=1
M_h=J
M=J^2.
```

For

```text
C_h = sum_t F(t)G(t+h)
```

and unnormalized DFT, Fourier transformation in `h` gives

```text
C_hat(xi)=F_hat(-xi) G_hat(xi).
```

Parseval yields exactly

```text
Q_flat = J^(-2) sum_xi |F_hat(-xi)|^2 |G_hat(xi)|^2.
```

Therefore

```text
sup_xi |F_hat(xi)| <= J L^(-delta)
```

is sufficient for

```text
Q_flat <= J^2 L^(-2 delta).
```

This shows that in a genuinely flat/separable slice geometry the eight-sign energy becomes a `U^2`/spectral-flatness problem for one endpoint sequence.

But frozen G836 turns that endpoint Fourier coefficient into

```text
sum_t mu(A0+beta*q*t) mu(C0-alpha*p*t) V(t) e(theta*t),
```

a fixed-target twisted two-Möbius affine correlation with growing physical coefficients. At `theta=0` the hard fixed-target correlation remains. The actual `K_h(t)` is also not proved translation invariant or separable.

Status: Fourier identity `proved_lemma / comparison model`; transfer to actual packet `OPEN`.

## T08 — physical kernel audit

Inspected the exact kernel provenance in frozen G647/G685/G729/G836.

G647 writes the punctured Fourier-overlap kernel as

```text
W_t conjugate(W_t') * integral_I tau
  Fhat_{m_t}(tau) conjugate(Fhat_{m_t'}(tau))
  exp(i tau(z_t-z_t')) d tau.
```

G685 explicitly warns that `W_phys` is the actual pullback of smooth/log factors, target selectors, root-number/kappa data and the punctured Fourier-overlap kernel; it is not a free bounded sequence.

G729 says the fixed-reflection arithmetic sign has Toeplitz/autocorrelation form but the physical kernel need not be translation invariant.

Therefore G1006 did not insert an unproved low-rank or convolution model for `K_h(t)`.

## T09 — current literature comparison

Because G1006's flat model exposes an endpoint spectral problem, checked current primary arXiv records for the obvious averaged-Chowla near match.

Comparison-only sources:

- Matomäki--Radziwiłł--Tao, arXiv:1503.05121, *An averaged form of Chowla's conjecture*: the main displayed result averages the absolute Liouville correlation over complete shift tuples.
- Siddarth Menon, arXiv:2607.15574, *Improved bounds for multiplicative functions in almost all short intervals*, submitted 2026-07-17: the current abstract states an improved bound for the averaged Chowla conjecture of MRT.

Neither is used positively. The actual endpoint sequence is a product of two Möbius values on linked growing affine forms, is not multiplicative in the parameter `t`, has a prescribed adversarial target, and is coupled to the physical nonseparable kernel. Thus complete-shift averaged Chowla does not attach directly.

No new external theorem is used positively in G1006, so no new source theorem is promoted beyond printed hypotheses.

## T10 — exploratory finite arithmetic diagnostics

Before freezing the exact formulation, ran two finite exploratory diagnostics. These are **not proof evidence**.

### Small C4 toy packets

Enumerated 45,568 simplified exact squarefree/coprime C4 toy cases. Very sparse packets can have

```text
Q/M = 1
```

even after removing the zero-determinant slice, mainly because many surviving slices contain only one or a few legal points. Across the sampled nonzero slices, the median `Q/M` was about `0.54` and the 99th percentile reached `1`.

This warned against inferring an actual-measure deficit from geometry/cardinality alone.

### Larger unweighted p=q=1 toy line

For a simplified unweighted `p=q=1` target-line model, the observed nonzero-slice energy ratios were

```text
c2=2000   Q/M ≈ 0.02257
c2=5000   Q/M ≈ 0.009375
c2=10000  Q/M ≈ 0.004546
c2=20000  Q/M ≈ 0.002297
```

and remained of the same qualitative order after restricting to outer/macroscopic shift portions.

This is compatible with a diffusive/U2 picture in a favorable model, but no asymptotic claim is made and the true physical coefficient is not this model.

An attempted extension of this quick toy script to arbitrary `(alpha,beta)` used an oversimplified `s` mapping and produced empty cases; those outputs were discarded and are not used anywhere in RESULT.

## T11 — exact diagnostic checker

Created `outputs/G1006/checker.py` and ran it successfully.

Output:

```text
PASS shared-displacement exact energy identity cases=13
PASS weighted diagonal participation-ratio identity and concentration extremes
PASS cyclic flat-slice Fourier/U2 energy identity and one-sided spectral-cap bound
PASS endpoint affine target-line invariant cases=2365
ALL_G1006_DIAGNOSTIC_CHECKS_PASSED
```

The checker is stdlib-only. It verifies algebraic identities, not the unresolved asymptotic energy theorem.

## T12 — sharpened successor theorem

The direct actual-measure successor is now split into two gates for a simple absolute off-diagonal strategy.

### Gate D

```text
D_phys << M L^(-2 delta_D)
```

from a literal physical slice diffuseness/participation theorem.

### Gate O

```text
|sum_{r != 0} sum_{t,nu} A_r(t) B_r(nu) W_r(t,nu)|
    << M L^(-2 delta_O)
```

with the actual physical `W_r` and fixed adversarial target.

Together these imply the required energy deficit. A more delicate theorem could instead control the signed total `D_phys + offdiag` directly and would not need Gate D separately.

The flat model suggests a possible spectral route, but it would additionally require a source-legal way to reduce the actual physical kernel to controlled Fourier atoms; no such decomposition is proved here.

## T13 — mathematical status before freeze

```text
G946 ambient-box normalization loss: REMAINS REMOVED
shared-displacement factorization: PROVED / NEW
actual weighted diagonal participation identity: PROVED / NEW
flat cyclic Fourier/U2 identity: PROVED / MODEL
actual physical diffuseness Gate D: OPEN
actual shared-displacement covariance Gate O: OPEN
fixed-log physical determinant-slice energy deficit: NOT PROVED
H4: OPEN
binary Goldbach: OPEN
```

No target averaging. No Lean/lake. No push. All writes remain under `outputs/G1006`.

## T14 — validation/freeze record

Pre-freeze validation completed successfully:

```text
checker.py: ALL_G1006_DIAGNOSTIC_CHECKS_PASSED
git diff --check -- outputs/G1006: PASS
secret scan outputs/G1006: 0 findings
pre-freeze RESULT.md SHA-256:
20339ae61b4f69a0e8d9b88c728d63b23daf3a199df1d9d0d2d23a732213cb0d
```

The final completion sequence wrote `RESULT.sha256` in the predecessor convention, set `RESULT.md` read-only, and rechecked the stored hash against the frozen file.

Final frozen state:

```text
RESULT.md SHA-256 = 20339ae61b4f69a0e8d9b88c728d63b23daf3a199df1d9d0d2d23a732213cb0d
RESULT.md IsReadOnly = True
owned files = checker.py, RESULT.md, RESULT.sha256, TRACE.md
git status --porcelain -- outputs/G1006 = ?? outputs/G1006/
git diff --check -- outputs/G1006 = PASS
post-freeze secret scan = 0 findings
```

Durable completion command returned:

```text
child_task_id = goldbach-g1006-260901
durable_task_status = completed
legacy_task_state = COMPLETED
completion_ref = sha256:20339ae61b4f69a0e8d9b88c728d63b23daf3a199df1d9d0d2d23a732213cb0d
```

No edit to frozen `RESULT.md` occurred after hashing.
