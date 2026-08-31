# G541 RESULT — no current theorem gives a fixed aggregate gain beyond the I30 `15/8` wall

Date: 2026-08-31  
Durable child: `goldbach-g541-260831`  
Logical session: `s_912c203fa25243386b0315ee`

## Verdict

**LATEST-LITERATURE NO-MATCH / THEOREM-INTERFACE NO-GO.**

After auditing current primary literature through 2026-08-31, I found **no legal unconditional theorem** that improves the hostile-certified Route226/G501 balanced I30 aggregate bound

\[
\boxed{P^{15/8+o(1)}}
\]
to

\[
P^{15/8-\kappa+o(1)}
\]
for any fixed

\[
\boxed{\kappa>0}
\]
on the **full exact physical modulus family** with fixed numerator and balanced Type-II coefficients.

Thus the explicit current-literature answer is

\[
\boxed{\kappa_{\rm located}=0.}
\]

This is **not** a proof that `15/8` is mathematically optimal. It is a source-grounded certificate that the promising theorems checked here fail either quantitative normalization, modulus-family restoration, coefficient/hypothesis matching, or component-vs-whole legality.

Goldbach remains **OPEN**.

---

## 1. Exact target and why aggregate restoration is decisive

The maintained I30 packet is

\[
\mathcal T(P)=
\sum_{C\in\mathcal C(P)}
\left|
\sum_{l\sim P^{1/2}}\alpha_l
\sum_{m\sim P^{1/2}}\beta_m
 e_C(A\overline{lm})
\right|,
\tag{1.1}
\]
where

- `|C(P)|=P^(1+o(1))`;
- `A` is the fixed transformed numerator from Route214/G501;
- the Vaughan/twist coefficients are divisor-bounded;
- all mesoscopic cofactors are `P^o(1)`;
- diagonal/principal/zero/nonprimitive pieces are already separately ledgered in Route214/G501 and are not being reclassified here.

The certified off-zero estimate is

\[
\mathcal T(P)\ll P^{15/8+o(1)}.
\tag{1.2}
\]

For fixed `alpha>8/15`, `P=N^alpha`, the exact required improvement is

\[
\boxed{
\kappa>\frac{15}{8}-\frac1\alpha.
}
\tag{1.3}
\]

Because (1.1) is an `L^1` modulus sum, dualizing its outer absolute values produces arbitrary unit phases on the modulus family. Therefore a theorem for one fixed modulus must be charged for restoring approximately `P` physical moduli unless it contains a genuine joint modulus average.

If a fixed-modulus theorem saves `P^{-delta}` over a trivial inner size `P`, family restoration gives

\[
P^{2-\delta+o(1)}.
\]

To beat `15/8` requires

\[
\boxed{\delta>1/8.}
\tag{1.4}
\]

This threshold eliminates several impressive modern pointwise theorems before any extra kernel-conversion loss is considered.

---

## 2. Irving successors: the published moment hierarchy still stops exactly at `15/8`

Irving's higher-moment Type-II estimate gives, on the balanced transformed cell,

\[
A_k=\frac74+\frac1{4k},
\qquad
B_k=2-\frac1{4k}.
\]

The unique integer optimum is `k=2`, where

\[
\max(A_2,B_2)=15/8.
\]

Every other printed Irving moment is worse. This reproduces the G521 no-go.

A targeted search of primary/current literature through 2026-08-31 did not locate a successor theorem with the same required combination:

> fixed numerator + arbitrary balanced Type-II arrays + full averaged `P`-scale modulus family + exponent strictly below `15/8`.

The modern near-matches below do not supply that missing combination.

---

## 3. Bettin–Chandee and Wright: exact mappings are legal but quantitatively worse

### Bettin–Chandee

Compress the product variable exactly:

\[
n=lm\asymp P,
\qquad
\gamma_n=\sum_{lm=n}\alpha_l\beta_m,
\qquad
\|\gamma\|_2\le P^{1/2+o(1)}.
\]

Dualize the outer modulus absolute values, use `n` as the BC inverse variable, the physical modulus `C~P` as the denominator variable, and take the BC frequency variable to be a singleton. The fixed-numerator conductor is `P^o(1)` by the already-audited G501 numerator bound.

The two BC terms become

\[
P^{39/20+o(1)},
\qquad
P^{15/8+o(1)}.
\]

The first dominates, so BC is worse than the current Irving aggregate.

Keeping `l,m` separate is not a legal BC substitution: the phase contains `\overline{lm}` and cannot place one of the two factors into BC's linear frequency slot without introducing dependence on the other theorem variable.

### Wright 2026 v2

Wright's partially-fixed-denominator theorem is even closer structurally because it retains a fixed denominator factor `R`. In I30, however, the only common fixed cofactors are mesoscopic:

\[
R=P^{o(1)}.
\]

Under the same legal compression, the five Wright contributions have exponents

\[
15/8,\ 15/8,\ 39/20,\ 39/20,\ 15/8.
\]

Hence the theorem again yields a binding

\[
\boxed{P^{39/20+o(1)}}.
\]

Wright's AP-distribution corollaries are downstream dispersion theorems for unbalanced convolutions with additional Siegel–Walfisz and residue hypotheses. They cannot be reversed into a stronger arbitrary balanced reciprocal subcomponent estimate.

**Result:** Bettin–Chandee/Wright give no positive I30 `kappa`.

---

## 4. Modern fixed-modulus Kloosterman records all miss the necessary `1/8` restoration threshold

Even under the unrealistically favorable assumption that a complete-Kloosterman theorem transfers directly to the reciprocal kernel, the best relevant balanced fixed-modulus savings checked are insufficient after restoring the physical family.

| Theorem family | optimistic fixed-modulus saving `delta` | aggregate after `~P` restoration | comparison with `15/8` |
|---|---:|---:|---:|
| Pascadi favorable composite example | `1/12` | `23/12` | worse by `1/24` |
| Blomer–Pascadi 2026, all moduli | `1/32` | `63/32` | worse by `3/32` |
| Milićević–Qin–Wu, arbitrary moduli | `1/100` | `199/100` | worse by `23/200` |
| older prime critical record (`1/64` scale) | `1/64` | `127/64` | worse by `7/64` |

All satisfy

\[
\delta<1/8.
\]

Thus none can improve the aggregate wall via fixed-modulus application plus ordinary restoration.

This quantitative failure is independent of the further fact that the exact I30 phase is a reciprocal fraction rather than a complete Kloosterman sum.

---

## 5. Pascadi's actual modulus-average theorem is the closest current near-match, but its common large divisor does not exist uniformly at `P`-power scale in I30

Pascadi's current Corollary 7.9 is substantially more relevant than a fixed-modulus theorem: it averages absolute values over moduli `c~C` satisfying

\[
q\mid c
\]
for one **fixed common divisor** `q`, and it allows coefficient sequences depending on the modulus under controlled domination.

This really is a joint modulus theorem.

However, the exact G501/I30 transformed modulus has form

\[
C_{\rm phys}
=(\text{subpower cofactors})\,p,
\qquad p\asymp P
\]
with the giant prime `p` varying across the family.

After the short parameters are fixed, the common divisor shared by the whole physical family is only

\[
q_{\rm common}=P^{o(1)}.
\]

Pascadi's factor-dependent gain then produces at most a subpower improvement, for example powers comparable to `q_common^{-1/6}` in the favorable critical specialization:

\[
q_{\rm common}^{-1/6}=P^{-o(1)},
\]
not a fixed `P^{-kappa}`.

Choosing the giant prime as the common divisor is not legal for the full family because that prime varies. Splitting according to the giant prime destroys the joint average and requires restoring essentially the same `P`-sized family.

So this theorem is a genuine structural near-match, but

\[
\boxed{\kappa=0\text{ at fixed }P\text{-power scale}.}
\]

A successful successor could plausibly be a **varying-common-divisor** extension of this architecture, but that would be new input.

---

## 6. Trace-function and spectral-large-sieve routes do not furnish the missing aggregate theorem

### Trace functions

Fouvry–Kowalski–Michel–Sawin's recent bilinear trace-function theorem is for a **fixed prime modulus** and imposes geometric monodromy hypotheses on the trace function.

Even ignoring the fact that the reciprocal rank-one phase is not automatically in its favorable gallant/nonabelian class, the balanced theorem yields at best, after optimizing its integer moment parameter,

\[
\delta=1/224.
\]

That is far below `1/8`, and restoring the modulus family gives the optimistic scale

\[
P^{447/224},
\]
worse than `15/8` by `27/224`.

Thus trace-function bilinear technology as currently printed does not cross the aggregate wall.

### Spectral large sieve

Current exceptional-spectrum improvements are either

- fixed-level theorems, or
- inputs to prime/AP distribution theorems with highly structured modulus weights.

They do not give the exact I30 `L^1` reciprocal theorem with arbitrary outer modulus phases.

If one Cauchy-reduces the target, a sufficient spectral second-moment successor would have to achieve

\[
\boxed{
\sum_{C\sim P}|W_C|^2
\ll P^{11/4-2\kappa+o(1)}
}
\tag{6.1}
\]
for the exact fixed-numerator packet. No current theorem located in the audit has this statement.

Finite-Fourier conversion from a reciprocal phase to complete Kloosterman sums moves the arithmetic sequence into full `L^2` energy and introduces another dual-frequency family; the current fixed-level large sieves do not restore the missing arbitrary modulus-family cancellation for free.

So spectral technology identifies a clean future target but gives no present `kappa>0`.

---

## 7. Very recent AP-distribution papers do not legally imply a stronger reciprocal Type-II component

Runbo Li's current 2026 v6 paper proves new mean-value theorems for primes in arithmetic progressions, including bilinear modulus weights to about `x^(9/17)` and trilinear forms to `x^(17/32)`.

These are whole **prime/AP discrepancy** theorems obtained using Harman-sieve decompositions and arithmetic Type-II inputs. They are not black-box estimates for the exact reciprocal sum (1.1) with arbitrary Vaughan arrays.

Using the final AP conclusion to assert a better bound for one internal balanced Type-II component would reverse the proof direction and violate the component-vs-whole requirement in G541.

The same caution applies to strong Maynard/Lichtman/Pascadi beyond-square-root distribution results with well-/triply-well-factorable modulus weights: the outer coefficient in the exact I30 `L^1` target is arbitrary after dualization and has not been proved to belong to those special factorable classes.

Therefore these impressive distribution levels do not supply an aggregate I30 `kappa`.

---

## 8. Dong–Robles–Zeindler cannot be used as positive evidence

The local workspace contains the original v1 source of arXiv:2601.00292, whose abstract advertised a balanced `1/12` improvement for Kloosterman fractions.

The current e-print correction states that equation (2.53) missed a factor `L^2`, changing `L^5` to `L^7`, and that the argument **does not lead to the claimed improved bound**.

Accordingly G541 does not use this claim as a theorem.

The old G521 `P^(23/12)` calculation may still be read as a historical negative scale diagnostic, but it is not current positive literature evidence.

---

## 9. Final theorem-interface certificate

The audit through 2026-08-31 gives the following classification.

| Candidate route | G541 verdict |
|---|---|
| Irving higher moments | exact no-go; integer optimum is `k=2`, exponent `15/8` |
| Bettin–Chandee direct compression | legal, but includes `P^(39/20)` |
| Wright v2 fixed-factor theorem | legal compression, but binding `P^(39/20)` |
| Blomer–Pascadi all-moduli fixed-c | `1/32<1/8`; family restoration loses |
| Pascadi strongest special fixed-c factorization | `1/12<1/8`; family restoration loses |
| Pascadi Cor. 7.9 actual modulus average | closest near-match; fixed common divisor is only `P^o(1)` in full I30 family |
| Milićević–Qin–Wu fixed modulus | saving too small after family restoration |
| trace-function bilinear forms | fixed prime modulus; optimistic saving far below `1/8`; sheaf mismatch also present |
| spectral large sieve | wrong/currently insufficient averaging axis; no exact arbitrary-outer-coefficient I30 theorem |
| Maynard/Lichtman/modern AP distribution | special AP/factorable-weight whole theorems, not arbitrary reciprocal Type-II component |
| Runbo Li v6 | very recent whole prime/AP theorem; cannot be reversed to internal reciprocal component |
| Dong–Robles–Zeindler advertised improvement | current correction invalidates claimed improvement; excluded positively |

Therefore:

\[
\boxed{
\text{No current audited theorem gives a legal fixed aggregate }\kappa>0.
}
\]

The next I30 theorem remains exactly

\[
\boxed{
\sum_{C\in\mathcal C(P)}
\left|
\sum_{l\sim L}\alpha_l
\sum_{m\sim M}\beta_m
 e_C(A\overline{lm})
\right|
\ll P^{15/8-\kappa+o(1)},
\qquad \kappa>0.
}
\tag{9.1}
\]

A pre-absolute/vector-valued formulation is acceptable only if exact restoration implies (9.1).

The most plausible genuinely new directions exposed by this audit are:

- a cross-modulus reciprocal theorem allowing arbitrary outer coefficients;
- a spectral second moment at the scale (6.1);
- a Pascadi-type modulus average where the large common factor itself varies without losing the gain;
- or a new global use of the signed Möbius/kappa structure **before** the outer absolute values are introduced.

No such theorem was located in current primary literature.

Goldbach remains open.

---

## Reproducibility

`outputs/G541/exponent_audit.py` ran successfully using exact rational arithmetic and verifies the quoted fixed-modulus restoration exponents, the BC/Wright compressed exponents, the trace-function optimistic `1/224` maximum, the necessary `delta>1/8` threshold, and the relation between a hypothetical fixed `kappa` and the extended `alpha` endpoint.

Primary/project provenance and exact hashes are preserved in `TRACE.md`.

No Lean/lake command was used. No push was performed.
