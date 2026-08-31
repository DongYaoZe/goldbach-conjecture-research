# G670 TRACE — blind hostile duplicate of G662 M1 determinant/local anatomy

Date: 2026-08-31
Durable child: `goldbach-g670-260831`
Logical session: `s_4b97886ffb594b97047c82cc`
Goal plan: `6d10c733cec044638a7a6dc4c23c7b32`

## Protocol / write scope

- Read `00_RESEARCH_PROTOCOL.md` and `tasks/G670.md` first.
- Started a new Local Shell durable logical session in Goal mode and bound it to `goldbach-g670-260831`.
- No Lean/lake.
- No push.
- All write operations were confined to `outputs/G670/`.
- Fixed adversarial target throughout; no target averaging used.
- Physical Möbius signs / centered semiprime structures were not replaced by positive norms in any claimed covariance step.
- Finite computation is diagnostic only.

## Blindness fence

Task required strict blindness until a provisional result was frozen.

Before provisional freeze I did **not** read:

- `outputs/G662/*`;
- Route323;
- Route328;
- derivatives of those results.

Blind-stage material read:

1. `00_RESEARCH_PROTOCOL.md`;
2. `tasks/G670.md`;
3. `synthesis/PARENT_ROUTE_289_hostile_certified_M1_large_separation_cross_unit_cleanup.md`, SHA-256 `683f001cf79be543ff2f04912c63247ab7587741451c252f67404718f71ea7e0`;
4. `synthesis/PARENT_ROUTE_304_hostile_certified_M1_common_k_determinant_selector.md`, SHA-256 `259ae83e07899314348ece0758307275c51669242186b0e4c7f0b03a61bf80c8`;
5. only the pre-305 structural ancestors explicitly needed to decode those endpoint statements: Routes244/248/254/277.

No external theorem was used positively in the blind derivation.

## Blind derivation

Set

`b_i=B_i+q_i k`,

`D=q_2 b_1-q_1 b_2=q_2B_1-q_1B_2=N_0(j_2-j_1)`,

`g=(q_1,q_2)`.

Using squarefree `q_i`, own/cross unit and no shared physical semiprime prime, independently derived:

- `(D,q_1)=(D,q_2)=g`;
- `(D,[q_1,q_2])=g`;
- writing `q_i=g u_i`, `(D/g,u_1u_2)=1`;
- crucial valuation warning: `(D/g,g)` need not be `1`;
- exact safe off-modulus radical statement `(rad(D)/g,q_1q_2)=1`;
- `(D,b_1b_2)=1`.

Prime-by-prime root ledger for `F_i(k)=B_i+q_i k`:

- `p|g`: zero roots for both forms;
- `p` divides exactly one modulus: one total root, and `p\nmid D`;
- `p\nmid q_1q_2`: two roots unless `p|D`, when the roots coincide.

The exact unit-normalized two-form local factor follows:

`1` for `p|q_1q_2`;

`p/(p-1)` for `p|D`, `p\nmid q_1q_2`;

`1-1/(p-1)^2` otherwise.

On parity-admissible live fibres, the generic odd-prime product has a positive limiting constant; modulus primes replace a generic factor by `1`; determinant collision primes replace it by a factor >1. Therefore the local product is bounded below by an absolute positive constant and above by a subpower determinant Euler factor. This refutes any uniform fixed `K^{-delta}` saving from local support/sieve anatomy.

## Independent finite diagnostic

Created `outputs/G670/independent_check.py` from scratch; it does not import or call the G662 checker.

The diagnostic enumerates squarefree moduli and squarefree semiprime physical values satisfying unit/no-shared conditions. It checks:

- determinant/modulus gcd identities;
- determinant/semiprime coprimality;
- prime-by-prime root classification through primes `<=53`.

Initial and preserved run found 250 live examples and passed.

## Frozen strict-blind provisional

Wrote `outputs/G670/PROVISIONAL.md` before reading comparison material.

Then:

- computed SHA-256
  `861CE9535BD3C895883EB9FE35775DD2CDCE6452B79EF24FF936C6D4AB5CA75C`;
- wrote `PROVISIONAL.sha256`;
- set `PROVISIONAL.md` read-only.

Only after this completed did the comparison phase begin.

## Post-freeze comparison

Read:

- `outputs/G662/RESULT.md`, SHA-256 `87c6640101bd66a72f2cf08bedb1e993a8ba0e3e1b5d351f9c05d6d050dfffc9`;
- `outputs/G662/TRACE.md`, SHA-256 `7c34eee2a9be1091bdc0c3962016386e996164df95351904d8beb752535aa39b`;
- Route323, SHA-256 `777772372cf1796b8bc797be6a48e41ee9c1207d11b44b046656f15c6288b175`;
- Route328, SHA-256 `5391dbd1cf5bf5180c34b6327fa654642dfe9c2f4aa3a0c1693f870630d14bd4`.

The blind derivation independently agrees with G662/Route323 on the determinant-prime separation, exact local factor and local-factor no-go.

### Hostile wording repair found

G662 §4 says, after proving `(D,rad(q_1q_2))=g`, that every prime of `D/g` is disjoint from `q_1q_2b_1b_2`.

The implication is too strong on the modulus side. Because `g` is squarefree, dividing `D` by `g` removes only one copy of each common modulus prime. A common prime remains in `D/g` whenever it divides `D` to exponent >=2. Routes289/304 do not impose a valuation condition excluding this.

The safe statements are:

- determinant primes outside `g` are off-modulus;
- `(rad(D)/g,q_1q_2)=1`.

The statement `(D,b_1b_2)=1` remains fully correct.

### Explicit diagnostic

After comparison, appended to the independent checker the affine example

`q0=a0=B0=1, c0=0, j1=5, j2=9, k=22`, giving

`q1=6, q2=10, g=2`,

`b1=133=7*19`, `b2=221=13*17`,

`D=4=N0*(j2-j1)`.

All own/cross-unit and no-shared conditions hold, while

`D/g=2`

still shares the modulus prime `2`.

The rerun passed and preserves this explicit counterexample to the unsafe wording.

Route323 itself uses the safe phrase “determinant prime outside the common gcd”, so its maintained structural statement is unaffected. Route328's M1 frontier is likewise unchanged.

## Final result

`RESULT.md` records:

- exact gcd anatomy;
- exact determinant/semiprime separation;
- exact unit-normalized local factor;
- common-u selector compatibility;
- local product order-one/subpower no-go;
- G662 wording repair;
- shortest remaining signed covariance theorem.

No whole M1 closure was obtained. Goldbach remains OPEN.

## Completion record

- RESULT.md SHA-256: `41B196E257DB21BE32C00FAB559075DFB9F136B4D581722DD38B0272C0A95BE8`.
- PROVISIONAL.md SHA-256: `861CE9535BD3C895883EB9FE35775DD2CDCE6452B79EF24FF936C6D4AB5CA75C`.
- RESULT.md and PROVISIONAL.md are read-only.
- `git diff --check -- outputs/G670`: clean.
- task-local secret scan: no findings.
- durable `child-complete`: `completed`, completion ref `sha256:41B196E257DB21BE32C00FAB559075DFB9F136B4D581722DD38B0272C0A95BE8`.
- No Lean/lake. No push.
