# G973 TRACE

Date: 2026-09-01
Durable child: `goldbach-g973-260901`
Logical session: `s_ebc34c8115b4e824db63d680`

## 1. Task and protocol

Read `00_RESEARCH_PROTOCOL.md` and `tasks/G973.md` directly. Task objective: audit G861+G913+G920+G921 as one theorem and check `u/log p`, hard `Lambda(n)`, local factors, singular integral, projective norm, minor arcs, one-count and all G814 legality conditions.

Protocol SHA-256: `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.
Task SHA-256: `80755618c95e746339b8d9e4dee17885c3f84ab5bf356da84e16e3624135430d`.

Started a new durable logical Goal session and bound it to `goldbach-g973-260901`.

## 2. Frozen dependency gate

Read and hash-validated G814, G861, G913, G920, G921. Their `RESULT.md` files are read-only and their sidecars match.

Also read G605 for the hostile Route125 `H^{-1}` normalization, G724/G752 for the circle/projective theorem and source guardrail, and G857 for the exact Abel/Stieltjes source-class structure.

No unfinished sibling was used positively.

## 3. First-pass hostile findings

The following parts of the chain were internally consistent:

- G920 correctly repairs the short-prime Lambda normalization by replacing physical `u,v` with `u/log p`, `v/log p` inside Lambda-weighted prime sums.
- The hard coordinate must remain `Lambda(n)` because equality ancestry already reassembled the grouped Vaughan coefficient to the true von Mangoldt family.
- The local ternary factors agree with the conditioned binary Route342/G671 factors.
- The singular-integral Jacobian cancels exactly under affine-line parameterization.
- G921's prime-indexed BV argument is compatible with G861's smooth hard-prime coordinate and is only helped by division by `log p` on the short sides.
- The global `(A,B)=1` Möbius projector must be retained before the major/minor split; the incidence-only finite `d|c` identity cannot replace it there.
- No Möbius/root-number sign is reused after positivity.

Two gaps in the prose were identified.

### 3.1 Short-prime theorem source class

G752 requires that each scalar prime factor passed to a prime theorem be source-legal; arbitrary bounded `u_{A,p}` is not enough. G861's notation `T_A,C_A` is therefore not automatically harmless.

Backtracking the literal packet and the G857/G861 dependency inventory shows that, for fixed slope state, the actual prime-variable dependence is only prescribed interval/window membership, finite local exclusions or fixed-power-sparse target-divisor faces, and genuine smooth/BV localizers. One-count/material labels live in the slope/side state. Therefore the short prime variable is an interval/smooth/BV prime sum after Abel/Stieltjes separation. Arbitrary dependence on the outer slope state is allowed inside the exact slope-prime L2 norm.

This supplies the missing explicit source typing. G973 does not claim a prime theorem for arbitrary `u_{A,p}`.

### 3.2 P^2 versus Q0 P normalization

G913/G920 state the inner theorem at natural circle scale `P^2=(DG)^2` and then say arbitrary logarithmic precision is stronger than the physical target `Q0 P L^{-4-delta}`. Taken literally this is false, because `P/Q0=H` is a fixed positive power.

G605 independently and hostilely certifies that the Route125 Poisson packet carries the physical prefactor `H^{-1}`. This factor is common to the Stage-B exact incidence and singular-series main and sits outside the inner ternary circle estimate.

Hence the correct exact conversion is

`H^{-1} P^2 = (Q0/P) P^2 = Q0 P`.

After that power conversion, arbitrary fixed logarithmic precision can pay the finite restoration logs. G973 rejects the shortcut “choose A larger” unless this `H^{-1}` multiplication is first displayed.

## 4. Exact audit items

### One-count

`R=H^2`, `D=H^3`, so `R^2>D`. Two distinct residual primes of size `R` cannot divide the same slope `A~D`. Thus one-count is exact and sidewise.

### Hard gcds

All side variables are below `n~P`; `(AB,cn)=1` reduces to `(AB,c)=1`. The only hard target-divisor predicate is `n|N`, supported at at most one hard prime because `P>N^{1/2}`.

### Short-prime normalization

On prime support `Lambda(p)/log p=1`, so using `u/log p` and `v/log p` is exactly the physical unweighted prime count. `1/log p` preserves the smooth/BV source class and improves L2 norms.

### Hard-prime normalization

No `1/log n` is inserted. Proper hard prime powers are fixed-power sparse.

### Projective norm

The smooth fixed-dimensional decomposition and global gcd projector give short-side squared norms `<< (P/d)L^{O(1)}` and total projective mass `<< P L^{O(1)}`.

### Minor arcs

Hard-prime arbitrary-log saving times the two exact slope-prime L2 norms gives `P^2 L^{-A}` at the inner scale.

### Local factors

For odd `ell`:
- generic: `ell(ell-2)/(ell-1)^2`;
- exactly one coefficient divisible: `ell/(ell-1)`;
- parity factor: 2.
The hard prime is conditioned out in both normalizations.

### Singular integral

Integrating `delta(Ax-By-cz)` in `y` gives `1/B`; setting `x=u+B t` gives `dx=B dt`. They cancel. With short `/log p` normalization the resulting real-shell integral is exactly the G671 affine physical volume.

### G814 legality

The same extension is used for major and minor arcs. Exact outer selectors are retained off shell. Only the already-certified reciprocal representation and genuine smooth remainder are altered, with uniform approximation on the full normalized box. Thus both integer-shell error and main-functional error are controlled.

## 5. Verdict evolution

Initial hostile pass after reading G913/G920: `project-closed / certification pending repair` because the two issues above were not explicit enough.

After reading G605 and the literal G857/G861 source typing, both gaps were repaired without importing a new deep theorem.

Final verdict:

`HOSTILE PASS WITH TWO EXPLICIT NORMALIZATION/SOURCE-CLASS REPAIRS.`

The prime-residual singular-series-centered Stage B may be marked hostile-certified at this theorem interface.

Stage A remains OPEN. Whole U1 equality remains OPEN. Goldbach remains OPEN.

## 6. Diagnostics and closeout

`CHECKER.py` verifies the strict exponent identities and finite-field local factors, and checks representative exact `Lambda(p)/log p=1` normalization symbolically/numerically on prime inputs. Diagnostic computation is not a substitute for the proofs above.

Closeout steps: run checker; `git diff --check`; secret scan; freeze `RESULT.md`; write `RESULT.sha256`; verify hash and read-only state; mark durable child complete; finish Goal plan/session.
