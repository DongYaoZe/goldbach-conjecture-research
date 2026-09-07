# G1005 TRACE

Date: 2026-09-01
Task: `G1005`
Durable logical session: `s_0ed77ca2fba772be29f733af`

## Scope / protocol

- Fixed one sufficiently large adversarial even Goldbach target `N` throughout.
- Read `tasks/G1005.md` and `00_RESEARCH_PROTOCOL.md` before substantive work.
- No STRICT BLIND fence applies.
- No Lean/lake. No push.
- Writes confined to `outputs/G1005`.
- Goldbach not claimed solved.

## Durable-session setup

Started a new logical Goal session `s_0ed77ca2fba772be29f733af`, then bound durable child

`goldbach-g1005-260901`

to that session with

`python -m lws child-bind-session goldbach-g1005-260901 --session-id s_0ed77ca2fba772be29f733af`.

## Frozen dependency gate

Read directly and hash/read-only checked:

```text
G609  40232c092a174b94fc018a3848b92b1442fe3d556eb77235149d40474d817364
G612  6049aa6a830d87530ac4720eca6be03f324771c9c8b4d54915c196f9fca0aafe
G672  60c98ef71eb59128aebdc65d49af0637412258085192d607bb4d9bc19c508966
G729  61e1009321ffe551cd949ca92fcf39cf7012969d9e9170e25489d61a4ce55370
G834  48ab1c7801a7caa15163e9402d5e3c1a96621b7551fb22ac5c8e11459eff251b
G885  6dc6e32c27c72abc02fa7e762165662afc12f8b802ef39ddef6a3dfcc161b449
G947  d8fd2d669c142441a0fe7781342d75150599a6f487b8a641598976d902235f27
G948  e6b7ae90a1d4cfaac19f3b7b34b9adb65fb3486e6ad69fb8fd8aaababc1db450
```

Protocol hash:
`67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.

Task hash:
`53fdf05dabd068db21f2ad066e5827ce1c5c75489e409317534178c49ecdacfc`.

Checked `outputs/G1004` only for completion status. It contained an unfrozen `TRACE.md` and no frozen result at the time of G1005's dependency gate. G1004 content was not read and no sibling theorem was used.

No external theorem is used positively by the new G1005 statements, so no new external correction/withdrawal audit is required.

## Mathematical search chronology

### 1. Reconstructed the exact post-G948 target

G948 deletes every legal `q=de>=H_A`, where

`H_A = exp(D_A (loglog N)^2)`.

The surviving ordinary target-gcd Walsh frontier is therefore:

- `q=1`: master lattice;
- `q=p<H_A`: first-order prime transfer;
- `1<q<H_A`, `omega(q)>=2`: composite higher-Walsh remainder.

G1005 is only the third item.

### 2. Combined G609 Fourier inversion with G947 Walsh factorization

For fixed reduced core and fixed squarefree q, write

`z0 = log(k2/E1)`.

The assignment `e|q`, `d=q/e` contributes ratio phase

`exp(i tau (z0 + 2 log e - log q))`

and logarithmic coefficient `log(e k2)`.

Therefore exact Fourier inversion gives

`W_q[F] = sum_{e|q} mu(e) log(e k2) F(z0 + 2log e - log q)`.

This is the physical-space version of G947's

`q^{-itau}(log k2 Z_q + Z_q'/(2i))`.

### 3. Converted the ratio-Walsh block to literal prime-transfer differences

Put

`x0=z0-log q`

and

`G(x) = (log k2 + (x-x0)/2) F(x)`.

Then the assignment `e` evaluates G at

`x0 + 2 log e`.

Thus for q with primes p1,...,pr,

`W_q[F] = (-1)^r Delta_{2log p1}...Delta_{2log pr} G(x0)`.

This is exact. It shows the ratio-frequency and assignment-transfer pictures are not separate effects; they are Fourier-dual descriptions of the same finite difference.

### 4. Identified the exact positive cancellation

If the ratio profile is constant on the whole transfer orbit and all remaining physical coefficients are transfer-covariant, then G is affine. Therefore every composite q (`r>=2`) vanishes exactly.

This sharpens G947's center statement: the composite Walsh sign annihilates the transfer-covariant affine ratio-log component.

### 5. Tested whether the center zero gives the required fixed logarithm

It does not.

For q=pr,

`Z_q(tau) = -4 log(p)log(r) tau^2 + O(tau^3)`

and

`Z_q'(tau)/(2i) = 4 i log(p)log(r) tau + O(tau^2)`.

So the center is zero but the multiplier is analytic and non-identically zero. In particular q=6 has a nonzero multiplier at fixed material frequencies. Since tau=1 lies in `L^-J <= |tau| <= L^D` for all sufficiently large N, no N-dependent saving is forced there.

G609 gives smooth Fourier decay only in the far tail and fixed-polylog control in the material band. It does not concentrate Fourier mass near tau=0. Therefore the center vanishing cannot be integrated into a fixed-log theorem by smoothness alone.

The physical-space explanation is even simpler: q=6 is a fixed second finite difference across the nonshrinking shifts `2log2` and `2log3`. A generic fixed smooth profile has a constant-size second difference.

### 6. Checked whether small q itself supplies a gain

No. q=6 is below H_A eventually and its reciprocal target-state mass is 1/6. Thus neither `q<H_A` nor `omega(q)>=2` implies high-dimensional smoothing in the uniform fixed-target problem.

This is only an architecture no-go. It is not a lower bound for the true arithmetic H4 sum.

### 7. Reduced every composite block to a two-prime mixed commutator

For G885's complete assignment scalar A_q(S), choose any two distinct primes p,r|q and group over all assignments U of the other primes. Then exactly

`H_q = sum_U (-1)^|U| Delta_p Delta_r A_q(U)`.

Missing physical assignments remain represented by zero, so boundary states are automatically included in the mixed commutator.

This is the key new reduction: no theorem of order >2 is needed for Gate B2.

### 8. Restored the remaining Walsh directions positively

Triangle inequality gives

`|H_q| <= sum_U |Delta_p Delta_r A_q(U)|`.

If a uniform pair theorem supplied natural-scale saving

`|Delta_p Delta_r A_q(U)| << (Y/q) L^-A*`,

then

`|H_q| << 2^(omega(q)-2) (Y/q) L^-A*`.

The complete target-divisor restoration obeys

`sum_{q|c} 2^omega(q)/q = prod_{p|c}(1+2/p) <= (1+log|c|)^2 << L^2`.

Hence fixed spare logarithms would integrate the whole small-composite-q family. The q<H_A cutoff only makes the sum smaller.

### 9. Checked whether the pair theorem is already implicit in frozen covariance

No.

G947 transfer preserves the reduced affine core, but G729/G834/G947 retain state-dependent root residue/interval, P_omega, sparse master-lattice modulus, Fourier/localizer, one-count and kappa/root-number data. Their mixed two-prime transfer defect has no frozen logarithmic estimate.

Therefore the exact successor is a background-stable two-prime physical commutator theorem.

A background-stable G1004-type first-order theorem would also suffice, because applying it uniformly before and after one extra frozen prime assignment controls the mixed second difference. But an isolated q=p theorem does not automatically provide that hereditary quantifier.

## Sign chronology

- The surviving physical `mu(e)` is used exactly to form the Walsh block before positivity.
- The exact two-prime grouping preserves all signs.
- The triangle inequality over background assignments spends the remaining Walsh signs; they are not reused.
- Residual `mu(E1)mu(n2)`, outer Mobius, kappa/orientation/root-number and Liouville reflection signs are not spent by G1005; they remain inside the missing pair theorem.
- The harmonic divisor restoration is positive and does not recover any spent sign.
- No target averaging.

## Diagnostics

`CHECKER.py` checks:

1. direct Walsh sum equals the repeated finite-difference form;
2. direct divisor sum equals G947's Fourier factorization numerically;
3. composite q center vanishing;
4. q=6 has nonzero material multiplier at tau=1;
5. the exact two-prime grouping identity for arbitrary cube data;
6. the harmonic restoration identity/upper bound on finite squarefree target examples.

Finite diagnostics are not proofs of the asymptotic claims; the identities are proved algebraically in RESULT.

## Final mathematical status

New proved exact statements:

- integrated ratio-Walsh finite-difference identity;
- transfer-covariant affine composite cancellation;
- center-zero/material-frequency no-go;
- exact two-prime reduction of every composite Walsh block;
- fixed-log harmonic restoration conditional on a pair commutator theorem.

Still open:

- the background-stable two-prime physical transfer commutator;
- complete small-composite-q deletion;
- q=p first-order gate;
- q=1 master gate;
- H4;
- binary Goldbach.

## Completion validation

- `CHECKER.py`: PASS — 108 ratio finite-difference cases, 120 Fourier-factorization cases, composite center/q=6 material obstruction, 1,200 arbitrary-cube two-prime grouping cases, harmonic restoration checks.
- task-local trailing-whitespace/control-character scan: PASS.
- LocalShell task-local secret scan: PASS, no findings; receipt in `SECRET_SCAN.txt`.
- scoped `git status --porcelain=v1 -- outputs/G1005`: only the owned untracked task directory.
- scoped `git diff --check -- outputs/G1005`: PASS.
- no Lean/lake; no push.
- `RESULT.md` frozen read-only.
- frozen RESULT SHA-256: `60f51fa67027e3085d95455aca3da6780f802e1f1d9b14fac3de452af3ca11db`.
- `RESULT.sha256` written and RESULT rehashed to the same digest.

RESULT is frozen and ready for durable-child completion.
