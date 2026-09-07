# G1037 TRACE

Date: 2026-09-01
Durable child: `goldbach-g1037-260901`
Logical session: `s_b3018ab9218703a7a5560cd7`

## 0. Task and protocol

Read `tasks/G1037.md` and `00_RESEARCH_PROTOCOL.md` first.

Task objective: restore just enough of the pre-Stage-A discrete shell to retain the principal/identity resonance and nonidentity arithmetic states simultaneously, then test whether a centered relative-trace estimate can cancel the aggregate resonance without a separate identity-orbit bound.

Hard constraints obeyed:

- one fixed adversarial sufficiently large even `N`;
- no target averaging;
- exact one-count / Möbius-kappa-root-number chronology;
- no reuse of signs after positivity;
- no Lean/lake;
- no push;
- all writes under `outputs/G1037`.

The task is not STRICT BLIND.

## 1. Durable session

Started Local Shell durable logical session

` s_b3018ab9218703a7a5560cd7 `

in Goal mode and bound it to

`goldbach-g1037-260901`.

Goal plan:

1. read protocol/task and predecessor sources;
2. reconstruct the relevant pre-/post-Stage-A trace interface;
3. test centered relative-trace cancellations and no-go cases;
4. write/validate/freeze/hash/complete.

## 2. Dependency gate

Hash/read-only checks showed the following frozen positive inputs:

- G917: exact theorem-facing A0 shell and aggregate;
- G918: nonresonant Poisson/Ramanujan filter and resonant reconstruction of `A_E(c)`;
- G919: pre-Stage-A joint circle formulation and gauge rigidity;
- G974: post-Stage-A normalized spectral no-go / principal orbit reconstructs A0;
- G983: exact one-sided Poisson-Mellin principal block and primitive rank-one constant.

Exact checked hashes are recorded in RESULT.md.

G722 was also read for the frozen determinant-black-box power gaps.

At the dependency gate G1033--G1036 had no `RESULT.md` and were not used. G976 had a writable `RESULT.md` with no sidecar; it was seen as provisional comparison only and is not a premise of any G1037 proof.

No external analytic theorem is used positively in G1037.

## 3. First attempted architecture: ordinary principal-centered relative trace

Restored the discrete determinant

`a2*r1*p1 - a1*r2*p2 = c*n`

before the continuous giant-prime Stage-A shell, while retaining the actual Poisson factors, projectors, one-count and fixed-target phase.

Defined:

- `D_res(e,c)` = exact discrete resonant projector functional;
- `X(e,c)` = matching Stage-A unit-reference shell;
- `A_E(c) X(e,c)` = standard CRT principal/identity model.

Natural spectral centering:

`C(e,c) = D_res(e,c) - A_E(c) X(e,c)`.

Exact algebra immediately gives

`D_res - X = C + (A_E(c)-1) X`.

The compensation is precisely the G917 A0 layer. After aggregation:

`R_agg = C_agg + A0`.

Conclusion: a theorem proving `C_agg` small separately does not solve A0. It makes the remaining obstruction exactly A0. This is the key negative result.

## 4. Second attempted architecture: choose a different centering multiplier

For an arbitrary centering multiplier `M(e,c)`, checked

`D_res - X = (D_res-MX) + (M-1)X`.

Consequences:

- `M=A_E`: spectrally natural, compensation = A0;
- `M=1`: zero compensation, but first bracket is exactly the desired hard unit-centered theorem;
- intermediate `M`: only redistributes the same scalar.

Tried the aggregate idea of choosing `M` so that `sum(M-1)X=0`. This simply forces the centered term to equal the original unit-reference trace, so it encodes the target rather than proving it.

Conclusion: no state-independent gauge creates a free cancellation.

## 5. Third attempted architecture: center the actual Poisson coefficient

Checked frozen G983.

For the concrete G583 profile, the one-sided principal coefficient is nonzero:

`lambda sum_a hat w(e a lambda) -> - i log(2)/(2 pi e)`.

After exact primitive-gcd restoration the two-copy principal rank-one mass is

`3(log 2)^2/(2 pi^4 e^2) > 0`.

Therefore replacing the actual coefficient by a centered coefficient with zero principal projection changes the physical trace by a genuine main-order rank-one term. Restoring that term returns to the same principal resonance channel.

Conclusion: coefficient-centering is also a gauge change, not a free theorem.

## 6. Fourth attempted architecture: orientation cancellation

Used frozen G917/G918:

- `A_E(-c)=A_E(c)` in the relevant local convention;
- `X_{e,-c}=conj(X_{e,c})`.

Thus the pair contributes `2(A_E(c)-1) Re X_{e,c}`, not zero.

In the flat calibration `A_flat(c)>1` for all nonzero bounded `c`.

This does not prove a lower bound for A0, but it rules out a universal antisymmetric identity.

## 7. What remains logically possible

The only possible relative-trace mechanism is to retain identity and nonidentity **resonant** arithmetic states together and estimate the unit-reference difference directly:

`sum_{e,c} (D_res(e,c) - X(e,c))`.

This allows identity/nonidentity cancellation because it has not separated them by absolute values. But it is a genuinely new fixed-target signed theorem. It is not obtained from the standard principal-centered trace.

This was formulated as G1037-URT in RESULT.md.

## 8. Chronology audit

No sign was invented or reused:

- Route125 `kappa` is already `kappa(1)=1` on this packet;
- residual prime Möbius pair is `+1`;
- root-number phase was spent in the exact reciprocal reassembly and then paired with its conjugate;
- primitive-gcd Möbius signs are retained only where they are part of the exact pre-positive projector and are not credited after a positive norm.

## 9. Quantitative black-box check

No new literature theorem was imported.

Frozen G722 already establishes that the closest coefficient-uniform determinant/Kloosterman black boxes are power-supercritical at the physical geometry:

- direct determinant comparison: ratio `N^(39/40-beta+o(1))`;
- optimistic hard-prime grouping: ratio `N^(15/16-beta+o(1))`.

Frozen G974 establishes that after Stage A the normalized shell has no large spectral parameter. Therefore the successor theorem must be both pre-Stage-A and coefficient-specific.

## 10. Diagnostics

Created `outputs/G1037/CHECKER.py`.

It checks:

1. exact relative-trace centering identity;
2. arbitrary gauge invariance;
3. flat multiplier evenness/nonzero property;
4. Hermitian orientation gives `2 Re`;
5. G983 primitive rank-one constant is positive.

Output:

```text
PASS exact relative-trace gauge identity
PASS flat principal multiplier even/nonzero
PASS orientation pair = 2 Re, not antisymmetric cancellation
PASS G983 primitive rank-one principal mass positive
G1037 DIAGNOSTICS PASS
```

## 11. Final mathematical status

New proved content:

- exact pre-/post-centering relative-trace identity `R=C+A0`;
- arbitrary centering-gauge invariance;
- exact explanation of why principal centering or coefficient centering cannot erase A0;
- weakest sufficient unit-centered resonant relative-trace successor theorem.

Not proved:

- the unit-centered resonant relative-trace estimate itself;
- Stage-A A0 deletion;
- U1 closure;
- binary Goldbach.

Goldbach remains OPEN.

## Final continuation / pre-freeze validation (2026-09-02)

The resumed durable session cleaned two trailing-space lines in `RESULT.md` and two in `TRACE.md`; no mathematical content changed. UTF-8 validation reports no U+FFFD replacement characters and no trailing whitespace in task-owned text files. `CHECKER.py` reran successfully with all five diagnostics passing. Scoped Git status shows only the new `outputs/G1037/` tree, whose pre-freeze files are exactly `CHECKER.py`, `RESULT.md`, and `TRACE.md`. Local Shell `secret_scan` over `outputs/G1037/**` returned zero findings. `RESULT.md` is now final and will not be edited after the SHA-256/read-only freeze below.

## Durable completion

Final frozen `RESULT.md` SHA-256: `d331d7b0ef72336d20bcb3304d34a862e4ac0513cf8899f886387d0121fa7aef`. The sidecar matches the frozen bytes and `RESULT.md` remains read-only. Post-freeze `CHECKER.py` passed, exact task-owned file scope is `CHECKER.py`, `RESULT.md`, `RESULT.sha256`, `TRACE.md`, and the final Local Shell secret scan returned zero findings. LWS `child-complete goldbach-g1037-260901 --completion-ref sha256:d331d7b0ef72336d20bcb3304d34a862e4ac0513cf8899f886387d0121fa7aef --json` succeeded with `durable_task_status=completed`, `legacy_task_state=COMPLETED`, generation `0`, protocol revision `1`. No Lean/lake and no push were used.
