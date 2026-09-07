# G925 TRACE — strict-blind complementary-divisor localization

Date: 2026-09-01 (+08:00)
Durable child: `goldbach-g925-260901`
Logical session: `s_d1442471e6f46342f44fc736`

## T01 — task and strict-blind fence

Read `tasks/G925.md` and `00_RESEARCH_PROTOCOL.md`.

Required blind fence recorded before research:

- do not read G869;
- do not read Route411;
- fixed adversarial sufficiently large even `N` only;
- preserve one-count and physical sign chronology;
- no sign reuse after positivity;
- only `outputs/G925` may be written;
- Goldbach remains open absent a complete independently audited proof.

The forbidden sources were not read during this task.

## T02 — controlling frozen inputs

Read and verified frozen/hash-valid:

- G867 RESULT: `352a1a01714fc57095709f2e1a99622fb0fd12bddc85979795307adb23582ba0`;
- G868 RESULT: `215b6272bea1857b3233c20187736eb464eeadd418e233a1a1324e202c16ac3a`;
- G826 RESULT: `10841c303568df01ff63e554fedd0329c0716b80546b5341d7633cdac64ed8e1`.

All three were read-only and matched their `RESULT.sha256` sidecars at the dependency gate.

G867/G868 provide the hostile-certified Parseval H-repair and logarithmic ledger. G826 is used only for the earlier exact coordinate/sign identity that the coherent shell factorization is `r=vD`, with `v`-dependent complementary coefficient `1/phi(v)` and physical shell sign `mu(v)mu(D)` after other fixed cell factors are suppressed. No later post-Poisson descendant family is multiplied into the pre-Poisson G868 packet.

No new external theorem is used positively, so no new primary-source theorem audit is needed.

## T03 — frozen Parseval input

On one normalized legal separated pre-h-Poisson cell, G868 certifies for the large incidence shell

`|S_D| << P sqrt(H D) / log P`,

with `D > C_* H P` and

`P=Q^beta`, `H=Q^(2 beta-1)`, `P^2=QH`, `4/7<beta<7/12`.

The physical restoration is

`H^-1 sum_s 1/phi(s) sum_{r~Q/s} mu(r) E_{r,s}`.

Instead of summing all `D|r`, retain `r=vD`.

Because `mu(r)` restricts to squarefree r:

- v and D are squarefree;
- `(v,D)=1`;
- `mu(r)=mu(v)mu(D)`.

The exact `v`-dependent divisor coefficient is `1/phi(v)` after suppressing the other fixed exact-cell factors.

## T04 — local one-count lemma

For `X>=1`, finite inclusion-exclusion gives exactly

`# {n<=X : (n,v)=1} = X phi(v)/v + O(tau(v))`.

On a dyadic interval this implies

`sum_{D~X,(D,v)=1} sqrt(D) << X^(3/2) phi(v)/v + X^(1/2) tau(v)`.

The physical squarefree restriction on D only decreases this positive sum.

Classification: proved elementary lemma. No external theorem.

## T05 — re-summed main v-tail

After the fixed-D Parseval estimate, the pre-Poisson positive majorant has prefactor

`H^-1 * P sqrt(H) / log P = P/(sqrt(H) log P) = sqrt(Q)/log P`.

For `r=vD~Q/s`, set `X~Q/(sv)`.

The main term from T04 becomes

`1/phi(v) * X^(3/2) phi(v)/v = (Q/s)^(3/2) v^(-5/2)`.

Hence the large-D main tail `v>V` is

`<< Q^2/log P * [sum_s 1/(s^(3/2)phi(s))] * [sum_{v>V} v^(-5/2)]`

`<< Q^2/log P * V^(-3/2)`.

This is the central new G925 gain.

## T06 — inclusion-exclusion error

For squarefree v, elementary factorwise bounds give

- if v is odd, `phi(v)>=sqrt(v)`;
- if 2 divides v, `phi(v)>=sqrt(v/2)`.

Therefore

`tau(v)/(sqrt(v) phi(v)) << tau(v)/v`.

Also

`sum_{v<=Y} tau(v)/v << (1+log Y)^2`

by the elementary double sum over divisors.

Thus the T04 error, after the Parseval prefactor and the polylogarithmic s range, contributes only

`Q/log P * L^O(1)`.

This is a full fixed power of Q below Q^2 and therefore arbitrary-log negligible after every fixed legal restoration.

## T07 — small-D branch

G868 already hostile-certifies `D<=C_*HP` as fixed-power negligible after the full divisor/lift restoration. Re-splitting by v cannot enlarge it. It is therefore arbitrary-log negligible and does not affect the new collar theorem.

## T08 — physical log restoration

G868 certifies:

- the two prime L2 norms yield exactly `1/log P` clean;
- the Route125 macroscopic coefficient is `asymp L`;
- `log P=(beta/2)L`, so `L/log P=O(1)` uniformly on M2;
- all remaining legal tensor/localizer/endpoint/cell costs are a fixed `L^C_rest`.

Therefore the physical v-tail is

`<< Q^2 L^C_rest V^(-3/2) + Q L^O(1)`.

For every prescribed fixed R, choose fixed B with

`3B/2 > C_rest + R`

(and any fixed margin), then `V=L^B` yields

`v>L^B => O_R(Q^2 L^-R)`.

Quantifier warning: this proves `forall R exists B(R)`, not `exists B forall R`.

## T09 — exact sign chronology

Chronology recorded explicitly:

1. Coherent shell begins with `mu(v)mu(D)` and the other fixed exact-cell data in their actual locations.
2. Cauchy is used only inside one fixed D shell; coefficient phases that enter the L2 norm are spent there, while the outer mu(D) family is not used.
3. Complete additive Parseval is likewise at fixed D.
4. For the deleted large-v tail, modulus/divisor absolute values are taken only after the Parseval gain; all outer signs on that deleted tail are then spent and never reused.
5. For the surviving small-v collar, especially v=1, stop before modulus-family positivity; mu(D), and only outer coefficient data not already spent inside fixed-D Cauchy/Parseval, remain available.
6. Do not insert post-Poisson Ramanujan mu(w) or active x,y states into the pre-Poisson count. That would mix coordinate systems/double count.

Classification: chronology audit PASS.

## T10 — v=1 top shell

At v=1:

- D=r;
- `1/phi(v)=1`;
- `mu(r)=mu(D)`.

The exact residual before modulus triangle is schematically

`T_top = H^-1 sum_s 1/phi(s) sum_{D~Q/s} mu(D) rho_{s,D} S_D`,

where rho contains only inherited outer legal data that remain linear after the fixed-D Cauchy/Parseval construction of S_D; phases already absorbed in L2 are not reusable.

If modulus absolute values are taken, the same Parseval summation gives

`|T_top_clean| << Q^2/log P`.

Route125 `+L` consumes the clean `1/log P`, leaving the critical `Q^2` scale before fixed positive restoration logs.

Thus v=1 has no certified spare negative logarithm under the current positive architecture.

Important: this is an upper-bound obstruction, not a lower bound asserting actual saturation.

## T11 — fixed v>1 cannot be discarded by size alone

For each fixed squarefree v, the re-summed main majorant carries only the constant `v^(-5/2)`. That does not tend to zero with N.

Therefore G925 does NOT prove that only v=1 survives. It proves compression to a polylogarithmic collar `v<=L^B(R)`. The v=1 top shell is the cleanest/largest member, but every fixed small v can remain at the same logarithmic scale up to a constant factor.

This is the sharp obstruction found under strict blindness.

## T12 — successor theorem target

A theorem capable of crossing the remaining wall should preserve the D-family sign before positivity, uniformly over the residual collar. A robust target is

`|sum_{D~X,(D,vs)=1}^{sf} mu(D) rho_{s,v,D} S_D|`

`<< (P sqrt(H)/log P) X^(3/2) L^-A0`,

uniformly for polylogarithmic v,s and legal fixed cells, with A0 quantitatively exceeding the fixed restoration exponent. An arbitrary-fixed-log version would automatically pay all fixed bookkeeping losses.

Potential resources are the still-linear outer mu(D) sign, root-number/kappa correlation, or a non-complete sampling theorem. None is proved here.

## T13 — strict-blind final classification

- large-v tail after exact v retention: PROVED arbitrary-fixed-log negligible with B=B(R);
- one universal B independent of R: NOT proved by this positive argument;
- v=1 top shell: exact critical residual with mu(D) still available before modulus positivity;
- fixed v>1 inside collar: not deleted by size alone;
- new external theorem: none;
- target averaging: none;
- Lean/lake: none;
- push: none;
- G869: not read;
- Route411: not read;
- M2: OPEN;
- binary Goldbach: OPEN.

## T14 — finite diagnostics

`CHECKER.py` completed successfully:

```text
G925 diagnostics PASS
checked squarefree phi bound through 2000
checked inclusion-exclusion discrepancy and dyadic weighted-count samples
checked Parseval prefactor exponent identity
finite checks are diagnostic only
```

These checks are sanity diagnostics only; the infinite estimates are proved analytically in RESULT.md.
