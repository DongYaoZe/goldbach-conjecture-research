# G916 TRACE — strict-blind duplicate of Stage-A A1 cancellation

Date: 2026-09-01 (+08:00)  
Durable child: `goldbach-g916-260901`  
Logical session: `s_b1bb6d8dfbb45f961c928c7a`

## Assignment and hard constraints

Task: `tasks/G916.md`.

Objective: independently attack the centered Stage-A A1 local-density covariance from G819/G820 and the actual Poisson coefficient, under a literal **STRICT BLIND before PROVISIONAL** fence excluding G865 and its derivatives.

Hard constraints followed:

- one fixed adversarial sufficiently large even `N` throughout;
- no target averaging;
- preserve physical one-count and Möbius/kappa/root-number/sign chronology;
- no reuse of signs after positivity;
- exact/proved/literature/candidate/finite-diagnostic claims distinguished;
- no Lean/lake;
- no push;
- writes only under `outputs/G916`;
- Goldbach remains OPEN.

## Durable planning chronology

Logical session `s_b1bb6d8dfbb45f961c928c7a` was resumed and the active Goal plan `116bc456cc3e45e5866e4efee9811d3c` was used for the multi-step audit.

Plan stages:

1. read only allowed frozen inputs and recover actual Poisson formula;
2. reconstruct A1 with one-count/sign chronology;
3. independently attack the covariance;
4. freeze strict-blind provisional;
5. only then compare with G865;
6. validate/freeze/hash/durable-complete.

## T1 — blind dependency gate

Before the provisional freeze, G865 and G865-derived material were not read.

Positive pre-unblind inputs included:

```text
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
04191ca661da8cfdd8b2a3dd47f4f7fa26b4c6a3659fb66bd272dcd0683cbb5d  tasks/G916.md
4d5c8df2df3c075d5d605baad0d9c049ef6354c077aebaa74fba211da971e3f9  outputs/G819/RESULT.md
09978d9eea25ba27de7dc1d2341d5ee3bd897ef0753dadae709b69cfb25a57fc  outputs/G820/RESULT.md
6e47c34a14127c43a3f0d023108880eb133b7a29092229742ca9f9821a011e61  outputs/G273/RESULT.md
9d20f4e3550a07e80935e69ca3e9297d5682af11f75d412013baa5f0be1210af  outputs/G301/RESULT.md
6c99d57d7eeb1eb3a689a5eb508e13ea616acd435f92117d6c034875c983de1b  outputs/G583/RESULT.md
5b9cf7aaa42903e550531c00d2e99ef80ba033515e0f629f509cdc56a33287f0  outputs/G688/RESULT.md
b0bfa0d3d3acd0f5d95f2db67884e7fffc25268bccfc69c1589a6d49af879611  outputs/G706/RESULT.md
f30c153f3f415b25da5eae0d28d3d073a5004c6164664f7fb74dc2c80585549e  outputs/G550/RESULT.md
```

All listed G-result inputs were read-only at final provenance recheck.

## T2 — exact Poisson coefficient recovered independently

G301 gives the literal smooth progression Poisson formula

`sum_{b=r (m0)} Psi(b) = m0^-1 sum_h exp(h r/m0) hat(Psi)(h/m0)`.

On a fixed smooth Route125 cell, after scaling the primal variable and extracting the usual Poisson factor `H^-1`, the material coefficient is a sampled smooth Fourier transform

`c_h = hat(W)(h/H_q)`, with `H_q ~ H`.

G583 supplies the concrete C^12 decay and normalized derivative/variation control.  Therefore multiplying `c_h` by one fixed G819 compact-smooth projective side factor produces a material sequence with discrete BV norm only `L^C`.

No external theorem was needed for this reconstruction.

## T3 — hostile one-count interface

The main potential failure was that the exact physical coefficient before G819 is joint in material/residual variables, so arbitrary joint one-count structure could in principle destroy residue sampling.

The ancestry audit found the needed bridge in G819/G550:

- physical one-count is the deterministic semiprime factorization `q=rp` with unique giant prime `p`;
- G819's continuous-shell reduction retains deterministic one-count and numerator-gcd descendants as one-side or finite-state projectors;
- on the prime-residual strict cell, `r_i ~ R=H^2` while material slopes have size `O(H L^B)`, so residual primes cannot divide opposite material slopes except the separately negligible residual diagonal;
- hard prime `n~P` cannot divide nonzero material slopes;
- bounded `c`, parity and fixed conditioned primes are finite local states.

Thus the only unbounded material coupling in the main Stage-A packet is exactly `(a1,a2)=1`.  This allows residue-class BV sampling without replacing the physical one-count family by an arbitrary smoother family.

## T4 — blind new lemma: weighted progression discrepancy

For a finitely supported sequence `f(a)`, define

`||f||_BV = sup |f| + sum |f(a+1)-f(a)|`.

For `b_a=1_{m|a}-1/m`, partial sums of `b_a` are O(1).  Discrete Abel summation gives

`sum_{m|a} f(a) = m^-1 sum_a f(a) + O(||f||_BV)`.

The same holds after a fixed bounded local residue restriction, by CRT when `(m,q0)=1`.

Crucially this does not assume `sum f=0`; it compares a divisibility subfamily to the same unrestricted physical side sum.

## T5 — exact primitive/local divisor algebra

G820 gives

`F(a)=sum_{d|a} lambda(d)`,

with squarefree odd

`lambda(d)=prod_{p|d}1/(p-2)`.

Open primitive material coprimality exactly:

`1_(a1,a2)=1 = sum_{d0|a1,d0|a2} mu(d0)`.

The two-side weighted material sum becomes

`sum_{d0,d1,d2} mu(d0) lambda(d1) lambda(d2)
 F_f(lcm(d0,d1)) F_g(lcm(d0,d2))`.

Elementary inequalities used:

`lambda(d) <= 3^omega(d)/d <= tau_3(d)/d`,

`sum_{d<=X}lambda(d) << (1+log X)^3`,

`sum_{d>D}lambda(d)/d << D^-1/2`.

No Mertens theorem or imported analytic theorem is used.

## T6 — blind Euler-main identification

For an unconditioned odd prime `p` not dividing bounded `c`, primitive residue space excludes only `(0,0)` modulo `p`, so

`P(p|a1 | primitive)=P(p|a2 | primitive)=1/(p+1)`.

With `lambda_p=1/(p-2)`, the primitive mean of the material local multiplier is

`1 + 2 lambda_p/(p+1)`.

Multiplying by the generic affine singular factor `p(p-2)/(p-1)^2` gives exactly

`p^2/(p^2-1)`,

which is G688/G820's pre-existing primitive constant local projection.  For `p|c`, both slopes are units and the local factor is constant; parity and conditioned primes are handled by the same finite-state normalization.

This proves that the divisor-expanded density main is literally `A_E(c)`, not a surrogate mean.  Therefore the A1 centered main cancels algebraically before positivity.

## T7 — blind provisional and diagnostic

The first full blind ledger organized the infinite divisor tails globally and suggested a relative `H^-1/2 L^O(1)` error.  This was written as a stronger provisional claim, then frozen before unblinding.

Immutable blind artifact:

```text
outputs/G916/PROVISIONAL.md
SHA-256 758e20a09cce414e0adbe9d2063be38ac0fd747bc1ec11323cceb803d29f9ee3
ReadOnly = True
```

A standard-library-only exact diagnostic was written in `checker.py`.  The first version accidentally imported SymPy; the local environment did not contain it, so the checker was repaired to pure standard-library rational arithmetic.  A subsequent exact-comparison issue came from a float-valued helper; that was repaired to use `Fraction` throughout.  Final blind checker output:

```text
G916 BLIND CHECK PASS
exact/local checks = 61
verified: primitive local centering, Euler-ratio match, finite CRT, BV progression sanity
```

The checker is diagnostic only and is not used as proof of the asymptotic theorem.

## T8 — post-freeze unblinding

Only after T7 was frozen did G916 read G865.

Final provenance hashes of the post-freeze comparison inputs:

```text
c7542c09299bc1923147cb3fc7346fd463b79a35dbcc6b8ad796e68a19653cc8  outputs/G865/RESULT.md
41872d4e61b528732a67d4e585391f08aa72355f0ac96e10e726205477811028  outputs/G864/RESULT.md
```

Both were read-only at final recheck.

The comparison showed independent agreement on all decisive steps:

- sampled smooth Fourier material coefficient;
- discrete Abel residue sampling;
- primitive Möbius opening;
- exact squarefree local-divisor expansion;
- prime-by-prime reconstruction of `A_E(c)`;
- power-small primitive/local-divisor tails;
- A0/X0 remains open.

G865 uses a conservative truncation `D=H^(1/10)`.  Replaying that ledger independently gives primitive-gcd relative error `H^-1/10 L^C` and local-divisor relative error `H^-1/20 L^C`.  This is sufficient for every fixed logarithmic target on a compact strict cell.

G916 therefore demotes its blind `H^-1/2` exponent to a candidate refinement and certifies the robust duplicate theorem with `H^-1/20+o(1)`.

G865 was comparison evidence only; the G916 mechanism and provisional existed immutably before access to it.

## T9 — final mathematical verdict

On a compact strict prime-residual U1 Stage-A equality cell,

`|A1_z| << Q0 P L^-4 H^(-1/20+o(1))`

for the finite Euler product.  The frozen G688/G674 Euler-tail bookkeeping gives arbitrary fixed negative logarithmic accuracy after taking the Euler cutoff with sufficient margin.  Therefore

`|A1| << Q0 P L^(-4-delta)`

for some fixed `delta>0` (indeed the fixed power beats every prescribed fixed log for sufficiently large `N`).

Status:

- centered Stage-A A1: CLOSED by independent duplicate;
- constant Stage-A A0/X0: OPEN;
- whole Stage A / U1 equality: OPEN;
- binary Goldbach: OPEN.

No target averaging, no new external theorem, no Lean/lake, no push.

## T10 — closeout checklist

Owned G916 artifacts at pre-freeze closeout:

- `PROVISIONAL.md` — immutable strict-blind artifact;
- `PROVISIONAL.sha256`;
- `RESULT.md`;
- `TRACE.md`;
- `checker.py`;
- `checker.txt`.

Final closeout actions are recorded below after they run: checker rerun, UTF-8/replacement scan, `git diff --check`, scoped git status, Local Shell secret scan, RESULT hash/read-only freeze, sidecar verification, LWS child bind/completion, Goal plan finish, and durable logical-session finish.

### Validation pass before RESULT freeze

- `python outputs/G916/checker.py`: PASS, 61 exact/local checks.
- UTF-8 strict decoding: PASS; no U+FFFD replacement character.
- trailing-whitespace scan: PASS.
- `git diff --check -- outputs/G916`: PASS.
- scoped `git status --short -- outputs/G916`: only the child-owned untracked directory `outputs/G916/`.
- Local Shell secret scan on `outputs/G916/**/*`: zero findings.
- LWS CLI help was inspected before mutation; exact commands require `child-bind-session <id> --session-id <session>` and `child-complete <id> --completion-ref <ref>`.

RESULT freeze, sidecar and durable completion are appended after execution.

### Final freeze and durable completion

- Frozen `RESULT.md` SHA-256: `d597b9a3e2638f5a46bf08ef5c869e7d6b9977cfe46a353c6dc309fcc0e6f68f`.
- `RESULT.sha256` matches exactly.
- `RESULT.md` verified read-only after hashing; rehash unchanged.
- Post-sidecar Local Shell secret scan on `outputs/G916/**/*`: zero findings.
- LWS child `goldbach-g916-260901` bound to logical session `s_b1bb6d8dfbb45f961c928c7a`.
- Durable child completion returned `durable_task_status=completed`, `legacy_task_state=COMPLETED`, `generation=0`, `protocol_revision=1`.
- Completion ref: `sha256:d597b9a3e2638f5a46bf08ef5c869e7d6b9977cfe46a353c6dc309fcc0e6f68f`.

Final RESULT theorem status is unchanged: A1 CLOSED by strict-blind independent duplication; A0/X0 OPEN; whole U1 equality OPEN; Goldbach OPEN.
