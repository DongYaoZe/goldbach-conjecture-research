# G921 TRACE — physical Stage-B prime-indexed BV norm

Date: 2026-09-01  
Durable child: `goldbach-g921-260901`  
Logical session: `s_e0687448a76182d7407ef111`

## 0. Task / protocol

Read `tasks/G921.md` and `00_RESEARCH_PROTOCOL.md`. Started a new durable Goal session and bound `goldbach-g921-260901` to it.

Task: combine G861's exact Stage-B coefficient extraction with G863's prime-indexed variation theorem and compute the **actual** physical total variation/projective BV mass. Determine whether minor arcs close to arbitrary fixed logarithmic precision without a low-rank assumption.

Constraints maintained:

- one fixed adversarial sufficiently large even `N`;
- no target averaging;
- no reuse of physical Möbius/kappa/root-number signs after positivity;
- no Lean/lake;
- no push;
- writes only under `outputs/G921`;
- Goldbach status remains OPEN.

## 1. Frozen dependency gate

Hash-validated:

- `tasks/G921.md`: `669D010454B75405C55762FDCC622E347C7B37E1B15B3FD553EAD733F452BD92`;
- `00_RESEARCH_PROTOCOL.md`: `67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3`;
- `outputs/G861/RESULT.md`: `7382E5F6385FD0D8ADF5991937FB38C17434AAE2D1404C94728C9E2251B1A8F0`;
- `outputs/G863/RESULT.md`: `47323B01213EFB29C31489DBBA3057DE0C5CEA9D93354946FBDE371D2A642277` (case-insensitive digest; rechecked from file);
- `outputs/G814/RESULT.md`: `7C1E8419C993D7DC83414B101F52CE86A6390102E08ED99116BBCEC33C467E11`.

G861 and G863 are the positive inputs requested by the task. G814 is used only to delimit the nonclaim on major/main compatibility.

No new external theorem is invoked directly in G921. G863 already froze the primary-source Vaughan audit used for its scalar prime minor theorem.

## 2. Exact G861 decomposition

G861's generic theorem-facing coefficient is

`Lambda(n) omega_P(n)` times `n`-independent exact one-count/support/gcd/target side factors and a fixed-dimensional smooth factor `Psi(A/D,p1/G;B/D,p2/G;n/P)`.

The complete hard-prime dependency inventory from G861 is decisive:

- one-count `J_A(A)J_B(B)`: independent of `n`;
- hard-prime units: automatic except possible `n|N`;
- `n|N`: at most one hard prime because `P>N^(1/2)`;
- `(AB,cn)=1`: equals `(AB,c)=1`, independent of `n`;
- `(A,B)=1`: independent of `n`, exact Möbius projector in `d`;
- target/numerator gcd side layers: independent of running hard prime;
- prime diagonal: absent;
- no residual/root-number sign is available for new cancellation.

Thus the generic moving hard-prime family is purely smooth.

For each fixed smooth precision `E`, G861 gives

`Psi = sum_rho a_rho u_rho v_rho t_rho + O(L^-E)`

with fixed-polylog coefficient/seminorm mass and

`||F_A,d,rho||_2^2, ||F_B,d,rho||_2^2 << (P/d) L^{O_E(1)}`.

The smooth tensor remainder is already bounded by `P^2 L^{-E+O(1)}` in the relevant incidence/Parseval norm.

## 3. G863 theorem interface

G863 proves the moving-kernel Abel theorem. If hard primes are `n_1<...<n_J` and

`V1(K;m)=||K_{n_J}||_1 + sum_{j<J} ||K_{n_{j+1}}-K_{n_j}||_1`,

then after choosing scalar prime-prefix strength `B`,

`E_minor << P L^{-B-2} V1(K;m)`.

In particular `V1(K;m) << P L^C` gives arbitrary fixed log saving after choosing `B` larger than the desired exponent plus `C`.

G863 also states the projective-BV sufficient condition

`sum_rho ||t_rho||_BV ||F_u,rho||_2||F_v,rho||_2 << P L^C`.

The only reason G863 could not close the physical packet at its dependency gate was that G861 did not yet exist there.

## 4. New G921 prime-sampling BV lemma

Let hard primes be `P<n_1<...<n_J<=2P` and let `theta in C^1[1,2]`. By the fundamental theorem of calculus,

`|theta(n_{j+1}/P)-theta(n_j/P)| <= int_{n_j/P}^{n_{j+1}/P}|theta'(x)|dx`.

The intervals are disjoint, so

`|theta(n_J/P)| + sum_j |theta(n_{j+1}/P)-theta(n_j/P)| <= ||theta||_inf + int_1^2 |theta'|`.

This is exact and independent of prime gaps. Therefore a smooth scalar coordinate sampled on the primes has no hidden factor `#primes` in its BV norm.

For `theta_rho=omega t_rho`, G861's fixed `C^12`/Abel seminorm budget dominates this `C^1` total-variation seminorm.

## 5. Actual projective-BV mass

Define

`tau_rho(n)=omega_P(n)t_rho(n/P)`

and

`B_E = sum_{d,rho}|a_rho| ||tau_rho||_BV ||F_A,d,rho||_2||F_B,d,rho||_2`.

If the inherited smooth ledger is

`sum_rho |a_rho| C1(theta_rho) <= L^{S_E}`

and each side norm is

`<= (P/d)^(1/2)L^{R_E}`,

then

`B_E <= P L^{S_E+2R_E} sum_{d<=D}1/d <= P L^{S_E+2R_E+1}`.

This is the actual requested norm.

Important interpretation: the number of `d` labels may be power-size (`D`), but the physical Parseval norm contributes `1/d`; the correct absolute restoration is harmonic. Replacing it by the raw component count would create a fake polynomial rank loss.

No low-rank assumption appears.

## 6. Direct kernel variation

For the finite/projective smooth main,

`K_n^E(alpha)=sum_{d,rho} a_rho tau_rho(n) H_{d,rho}(alpha)`

with `H=F_A F_B` and no remaining `n` dependence in `H`.

Triangle plus Cauchy gives

`V1(K^E;m) <= sum |a| BV(tau) ||H||_1 <= B_E <= P L^{C_E}`.

Thus the strongest/direct G863 Level-1 test is verified, not merely the more structured projective criterion.

## 7. Arbitrary-log ledger

Fix desired final precision `A_0`.

1. Choose fixed `E` so G861's already-proved tensor remainder is `<=P^2 L^{-A_0-10}`. No BV claim is made for that error.
2. This fixed `E` produces a fixed exponent `C_E` in `V1(K^E)<=P L^{C_E}`.
3. Apply G863 with `B=A_0+C_E+4`.
4. Main minor integral is then `<=P^2 L^{-A_0-6}`.
5. Add the tensor remainder.
6. Restore the optional `n|N` singleton: one hard prime times natural short-side `L^1` mass is only `P L^{O(1)}`, hence smaller than `P^2L^{-A_0}` for every fixed `A_0` and sufficiently large `P`.
7. Other G861-deleted pieces are fixed-power negligible and therefore smaller than every fixed log target.

Conclusion:

`E_minor^physical <<_{A_0} P^2 L^{-A_0}`

for every fixed `A_0`.

## 8. Sign and chronology audit

- `Lambda(n)` remains the actual prime coefficient; it is not replaced by an arbitrary bounded sequence.
- residual physical Möbius signs are not reused after the Gram step;
- cross-slope `mu(d)` is used only in an exact projector and restored absolutely;
- root-number/reciprocity signs already spent upstream are not credited again;
- target fixed throughout.

## 9. G814 scope guardrail

G921 works with the original/legal G861 theorem-facing coefficient. It does not invoke a new shell-equal replacement.

G814 remains binding for major arcs: on-shell equality alone does not imply equality of major/minor pieces or main functionals. Therefore G921's positive statement is **physical Stage-B minor-arc closure only**.

Whole Stage B remains open until major/main compatibility is certified.

## 10. Diagnostic checker

`CHECKER.py` was created before final writing. It checks:

- discrete smooth sample BV versus a `C^1` variation proxy;
- direct kernel variation versus a projective-BV upper bound;
- a finite logarithmic exponent ledger for `A=1..30`, `C=0..40`.

Recorded run:

`G921 diagnostics PASS`

with

- smooth prime-BV `1.559580360767` versus proxy `1.862132541087`;
- direct kernel variation `3.640222173374` versus projective upper `10.211560746662`;
- spare log exponent `6` on the tested ledger.

Finite checks are diagnostic only.

## 11. Final mathematical status

New G921 proved items:

- prime-sampling BV lemma;
- actual physical projective-BV mass `P L^{O_E(1)}`;
- actual physical direct-kernel variation `P L^{O_E(1)}`;
- arbitrary fixed logarithmic Stage-B minor-arc saving without low-rank assumptions.

Remaining:

- Stage-B major/main-functional attachment under G814;
- whole Stage B;
- U1 equality;
- binary Goldbach.

## 12. Final validation procedure

After RESULT/TRACE stabilize:

- rerun `CHECKER.py`;
- verify frozen dependency hashes;
- verify required OPEN and minor-closure markers;
- run `git diff --check -- outputs/G921`;
- confirm scoped status only `outputs/G921/`;
- run task-scoped secret scan;
- write `RESULT.sha256`;
- freeze `RESULT.md` read-only;
- rehash and verify read-only flag;
- mark Goal plan complete;
- invoke LWS `child-complete` with the frozen hash as completion reference;
- finish durable logical session.
