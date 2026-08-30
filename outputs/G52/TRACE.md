# G52 TRACE

## 2026-08-29 — session/bootstrap
- New durable logical session: `s_1eed3cf8646fc35da1d29429`, run `r_d08cffe5b1d6f1c77a0adf5b`.
- Goal mode plan started and LWS child `goldbach-g52-260829` bound successfully.
- Read `00_RESEARCH_PROTOCOL.md`, `tasks/G52.md`, repaired Route020 and Route022.

## Primary-source recovery: Lichtman arXiv:2309.08522 recovered TeX
Source: `literature/lichtman_2309.08522_source.tar`, member `primesAPGold2.tex`.

Recovered exact statements/passages:
- `proposition:MainProp` (source lines 1176–1194): hypotheses
  `Q1 < N/x^eps`, `N^2 Q2 Q3^2 < x^(1-8eps)`,
  `a^theta N Q1 Q2^5 Q3^2 < x^(2-15eps)`, and
  `(N Q3/Q2)^(2theta) N Q1 Q2^5 Q3^2 < x^(2-15eps)`.
- `lemma:Factorable` (936–955): variables `(Q,R,S)` satisfy the analogous system with `Q < N x^-eps`; the Cauchy-produced `r1,r2,s1,s2` are copies inside the second moment, not independent factors of the original modulus.
- MainProp proof (1199–1263): split original `q2=q2' q2''`, `q3=q3' q3''` into rough/smooth; set `d=q2''q3''`, `r=q2'q3'`; after dispersion/Cauchy the copies `r1,r2` occur. At line 1254 the proof expands `lambda_{q,d,r}` back as `q2' q3'` and invokes `lemma:Factorable`. Matching the exponent pattern gives the exact roles `Q -> Q1`, `R -> Q3'`, `S -> Q2'`: indeed `N^2 R^2 S` becomes `N^2 Q3'^2 Q2'`, and `N R^2 S^5 Q` becomes `N Q3'^2 Q2'^5 Q1`. Thus no new intrinsic modulus factor is created by Cauchy. Smooth `d<=x^{o(1)}` can absorb only exponent-o(1) modulus mass.
- `proposition:DoubleDivisor` (516–530): `N1,N2>=x^(3eps)`, `N1 N2 M ~ x`, and `Q <= (x/M)^(2/3-3eps)`. The two distinguished rough variables are unweighted (apart from optional `log n1`); only the residual `m` carries an arbitrary divisor-bounded coefficient.
- Heath–Brown identity (552–564): exact `j=1..k` identity, `m_i<=2x^(1/k)`.
- Fundamental-lemma fallback (574–586): requires the directly summed rough variable length `t >= q x^eps`.
- The proof of the prime theorem with `k=3` (596–613) handles medium individual variables by WellFactorable, one huge `N_i` by Fundamental, and two huge `N_i` by DoubleDivisor.
- Crucial source comment (around 926): in the proof architecture surrounding `WellFactorable`, the critical Type-II range is `x^(1/10) <= N <= x^(1/3)`; shorter/longer pieces are handled in combination with `DoubleDivisor`. This is not an upper-bound hypothesis of `MainProp` itself. Hence a bad-nu interval computed for individual Type-II variables must not be inflated into an unconditional obstruction for every regrouping architecture.

Next: exact six-support LP audit including spectral inequality and epsilon endpoints; then DoubleDivisor regrouping and HB witness audit.

## Exact LP audit and endpoint slack
I independently enumerated all vertices for each nonempty support of size <=2 (the only supports possible for a squarefree semiprime) using exact `fractions.Fraction`; reproducible script: `outputs/G52/lp_exact.py`.

With `theta=7/32`, fixed Goldbach-size residue exponent `rho=1`, and the zero-epsilon closure, MainProp becomes
- A: `u1 <= nu`,
- B: `u2+2u3 <= 1-2nu`,
- C: `u1+5u2+2u3 <= 57/32-nu`,
- D: `16u1+73u2+39u3 <= 32-23nu`,
with `u_i>=0`.

The exact six optima for `0<nu<1/3` are
- `{1}`: `nu`;
- `{2}`: `57/160-nu/5`;
- `{3}`: `1/2-nu`;
- `{1,2}`: `57/160+3nu/5`, at `(u1,u2)=(nu,57/160-2nu/5)`;
- `{1,3}`: `1/2`, at `(u1,u3)=(nu,1/2-nu)`;
- `{2,3}`: `153/256-7nu/8`, at `(u2,u3)=(25/128+nu/4,103/256-9nu/8)`.

The spectral inequality D is not the envelope bottleneck. Its exact slack (RHS minus LHS in the integer-multiplied D form) is `(525+672 nu)/256>0` at the `{2,3}` optimizer and `959/160-49nu/5>0` at the `{1,2}` optimizer throughout `0<nu<1/3`.

Hence
`Tmax(nu)=max(153/256-7nu/8, 1/2, 57/160+3nu/5)`.
The intersections with `1/2` are exactly
`L=25/224` and `R=23/96`; window width `43/336`.

Actual MainProp epsilon losses make both endpoints strictly bad. Keeping the source's `-8 eps` / `-15 eps` margins and A's `Q1<N/x^eps`, for fixed `|a|=O(x)`:
- `{1,3}` gives `T <= 1/2-5 eps`;
- `{2,3}` gives `T <= 153/256-7nu/8-(39/8)eps`;
- `{1,2}` gives `T <= 57/160+3nu/5-(19/5)eps`.
Thus at `nu=L` and `nu=R` no `T>1/2` survives. For fixed `nu<L` or `nu>R`, the zero-slack margin is positive, so choosing theorem epsilon sufficiently small preserves some `T>1/2` (geometry only, not automatic coefficient factorability).

## DoubleDivisor scope and original Maynard source
Lichtman's Proposition `DoubleDivisor` is strong enough to control any bounded subset/weight of moduli once its *integer-side* hypotheses hold, because it sums `|E(q)|` over all `q~Q`. But it is not a generic weighted divisor-convolution theorem: exactly two distinguished rough variables are unweighted (optional `log n1`); all arbitrary divisor-bounded structure must be in the residual `m` coefficient.

Maynard recovered primary source `literature/maynard_2006.08250_source.tar`, `Uniform.tex`:
- lines ~532–540 state the underlying unweighted double-divisor estimate uniformly for `q<=x^(2/3-eps)`;
- lines ~255–261 explicitly discuss decomposition bottlenecks and say the difficult terms include convolutions of five factors of length `x^(1/5+O(delta))` and four of length `x^(1/4+O(delta))`.
This is useful independent corroboration that balanced multilinear blocks are a genuine issue, while also warning that regrouping factors is part of the standard architecture.

For a balanced block with two individual distinguished factors of exponent `nu`, direct Lichtman DoubleDivisor gives `Q <= x^(4nu/3-o(1))`: at `nu=1/6,1/8,1/5` the ceilings are respectively `2/9,1/6,4/15`, all below `1/2`. Grouping multiple HB factors into one distinguished DoubleDivisor variable is *not* directly allowed, because it inserts a localized divisor/convolution multiplicity on a variable required to be unweighted. A new weighted double-divisor theorem could be a loophole, but it is outside the cited proposition.

## Hostile HB regrouping audit — Route022 loophole found
The named balanced `k=3` and `k=4` witnesses are legal as HB dyadic boxes, but they are **not unavoidable Type-II obstructions** once standard regrouping is allowed.

- `k=3,j=3`, six factors each `x^(1/6)`: group two unweighted `n_i` factors (e.g. `n2*n3`) into the Type-II `N` variable. Then `N~x^(1/3)`, which lies above the bad-window endpoint `23/96` and still lies in the standard Type-II range used by the source. Applying the direct semiprime MainProp geometry gives `T12(1/3)=89/160>1/2`.
- `k=4,j=4`, eight factors each `x^(1/8)`: group two unweighted `n_i` factors into `N~x^(1/4)`. Again this lies above the bad window, and `T12(1/4)=81/160>1/2`; with source epsilon losses this remains >1/2 for sufficiently small fixed eps.

The grouped coefficient is a localized rough divisor convolution. It is divisor-bounded and satisfies the required Siegel-Walfisz condition by a standard polynomial small-q / large-q split: fix a small `eta>0` below the exponent of either constituent. For `q<=x^eta`, expand one factor and apply the fundamental-lemma/Siegel-Walfisz estimate to the other (choose `eta+eps` below its length exponent; coprimality with auxiliary `d` costs `tau(d)^O(1)`). For `q>x^eta`, the localized convolution is bounded by a fixed divisor function and there are at most `N/q+1` integers in a residue, giving `N x^{-eta+o(1)}+x^{o(1)} << N/(log N)^A`. A constant number of product-dyadic subintervals handles the fact that two dyadic factors multiply into `[UV,4UV]`. Rough support is preserved under multiplication. Thus this is not merely exponent numerology.

A random subset-sum stress test (`300,000` Dirichlet samples each for 6 and 8 factors) found no counterexample to the broader heuristic that arbitrary regrouping often escapes the bad interval; this computation is diagnostic only, not used as a proof.

An initial check mistakenly treated `N<=x^(1/3+eps)` as a hypothesis of `MainProp`; it is instead a hypothesis of the later `WellFactorable` proposition. Re-reading the primary statement of `MainProp` shows no such upper bound (apart from its own inequalities). Therefore Route022's `k>=5` witness also has a standard regrouping escape: in the legal `j=5`, `m_i=1`, `n_i~x^(1/5)` block, group two unweighted `n_i` into the Type-II `N` sequence, so `nu=2/5`. The direct MainProp semiprime LP at `nu=2/5` is feasible and gives `Tmax=477/800=0.59625>1/2`, with the `{Q1,Q2}` optimizer `(u1,u2)=(2/5,157/800)` in the zero-slack closure. The coefficient `binom(k,5)` is nonzero for every `k>=5`, but that nonzero layer is therefore not by itself an unhandled block.

Source typo noted: Lichtman's displayed HB identity uses `(-1)^j`; at `k=1` this gives `-Lambda`, so it has a global-sign typo relative to the standard identity (`(-1)^{j-1}`). This does not affect nonvanishing of the `j=5` layer or any separate absolute-value treatment.

## Current literature scan (2026-08-29)
- Runbo Li, arXiv:2602.20917 (2026), uses variants of Harman's sieve and announces/proves mean-value theorems with bilinear moduli to `x^(9/17)` and trilinear moduli to `x^(17/32)`. This is a genuine *different decomposition* signal, but the abstract does not supply the exact Goldbach-sized-residue, arbitrary semiprime-box theorem required here; I do not use it to close G52.
- Alexandru Pascadi, arXiv:2505.00653v2, *On the exponents of distribution of primes and smooth numbers* (preprint, 2025): I inspected the current primary TeX in memory. Theorem `thm:primes` gives the unconditional `5/8-eps` level for **triply-well-factorable** weights, but begins with a fixed nonzero residue `a` and has implied constant `<<_{eps,A,a}`. Thus it materially improves Lichtman's weighted exponent but is not uniform for Goldbach-sized `|a|~x` and is not a theorem for an arbitrary semiprime-box indicator. The 2026 Forum Math. Pi exceptional-Maass large-sieve paper is a published technical precursor, not the only source of the 5/8 claim.
- Maynard's published large-moduli series (including the 2025 Memoirs AMS well-factorable result and the uniform-residue-class work) provides powerful complementary regimes, but no direct theorem located here converts an arbitrary squarefree semiprime-box weight with `|a|~x` into an off-the-shelf beyond-square-root estimate.
- Tomos Parry, BLMS 2026, proves power-saving sign cancellation in a third moment averaged over residue classes/moduli. This is evidence that signed averaging can matter, but it is not a cross-Heath--Brown-`j` estimate and does not match the semiprime/Goldbach residue problem.
No current **published** theorem located gives the exact off-the-shelf large-residue estimate for arbitrary squarefree semiprime boxes needed to erase the bad geometry. Pascadi and Runbo Li provide important newer preprint directions, with different hypotheses.


## Standard regrouping and cross-j cancellation: source-level check
Maynard `Uniform.tex` lines ~683–701 defines a Type-II weight over all HB `j=1,...,5` and, crucially, the membership criterion is that **some subproduct** of the original `n_i,m_i` lies in the good Type-II interval. The proof explicitly says “by grouping variables suitably” it applies the Type-II proposition. This primary-source passage confirms that treating only individual HB factors as candidate `N` variables is not a faithful model of standard decomposition practice.

This does *not* exhibit cross-j cancellation: Maynard line ~700 first resolves inclusion-exclusion/sign choices and then applies the proposition termwise after grouping. So it supports the regrouping loophole but not a cancellation-across-j theorem.

A genuine cross-j loophole remains logically possible: postpone triangle inequality and keep the signed binomial combination from the HB identity coupled through dispersion. However, no theorem in the inspected Lichtman/Maynard sources estimates that coupled signed coefficient in the semiprime large-residue setting. Thus cross-j cancellation is an OPEN route, not a presently justified repair.


## Extended MainProp envelope beyond Route022's `nu<1/3` range
The task asked for the full `nu` envelope, so I also removed Route022's inherited `nu<1/3` restriction and solved the same exact semiprime LP wherever MainProp itself can be feasible. Constraint B forces `nu<1/2` (up to source epsilon slack). On `0<nu<1/2`, the zero-epsilon closure is

`Tmax(nu) =`
- `153/256 - 7nu/8` for `0<nu<=25/224`;
- `1/2` for `25/224<=nu<=23/96`;
- `57/160 + 3nu/5` for `23/96<=nu<=103/256`;
- `1-nu` for `103/256<=nu<1/2`.

The new breakpoint `103/256` is where the `{Q1,Q2}` A+C vertex first hits B. At that point
`Tmax(103/256)=153/256`.
For `nu>103/256`, A+B are active and `T12=1-nu`.
The spectral D constraint remains nonbinding on these envelope branches: on the A+C branch its zero-slack margin is `959/160-49nu/5>0`; on the A+B branch D is satisfied once `nu>=41/107`, and `103/256>41/107`.

Reproducible exact checks: `outputs/G52/lp_extended.py` and the vertex enumerator in `lp_exact.py`.

Consequences for the three Route022 HB witnesses after **subproduct regrouping**:
- `k=3` balanced: pair -> `nu=1/3`, `Tmax=89/160`;
- `k=4` balanced: pair -> `nu=1/4`, `Tmax=81/160`;
- every `k>=5`, named `j=5,m_i=1,n_i~x^(1/5)` block: pair -> `nu=2/5`, `Tmax=477/800`.
All are strictly above `1/2` in zero slack and remain so for sufficiently small theorem epsilon. Hence the claimed `HB-BARRIER` is **refuted as stated**: its individual-variable exponent observation is true, but standard subproduct grouping was omitted.

This does NOT prove the desired semiprime distribution theorem for every modulus-factor box: `Tmax` is an existence envelope over slot sizes, and a fixed semiprime box may have incompatible prime-factor exponents. It does prove that the named HB blocks cannot serve as universal black-box obstructions merely because each original factor has bad `nu`.


## Fixed-epsilon feasibility of the regrouped j=5 witness
At `nu=2/5`, take the `{Q1,Q2}` A+C vertex with actual MainProp losses:
`u1=2/5-eps`, `u2=157/800-(14/5)eps`, `u3=0`.
Then
`T=477/800-(19/5)eps`.
Constraint B has residual slack
`3/800-(26/5)eps`,
so B remains strict whenever `eps<3/4160`. The condition `T>1/2` permits the much weaker `eps<77/3040`; D has ample positive slack. Hence the `nu=2/5` regrouping is not an artifact of the zero-epsilon closure: a sufficiently small fixed source epsilon makes the named j=5 block genuinely compatible with MainProp geometry beyond square root.


## Stronger source support for the regrouped coefficient hypothesis
Maynard `Uniform.tex` makes the regrouping point fully explicit under the same strong Siegel--Walfisz definition (including the auxiliary coprimality parameter `d`):
- lines ~305--317 define the same SW condition;
- his Type-II Main Proposition, lines ~337--347, allows divisor-bounded `alpha,beta` and requires SW only for `alpha`;
- the HB Type-II lemma, lines ~683--701, selects terms for which **some subproduct** of the original HB variables is in the Type-II interval, then states that “by grouping variables suitably” the Main Proposition applies.
Thus standard published/preprint machinery does treat a product of several HB factors as the Type-II sequence under this SW framework. This materially strengthens the G52 loophole: it is not an invented post-hoc grouping convention.

For Lichtman's 1-bounded `MainProp`, his own later WellFactorable proof (lines ~1273--1275) supplies the routine divisor-bounded-to-1-bounded truncation/normalization using Shiu's divisor-function lemma and preservation of SW. On a fixed semiprime dyadic box the same exceptional-coefficient estimate sums with only logarithmic loss over `q1,q2`. I therefore classify the three named Route022 HB witnesses as refuted **within the standard regrouping architecture**, not merely as suggestive exponent counterexamples.
