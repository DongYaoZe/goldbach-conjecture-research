# G787 TRACE — M1 dual-resonance two-modulus spectral theorem attempt

Date: 2026-09-01
Logical session: `s_323896714e8fc511493f4180`
Write boundary: `outputs/G787/` only.

No Lean/lake. No push. Fixed adversarial even Goldbach target throughout. No target average used as a positive input.

## T00 — task and durable setup

Read directly:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G787.md`.

Started a Local Shell durable logical session and Goal plan for G787. The task is not STRICT BLIND. No sibling RESULT/TRACE was read; sibling task packets G784--G790 were read only to understand the current wave's intended separation of approaches.

Goal: start from G736's exact `nu` dual-resonance kernel, preserve both Möbius signs and both centered-semiprime structures, and test whether a vector-valued/two-modulus Kuznetsov, reciprocity, or modern bilinear-Kloosterman theorem can beat G736's exact separable square-root critical ledger by a fixed `K^{-delta}`.

## T01 — frozen G736 input

Read frozen `outputs/G736/RESULT.md` and TRACE.

Maintained exact favorable-coprime kernel:

```text
K_nu = e_{c1}(nu X1 inverse(q1 c2))
       e_{c2}(nu X2 inverse(q2 c1)),
X_i = a0 b_i - N0,
c1,c2 ~ Q,
|nu| << Q K^o(1).
```

All four physical structures remain live outside the kernel:

```text
mu(q1) mu(q2) beta_K^circ(b1) conj(beta_K^circ(b2)).
```

G736 frozen critical ledger:

```text
B0 = QK = R K K^o(1),
B0^-1 * K^-1 * R^-1 = B0^-2 K^o(1),
```

so separate square-root/L2 gains merely reconstruct the two physical delta densities and leave scale `A R K^2 N^o(1)`.

## T02 — exact inverse-Fourier Kloostermanization

Define

```text
S(a,n;c) = sum_{y mod c}^* e_c(a y + n inverse(y)).
```

For a unit `x mod c`, finite Fourier orthogonality gives exactly

```text
e_c(a inverse(x))
 = (1/c) sum_{n mod c} S(a,n;c) e_c(-n x).
```

Proof: expand `S`, swap sums, and use the complete `n`-sum to force `inverse(y)=x`.

Apply this independently with

```text
A1=nu X1, x1=q1 c2 mod c1,
A2=nu X2, x2=q2 c1 mod c2.
```

This produces the exact tensor lift

```text
K_nu = 1/(c1 c2) sum_{n1 mod c1} sum_{n2 mod c2}
       S(A1,n1;c1) S(A2,n2;c2)
       e_{c1}(-n1 q1 c2) e_{c2}(-n2 q2 c1).
```

No positive norm and no sign deletion has occurred.

Status: proved exact lemma.

## T03 — Parseval / no-compression identity

Changing variable `x=inverse(y)` shows that `S(a,n;c)` is the finite Fourier transform of

```text
f_a(x)=1_{(x,c)=1} e_c(a inverse(x)).
```

Therefore Parseval gives

```text
sum_{n mod c} |S(a,n;c)|^2 = c phi(c).
```

Normalized lift vector:

```text
sum_n |S(a,n;c)/c|^2 = phi(c)/c.
```

Tensor lift:

```text
sum_{n1,n2} |S(A1,n1;c1) S(A2,n2;c2)/(c1 c2)|^2
 = phi(c1) phi(c2)/(c1 c2).
```

Conclusion: Kloostermanization is an exact Fourier recoding with ambient L2 norm about one, not a source of extra cancellation. It introduces full Fourier vectors of lengths `c1,c2`.

Status: proved exact lemma.

## T04 — vector-valued Kuznetsov no-gain certificate

Abstracted the proposed “keep all arithmetic structures as vector coefficients” construction.

For Hilbert spaces and a bounded operator `T`,

```text
||T tensor I_V|| = ||T||.
```

For two independent transforms,

```text
||T1 tensor T2|| = ||T1|| ||T2||.
```

Thus simply promoting the scalar Kuznetsov/spectral-large-sieve transform to Hilbert-valued coefficients cannot improve the scalar operator norm, and two independent Kuznetsov transforms remain tensor/separable.

Combined with G736's frozen critical ledger, the architecture

```text
exact Kloosterman lift
 -> scalar/vector Kuznetsov in c1
 -> scalar/vector Kuznetsov in c2
 -> Cauchy/Parseval
```

cannot by formal vectorization alone produce a new fixed `K^-delta`.

This is a no-gain theorem only for the tensor/product architecture. It does not rule out a genuinely new correlated trace formula or restricted-subspace estimate.

## T05 — full Fourier conductor diagnosis

After the lift, the `c1` side contains weights

```text
W(c1/Q) e(-n1 q1 c2 / c1) S(A1,n1;c1).
```

At `q1,c2,c1 ~ Q`, derivatives of the cross phase in the modulus cost powers of `|n1|`; after unit-scale rescaling they cost powers roughly `|n1|Q`. But `n1` is a full residue-class variable modulo `c1`, with no decay supplied by the exact lift/Parseval identity.

Hence standard smooth-weight scalar Kuznetsov cannot simply treat the cross phase as a harmless test function with `N^o(1)` seminorms uniformly in all Fourier modes. Any useful transform must process this oscillation jointly with the opposite modulus/physical variables.

Status: interface/conductor diagnosis, not an impossibility theorem.

## T06 — zero-resonance obstruction

Set `nu=0`. Then both original reciprocal phases equal one:

```text
K_0 = 1.
```

G736 already established that `nu=0` is not the removed row diagonal and is not automatically deleted by support.

Therefore a theorem that promises a uniform fixed `K^-delta` on the complete `nu` packet cannot get that saving only from oscillation of the reciprocal/Kloosterman kernel: the kernel is flat on `nu=0`.

A successful route must either:

1. delete/cancel the `nu=0` slice using the live Möbius/centered-semiprime/one-count arithmetic, or
2. have a genuinely joint theorem in which those arithmetic structures participate in the spectral cancellation.

No lower bound on the zero-mode contribution is claimed.

## T07 — current primary-source search and direct audit

Direct web/primary-source audit focused on the strongest current Kloosterman tools likely to matter.

Preserved primary arXiv HTML under `outputs/G787/sources/`.

### Pascadi 2026

Read Alexandru Pascadi, *Non-Abelian Amplification and Bilinear Forms with Kloosterman Sums*, arXiv:2511.08445 and the published GAFA page.

The current theorem gives fixed-modulus Type-II power savings for

```text
sum_m sum_n alpha_m beta_n S(a m,n;c)
```

with two arbitrary arrays; the published general square-root regime has a small fixed power saving. A modulus-average corollary still places absolute values around each fixed-modulus bilinear form.

No direct G787 attachment: two moving moduli, product of two Kloosterman sums, cross Fourier phases, full `n_i` vectors, non-unit first entries possible, and four physical arithmetic structures all remain live.

### Milićević--Qin--Wu 2025

Read Djordje Milićević, Xinhua Qin, Xiaosheng Wu, *Bilinear forms with Kloosterman sums and moments of twisted L-functions*, arXiv:2511.07550.

Theorem 1.1 treats one fixed arbitrary modulus and two coefficient arrays in a normalized Kloosterman bilinear form. The proof architecture explicitly Cauchy--Schwarz's one coefficient family before complete-sum analysis.

No direct two-modulus/four-slot attachment.

### Blomer--Risager--Shparlinski 2025

Read Valentin Blomer, Morten S. Risager, Igor E. Shparlinski, *Triple sums of Kloosterman sums and the discrepancy of modular inverses*, arXiv:2411.17823 / JLMS 2025.

Theorem 1.3 bounds a positive second moment over a Kloosterman-frequency variable of a one-modulus sum using Kuznetsov and the spectral large sieve. This is relevant evidence that modulus/frequency interactions can be strong, but the theorem already takes a positive second moment and has only one modulus family; mapping G787 into it would norm away the opposite physical side.

No positive external theorem was imported into the G787 bound. These sources are interface/no-match evidence only.

## T08 — sharper successor theorem

The missing theorem is now formulated as a restricted physical-subspace improvement rather than generic vectorization.

Let `P_phys` be the subspace generated by actual M1 tensors

```text
mu(q1) mu(q2) beta_K^circ(b1) conj(beta_K^circ(b2)) H_X(c1,c2,nu)
```

inside the full tensor Kloosterman/Fourier space.

Need:

```text
nonzero nu:
  operator norm on P_phys <= K^-delta times ambient tensor large-sieve norm,

nu=0:
  separate arithmetic deletion/cancellation <= A R K^(2-delta0) N^o(1).
```

This explicitly avoids the false hope that `T tensor I` has a smaller norm than `T`.

Status: open theorem target.

## T09 — diagnostics

Created stdlib-only `CHECKER.py` and recorded `checker.txt`.

Output:

```text
ALL G787 DIAGNOSTIC CHECKS PASSED
inverse_fourier_kloosterman_checks 418
kloosterman_parseval_checks 156
two_modulus_tensor_lift_checks 177
```

Finite checks are diagnostic only.

## T10 — provenance hashes before final validation

```text
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
2e356ebb72154ab381ef4e559853c47251862082391a470087fc71c1ba0cf486  tasks/G787.md
c2f245649a32b28e94f8e1ff2ea04996bd4be29c37df6d23548396901512fbd8  outputs/G736/RESULT.md
8c1f986dd134a5890daceef288cd9d48b4678dabe3b05358c3846e733ab5e9ed  sources/pascadi_2511.08445.html
bd818f7e83f856a714d6eeecdf560ca110164a01e3cc777882415a38ae087c0b  sources/milicevic_qin_wu_2511.07550.html
15a18f083de9cd50251a9ef63be859d7fb68008e1d4d3e169150467741db1bb6  sources/blomer_risager_shparlinski_2411.17823.html
```

Mathematical verdict fixed before freeze: exact spectral/Kloosterman lift and a rigorous tensor/vectorization no-gain certificate, but no joint fixed-power theorem. M1 OPEN. Goldbach OPEN.

## T11 — freeze and validation

Final pre-completion checks passed:

- `CHECKER.py`: PASS with the recorded counts;
- owned RESULT/TRACE/checker text: UTF-8, zero replacement characters, zero trailing spaces/tabs (validated with Python line-ending-safe checks);
- scoped `git diff --check -- outputs/G787`: clean;
- scoped status: only the owned new `outputs/G787/` tree;
- secret scan over `outputs/G787/**`: zero findings;
- no Lean/lake; no push/reset/rebase/clean.

`RESULT.md` was frozen read-only. Final SHA-256:

`96b7be3f8517327346416b2bf64b454f383365e78da99cd7e8782abcee6a932b`

`RESULT.sha256` contains the same digest. RESULT is not modified after this checkpoint.

## T12 — durable completion

Bound the authoritative LWS child

`goldbach-g787-260901 -> s_323896714e8fc511493f4180`

and executed official durable completion with frozen RESULT reference

`sha256:96b7be3f8517327346416b2bf64b454f383365e78da99cd7e8782abcee6a932b`.

LWS returned:

```text
child_task_id=goldbach-g787-260901
durable_task_status=completed
generation=0
protocol_revision=1
legacy_task_state=COMPLETED
completion_ref=sha256:96b7be3f8517327346416b2bf64b454f383365e78da99cd7e8782abcee6a932b
```

The frozen RESULT was not modified. The mathematical verdict remains unchanged: exact two-modulus Kloostermanization and tensor/vectorization no-gain certificate, but no complete fixed `K^{-delta}` gain. M1 OPEN. Goldbach OPEN.
