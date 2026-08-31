# G530 TRACE — hostile audit of M1 random-scale prime spectral variance

Date: 2026-08-31
Durable child: `goldbach-g530-260831`
Logical session: `s_41dba46918d719db6f0b3261`
Active run: `r_04466c0de2d1ad5eae3658f7`
Status: active

Hard constraints: write only under `outputs/G530`; no Lean/lake; no push; freeze final RESULT, write RESULT.sha256, scope-validate, durable-complete.

## 0. Protocol, task, binding

Read `00_RESEARCH_PROTOCOL.md` and `tasks/G530.md` in full. Started a new Goal-mode logical session and bound it exactly to persisted durable child `goldbach-g530-260831`.

Task target: on the maintained Route224 primitive M1 low-conductor side, audit whether one can prove for the actual smooth prime coefficient `delta_t`

\[
V_T(D):=\sum_{d\sim D}\sum_{\chi\bmod d}^{*}
\left|\sum_{t\sim T}\delta_t\chi(t)\right|^2
\ll D^2T N^{o(1)}
\tag{0.1}
\]

uniformly for `D<=K<=T^(1/3)` (with `T=T1`), and exactly identify unconditional subranges / remaining obstruction.

## 1. Maintained route and inherited exact geometry

Read Route224, Route227, Route222, G511, G512, G513, and the relevant Route125/G454/G460 coefficient descriptions.

The strict M1 geometry is

\[
Q=N^{1/2},\qquad X=PT=QK,
\qquad K<N^{1/12},
\qquad T>K^3,\qquad P>K^4,\qquad Q>K^6.
\tag{1.1}
\]

At the hostile limiting ratios one may think of

\[
Q=K^6,\qquad P=K^4,\qquad T=K^3,\qquad X=K^7.
\tag{1.2}
\]

The corrected low primitive-conductor energy is schematically

\[
\mathcal E_{<K}
=\sum_{2\le d<K}\frac{N^{o(1)}}d
\sum_{\chi\bmod d}^{*}|P_\chi T_\chi|^2,
\tag{1.3}
\]

with exact tensor factorization on each smooth Route125 component

\[
P_\chi=\sum_{p\sim P}\alpha_p\chi(p),
\qquad
T_\chi=\sum_{t\sim T}\delta_t\chi(t).
\tag{1.4}
\]

The coefficient `delta_t` is an actual smooth/bounded-variation **prime-supported** tensor weight. There is no hidden character-dependent centering or random sign in it. The physical three-prime Möbius coefficient on this hostile fiber is constant (`kappa(pt1t2)=-8`), so no forgotten physical sign cancellation can be credited inside the positive spectral variance.

The principal conductor `d=1` is absent exactly because the Route207 residue array was centered before primitive-conductor decomposition. Do not reinsert it into (0.1).

## 2. A normalization correction to the inherited wording

Route224 presents (0.1) as a convenient sufficient random-scale theorem. It is much stronger than the logically minimal one-factor estimate needed to close the original product energy.

If one treats the P-factor trivially, the dyadic D block of (1.3) satisfies

\[
\mathcal E_D
\lesssim \frac{P^2}{D}V_T(D)N^{o(1)}.
\]

Since the critical target is `QX=QPT`, it is enough to have

\[
\boxed{V_T(D)\ll \frac{DQT}{P}N^{o(1)}.}
\tag{2.1}
\]

The Route224 random-scale condition is

\[
\boxed{V_T(D)\ll D^2T N^{o(1)}.}
\tag{2.2}
\]

Thus (2.2) has spare factor

\[
\frac{Q}{PD}.
\tag{2.3}
\]

At (1.2), write `D=K^theta`, `0<theta<=1`. Then

\[
\frac{Q}{PD}=K^{2-\theta},
\]

so (2.2) is stronger than the one-factor sufficient bound by at least a full factor `K` even at `D=K`, and by nearly `K^2` deep in the low spectrum.

Symmetrically, using the T-factor trivially only requires

\[
V_P(D)\ll \frac{DQP}{T}N^{o(1)},
\]

where the random target `D^2P` has spare factor `Q/(TD)=K^{3-theta}` at (1.2).

This distinction is essential when auditing literature. Failure of (2.2) does not by itself refute the M1 route; success of (2.2) would be a deliberately strong closure mechanism.

## 3. Correction: Siegel--Walfisz does NOT prove the standalone random variance even for fixed/polylog D

Vaughan's author notes, Theorem 2, state for `q<=(log x)^A`

\[
\psi(x,\chi)-\delta(\chi)x
\ll_A x\exp(-c\sqrt{\log x}).
\tag{3.1}
\]

For a primitive nonprincipal character `delta(chi)=0`; bounded-variation partial summation transfers this to the actual smooth prime weight.

But for a fixed nonprincipal primitive character, (3.1) only yields

\[
|T_\chi|^2
\ll T^2\exp(-2c\sqrt{\log T})N^{o(1)},
\tag{3.2}
\]

whereas (2.2) for bounded D asks for essentially

\[
|T_\chi|^2\ll T N^{o(1)}.
\tag{3.3}
\]

The ratio is

\[
T\exp(-2c\sqrt{\log T})=T^{1-o(1)},
\]

not `N^{o(1)}`. Thus Siegel--Walfisz does not establish the random-scale target at bounded, fixed, or polylogarithmic conductor. It supplies arbitrary **logarithmic** saving from the trivial prime scale, not square-root prime cancellation.

There is a second inherited overstatement to correct. G513 claimed fixed/polylog conductors are harmless for the whole product energy because both normalized factors get arbitrary logarithmic saving. But for fixed-power `K=N^kappa`, its exact single-character formula is

\[
\frac{\mathcal E_\chi}{QX}
=\frac Kd\left|\frac{P_\chi}{P}\right|^2
\left|\frac{T_\chi}{T}\right|^2N^{o(1)}.
\tag{3.4}
\]

Using (3.1) on both factors gives at best

\[
\frac Kd\exp(-c'\sqrt{\log N})
=N^{\kappa-o(1)}/d,
\tag{3.5}
\]

which is still supercritical on a fixed-positive-kappa cell. Fixed powers of N are not paid by arbitrary fixed powers of log, nor by `exp(-c sqrt(log N))`. Therefore the earlier fixed/polylog whole-product deletion is valid only when K itself is subpower at a compatible scale; it is **not** a fixed-power M1 closure consequence of Siegel--Walfisz alone.

This is a substantive normalization correction, not merely wording.

## 4. Generic primitive multiplicative large sieve: no overlap with D<=T^(1/3)

The primitive character large sieve gives, for coefficients supported on an interval of length T,

\[
\sum_{d\le D}\frac d{\phi(d)}\sum_{\chi\bmod d}^{*}
\left|\sum_n a_n\chi(n)\right|^2
\ll (T+D^2)\sum_n|a_n|^2.
\tag{4.1}
\]

For the certified tensor normalization one safely has

\[
\sum_t|\delta_t|^2\ll T N^{o(1)}.
\tag{4.2}
\]

(If one normalizes to a genuinely bounded unweighted prime indicator there is an additional `1/log T` density gain; logarithmic normalization differences are absorbed in `N^{o(1)}` and do not change any exponent conclusion below.) Hence on `D<=T^(1/3)`, where `D^2<=T^(2/3)<<T`,

\[
V_T(D)\ll T^2N^{o(1)}.
\tag{4.3}
\]

To be at most the random target `D^2T`, this requires

\[
D^2\gg T N^{-o(1)},
\qquad D\gg T^{1/2-o(1)},
\tag{4.4}
\]

which is disjoint from `D<=T^(1/3)` by a fixed power. Even exploiting prime density for fixed powers of logarithm in the T-term would not change the exponent barrier.

Therefore the generic/prime-supported large sieve supplies **no fixed-power D/T subrange inside the hostile band**.

## 5. Classical BDH and Harper 2025: the small-Q error is exactly fatal here

For the von Mangoldt prime sequence, the classical Barban--Davenport--Halberstam upper bound has the shape

\[
G(T,D)\ll DT\log T+\frac{T^2}{(\log T)^A}.
\tag{5.1}
\]

Character orthogonality converts progression variance to a character second moment with an additional factor of order D on a dyadic conductor block. After removing the Λ/log normalization by partial summation, the random-size term has the right scale `D^2T` up to logarithms, but the small-Q error contributes schematically

\[
\frac{D T^2}{(\log T)^A}.
\tag{5.2}
\]

To absorb (5.2) into `D^2T` requires

\[
D\gg T(\log T)^{-A},
\tag{5.3}
\]

again completely disjoint from `D<=T^(1/3)` on any fixed-power cell.

Adam Harper's 2025 JLMS paper was checked directly. Its introduction records Hooley's prime variance formula with error `O_A(T^2/log^A T)` and explicitly says this is why one gets a genuine asymptotic only for `D>=T log^{-A}T`. Harper's Theorem 1 itself assumes `D>sqrt(2T)`; his quick prime application is stated for `T^0.51<=D<=T`. Thus the recent general-sequence BDH technology does not enter the G530 band.

## 6. Vaughan Basic Mean Value: first moment is too weak for random second moment

Vaughan's 2025 author notes, Theorem 4, state

\[
\mathcal T(T,D):=
\sum_{d\le D}\frac d{\phi(d)}
\sum_{\chi\bmod d}^{*}\sup_{y\le T}|\psi(y,\chi)|
\ll
(T+T^{5/6}D+T^{1/2}D^2)(\log TD)^3,
\tag{6.1}
\]

and the following page remarks that the middle term can be improved to `T^(4/5)D`.

Using only `|T_χ|<=T/log T` to convert this L1 result to an L2 result gives terms of schematic sizes

\[
T^2,\qquad T^{9/5}D,\qquad T^{3/2}D^2
\tag{6.2}
\]

(up to powers of log). Against `D^2T`, these respectively demand

\[
D\gtrsim T^{1/2},\qquad
D\gtrsim T^{4/5},\qquad
T^{1/2}\lesssim1.
\tag{6.3}
\]

So this attachment yields no random-scale range inside `D<=T^(1/3)` either. It is useful for the **product** energy because one can spend the other prime factor and exploit `U_χ^2V_χ^2<=min(U_χ,V_χ)N^{o(1)}`; it is not a proof of the standalone random variance.

## 7. Exceptional characters and zero-density: why isolating Page is insufficient

The target (2.2) is positive. A single large primitive character can violate it.

Write `D=T^theta`. A single character sum of size `T^beta` has square `T^(2 beta)`. The random target is `D^2T=T^(1+2theta)`, so one character is supercritical when

\[
\boxed{\beta>\frac12+\theta.}
\tag{7.1}
\]

At the deepest end `theta≈0`, (2.2) is nearly square-root cancellation for each surviving character. Even at the largest allowed `theta=1/3`, one character of size above `T^(5/6+o(1))` can dominate.

Landau--Page isolates at most one **very-near-one** exceptional primitive character, necessarily real quadratic. It does not assert that every character whose prime sum crosses the threshold (7.1) is this Page character. Mesoscopic complex characters and ordinary real characters remain in the positive family.

Similarly, zero-density estimates count zeros near 1 on average; they do not forbid a single character with a zero far enough right to create a contribution above (7.1). Since one character can already exceed the positive second-moment budget, a density theorem must be paired with a separate large-value/individual treatment of the rare characters. Merely deleting one Page/Siegel character is not a complete proof of (2.2).

Recent improvements in Dirichlet zero-density exponents therefore do not automatically change this conclusion: they reduce the number of rare characters, but the G530 target must control their **mass**, not only their count.

## 8. Interim theorem map

For the standalone random-scale target (2.2), the audited unconditional interfaces currently give:

- `d=1`: absent exactly by centering;
- fixed / bounded / polylog `d>=2`: **not certified** at random scale by Siegel--Walfisz;
- generic primitive large sieve: closes only at `D>=T^(1/2-o(1))`, outside the hostile band;
- classical BDH / Harper prime variance: genuine random asymptotic only when D is almost T (or at least above square-root in Harper Theorem 1), outside the hostile band;
- Vaughan Basic Mean Value: no standalone L2 range inside `D<=T^(1/3)`;
- Landau--Page: reduces at most one very-near-one quadratic character, not the full large-value family;
- zero-density/hybrid large-value inputs: potentially useful for stratifying rare characters, but no checked theorem yet yields the complete positive second moment at `D<=T^(1/3)`.

Further source audit below will check whether any specialised hybrid/large-value theorem changes the last line and will formulate the weakest corrected successor target if not.

## 9. Gallagher PNT: hypothesis not certified at exponent 1/3, and saving is constant on fixed-power ratios

Ramaré's *Chennai Lectures 2010*, Theorem 11.2, was checked at the author-hosted primary PDF. It states that there are effective absolute constants `a0,a1,a2` such that

\[
\sum_{q\le Q}\sum_{\chi\bmod q}^{*}
|\widetilde\psi(x,\chi)-\widetilde\psi(x-h,\chi)|
\ll \Delta h\exp\!\left(-a_2\frac{\log x}{\log Q}\right)
\tag{9.1}
\]

provided

\[
Q^{a_0}\le x/Q\le h\le x,
\qquad e^{\sqrt{\log x}}\le Q,
\tag{9.2}
\]

with the exceptional-zero factor `Delta` separated in the theorem.

For G530, setting `x~T`, `Q~D`, the lower hypothesis would follow from `D<=T^(1/3)` only if the source constant happened to satisfy

\[
a_0+1\le3,
\]

i.e. `a0<=2`. The theorem does not state such a numerical value, so the hostile M1 relation cannot be claimed to verify (9.2).

Even if the hypothesis were granted, when `D=T^theta` with fixed `theta>0`, the exponential in (9.1) is

\[
\exp(-a_2/\theta),
\]

a fixed constant rather than a power of T. After the necessary L1-to-L2 conversion this does not yield (2.2), nor does it supply a fixed `K/D` power for the relaxed M1 target deep below D=K. Thus Gallagher is valuable for the exceptional-mode anatomy but is not a random-scale spectral-variance theorem in the present fixed-power geometry.

## 10. Latest 2026 character large values: improved rare-event control, but the N^2/V^2 term remains

Checked the current revision of Bin Chen, Vishal Gupta and Yung Chi Li, *Large Value Estimates for Dirichlet Polynomials with Characters and Zero Density of Dirichlet L-Functions*, arXiv:2507.08296v2 (27 Jul 2026).

Their Theorem 1.1 studies

\[
D_M(t,\chi)=\sum_{M<n\le2M}a_n\chi(n)n^{it},\qquad |a_n|\le1,
\]

for primitive characters modulo a **fixed modulus q** and a well-spaced set of pairs `(t,chi)`. In every displayed form the large-value count contains the unavoidable classical term

\[
\boxed{|\mathcal W|\ll(qT_h)^{o(1)}\bigl(M^2V^{-2}+\text{higher large-value terms}\bigr),}
\tag{10.1}
\]

where `T_h` is the analytic-height parameter. The paper substantially improves the higher terms near the `M^(3/4)` large-value scale and obtains the zero-density exponent `7/3`, improving Huxley's `12/5`.

For G530 the Dirichlet-polynomial length is `M~T1`, the physical character sums are evaluated at analytic height zero (`T_h=O(1)`), and `M>>q^3` in the hostile band. The first term in (10.1) does not disappear. Integrating the distribution function of large values, this term alone permits a second moment of order

\[
M^2N^{o(1)}
\]

per fixed modulus. Summing `q~D` permits `D M^2N^{o(1)}`, whereas the desired all-conductor random variance is only

\[
D^2M N^{o(1)}.
\]

Thus the first term misses by `M/D`, at least `T1^(2/3)` in the G530 band. Restricting `a_n` to primes can change logarithmic density but, without an additional prime-specific cancellation theorem, cannot erase this fixed-power gap.

The new `7/3` zero-density result is therefore useful for stratifying rare bad characters/zeros, but it is not a direct black box for (2.2). This agrees with the paper's own comparison: its novelty concerns large values close to `M^(3/4)` and zero density, while the classical `M^2V^-2` mean-value term remains present.

## 11. What zero density would have to accomplish

A density theorem alone controls the **number** of characters carrying zeros in a right-half strip. The target is a positive **mass** second moment. The distinction is quantitative.

Let `D=T^theta`, `0<theta<=1/3`. If one character has a prime twist of size `T^beta`, its contribution is `T^(2beta)` and the complete random budget is `T^(1+2theta)`. Hence (7.1): a single character can consume the budget once `beta>1/2+theta`.

For the weaker one-factor M1 target (2.1), at the hostile top `T=K^3`, `D=K^vartheta=T^(vartheta/3)`, the total allowed variance is

\[
\frac{DQT}{P}=D\frac{T^2}{K}=T^{5/3+\vartheta/3},
\]

so a single T-character is individually supercritical only when

\[
\boxed{\beta>\frac56+\frac{\vartheta}{6}.}
\tag{11.1}
\]

This illustrates why the Route224 random theorem is much stronger: its one-character threshold is `1/2+vartheta/3`, whereas the original product route, after spending the long P-factor trivially, can tolerate much larger isolated T-biases.

A productive zero-density/large-values attack on M1 should therefore be aimed at the **relaxed weighted product budget**, not necessarily at proving square-root-scale variance for every low-conductor prime factor separately.

## 12. Exact unconditional subranges obtained from the audited inputs

### 12.1 Standalone random-scale variance (Route224.2)

Within the required hostile fixed-power band

\[
2\le D\le K\le T^{1/3},
\]

no nonempty fixed-power D/T region is certified by the audited unconditional theorems.

- primitive large sieve reaches random scale only for `D>=T^(1/2-o(1))`;
- Harper/classical prime BDH require moduli at or above the square-root/almost-full range for the random asymptotic/error to dominate;
- Vaughan's first moment gives no L2 random range here;
- Gallagher neither has a certified exponent-1/3 hypothesis nor a power saving at fixed `log T/log D`;
- Chen--Gupta--Li large values retain the `T^2V^-2` mean-value obstruction;
- Page removal and zero density do not by themselves control the positive mass of the remaining large values.

The only exact deletion is the principal conductor `d=1`, which is absent by centering. For any fixed nonprincipal primitive conductor, (2.2) is already a GRH-scale square-root prime-character statement and is not supplied unconditionally by Siegel--Walfisz.

### 12.2 Original M1 one-factor sufficient target

For

\[
V_T(D)\ll \frac{DQT}{P}N^{o(1)},
\tag{12.1}
\]

the generic large sieve `V_T(D)<<T^2N^{o(1)}` is sufficient exactly when

\[
D\ge \frac{PT}{Q}N^{-o(1)}=K N^{-o(1)}.
\tag{12.2}
\]

Thus the previously certified **near-K conductor collar** is recovered precisely: `D=K N^{-o(1)}` (in particular `D>=K(log N)^(-B)`) is harmless. No fixed-power-separated band `D<=K^{1-delta}` follows from this mechanism.

Likewise the generic full-product large sieve already closes subpower K in the project's `N^{o(1)}` sense; that is a different statement from proving the standalone random variance.

### 12.3 Siegel--Walfisz compatibility

For a low fixed/polylog conductor on the whole product, SW can compensate the multiplicity only when the growth of K is itself dominated by the zero-free saving. A safe qualitative condition from the square-root-log SW form is

\[
\log K=o(\sqrt{\log N}).
\tag{12.3}
\]

Polylogarithmic K satisfies this. Fixed-power `K=N^kappa` does not. The generic `K=N^{o(1)}` deletion in G511 is instead a consequence of accepting an `N^{o(1)}` loss in the full energy, not a proof of (2.2).

## 13. Conditional calibration

Under GRH for all relevant primitive Dirichlet L-functions, the explicit formula gives for the smooth prime-supported sum

\[
|T_\chi|\ll T^{1/2}(\log NT)^{O(1)}.
\tag{13.1}
\]

There are `O(D^2)` primitive characters with conductor `d~D`, so

\[
V_T(D)\ll D^2T(\log N)^{O(1)},
\tag{13.2}
\]

which is exactly (2.2). Thus the random-scale target is naturally calibrated at GRH strength; this is only a conditional diagnostic.

## 14. Corrected successor theorem hierarchy

The literature audit suggests the parent should distinguish three targets.

**Target R (strong random variance, Route224.2):**
\[
V_T(D)\ll D^2T N^{o(1)}.
\]
It is elegant and sufficient with large spare, but for very small D it demands GRH-scale prime cancellation and no unconditional hostile subrange was found.

**Target W (weaker one-factor variance actually sufficient for M1):**
\[
\boxed{V_T(D)\ll \frac{DQT}{P}N^{o(1)}.}
\tag{14.1}
\]
At the top this is `D T^(5/3)`. It permits much larger rare character biases than Target R. Any future zero-density/large-values theorem should be tested against (14.1) before being rejected for not reaching random scale.

**Target B (bilinear same-character product, assigned separately to G532):** control
\[
\sum_{d\sim D}\frac1d\sum_{\chi}^{*}|P_\chi T_\chi|^2
\]
directly at `QPT` scale. This is logically weakest among the positive-variance options because it can exploit that a character must be simultaneously biased on two separated prime scales. G530 does not claim a theorem for Target B; it records why one-factor randomization may be unnecessarily strong.

The fixed-target signed determinant route of G514/Route224.4 is transverse and is assigned separately to G533.

## 15. Interim final classification

- random-scale prime spectral variance for all `D<=T^(1/3)`: **OPEN**;
- any certified fixed-power D/T subrange inside that band from current large sieve/BDH/Gallagher/Vaughan/CGL: **none found**;
- principal conductor: **removed exactly**;
- fixed/polylog nonprincipal conductor random variance: **not proved by SW**;
- fixed/polylog whole-product deletion on fixed-power K from SW alone: **not proved; inherited wording corrected**;
- near-K conductor collar for the original M1 target: **certified/recovered**;
- subpower-K whole low spectrum: **certified in the N^{o(1)} project sense, but not because (2.2) holds**;
- GRH implies (2.2): **conditional**;
- latest 2026 large-value/zero-density improvement: **useful rare-event input but insufficient as a standalone random-variance theorem**;
- Goldbach: **OPEN**.

## Finalization evidence

- Final RESULT SHA-256: `6cbf4b91fb5c6df86c9ef8bcaa0b295056754608f1f3368507c8a6496d436cc6`.
- RESULT.md was hashed after the last content edit and then frozen read-only.
- RESULT.sha256 records the same digest.
- UTF-8/replacement/NUL/TODO/trailing-whitespace checks passed for RESULT and TRACE.
- Secret scan over outputs/G530/** returned zero findings.
- Output scope contains only G530-owned files under outputs/G530/.
- No Lean/lake and no push/reset/rebase/clean were run.

## Durable completion

The first `child-complete` CLI invocation returned no output before the transport timeout, so it was **not** blindly replayed. The authoritative per-user LWS registry was then inspected read-only with `sqlite3 -readonly`.

Verified durable state:

- `tasks.state = COMPLETED` for `goldbach-g530-260831`;
- `worker_protocol_tasks.task_status = completed`;
- stored `completion_ref = outputs/G530/RESULT.md#sha256=6cbf4b91fb5c6df86c9ef8bcaa0b295056754608f1f3368507c8a6496d436cc6`;
- stored `completed_at = 1788146501.91286`.

Thus the timed-out CLI call had committed successfully; no duplicate completion mutation was issued.
