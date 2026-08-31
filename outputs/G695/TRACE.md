# G695 TRACE — full near-primitive composite-conductor M2 logarithmic-saving attack

Date: 2026-08-31  
Durable child: `goldbach-g695-260831`  
Logical session: `s_a2c063e86baa8533f09a1afb`

## Task

Attack the full near-primitive squarefree composite-conductor M2 wall at `r=Q^(1-o(1))`, retaining fixed adversarial even `N`, physical `mu(r)`, Gauss/root-number phase, material `H_chi`, both prime character polynomials, and exact small quotient / numerator / coprimality descendants. Seek any true negative power of `log N`; no whole-route closure unless actually proved.

## Protocol

Read `tasks/G695.md` and `00_RESEARCH_PROTOCOL.md`. No blindness fence was specified. Only `outputs/G695` is written. No target average. No Lean/lake. No push.

## Durable binding

Started logical session `s_a2c063e86baa8533f09a1afb` in Goal mode and bound

`goldbach-g695-260831`.

## Project inputs inspected

- Route194 hostile-certified repaired M2 conductor critical.
- Route206 hostile-certified polylog lift compression.
- Route218 post-polylog M2 obstruction map.
- Route249/G566/G571 common-frequency small quotient + corrected `(t,c)` descendant geometry.
- Route268/285 reciprocal-prime no-go/targets.
- Route299/311/324 grouped semiprime Bettin--Chandee component, as comparison only.
- Route327 Mobius-modulus theorem target.
- Route338 candidate one-extra-log boundary from G679.
- G446/G448/G450 conductor decomposition and exact Gauss factorization.
- G462/G476/G477/G518 root-number/projector/positive-moment saturation guardrails.
- G550/G589 prescribed-prime-factor density warning in another route, used only as structural comparison.
- G679 source-legal prime-conductor boundary benchmark.

G686 had no final RESULT at continuation time and was not used.

## Primary source used positively

Henryk Iwaniec, *The large sieve with prime moduli*, Rev. Mat. Iberoam. 38 (2022), 2337--2354.

Local primary PDF:
`literature/iwaniec_2022_large_sieve_prime_moduli.pdf`
SHA-256:
`86c22dd08687effb6e458e45c33ef4220f3f02860575eb488d87be6db29a568b`.

Directly inspected:

- Theorem 1: prime-modulus large sieve with `loglog Q / log(Q/sqrt X)` scale for general coefficients.
- Theorem 2: true-order `Q^2/log D` bound after excluding a suitable product of small primes, with `D=Q/sqrt X` and printed `X<=Q^2 z^-2` condition.
- Theorem 4: endpoint character/additive version has a crop; not used for the G695 positive attachment.

The semiprime coefficient is supported on products of physical primes `~P`, hence is automatically coprime to the small-prime product in Theorem 2.

## T01 — maintained critical scale

Balanced M2:

`4/7<beta<7/12`,
`Q=N^(1/2)`,
`H=Q^(2beta-1)`,
`P=Q^beta`,
`U=P^2=QH`.

Near-primitive theorem-facing packet:

`sum_{r~Q} mu(r)/phi(r) sum_{chi mod r}^* tau_r(chi) chi_bar(N) H_chi P1_chi P2_chi`.

All polynomial conductor drops are already power-small; lift quotient can be compressed to polylogarithmic range. Generic conductor-aware Cauchy/large sieve stays at `Q^2 H L^O(1)`.

## T02 — first attempted grouping and correction

Initial idea: factor composite `r=p0 s`, keep `s,chi_s` as vector coordinate, and combine `H_chi` with one physical prime polynomial to obtain length `HP`. This would suggest threshold `p0>Q^((3beta-1)/2)`.

Hostile correction: illegal. `H_chi` uses `chi_bar(h)` while `P_chi` uses `chi(p)`, so

`H_chi P_chi = sum_{h,p} a_h b_p chi(p h^{-1} mod r)`.

The inverse depends on the varying prime modulus. There is no modulus-independent integer coefficient sequence of length `HP` for Iwaniec's theorem.

This invalidates the `(3beta-1)/2` threshold for this route.

Legal grouping:

`P1_chi P2_chi = sum_{u~U} c_u chi(u)` with `U=P^2`.

Unique factorization on separated prime boxes gives

`sum |c_u|^2 << U/L^2` up to fixed tensor logs.

Therefore the designated conductor prime must satisfy `p0>Q^(beta+eps)`.

## T03 — concrete giant conductor prime

Choose

`p0~Q^(3/5)`.

Uniform M2 margins:

`3/5-beta >= 1/60`,
`(p0^2/U)` exponent `6/5-2beta >=1/30`.

Thus Iwaniec Theorem 2's subpower length restriction has a fixed-power margin on the whole M2 strip.

Exact checker later verifies these fractions.

## T04 — CRT factor interface

For squarefree `r=p0 s`, primitive `chi mod r` factors uniquely as `chi0 chi_s`, with `chi0` nonprincipal mod prime `p0` and `chi_s` primitive mod `s`.

For fixed `(s,chi_s)`, the semiprime polynomial is

`sum_u c_u chi_s(u) chi0(u)`.

The sequence `c_u chi_s(u)` is independent of the varying prime modulus `p0`, retains the complementary CRT character exactly, and has norm at most `sum|c_u|^2`.

This is a legal Iwaniec interface.

The normalized Gauss factor is bounded by

`sqrt(r)/phi(r) << Q^-1/2 loglog Q`.

Root-number and `mu(r)` phases remain attached until the later Cauchy step; after Cauchy they are treated as spent and never reused.

## T05 — prescribed conductor-factor cell

For fixed `J>=1`, define a deterministic cell

`r=p0 q2 ... qJ w ~Q`,

where `p0~Q^(3/5)` and each additional `qi` is prime in one prescribed positive-power dyadic window. `w` is the forced complementary squarefree cofactor.

Elementary prime upper bounds give

`#F_J << Q/L^J`.

Writing `s=r/p0~S`, and using `phi*(s)<=s`,

`sum_{s in cell} phi*(s) << S^2/L^(J-1)`.

Concrete J=2 witness cell:

`p0~Q^(3/5)`, `q~Q^(1/10)`, `w~Q^(3/10)`.

Target-divisor overlaps of the giant prescribed prime are O(1) choices and fixed-power negligible.

## T06 — H moment

Because `H<r`, full character orthogonality on each fixed conductor is diagonal on the h interval. Primitive characters form a subset:

`sum_{chi mod r}^* |H_chi|^2 <= phi(r) sum_h |a_h|^2`.

Summing the cell gives

`M_H(F_J) << Q^2 H / L^J`

up to fixed tensor/localizer logs.

No signed phase is used.

## T07 — semiprime moment

For each fixed `(s,chi_s)`, Iwaniec Theorem 2 on prime `p0~R` gives

`sum_{p0 prime} sum_{chi0 nonprincipal} |sum_u c_u chi_s(u)chi0(u)|^2`
` << (R^2/L) * (U/L^2)`

up to fixed tensor logs.

Summing over complementary coordinates and using

`sum_s phi*(s) << S^2/L^(J-1)`

gives

`M_U(F_J) << Q^2 U / L^(J+2)`.

Log sources:

- J-1 extra prescribed conductor primes;
- one Iwaniec prime-modulus log;
- two physical prime-density logs in `sum|c_u|^2`.

## T08 — Cauchy and physical restoration

Cauchy with the composite totient maximum gives

`|G_J| << Q^-1/2 loglogQ * sqrt(M_H M_U)`.

Power identity using `U=QH`:

`Q^-1/2 sqrt((Q^2H)(Q^2U)) = Q^2H`.

Log identity:

`(J+(J+2))/2 = J+1`.

Therefore clean theorem-facing component:

`G_J << Q^2H loglogQ / L^(J+1)`

up to fixed tensor logs.

Restore the single macroscopic Route125 positive logarithm and then `H^-1`:

`B_J << N loglogN / L^J`.

Consequences:

- J=1: boundary strength only under crude composite totient loss;
- J=2: `N loglogN/L^2=o(N/L)` on the clean cell;
- sufficiently large fixed J beats any fixed legal descendant/tensor logarithmic restoration budget on that prescribed-factor component.

## T09 — why fixed factor cells do not cover the whole composite family

The gain depends on fixed factor scales. The giant factor range contains O(L) ordinary constant-ratio dyadic scales. Cellwise triangle restoration can consume the Iwaniec/density logarithm. Each additional freely varying prescribed factor similarly restores a harmonic scale integral.

Thus the component theorem does not imply an unrestricted squarefree-composite theorem.

For fixed `Omega(r)=J`, the Mobius sign is constant `(-1)^J`, so it cannot repair the lost scale summation inside that fixed-J sector.

This is an architecture limitation, not an impossibility theorem for a new cross-scale signed theorem.

## T10 — primitive-character sparsity no-go

For odd squarefree `r`,

`phi*(r)=prod_{p|r}(p-2)` and
`phi*(r)/phi(r)=prod_{p|r}(1-1/(p-1))`.

If all `p|r` exceed z, the ratio differs from 1 by at most `O(omega(r)/z)`. Hence there is no uniform negative power of log from primitive-character cardinality on composite conductors.

This agrees with the exact G476 root-number/divisor projector: the full-conductor `m=1` reciprocal face survives with coefficient one.

## T11 — vector-valued positive norm no-go

For any Hilbert vector `v_{r,chi}` and unit phases `z_{r,chi}`,

`sum ||z v||^2 = sum ||v||^2`.

Therefore positive vector large sieves cannot exploit `mu(r)` or root-number unit phases after norming. Their use is only to preserve CRT coordinates long enough to exploit prime-modulus sparsity, as in T07.

## T12 — descendant compatibility

The exact polylog lift/small quotient/numerator/coprimality families are retained as fixed cells. Giant `p0` is power-separated from every polylog factor. Unit/gcd masks either stay in the complementary coordinate or remove support. No arbitrary representation-dependent coefficient is inserted into the Iwaniec semiprime sequence.

Full restoration has a fixed log budget. The arbitrary fixed-J component theorem can absorb it by taking J large enough, but this still does not cover unrestricted factor scales.

## Exact checker

`check_g695.py` verifies:

- beta endpoints;
- `alpha=3/5` uniform margin `1/60`;
- `R^2/U` worst exponent margin `1/30`;
- concrete J=2 exponents `3/5+1/10+3/10=1`;
- exact Cauchy power identity;
- exact logarithm ledger `J -> J+1 -> J` after physical log restoration.

## Final classification before freeze

- real new composite prescribed-factor component theorem: **PASS**;
- legal designated-prime threshold is `alpha>beta`, not `(3beta-1)/2`: **proved repair**;
- J=2 clean component gives `o(N/L)`: **PASS**;
- sufficiently large fixed J absorbs arbitrary fixed descendant log budget on prescribed cells: **PASS**;
- unrestricted positive-density squarefree composite near-primitive family: **OPEN**;
- root-number/Mobius phase gives free positive-norm log: **NO**;
- primitive-character cardinality gives uniform log: **NO**;
- whole M2: **OPEN**;
- Goldbach: **OPEN**.

## Final validation / durable completion

- `python outputs/G695/check_g695.py`: PASS (`G695 EXACT LEDGER CHECKS PASS`).
- `git diff --check -- outputs/G695`: PASS.
- `secret_scan` over `outputs/G695/**`: no findings.
- Scoped status before completion: only `?? outputs/G695/`; no G695-owned write outside the task directory.
- `RESULT.md` frozen read-only.
- Frozen RESULT SHA-256: `492530726645317a9817a6ef7a7a758e9f24279d5e1c50f581b3cdfcfdd0b76a`.
- `RESULT.sha256` contains that exact digest.
- `child-complete goldbach-g695-260831` succeeded with `durable_task_status=completed`, `legacy_task_state=COMPLETED`, generation 0, protocol revision 1, and the same completion ref.
- No Lean/lake. No push.
