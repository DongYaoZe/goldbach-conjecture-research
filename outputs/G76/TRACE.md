# G76 TRACE

Date: 2026-08-29
Durable child: `goldbach-g76-260829`
Logical session: `s_dd662a03f90922195e44d518`

## Constraints respected

- Wrote only under `outputs/G76/`.
- No Lean/lake command was run.
- No git push was performed.
- Work was done in a new durable Goal-mode logical session and bound to the requested child id.

## Material read

1. `00_RESEARCH_PROTOCOL.md`.
2. Task packets `G54.md`, `G57.md`, `G70.md`, `G76.md`.
3. Parent routes:
   - `PARENT_ROUTE_006_exact_triangular_signed_criterion.md`
   - `PARENT_ROUTE_006_BV_signed_scalar_criterion.md`
   - `PARENT_ROUTE_010_exact_joint_margin_extremizer.md`
   - `PARENT_ROUTE_014_budgeted_one_hole_extremizer.md`
   - `PARENT_ROUTE_018_unique_divisor_shell_obstruction.md`
   - `PARENT_ROUTE_035_canonical_omega4_two_dimensional_upper_sieve.md`
   - `PARENT_ROUTE_052_dual_modulus_local_prime_detector.md`
4. Prior adversarial results `outputs/G54/RESULT.md`, `outputs/G57/RESULT.md`, `outputs/G70/RESULT.md`.
5. Primary Wu source: J. Wu, *Chen's double sieve, Goldbach's conjecture and the twin prime problem, 2*, arXiv:0709.3764 / Acta Arith. 131 (2008). Checked Lemma 2.2 and proof on pp. 4--6: the coefficient combination `3 U1 + U2 - U3 - U4 + U5 + U6 - 2 U7 - U8 - U9 - U10 - U11`; `U7` ordered range; and, crucially, the one-sided steps (2.3)--(2.6), including dropping a nonnegative term and lower-bounding `Delta_2` to create `U10,U11`.
6. Primary Li source: Runbo Li, *On Chen's theorem, Goldbach's conjecture and almost prime twins II*, Mathematical Reports 28 (2026), 39--61. Checked pp. 11--12, equations (26)--(28): `S11` is switched to `A'`; its residual `m` is `P1` or `P2`; the later Buchstab primes factor the switched prime-side variable, not the original complement.

## Exact Route006 block used for Abel summation

For a dyadic complementary-modulus block `H <= k < 2H`, the physical piece is

`P_H = - sum_{d>alpha} mu(d) log d * sum_{H<=k<2H, dk<N} mu^2(dk) Lambda(N-dk)`,

with `alpha = sqrt(N)/(log N)^L`.

For a real cutoff `D`, define the unweighted prefix

`F_H(D) = - sum_{alpha<d<=D} mu(d) * sum_{H<=k<2H, dk<N} mu^2(dk) Lambda(N-dk)`.

The inner `dk<N` condition is retained, so a single outer endpoint `D<N/H` is harmless. Exact strict-integer endpoints are handled by taking the right-continuous step function `F_H` and the last admissible integer divisor below `N/H`.

Partial summation gives exactly

`sum_{alpha<d<=B} a_d log d = F_H(B) log B - int_alpha^B F_H(t) dt/t`,

where `a_d` is the unweighted outer summand and `F_H(alpha)=0`. Equivalently,

`= log(alpha) F_H(B) + F_H(B) log(B/alpha) - int_alpha^B F_H(t) dt/t`.

Therefore an identically zero cutoff-prefix would indeed remove the derivative logarithm. Abel summation itself is not the obstruction.

## Two different cutoff constructions must not be conflated

### A. Artificial common Wu cutoff

For a squarefree complement `m` in the canonical ordered U7 geometry, write its two smallest prime factors as `p1<p2`, put `d0=p1 p2`, residual `k=m/d0`, and multiply every pointwise Wu indicator `U1,...,U11` by the same common support factor

`1_{alpha<d0<=D} 1_{H<=k<2H} mu^2(m) Lambda(N-m)`.

On the canonical `Omega=3` cell, the active multiplicities are still

`U1=1, U2=1, U3=2, U7=1`, all other displayed terms zero,

so the Wu point coefficient is

`3+1-2-2=0`

for every real `D`: before `D=d0` all four contributions are gated off, and after `D=d0` all four turn on simultaneously. The reflected-prime `Lambda(N-m)` is a common nonnegative factor, the `p1<p2` order is unique on squarefree support, the Route006 threshold is the common gate `d0>alpha`, and the dyadic residual gate is also common. Thus this artificial prefix has an exact zero and Abel would preserve it.

But this is not the Route006 `d`-prefix. `U1,U2` have no extracted `d`; `U3` extracts single primes; only `U7` explicitly extracts the canonical pair `p1p2`. The artificial common gate uses knowledge of the full ordered factorization of `m` to retrofit `p1p2` onto terms that do not carry that divisor in Wu's sieve sums.

### B. Natural/source-syntactic cutoff

If one instead inserts the moving product cutoff only where the relevant extracted variables actually occur, the canonical `Omega=3` coefficient is not uniform in `D`. In the root-adjacent cell `p1,p2` are far below `alpha`, while `d0=p1p2>alpha`. Thus `U1,U2,U3` are already present throughout the Abel range, whereas the `-2U7` term turns on only at `D=d0`. The point coefficient is

- `2` for `alpha < D < d0`, since `3+1-2=2`;
- `0` for `D >= d0`, after `-2U7` appears.

So even the Wu certificate's own natural variables exhibit a boundary crossing unless one imposes the non-source common gate described in A.

## Fixed-H Route006 obstruction

For the canonical `Omega=3` point

`m=p1 p2 p3`, `d0=p1p2>alpha`, `k=p3 in [H,2H)`,

Route006 contains the physical block summand

`- log(d0) Lambda(N-m)`

because `mu(d0)=+1` and `mu^2(m)=1`.

After removing `log d`, the actual fixed-H prefix for this point is simply

- zero for `D<d0`;
- `-Lambda(N-m)` for `D>=d0` (until the physical upper endpoint).

There is no `U1/U2/U3` Route006 summand in this same `d`-prefix/H block that turns on with it. Therefore `F_H(B)` is not zero. Abel's boundary term contains

`-Lambda(N-m) log B`,

and at the root endpoint `log B=(1/2+o(1))log N`. Summed over the canonical three-prime support, the unweighted reflected-prime mass is only at the `N/log^2 N` scale by the same prime-density count used in G54, so the boundary term is back at the bad `N/log N` scale. The derivative logarithm has not been removed; it has merely moved into the Abel endpoint.

This remains true before Cauchy or absolute values.

## Global divisor-prefix diagnostic

As a secondary check, if one drops the fixed-H localization and lets a squarefree three-prime complement contribute through every high divisor, the true unweighted Route006 prefix still does not match the Wu zero. For `m=q1 q2 q3`, the coefficient is

`A_D(m) = - sum_{d|m, alpha<d<=D} mu(d)`.

A concrete exact example with `(q1,q2,q3)=(11,13,101)`, `alpha=100` has high divisors

`101, 143, 1111, 1313, 14443`

with `-mu(d)` equal to

`+1,-1,-1,-1,+1`,

so the successive prefixes are

`1,0,-1,-2,-1`.

Thus the full high-divisor prefix is neither pointwise zero nor uniformly zero in the cutoff. This agrees with Routes018/052: restoring the whole divisor lattice produces the localized prime detector, not the Wu certificate.

## Why Wu's one-sided proof cannot repair the mismatch

Wu Lemma 2.2 is not an arithmetic-function equality. The proof of (2.2) uses one-sided inequalities: in (2.3) a nonnegative term is dropped, and in passing from (2.6) to the final formula `Delta_2` is lower-bounded by differences that create `U10,U11`. Therefore the pointwise balanced coefficient `0` is a property of the final signed certificate, but it does not give an identity replacing the Route006 canonical-pair indicator.

Removing `log d` first does not change this logical type. To turn the artificial zero of construction A into a Route006 equality one would still have to multiply/substitute a one-sided Chen/Wu certificate into a signed centered discrepancy. That is the same first incompatibility identified by G70, only with the derivative weight temporarily absent.

## Alpha, order, H, reflected weight, and centering audit

- **Order:** squarefree support gives distinct primes, and the U7 residual sieve makes `p1<p2` the two smallest relevant factors. No tie boundary exists.
- **Alpha:** the canonical Route006 cell is relevant only for `p1p2>alpha`. The common-gated artificial Wu zero respects this; the real Route006 prefix has its jump exactly there/above there.
- **Dyadic H:** for canonical `Omega=3`, `H~p3`. Since `p1p2>alpha` and `p1<p2<p3`, one has `p2>sqrt(alpha)` and hence `H >= N^(1/4)(log N)^(-L/2+O(1))`. Thus `log H` is a fixed positive fraction of `log N`.
- **Reflected prime:** `Lambda(N-m)` is common and nonnegative on the physical point, so it does not destroy a genuine pointwise zero. It also cannot create a missing compensator for the real Route006 prefix.
- **Centered mean:** the mean term has no condition `k|m` and therefore no pointwise complementary divisor `d=m/k`, so it has no factor-by-factor Wu cutoff. There is no exact centered Abel-Wu identity. However, in this canonical H range, Route011/G57's Huang--Li difference-of-initial-sums argument gives the whole unpartitioned block mean `O_A(N/log^A N)` for every fixed `A`. Hence the mean may be removed globally before physical factorization; it is not the main obstruction. What is invalid is assigning a Wu subcell mean and assuming the same cancellation pointwise.
- **Reciprocal G70 bridge:** if the residual prime `p3>alpha`, swapping `(d,k)` gives the exact physical coefficient `log(k/d)`. But the swapped term lives in the dyadic block `H'~d`, not generally the original `H~k`. Thus fixed-H Abel summation does not inherit the reciprocal cancellation unless the blocks are self-reciprocal or paired before absolute values. This is useful but distinct from a uniform Wu cutoff zero.

## Abel decision

Let `W_H(D)` denote the artificial common-gated Wu signed combination. Then on canonical `Omega=3`, `W_H(D)=0` for every `D`, and both its Abel boundary and integral are exactly zero.

Let `F_H(D)` denote the actual Route006 unweighted physical prefix. Then on the same point `F_H` has a nonzero jump `-Lambda(N-m)` at `D=p1p2`; its terminal value is nonzero. Hence the Abel boundary restores a factor `log N`, giving the same `N/log N` scale that G54/Routes026--027 identify as the missing-log branch.

Therefore the attempted route fails at the equality/transport step, not at the calculus of partial summation.

## Conditional Omega=4 remainder

If a future argument did produce a genuine Route006 prefix identity that annihilates the canonical `Omega=3` branch before Abel, the surviving canonical ordered `Omega=4` physical sector is already controlled by Route035 as hostilely audited by G57:

per root-adjacent dyadic H block,

`|P_{H,can,Omega4}| <<_L N (loglog N)^5/(log N)^3 + N^(3/4+o(1)) + N^(1/2+o(1)) = o(N/log^2 N)`.

Summing all root-adjacent H blocks costs only one more `O_L(loglog N)` factor, still

`O_L(N (loglog N)^6/(log N)^3) + N^(3/4+o(1)) = o(N/log^2 N)`.

Route035 already includes the Route006 `log d` coefficient, so no extra derivative loss remains in that sector.

## Final classification reached in this child

- Abel/partial summation preserves an identically zero cutoff-prefix: **proved**.
- A common-factorization-gated Wu `Omega=3` prefix can be made identically zero: **proved but artificial**.
- That prefix equals the actual Route006 `d`-prefix: **refuted**.
- Natural/source-syntactic Wu terms stay zero across the moving cutoff: **refuted; U7 crosses separately**.
- Fixed-H Route006 canonical `Omega=3` unweighted prefix is zero at the terminal cutoff: **refuted**.
- Abel removes the Route006 derivative logarithm in this architecture: **refuted; endpoint term restores it**.
- Centering is the first obstruction: **no; the whole root-block mean is separately negligible**.
- The first obstruction is the absence of an exact identity transporting the one-sided Wu certificate into the Route006 prefix: **confirmed**.
- Conditional canonical `Omega=4` remainder after a hypothetical successful transport: **already `o(N/log^2 N)` by Route035/G57**.
- Goldbach conjecture: **open**.
