# G780 TRACE

Date: 2026-09-01
Durable child: `goldbach-g780-260901`
Logical session: `s_32f9812165584b6be67daf3b`

## T00 — durable setup

Started a fresh Local Shell logical Goal session `s_32f9812165584b6be67daf3b`.

The first adjacent-batch guess `goldbach-g780-260831` was rejected by LWS as unknown. The date-correct persisted dispatch id `goldbach-g780-260901` bound successfully:

```text
goldbach-g780-260901 session=s_32f9812165584b6be67daf3b
```

No project file was mutated by the failed bind.

## T01 — task/protocol read

Read:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G780.md`.

Acceptance target: compute the unary-theta main term with the actual physical Liouville/localizer coefficient; seek a signed counterterm/centering identity; test a fixed-log gain for the cusp/continuous complement. No target averaging, no sign reuse after positivity, no Lean/lake, no push, writes only under `outputs/G780`.

## T02 — certified inputs

Read hostile-certified Route368 and frozen G728.

Route368 supplies

```text
P=akgh
M=XY'
C_-=c2-Ps
Delta=C_-^2-4PM=z^2
z=kgX-ahY'
```

G728 supplies the unary-theta obstruction, the exact physical packet

```text
lambda(M)lambda(M+c2*s) * sum_{z^2=Delta, legal} W_phys(...,z)
```

and the guardrail that projecting away theta without compensating its physical coefficient changes the target quantity.

## T03 — physical coefficient reconstruction

Read frozen/certified G647 and the H4 lineage needed to recover what `W_phys` means.

The punctured-tau mean-square kernel contains

```text
W_t * conjugate(W_{t+r})
* integral_{I_tau} Fhat_{m_t}(tau) conjugate(Fhat_{m_{t+r}}(tau))
  exp(i*tau*(zeta_t-zeta_{t+r})) dtau
```

with both endpoint squarefree/target/support/one-count selectors. Outer kappa/orientation/root-number factors remain in the physical coefficient. No free auxiliary sign sequence was substituted.

## T04 — root reconstruction audit

Read frozen hostile G715's converse repair. On physical support it explicitly uses `(X,ah)=1`.

The shifted endpoint selector gives the symmetric `(Y',kg)=1`:

- `(k,n')=1`, `n'=hY'` imply `(k,Y')=1`;
- shifted same-endpoint `(E',n')=1`, `E'=gX'` imply `(g,Y')=1`.

Also `(a,k)=(a,g)=(k,h)=(g,h)=1`, hence `(kg,ah)=1`.

## T05 — new orientation lemma

For the physical root,

```text
C_-+z=2kgX
C_--z=2ahY'
```

The opposite algebraic sign reconstructs

```text
X_-  = ahY'/(kg)
Y'_- = kgX/(ah).
```

If both are integral, coprimality forces `kg=ah=1`, hence `a=k=g=h=1`.

The same argument with `z=0` gives the same all-one restriction.

This proves that generic physical root support is oriented rather than a legal `+/-` pair.

Classification: new exact lemma; no analytic theorem used.

## T06 — finite diagnostic

Created `outputs/G780/CHECKER.py` and enumerated small squarefree primitive packets retaining the key inherited gcd selectors.

Output:

```text
physical_cases=17935
opposite_root_integral=193
opposite_root_legal=193
counterexamples_to_only_akgh1=0
orientation_lemma_diagnostic=PASS
```

All simultaneously legal opposite-root examples were on `a=k=g=h=1`. Diagnostic only.

## T07 — theta main coefficient

For each outer physical state define

```text
A_omega(z)=1_legal(z) W_phys(omega,z).
```

Because the Liouville sign is independent of the root sign, the exact arithmetic exceptional square coefficient is

```text
T_omega=lambda(M)lambda(M+c2*s)
        * (A_omega(z0)+A_omega(-z0))
```

for `Delta=z0^2>0`, with a single term at `z0=0`.

By T05, a nondegenerate state has only one legal sign, so this equals the full physical coefficient on that oriented root. Therefore root parity cannot make the theta coefficient small.

## T08 — direct primary-source read

Read directly the cached primary TeX of Louvel, *The first moment of Salié sums*, arXiv:1107.5282v2, SHA-256

`ef93ce1d375e7f7ea3765f2717b8c30a0a1e4d44d8e15327c06a57c023f7b2ce`.

Verified from the primary source:

- the modular root sum definition;
- exact relation to Salié sums;
- Corollary 1.2 first moment `main * C + O(C^(3/4+eps))`;
- square case has nonzero main term, with the basic `ell=1` constant `8/pi^2` (also confirmed by the source's numerical example);
- the exceptional `3/16` mechanism and unary-theta basis.

The cached TeX's displayed general `C(m,ell)` line contains an apparent extra `X` typographical artifact in the case expression; G780 avoids relying on that malformed general display and uses the unambiguous first-moment statement plus the `ell=1` constant confirmed elsewhere in the same source.

## T09 — exact centering test

An exact spectral decomposition may always retain

```text
H = M_theta + H_perp_theta.
```

This is bookkeeping, not deletion. The original H4 quantity is recovered only after `M_theta` is restored.

Tested the proposed root-parity compensation:

- generic state: `-z` is not a physical root, so there is no pair to cancel;
- all-one exceptional face: the Liouville sign is unchanged and no inherited kappa/root-number/localizer rule gives a forced minus sign.

Therefore no exact physical `+z/-z` counterterm exists.

No different already-present physical diagonal/main term matching `-M_theta` was found.

## T10 — remainder test

Louvel gives a positive comparison result. At fixed square `m` and basic mode `ell=1`, after subtracting the explicit `(8/pi^2)C` theta main from the auxiliary modulus first moment, the remainder is `O_m,eps(C^(3/4+eps))`. Thus the fixed-index post-theta spectrum gains a power.

This does not attach to the complete H4 aggregate:

1. Route368 has no independent free root/Kuznetsov modulus average.
2. H4 spectral indices, levels/root characteristics and physical coefficients move with the physical state.
3. Louvel's error constants depend on fixed indices.
4. G728's certified modern Kuznetsov audit requires all exceptional theta variants to be removed before applying strong remainder estimates.
5. `M_theta` itself retains the hard two-Liouville covariance.

Hence no physical fixed-log theorem is proved for either the theta term or the complete transformed remainder.

## T11 — post-analysis comparison

Read frozen G727 only after the main G780 orientation/centering analysis. It is comparison evidence, not a premise. Its exact delta-Salié transform independently finds that individual Salié square-root cancellation is normalization-neutral and that the physical linked coefficient remains the obstacle. This is compatible with G780 but is not used to prove the orientation lemma or main classification.

## T12 — classification before freeze

- Route368 discriminant coordinate: hostile-certified input.
- G728 theta obstruction: frozen/hash-validated input.
- physical coefficient reconstruction: certified input.
- opposite-root orientation lemma: new proved_lemma.
- finite checker: PASS, diagnostic only.
- exact theta arithmetic coefficient: proved interface identity.
- Louvel fixed-index theta main/remainder: primary literature.
- physical root-parity compensation: refuted generically.
- exact full theta projector subtraction: legal bookkeeping only.
- small physical theta term: OPEN.
- complete moving H4 cusp/continuous fixed-log estimate: OPEN.
- H4: OPEN.
- Goldbach: OPEN.

No target averaging is introduced into any H4 claim. No Lean/lake. No push.

## T13 — input hashes

```text
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
8511117c79809e1a6e9a261a9e5347d7aff01917e77ed49a1eea2ebfa91fbb61  tasks/G780.md
4040c408aead0fc5fd4fca96931f0104bc49982da4f8708699b4c2a0a899e105  synthesis/PARENT_ROUTE_368_hostile_certified_H4_quadratic_discriminant_coordinate.md
fbe31969e3acf5f119b13d040cf19304efe314225312d748a7309736854a7eec  outputs/G728/RESULT.md
4d88f10bf5e6268e0f63c38baa7d038935fbc772b26ad41493af535121ee1f9f  outputs/G715/RESULT.md
b8e386ca3ad1c1644e97aa4ce9c7d4a1ef0b451792cbee59b96f83b38b271963  outputs/G685/RESULT.md
0ebdfd066249c817a8a0d604bc82edad2061eb19c4256133d3fcf8f1aa2a1b7b  outputs/G647/RESULT.md
ef93ce1d375e7f7ea3765f2717b8c30a0a1e4d44d8e15327c06a57c023f7b2ce  outputs/G728/sources/louvel_src/SalieSums.tex
4bf36a931dcb4b8b6f7579bfc1f749a8f815386bf70ae12c108ffe9cf2bcdf60  outputs/G727/RESULT.md [comparison only]
```

## T14 — finalization pending

Run CHECKER, trailing-whitespace check, `git diff --check`, task-scoped secret scan, verify all writes remain under `outputs/G780`, freeze RESULT read-only, hash frozen bytes, then durable-complete with the file hash completion reference.



## T15 — freeze, integrity and durable completion

Pre-freeze/final gates:

- `CHECKER.py`: PASS (`physical_cases=17935`, zero counterexamples to the orientation lemma);
- `python -m py_compile outputs/G780/CHECKER.py`: PASS; transient `__pycache__` removed;
- task-authored trailing-whitespace findings: `0`;
- `git diff --check -- outputs/G780`: exit `0`;
- task-scoped Local Shell secret scan: zero findings;
- task writes are confined to `outputs/G780`;
- no Lean/lake and no push.

`RESULT.md` was set read-only and then hashed from the frozen bytes. It was not modified afterward.

Frozen SHA-256:

`6f7591d3bc152e12a28cab769496471ab4d630b76e09652dcdf333bd0574de54`.

Stored in `outputs/G780/RESULT.sha256`.

Official durable completion succeeded:

```text
child_task_id=goldbach-g780-260901
durable_task_status=completed
generation=0
protocol_revision=1
legacy_task_state=COMPLETED
completion_ref=file:outputs/G780/RESULT.md#sha256=6f7591d3bc152e12a28cab769496471ab4d630b76e09652dcdf333bd0574de54
```

H4 remains OPEN. Binary Goldbach remains OPEN.
