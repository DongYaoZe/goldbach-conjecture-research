# G34 RESULT — adversarial audit of Huang–Li wedge repair, Sections 5–8

## Final verdicts

**Huang–Li wedge repair (Sections 5–8): `repair_has_fixable_gap`.**

The analytic repair itself survives the hostile audit: after the missing wedge is written correctly, its main term is `O_{A,theta}(N/(log N)^A)` under Huang–Li's original full ordinary-EH hypothesis, and the finite-`b` to infinite-`b` extension, Euler product, and weighted use of Huang–Li Lemma 2 all close. However, the literal Section 6 small-`t` estimate in `PARENT_ROUTE_005` loses one logarithm: from `|a_N(d)| << (log d)^2/d` one obtains a partial sum of size `O((log t)^3)`, not `O((log t)^2)`. Keeping the correct cubic logarithm leaves the conclusion unchanged. The later parent self-audit already contains this correction.

**Cantarini Theorem 7 displayed proof: `wedge_not_justified_from_stated_inputs`.**

For fixed `theta<1/2`, the missing ordinary wedge can be repaired using the classical Bombieri–Vinogradov theorem, because the required moduli `N^theta (log N)^{O(1)}` lie below level `1/2` for sufficiently large `N`. For general `theta>=1/2`, Cantarini's endpoint-only classical diagonal input (2.1) does not supply the varying lower endpoints required by the wedge, and no target-change, reciprocity, partial-summation, or standard large-sieve argument found in this audit repairs that loss. This is a statement about the displayed proof, not a claim that Theorem 7 is false.

There is also a **separate log-range quantifier gap** in Cantarini Theorem 7: it fixes one `C>0` in the range `q<=N^theta log^C N`, while the proof takes `B=log^{A+4}N` and therefore needs moduli up to `N^theta log^{2A+8}N` for arbitrary desired saving exponent `A`. A fixed `C` does not support all `A` in the proof as written.

---

## Sources checked

1. Jing-Jing Huang and Huixi Li, **On the connection between the Goldbach conjecture and the Elliott-Halberstam conjecture**, arXiv:2005.03811v2, revised 28 Aug 2022. Relevant items: the ordinary EH definition; Theorem 1.1; Lemma 2, equations (8)–(9); Lemma 3; equations (14)–(21), especially the equation-(18) complementary-divisor step audited by the parent/G33.
2. Marco Cantarini, **Averages of diagonal Elliott-Halberstam problem twisted by Möbius function with Sobolev and Hölder-Zygmund weights**, arXiv:2607.09110v1, 10 Jul 2026. I independently fetched the arXiv source and inspected the primary TeX. Relevant item: Theorem 7 (`thm:GB proof DIAG`), its endpoint classical hypothesis (2.1), and the proof line `Continuing to follow [HL2020], we split S_2(alpha)`.
3. Current-version checks on 2026-08-28: arXiv export requests for `2005.03811v3` and `2607.09110v2` both returned HTTP 404; current search/author records still list Huang–Li v2 and Cantarini v1. No targeted correction/erratum addressing the wedge was found.

No local Lean compilation was performed. No push was performed.

---

## 1. Infinite-`b` extension with the extra `dK`

**Status: `proved_lemma`.**

Let

`alpha=N^theta`, `K=(N-1)/alpha`, `B=(log N)^(A+4)`.

After the wedge is expanded by `mu^2(dk)=sum_{b^2|dk}mu(b)` and the ordinary-EH main term is extracted, the main contribution has the form

`M_W = K sum_{d<=alpha} mu(d) log(1/d) d sum_{b<=B,(bd,N)=1} mu(b)/phi([b^2,d])`.

For squarefree `b,d`, Huang–Li's exact identity is

`1/phi([b^2,d]) = phi((b,d))/(b phi(b) phi(d))`.

Discarding coprimality/squarefree restrictions only for an absolute upper bound, the error from extending `b<=B` to all `b` is at most

`K log N * T(B,alpha)`,

where

`T(B,alpha) = sum_{d<=alpha} d/phi(d) sum_{b>B} (b,d)/(b phi(b))`.

Use

`(b,d)=sum_{r|(b,d)} phi(r)`

and write `b=r b1`, `d=r d1`. Since `phi(rs)>=phi(r)phi(s)`, one gets

`T(B,alpha) <= alpha sum_{r<=alpha} 1/(r phi(r)) U(B/r)`,

with

`U(x)=sum_{m>x}1/(m phi(m))`.

The standard average

`sum_{m<=X} m/phi(m) << X`

implies by partial summation that `U(x)<<1/x` for `x>=1`, while `U(x)=O(1)` for `0<x<1`. Hence

`T(B,alpha) << alpha/B * sum_{r<=alpha}1/phi(r) << alpha log(alpha)/B`.

Therefore

`b-extension error << K alpha log N log(alpha)/B << N (log N)^2/B`.

With `B=(log N)^(A+4)`, this is `O_A(N/(log N)^A)` with spare powers of `log N`. The extra factor `dK` is therefore harmless once it is explicitly retained.

---

## 2. Euler-product coefficient

**Status: `proved_lemma`.**

Fix squarefree `d` with `(d,N)=1`. After extending the `b`-sum to infinity, its coefficient is

`sum_{(b,N)=1} mu(b) phi((b,d))/(b phi(b))`.

The Euler factor at a prime `p not| N` is

- `1-1/[p(p-1)]` if `p not| d`;
- `1-1/p=(p-1)/p` if `p|d`.

Factoring out

`A_p=1-1/[p(p-1)]`,

the second local factor contributes the ratio

`((p-1)/p)/A_p = (p-1)^2/(p^2-p-1)`.

This is exactly Huang–Li's `g_N(p)` from equation (9). Consequently

`sum_{(b,N)=1} mu(b) phi((b,d))/(b phi(b)) = A(N) g_N(d)`

and the wedge main term becomes

`M_W = K A(N) sum_{d<=alpha,(d,N)=1} mu(d) log(1/d) d g_N(d)/phi(d) + O_A(N/log^A N)`.

Thus the Euler-product coefficient used in the repair is correct.

---

## 3. Huang–Li Lemma 2: uniformity and weighted Abel summation

### 3.1 What Lemma 2 actually gives

**Status: `literature`, with uniformity independently audited from the proof.**

Huang–Li Lemma 2, equation (8), states for positive even `N` and real `R` satisfying `log N << log R` that

`A(N) sum_{d<=R,(d,N)=1} mu(d) log(1/d) g_N(d)/phi(d)`

`= S(N) + O(exp(-c_2 sqrt(log R)))`.

The proof is important because the lemma statement alone does not spell out all dependence on the implicit constant in `log N << log R`. In the proof, the only `N`-growth entering the contour estimate is bounded by factors such as

`exp((log N)^(1/4))` and `exp((log N)^(1/4)) log N`.

Under a fixed relation `log N <= C log R`, these become `exp(c_3(C)(log R)^(1/4))`. With Huang–Li's choice `T=exp(sqrt(c log R))`, the negative `sqrt(log R)` exponent dominates the fourth-root term once `R` passes a threshold depending on `C`. Therefore, for fixed `theta>0`, the exponential error can be made uniform in `N` for `R=N^theta`.

The same proof is uniform for every

`t in [R^(1/2),R]`,

because throughout this interval

`log N <= (2/theta) log t`.

Thus the parent is allowed to apply Lemma 2 uniformly on the upper half of the Abel integral, with constants/asymptotic threshold depending on fixed `theta`.

### 3.2 The literal small-range error in Section 6

**Status: `refuted` as written, but `fixable`.**

Huang–Li prove

`|a_N(d)| << (log d)^2/d`,

where

`a_N(d)=1_(d,N)=1 mu(d)log(1/d)g_N(d)/phi(d)`.

Therefore

`sum_{d<=t}|a_N(d)| << (log(2t))^3`,

not `O((log t)^2)` as the literal Section 6 text states. Hence

`integral_1^{R0}|A_N(t)|dt << R0 (log R)^3`.

This one-power correction is harmless. The later parent self-audit Section 10.2 already uses the cubic logarithm.

### 3.3 Correct Abel argument

**Status: `proved_lemma` from Huang–Li Lemma 2.**

It is cleaner to avoid dividing by `A(N)`. Define

`F_N(x)=A(N) sum_{d<=x} a_N(d)`.

Let `X=floor(alpha)` and `X0=X^(1/2)`. Abel summation gives

`A(N) sum_{d<=X} d a_N(d) = X F_N(X) - integral_1^X F_N(t)dt`.

On `[X0,X]`, Lemma 2 uniformly gives

`F_N(t)=S(N)+O_theta(exp(-c_theta sqrt(log t)))`.

The singular-series constant **does not cancel exactly**. It leaves the boundary contribution

`S(N) X0`.

The pieces are bounded by

`X exp(-c sqrt(log X)) + integral_{X0}^X exp(-c sqrt(log t))dt`

`<<_theta X exp(-c'_theta sqrt(log X))`,

`S(N)X0 << X^(1/2) log log(3N)`,

and

`integral_1^{X0}|F_N(t)|dt << X^(1/2)(log X)^3`.

Thus

`A(N) sum_{d<=alpha,(d,N)=1} mu(d)log(1/d)d g_N(d)/phi(d)`

`<<_theta alpha exp(-c'_theta sqrt(log alpha)) + alpha^(1/2)(log N)^3 log log(3N)`.

Multiplying by `K<N/alpha` gives

`M_W <<_theta N exp(-c''_theta sqrt(log N))`

`+ N alpha^(-1/2)(log N)^3 log log(3N) + O_A(N/log^A N)`.

Because `alpha=N^theta` with fixed `theta>0`, both displayed terms are `O_{A,theta}(N/(log N)^A)` for every fixed `A`.

**Conclusion:** after the one-log correction, the wedge main term is negligible to arbitrary logarithmic order under Huang–Li's stated setting.

---

## 4. Consequence for Huang–Li's conditional theorem

**Status: `conditional` on Huang–Li's unproved EH and `EH_mu` assumptions.**

This G34 audit found no obstruction in Sections 5–7 to the parent repair. Combined with the separately audited exact wedge identity and the full ordinary-EH two-endpoint control, the missing triangular region can be bounded by

`W_alpha(N)=O_{A,theta}(N/(log N)^A)`.

Therefore the equation-(18) omission is repairable under Huang–Li's original full ordinary-EH hypothesis (with the corrected bookkeeping `B=(log N)^(A+4)`) and their Möbius-twisted EH hypothesis.

This does **not** make Goldbach unconditional. It only repairs the identified proof step under the same unproved distribution hypotheses.

---

## 5. Cantarini Theorem 7

### 5.1 Exact stated input

**Status: `literature`.**

Cantarini arXiv:2607.09110v1, Theorem 7, fixes `0<theta<1` and `C>0` and assumes the classical endpoint diagonal bound

`sum_{q<=N^theta log^C N,(N,q)=1}`

`| sum_{n<N,n==N mod q} Lambda(n) - N/phi(q) | <<_A N/log^A N`,

plus `dEH_{mu,log}(N^(1-theta))`.

The primary TeX then says, verbatim in substance, `Continuing to follow [HL2020], we split S_2(alpha)` and writes the same rectangular `S_3-S_4` form that omits the triangular cutoff.

### 5.2 Why the endpoint input does not supply the wedge for `theta>=1/2`

**Status: `open` as a possible theorem repair, but `wedge_not_justified_from_stated_inputs` for the displayed proof.**

After squarefree expansion, the missing wedge needs prime-distribution errors at two endpoints:

`E(N;q,N)` and `E(N-dK;q,N)`, `q=[b^2,d]`.

Cantarini (2.1) controls only `E(N;q,N)`.

The following attempted escapes fail:

1. **Partial summation.** A single endpoint value does not determine cumulative discrepancy at intermediate endpoints.
2. **Change the target to the lower endpoint.** Cantarini's diagonal hypothesis at a new target `M` controls residue `M mod q`, whereas the required lower-endpoint sum retains residue `N mod q`; these usually differ because `q=[b^2,d]` need not divide `dK`. Even in the special `b=1` case where residues may align after an integer cutoff, one would be applying the hypothesis at `~N^theta` different targets, and the hypothesis supplies no cross-target average.
3. **Reciprocity/complement.** Writing `m=N-n` converts the problem into a truncated set of multiples of `q`; the endpoint total gives no control of how the prime mass splits before and after the truncation.
4. **Standard BDH/large-sieve estimates.** The natural Cauchy loss closes only below level `1/2`; at and above level `1/2`, it is too large for `N/log^A N`.
5. **Trivial or Brun–Titchmarsh bounds at high moduli.** After summing over `d`, these are of main-term scale and do not give arbitrary logarithmic saving.

There is, however, an important partial repair:

- For every fixed `theta<1/2`, classical Bombieri–Vinogradov provides the needed `max_y` ordinary distribution for all `q<=N^theta(log N)^{O_A(1)}` once `N` is large. Hence the wedge can be repaired unconditionally on the ordinary-prime side in this subrange.
- For `theta>=1/2`, no such consequence follows from Cantarini's stated endpoint-only classical assumption.

### 5.3 Independent log-range quantifier gap in Theorem 7

**Status: `refuted` proof bookkeeping as written; `fixable` by strengthening/requantifying the hypothesis.**

Theorem 7 fixes one logarithmic width `C>0` in (2.1). But its `S_1` proof copies Huang–Li and chooses

`B=(log N)^(A+4)`.

The moduli then run up to

`alpha B^2 = N^theta (log N)^(2A+8)`.

To invoke (2.1) for a target saving exponent `A`, one therefore needs at least

`C >= 2A+8`.

A single fixed `C` cannot support arbitrary `A`. Choosing a smaller fixed `B` compatible with fixed `C` leaves only a fixed logarithmic saving in the absolute `b>B` tail.

A correction could require, for each desired output exponent `A`, the endpoint hypothesis up to `N^theta(log N)^(2A+8)`; equivalently, assume the endpoint estimate for every fixed logarithmic width `C`. This repairs the `S_1` range issue, but it still does not provide the missing lower endpoint for `theta>=1/2`.

### 5.4 Weaker additional hypothesis sufficient for the wedge

**Status: `proved_lemma` as a sufficient formulation.**

Full ordinary EH with `max_{y<=N}` is stronger than necessary. A tailored prescribed-endpoint condition suffices.

Let

`alpha=N^theta`, `K=(N-1)/alpha`, `B=(log N)^(A+4)`, `Q=alpha B^2`,

and for each `q` define

`D_q={d<=alpha : exists squarefree b<=B with [b^2,d]=q}`.

It is enough to assume an L1 bound, with adequate logarithmic saving, of the form

`sum_{q<=Q,(q,N)=1} max_{d in D_q}`

`| E(N-dK;q,N) | <<_A N/log^(2A+12) N`,

with the strict lower endpoints interpreted by the corresponding integer floors.

Together with Cantarini's endpoint estimate at `N`, the same `tau_3(q)` multiplicity and Cauchy–Schwarz argument controls the wedge. This condition requests only the finitely prescribed lower endpoints associated with the wedge and the single residue class `N mod q`; it is therefore structurally weaker than full ordinary EH with `max_y` and `max_a`.

---

## 6. Final claim-status summary

- `[proved_lemma]` Infinite-`b` extension remains admissible with the extra `dK`.
- `[proved_lemma]` The Euler-product coefficient is exactly `A(N)g_N(d)`.
- `[literature + independently audited uniformity]` Huang–Li Lemma 2 is uniform enough on `[N^(theta/2),N^theta]` for fixed `theta`.
- `[refuted, fixable]` Parent Section 6's literal `R^(1/2)(log R)^2` small-range bound misses one logarithm; the correct bound is cubic and remains negligible.
- `[proved_lemma]` After that correction, the weighted wedge main term is `O_{A,theta}(N/log^A N)` for every fixed `A`.
- `[conditional]` The Huang–Li equation-(18) wedge repair survives Sections 5–8 under their original full EH / `EH_mu` hypotheses.
- `[proof gap, not theorem falsity]` Cantarini Theorem 7's displayed proof does not control the wedge from its endpoint-only inputs for general `theta>=1/2`.
- `[partial repair]` For fixed `theta<1/2`, Bombieri–Vinogradov supplies the missing ordinary max-endpoint control.
- `[refuted proof bookkeeping, fixable]` Cantarini's fixed-`C` range is insufficient for the arbitrary-`A` `S_1` argument as written.

**Overall G34 verdict:** `repair_has_fixable_gap`.

The gap is minor and local to the parent Section 6 logarithmic bookkeeping; after fixing it, the Huang–Li wedge repair works. The more serious unresolved issues belong to Cantarini's endpoint-only weakening, not to the full-EH Huang–Li repair.
