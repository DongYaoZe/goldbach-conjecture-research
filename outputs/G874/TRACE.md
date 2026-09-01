# G874 TRACE

Date: 2026-09-01 (+08:00)
Logical session: `s_489abc72ad4dc42fad85bba9`

## 1. Task intake

Read:

- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- `tasks/G874.md`, SHA-256 `76591d73617b528d57871e970c34a9c182a40cdec1eb0900e91e3631a797ea68`.

Task objective: transfer G826's coherent shell saving to the composite-`D` active-subset side without illegally assigning the shell estimate to a single active divisor.

Constraints retained: fixed adversarial even `N`; no target averaging; no Lean/lake; no push; writes only under `outputs/G874`; physical sign and one-count chronology preserved.

## 2. Dependency gate

Read and hash-checked:

- frozen G826 `RESULT.md`: actual/declaration both `10841c303568df01ff63e554fedd0329c0716b80546b5341d7633cdac64ed8e1`;
- frozen G789 `RESULT.md`: actual/declaration both `989979bd465d70243257d2192cb3ddeff76c00affc8aaf83bb5ec9eef071154c`.

Task-specific chronology check:

- G824 was unfinished at G874 dispatch, but by the G874 dependency gate it had become frozen/hash-valid: actual/declaration both `728d4ac9eed486b5eaafb108ea69fe9577a28405186248b08361e3f6df35e045`.
- G830 still had no `outputs/G830/RESULT.sha256`; therefore it was excluded from positive evidence.  G830 was not read for the core proof.

G824 was read/recorded only as gate chronology and was not needed analytically.

## 3. Starting exact identity

From frozen G789/G826, one exact centered mask-aware shell has true incidence modulus `D` and centered arithmetic factor

`mu(D)(1_{D|M}-1/phi(D))`,

with

`M=N_A-vg ell p1 p2`.

For squarefree `D`, G789 gives

`mu(D)(1_{D|M}-1/phi(D)) = sum_{xy=D,x>1} mu(x) Delta_x(M) mu(y)/phi(y)`.

All common physical weights and inherited signs can be absorbed into one common shell coefficient without duplicating `mu(D)`.

Thus one shell is a signed vector indexed by nonempty active divisors `x|D`.

## 4. First attempted transfer and why it was rejected

A tempting approach was to reinterpret an active `x` term as a separate G790 shell of modulus `x` with the inactive complement `y` absorbed into the G790 shell complement `v`.

At coefficient level this looks promising because, on squarefree coprime support,

`1/(phi(v)phi(y)) = 1/phi(vy)`.

However the post-Poisson incidence/localizer does not transform literally:

- original active term has `Delta_x(N_A-vg ell u)`;
- a fresh G790 shell with complement `vy` would naturally produce `x | N_A-vyg ell' u` and a different Poisson scale/localizer.

A congruence relabeling `ell' = y^{-1} ell (mod x)` does not preserve the real Poisson frequency/localizer without extra work.  Therefore this route was not used as a proof.

This reproduces the substantive warning in G826: shell modulus and active modulus cannot simply be identified termwise after the active split.

## 5. Key observation: do not transfer termwise

The actual parent contribution sums all active descendants.  Therefore define, for a shell family `F`:

- `C^circ(F)`: whole centered coherent shell aggregate;
- `S_B(F)`: signed aggregate over active divisors with `Gamma x <= J L^-B`;
- `H_B(F)`: signed aggregate over active divisors with `Gamma x > J L^-B`.

Because the active sets partition the exact G789 expansion,

`C^circ(F)=S_B(F)+H_B(F)`

and hence

`H_B(F)=C^circ(F)-S_B(F)`.

This is exact before new positivity and has no divisor-count factor.

This became the main G874 projection theorem.

## 6. Hereditary restriction check for G789

Re-read the proof architecture in frozen G789 Section 6.

After exact reduced-frequency mean zero, G789 bounds the endpoint by `2^omega(x) tau(wy)` and restores all outer factors with positive divisor/harmonic/Euler majorants.  The proof does not need cancellation between different outer `D,v,A,t,c,g,w` shell labels.

Therefore restricting the outer family to any G826-defined shell subset only removes terms from the same positive majorant.  The G789 arbitrary-log estimate for `Gamma x <= J L^-B` is hereditary under the G826 shell restriction.

This is the critical compatibility check needed for the subtraction argument.

## 7. Main transfer

Suppose frozen G826 supplies on a shell family `F`

`C^circ(F) << Q^2 Q^-delta L^O(1)`.

For any fixed `R`, choose the G789 cutoff exponent `B` so that

`S_B(F) <<_R Q^2 L^-R`.

Then one final triangle inequality after both signed aggregates are formed gives

`H_B(F) << Q^2(Q^-delta L^O(1)+L^-R)`.

Because fixed powers beat every fixed logarithm, the hard-active projection is arbitrary-fixed-log negligible.

No G826 estimate is applied to an individual `x`; no `sum_{x|D}|A_x|` occurs; no `tau(D)` is paid.

## 8. Sign/coherence audit

- `mu(D)` is expanded exactly once into `mu(x)mu(y)`.
- G826 spends coherent shell oscillation only on the full shell aggregate.
- G789 spends reduced-frequency mean zero only on the small-active projection.
- G874 does not multiply those two gains; it subtracts the two signed aggregates and obtains the sum of their error bounds.
- No root-number/kappa/Mobius sign is reintroduced after positivity.

This passed the requested chronology rule.

## 9. Concrete composite deletion

Frozen G826 gives a coherent large-shell saving whenever

`phi(v) D^kappa >= H Q^eta`.

On the clean slice `A=t=c=g=w=1`, `q=vD~Q`, with

`kappa=(29-5sqrt(33))/160`, `eta0=kappa/4`,

its sufficient range is

`P^(3/4) <= D <= Q^((2-2beta-eta0)/(1-kappa))`.

The shell ledger does not use primality.  G826 used prime `D` only later to get a unique active descendant.  Therefore G874 restricts this shell range to squarefree composite `D` and applies the projection theorem.

The hard descendants obey

`vx>J L^-B`,

and since `q=vxy~Q`,

`y=q/(vx) << H L^B`.

Thus all hard active descendants of those composite shells, summed with their physical signs, are arbitrary-fixed-log negligible.

## 10. Diagnostic checker

Created `outputs/G874/CHECKER.py`, stdlib only, exact `Fraction` arithmetic.

The first version used an unnecessarily dense cross-product of every `M` and every integer threshold up to `D`; it timed out at 60 seconds without producing a mathematical failure.  The checker was then reduced to representative exact values of `M` and all structurally distinct divisor thresholds.

Final successful output:

```text
PASS active-subset centered identity cases=2285
PASS composite shell fanout cases=11
PASS signed small/hard projection cases=15368
PASS clean passive-collar equivalence cases=1220
G874 diagnostics PASS (finite checks are diagnostic only)
```

The computation is diagnostic only; the proof is the exact signed projection identity plus the frozen analytic inputs.

## 11. Final status

New proved component theorem: G826 coherent shell power saving transfers to the aggregate G789 hard-active projection on any shell family for which the G826 bound holds.  This yields a genuine squarefree composite-`D` hard-collar deletion on the clean G826 range.

Not proved:

- a termwise estimate for one active `x`;
- deletion of composite shells outside the G826 coherent-saving region;
- closure of the remaining top M2 collar;
- M2 or binary Goldbach.

Goldbach remains OPEN.
