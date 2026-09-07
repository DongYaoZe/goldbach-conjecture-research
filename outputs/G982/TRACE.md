# G982 TRACE

Date: 2026-09-01
Durable child: `goldbach-g982-260901`
Logical session: `s_83e443109064c51b04bd7553`

## Assignment

Hostile reconciliation of frozen G915 and frozen G916 Stage-A A1 proofs, specifically the mismatch in the phrase “finite density main equals A_E”, with an independent audit of the `H^{-1/20}` ledger.

Fixed adversarial sufficiently large even `N` throughout. No target averaging. No Lean/lake. No push. Writes restricted to `outputs/G982`.

## Dependency gate

Read task/protocol and checked that the direct positive dependencies were read-only and matched their SHA sidecars:

- G819 — Stage-A continuous-shell/projective reduction;
- G820 — exact A0/A1 decomposition, singular-series factorization and constant projection;
- G864 — actual Route125 Poisson material coefficient and BV/residue interface;
- G865 — original A1 argument;
- G688/G703 — exact primitive material constant projection;
- G674 — high Euler tail;
- G915 — hostile truncation repair;
- G916 — strict-blind duplicate final.

Also read frozen `G916/PROVISIONAL.md`, which was created before G865 was opened. This establishes genuine independent provenance for G916’s Poisson/BV/divisor mechanism.

## Exact conflict located

G865 and G916 both use a size cutoff `d0,d1,d2<=D` and then describe the finite small-state density scalar as factoring prime by prime to `A_{E,z}(c)`. G915 points out that this is false: an integer-size cutoff is not closed under multiplication of the finite Euler prime coordinates.

Recomputed the exact G915 counterexample independently:

- primes `{3,5}`;
- `D=5`;
- `C_D=2783/2025`;
- `B_D=191/225`;
- generic factor `G=45/64`;
- exact two-prime projection `A=75/64`;
- mismatch `G*C_D-A*B_D=-41/1440`;
- normalized truncated scalar `13915/12224=1.138334424...`, versus exact `75/64=1.171875`.

At `D=15`, the missing product divisor returns and exact factorization is restored.

## Terminology repair

Separated three objects:

1. **Full finite-Euler divisor closure:** choose a finite prime set (e.g. unconditioned primes `p<=z`) and include all squarefree products of those primes. Its density coefficient factors exactly and, after primitive normalization, equals `A_{E,z}(c)`.
2. **Integer-size D-truncation:** require `d0,d1,d2<=D`. This does not factor exactly. It differs from the full finite-Euler density main by `O(D^-1/2 L^C)`.
3. **Full A_E(c):** obtained from `A_{E,z}(c)` only after the high-Euler tail is restored.

This is the complete reconciliation of the disputed phrase.

## One-prime exact coordinate check

For odd unconditioned `p` not dividing bounded `c`, with `lambda_p=1/(p-2)`:

- primitive baseline `B_p=1-p^-2`;
- full local divisor density coefficient
  `C_p=(1+lambda_p/p)^2-(1+lambda_p)^2/p^2=(p-1)^2/[p(p-2)]`;
- generic affine local factor `g_p=p(p-2)/(p-1)^2`;
- exact ratio `g_p C_p/B_p=p^2/(p^2-1)`.

This is precisely the hostile-certified G688/G703 primitive material mean. So G916’s primewise algebra is correct when attached to the full finite-Euler closure.

## Independent deterministic mismatch proof

Let `C_{z,infty}, B_infty` be full finite-Euler density coefficients and `C_{z,D},B_D` their integer-size truncations. Exact factorization gives

`G_z C_{z,infty}=A_{E,z}(c) B_infty`.

Hence the truncated mismatch is the difference of tails. The primitive tail is `O(D^-1)`. For a local-divisor tail use

- `[d0,d1]>=sqrt(d0*d1)`;
- `[d0,d2]>=d0`;
- `lambda(d)<=tau_3(d)/d`;
- over the finite Euler divisor set, `sum lambda(d)=prod(1+1/(p-2))<<z^3<<L^C`.

The `d1>D` tail is therefore `O(D^-1/2 L^C)`; `d2` is symmetric; `d0>D` is `O(D^-1 L^C)`. Thus

`G_z C_{z,D}-A_{E,z}(c)B_D = O(D^-1/2 L^C)`.

## Independent H^{-1/20} ledger

Set `D=H^(1/10)`.

- deterministic D-cutoff mismatch: `D^-1/2 = H^-1/20`;
- primitive physical gcd tail: `D^-1+H^-1 = H^-1/10+H^-1`;
- either physical local-divisor tail: `D^-1/2+H^-1 = H^-1/20+H^-1`;
- one-Abel-error small-state contribution: relative `H^-1`;
- double-Abel-error: relative `D/H^2=H^-19/10`;
- residual/hard local factors: `R^-1+P^-1`, with `R=H^2`;
- projective/one-count/smooth restoration: fixed power of `L` only after the fixed-power errors have been isolated;
- high Euler tail with `z=L^(1+eta)`: arbitrary fixed logarithmic error after choosing `eta` large enough.

Binding power is exactly `H^-1/20`.

## Reconciliation result

G915’s repair is correct. G916’s strict-blind mechanism is independent and correct, but its final wording must replace “D-truncated finite main equals A_{E,z}(c) exactly” with the repaired statement above. The stronger `H^-1/2` ledger in G916’s blind provisional is retained only as a candidate refinement, not promoted.

Promotion theorem recorded in RESULT:

`|A1| << Q0 P L^-4 H^(-1/20+o(1)) + Q0 P L^(-4-A)`

for every fixed `A`, on every fixed compact strict prime-residual U1 equality cell and fixed adversarial sufficiently large even `N`.

Because `H` is a fixed positive power of `N` on a strict cell, this implies arbitrary prescribed fixed logarithmic saving. Use a cell-fixed `delta`, not `delta_N`.

A0/X0 remains open. Whole U1 equality and Goldbach remain open.

## Validation plan

Create task-owned exact checker for:

- one-prime ratio;
- finite full product factorization;
- exact `{3,5},D=5` mismatch;
- restoration at `D=15`;
- Abel discrepancy diagnostics;
- exponent hierarchy.

Then run checker, trailing-whitespace scan, `git diff --check`, scope inspection and secret scan; compute SHA-256; freeze RESULT read-only; durable-complete child.
