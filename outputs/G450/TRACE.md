# G450 TRACE

Date: 2026-08-30
Durable child: `goldbach-g450-260830`
Logical session: `s_fa1bac4a8bac0507196d2a6d`

## 0. Scope and independence

Task: hostile no-free-lunch audit for the Route190 M2 character-compressed critical wall.

I started from the exact Route190 joint expression only, plus certified Route125/162 normalization, and did **not** read sibling G446--G449 results or G418 during the derivation below. This section is the pre-unblind derivation.

The primitive-layer target is
\[
\mathfrak G=\sum_{q\sim Q}^{sf}\frac{\mu(q)}{\phi(q)}\sum_{\chi\bmod q}
\tau_q(\chi)\overline{\chi(N)}H_\chi P_{1,\chi}P_{2,\chi},
\]
with
\[
Q=N^{1/2},\qquad H=N^{\beta-1/2},\qquad U=P_1P_2=N^\beta=QH,
\qquad 4/7<\beta<7/12.
\]
In q-scale,
\[
H=Q^\theta,\qquad \theta=2\beta-1\in(1/7,1/6),\qquad P_i=Q^{\beta+o(1)}<Q.
\]
On primitive characters, `|tau_q(chi)|=q^{1/2}`, so the coefficient `tau_q/phi(q)` has size `Q^{-1/2+o(1)}`.

The semiprime coefficient on the residual-free M2 squarefree cell comes from `(mu*mu)(p1 p2)=4`; hence the two prime variables are indicator/smooth-prime variables rather than Lambda-weighted variables. Their two prime densities therefore contribute one net `1/log N` after Cauchy/Hölder. (This log is suppressed inside the Route190 `N^{o(1)}` notation.)

## 1. Primary sources checked independently

Downloaded under `outputs/G450/sources`:

1. Robert C. Vaughan, *Math 571 Chapter 5: The Large Sieve* (2025 lecture notes). Theorem 4 states the primitive-character large sieve
\[
\sum_{q\le Q}\frac q{\phi(q)}\sum_{\chi\bmod q}^{*}|S(\chi)|^2
\ll (L+Q^2)\sum |a_n|^2.
\]
SHA-256 `4661a4e7660609e2967b05e315a131634663eb1c168d6f562cc9b8ed3ea91a1c`.

2. D. R. Heath-Brown, *Burgess's Bounds for Character Sums*, arXiv:1203.5219. It records
\[
S(M;H)\ll_{r,\varepsilon}H^{1-1/r}q^{(r+1)/(4r^2)+\varepsilon}
\]
for the standard Burgess ranges. SHA-256 `6c97675278fa084b75741481c0e959b5926661a09d977a466afa0d84bd46e22f`.

3. Yoichi Motohashi, *On almost-primes in arithmetic progressions*, J. Math. Soc. Japan 28 (1976), 363--383. Checked for a possible pre-existing almost-prime AP theorem matching the M2 variance. Its theorems are sieve/distribution results for almost-primes in residue classes; they do not state the varying-modulus primitive-character variance needed below. SHA-256 `d8892769fbaa8f037ceb29818af214997da8e7fab1802643e11d3452eeef73ce`.

4. Kaisa Matomaki and Joni Teravainen, *Products of primes in arithmetic progressions*, arXiv:2301.07679 / Crelle 2024. Their Lemma 3.6 is the fixed-modulus character mean-value inequality; Lemma 3.8 supplies sparse/large-values refinements using Burgess; the paper explicitly needs higher moments/dense-model machinery for products of primes. Their main E2/E3 statements do not give a varying-q power-saving M2 variance for two primes of length `P_i=Q^beta<Q`. SHA-256 `8dbc212a0fb50df3f40cf8cd6e66e8d7576e92b48f3117f480cd1fda4fd3830e`.

Web bibliographic checks also identified the original Burgess 1962 paper and Montgomery--Vaughan large-sieve references; no theorem found in this bounded search supplies the missing fixed power for the present full q-family.

## 2. Exact large-sieve wall with logarithms restored

Let
\[
A_\chi=H_\chi,\qquad B_\chi=P_{1,\chi},\qquad C_\chi=P_{2,\chi}.
\]
For fixed smooth positive-power boxes,
\[
\sum_h |a_h|^2\asymp H,
\qquad
\sum_{p\sim P_i}|b_i(p)|^2\asymp \frac{P_i}{\log N}.
\]
The ordered squarefree semiprime convolution has
\[
\sum_u |c_u|^2\asymp \frac{U}{\log^2N}
\]
up to bounded representation multiplicity.

Since `H,U<<Q^2`, primitive multiplicative large sieve gives
\[
\mathcal M_H:=\sum_{q\sim Q}\sum_\chi^*|H_\chi|^2
\ll Q^2H N^{o(1)},
\]
\[
\mathcal M_U:=\sum_{q\sim Q}\sum_\chi^*|P_{1,\chi}P_{2,\chi}|^2
\ll \frac{Q^2U}{\log^2N}N^{o(1)}.
\]
Thus primitive Cauchy gives
\[
|\mathfrak G_{prim}|
\ll Q^{-1/2}(Q^2H)^{1/2}(Q^2U/\log^2N)^{1/2}N^{o(1)}
=\frac{Q^2H}{\log N}N^{o(1)},
\]
because `U=QH`. Restoring the Route125 `H^{-1}` factor gives
\[
\boxed{\frac{N}{\log N}N^{o(1)}}.
\]
So with prime density tracked, the standard wall is exactly the Goldbach critical logarithmic scale, not a hidden positive-power excess.

## 3. True saturation of the short H moment

For a prime modulus `q~Q`, all nonprincipal characters are primitive. Since `H<q` and the h-support occupies distinct residues,
\[
\sum_{\chi\bmod q}|H_\chi|^2=(q-1)\sum_h|a_h|^2.
\]
Removing the principal character costs at most
\[
|\sum_h a_h|^2\le H\sum_h|a_h|^2=o(q\sum|a_h|^2).
\]
Hence
\[
\sum_{\chi\ne\chi_0}|H_\chi|^2\asymp qH.
\]
Summing just prime q in the dyadic interval already gives
\[
\gg Q^2H/\log Q.
\]
Therefore no uniform separate estimate of the form `M_H << Q^2 H N^{-eta}` can hold. This is a **true fixed-power lower-bound obstruction** for the H moment, not merely a weakness of large sieve.

By power mean, for every fixed k>=1,
\[
\sum_{\chi\ne\chi_0}|H_\chi|^{2k}\gg qH^k,
\]
so all finite even moments have the same fixed-power diagonal scale.

## 4. Prime-sum moments are likewise fixed-power saturated

For each prime factor box `P_i<Q`, the primes are distinct residues modulo a prime `q~Q`. Put
\[
M_i=\sum_{p\sim P_i}|b_i(p)|^2\asymp P_i/\log N.
\]
Then
\[
\sum_{\chi\bmod q}|P_{i,\chi}|^2=(q-1)M_i,
\]
and the principal term is at most `(#p) M_i=o(qM_i)` because `P_i<q`. Hence
\[
\sum_{\chi\ne\chi_0}|P_{i,\chi}|^2\asymp qM_i.
\]
Power mean gives for every fixed k
\[
\sum_{\chi\ne\chi_0}|P_{i,\chi}|^{2k}\gg qM_i^k.
\]
In particular the fourth moment is bounded below at scale
\[
q P_i^2/\log^2N.
\]
Thus a standard fourth-moment theorem for a single prime character sum cannot have a fixed-power saving on the legal coefficient class.

For a same-box squarefree semiprime block, write
\[
D_\chi=\sum_{p_1\ne p_2}b(p_1)b(p_2)\chi(p_1p_2)=P_\chi^2-R_\chi,
\qquad R_\chi=\sum_p b(p)^2\chi(p^2).
\]
Power mean gives `||P_chi^2||_2^2 >> q M^2`, while orthogonality gives `||R_chi||_2^2 << qM`; since `M` is a fixed positive power, the diagonal-square removal is negligible. Hence
\[
\sum_{\chi\ne\chi_0}|D_\chi|^2\gg qM^2.
\]
After summing prime q, this is the `Q^2U` semiprime-variance scale up to logarithms. Therefore the full M2 class contains legal cells for which the semiprime second moment is genuinely fixed-power saturated.

Caveat: for two disjoint adversarial prime boxes `P_1,P_2`, separate L2 information alone does not force a mixed lower bound for `sum |P1_chi P2_chi|^2`; anticorrelation is logically possible. Any gain there would already be a **mixed prime-prime correlation theorem**, not a consequence of ordinary separate moments. Thus Route190's saturation statement should be read as a uniform-class/fixed-power obstruction, not as a proved lower asymptotic for every separated localizer.

## 5. General Holder no-free-lunch identity

Suppose one uses any finite even moments separately. At their natural diagonal scales write
\[
\|H_\chi\|_{2k_0}\ll Q^{1/k_0}H^{1/2}N^{o(1)},
\]
\[
\|P_{i,\chi}\|_{2k_i}\ll Q^{1/k_i}(P_i/\log N)^{1/2}N^{o(1)}.
\]
If moments are taken beyond the range where the `Q^2` term dominates the large sieve applied to the k-fold product coefficients, the length term makes the norm **larger**, so it cannot improve the result.

Let
\[
S=\frac1{2k_0}+\frac1{2k_1}+\frac1{2k_2}\le1.
\]
Apply Holder to the three factors and use the family-cardinality norm `|F|^{1-S}` for the unused exponent; `|F|=Q^{2+o(1)}`. The Q-power is identically
\[
Q^{-1/2}\cdot Q^{1/k_0+1/k_1+1/k_2}\cdot Q^{2(1-S)}
=Q^{-1/2}Q^{2S}Q^{2-2S}=Q^{3/2}.
\]
The length factor is
\[
H^{1/2}(P_1P_2)^{1/2}/\log N
=(HU)^{1/2}/\log N=Q^{1/2}H/\log N.
\]
Therefore **every such separate-moment Holder architecture lands at**
\[
\boxed{|\mathfrak G_{prim}|\ll Q^2H/\log N\;N^{o(1)}}.
\]
This includes:
- Cauchy on `H` versus the semiprime polynomial;
- exponents `(2,4,4)` on `(H,P1,P2)`;
- higher even moments with a leftover family-counting factor;
- interpolation between any of these natural moment bounds.

So rearranging Cauchy/Holder alone cannot cross exponent 1.

## 6. Burgess and Polya--Vinogradov on H_chi

Here `H=Q^theta` with `theta in (1/7,1/6)`. Burgess gives
\[
H^{1-1/r}Q^{(r+1)/(4r^2)+\varepsilon}.
\]
Relative to the trivial bound H, its q-exponent loss/gain is
\[
\frac{r+1}{4r^2}-\frac{\theta}{r}.
\]
A saving would require
\[
\theta>\frac{r+1}{4r}>\frac14.
\]
But `theta<1/6`, so Burgess is worse than the trivial bound for every admissible r, even on cube-free moduli where arbitrary r is allowed. At the hostile best case `theta=1/6`, the gap remains positive (e.g. `5/48` for r=2, `1/18` for r=3, and tends to `0+` only as r tends to infinity).

Polya--Vinogradov gives `O(Q^{1/2} log Q)`, much larger than `H=Q^{<=1/6}`. Thus neither pointwise theorem can create the missing power.

Heath-Brown mean-value refinements of Burgess do not change the fixed-power obstruction for a separate H moment: the exact primitive L2 lower bound above is already `qH` on prime moduli.

## 7. Restricting to primitive characters

Primitive restriction is not a source of a fixed-power gain. Prime q in the full q-family already supply `~q` primitive nonprincipal characters, have exact Gauss magnitude `sqrt(q)`, and support the fixed-power lower bounds above. Restricting to primitive characters removes principal/imprimitive pieces but leaves the critical family size and moment scales intact up to logarithms.

Imprimitive conductor lifts can be smaller because induced Gauss sums carry conductor-dependent factors; exploiting their signed lift quotient is a separate conductor-lift problem (G448 territory). It cannot improve the primitive prime-q subfamily by separate absolute moments.

## 8. Semiprime variance: what is and is not an obstruction

There are two logically distinct statements.

1. **Uniform-class obstruction (proved here).** Legal coincident/same-box squarefree semiprime cells have primitive semiprime variance at `Q^2U` fixed-power scale (up to prime-density logs), by the fourth-moment lower bound above. Thus no theorem that only replaces the semiprime second moment by a universally power-smaller separate moment can hold across the full legal M2 localizer class.

2. **Every separated box is saturated (not proved).** For disjoint prime boxes, a power-saving mixed variance is not ruled out by diagonal bookkeeping alone. Proving such a saving would be a new mixed prime-product distribution theorem. The standard multiplicative large sieve does not supply it.

Motohashi's almost-prime AP theorem and Matomaki--Teravainen's modern products-of-primes results were checked. They do not give a varying-modulus primitive mixed variance of the form
\[
\sum_{q\sim Q}\sum_\chi^*|P_{1,\chi}P_{2,\chi}|^2
\ll Q^2U N^{-\eta}
\]
in the M2 range. The latter paper's fixed-modulus sparse/large-values lemmas are useful for exceptional character sets, but when the full character family is restored their terms do not yield this power-saving variance; moreover its E2 theorem concerns product-set density at prime ranges up to the modulus, not the present balanced `P_i=Q^beta` varying-q variance.

## 9. What remains potentially useful

The no-free-lunch audit does **not** prove
\[
|\mathfrak G|\gg Q^2H/\log N.
\]
Separate moment lower bounds only show that the factors individually carry critical energy. They do not prevent cancellation in the signed joint quantity
\[
\mu(q)\tau_q(\chi)\overline{\chi(N)}H_\chi P_{1,\chi}P_{2,\chi}.
\]
Therefore the critical wall is a proof-architecture obstruction, not a lower-bound obstruction for the joint Gauss moment itself.

A positive-power improvement must retain at least one correlation discarded by the separate-moment Holder step. Sufficient possibilities include:

- the full Gauss/Mobius/fixed-target joint phase across `(q,chi)`;
- a genuinely mixed `P1`--`P2` primitive-character variance saving on the exact separated cells (not uniform same-box);
- a joint short-H/semiprime large-values theorem in which large `H_chi` and large `P1_chi P2_chi` cannot co-occur at natural frequency;
- conductor-lift cancellation before absolute values.

The clean Route190 theorem target remains
\[
\mathfrak G\ll Q^2H N^{-\eta},
\]
or, with prime-density normalization tracked, any theorem giving an unbounded saving beyond `Q^2H/log N` would suffice for `o(N/log N)` after the Route125 `H^{-1}` restoration.

## 10. Pre-unblind verdict

- No legal positive-power improvement was found from standard separate moments.
- The H moment and each individual prime-sum even moment are truly fixed-power saturated on primitive prime moduli.
- Same-box squarefree semiprime variance is also fixed-power saturated; every disjoint box need not be.
- Burgess/PV on H are quantitatively inapplicable (`H<Q^{1/4}`).
- Primitive restriction does not save a power.
- Arbitrary Cauchy/Holder recombination of natural separate moments is algebraically invariant at the critical wall.
- This does **not** lower-bound the joint Gauss moment; the surviving opportunity is joint correlation.

Next: unblind G418 and any completed G446--G449 results only as a late cross-check, then write RESULT.md and freeze/hash/complete.

## 11. Post-unblind repair and cross-check

The independent derivation above was frozen before reading G418/G446/G448. The late cross-check produces two repairs/clarifications.

### 11.1 Log-ledger repair

Section 2 above tracked the prime-density gain but stopped one restoration step too early. The semiprime L2 norm contributes a net `1/log N` after square root, so at the bare joint-moment level
\[
\mathfrak G_{prim}\ll Q^2H/\log N\cdot N^{o(1)}.
\]
After the Poisson factor `H^{-1}` this is `N/log N`. However the original Route125 logarithmic lift carries
\[
\frac{\log b\,\log f}{\log(mf)}\asymp \log N
\]
on the macroscopic M2 support. Restoring this final physical factor consumes the prime-density logarithm and returns
\[
\boxed{\mathcal B_{phys}\ll N^{1+o(1)}}.
\]
Thus the fixed-power conclusion of the pre-unblind audit is unchanged, but the fully restored physical wall is `N^{1+o(1)}`, exactly as G418 records; it is not `N/log N`.

Consequently a mere `o(1)` improvement over `Q^2H/log N` is not automatically enough. With the explicit prime/log normalization above, a sufficient logarithmic theorem would need roughly
\[
\mathfrak G\ll Q^2H/\log^{2+\varepsilon}N
\]
(or any comparable saving yielding `o(Q^2H/log^2N)` after all localizer costs). Any fixed positive power remains more than sufficient.

### 11.2 All-character conductor repair

G446 (late cross-check SHA-256 `1dcd32763acb578102130560f25877883c01e732d75287d6f0878b678edb0ad9`) independently found that the literal G418 all-character step cannot use the primitive large sieve after a uniform `|tau_q(chi)|<=sqrt q` replacement. Principal/imprimitive characters make the unweighted semiprime moment larger than `Q^2U` if treated that way.

The exact squarefree conductor formula repairs this. If `q=rs` and `chi mod q` is induced by primitive `chi* mod r`, then on the primitive numerator layer
\[
\tau_q(\chi;A)=\mu(s)\chi^*(s)\overline{\chi^*(A)}\tau_r(\chi^*),
\]
and therefore
\[
\mu(q)\tau_q(\chi;A)=\mu(r)\chi^*(s)\overline{\chi^*(A)}\tau_r(\chi^*).
\]
G446's conductor exponent ledger shows that every fixed-power conductor drop `r<=QN^{-eta}` is already power-small, while `r=QN^{-o(1)}` remains critical. G448 (SHA-256 `339b6db84bcfa3e115449be68b82dea7755df177019de0573c0016b218339d0c`) sharpens this: every polynomial lift `s=q/r>=Q^delta` gains `Q^{-3delta/2+o(1)}` in the joint moment; the lift Mobius sign cancels exactly; the unresolved family is near-primitive, especially `s=1`.

This is fully consistent with G450's primitive-prime-q no-free-lunch proof: prime q and nonprincipal characters already constitute a near-primitive critical subfamily. Hence restricting to primitive characters cannot itself give a fixed N-power saving.

### 11.3 Late comparison table

- G418 SHA-256 `7005a9ef592fdc99ce9fdf66388498f87f67a97e8681432fa82e60ab6b1f6b07`: agrees with the critical character-compressed wall and joint-theorem target, but its all-character proof needs the G446 conductor repair.
- G446 SHA-256 `1dcd32763acb578102130560f25877883c01e732d75287d6f0878b678edb0ad9`: independently confirms exact primitive `L2/L4` saturation, Burgess/PV failure on `H`, and the necessity of a joint phase theorem; adds the conductor repair.
- G448 SHA-256 `339b6db84bcfa3e115449be68b82dea7755df177019de0573c0016b218339d0c`: proves polynomially imprimitive conductors are power-safe and localizes the wall to near-primitive conductors; refutes any hoped-for surviving `mu(s)` lift sign.
- G447 and G449 RESULTS were not available at this cross-check time.

### 11.4 Final corrected G450 theorem map

The certified no-free-lunch statement is therefore:

1. On the primitive prime-q subfamily, the separate `H` second moment and every fixed even moment of each prime polynomial are forced by exact orthogonality/power mean to their `Q^2` fixed-power scales.
2. Legal same-box squarefree semiprime cells force the semiprime variance to the `Q^2U` fixed-power scale; for arbitrary disjoint localizers this is not a lower-bound theorem, and a saving would itself be a new mixed prime-prime correlation result.
3. Any Holder/Cauchy architecture that uses only such natural separate finite moments and family cardinality is algebraically invariant at the Route190 fixed-power wall. Restoring the physical Route125 log gives `N^{1+o(1)}`.
4. Burgess and Polya--Vinogradov are pointwise worse than trivial on `H=Q^{1/7..1/6}`.
5. Primitive restriction does not help; exact conductor decomposition merely deletes polynomially imprimitive characters and leaves near-primitive conductors critical.
6. None of these facts lower-bound the signed joint Gauss moment. A legal improvement can still exist, but must retain a correlation discarded by separate absolute moments: the near-primitive joint Gauss/Mobius/fixed-target phase, a genuine mixed prime-prime variance theorem for the exact separated cells, or a joint large-values theorem coupling `H_chi` with the semiprime polynomial.

This is a proof-architecture no-free-lunch theorem, **not** an impossibility theorem for the Route190 joint moment.

### 11.5 Newly completed G447 cross-check

G447 became available only after G450 RESULT drafting; SHA-256 `0f16412499bf1c0b82560107bc020ac4ebaf9bf0712dc11faf38812f85ffb054`. It independently reaches the same structural conclusion from the phase-sensitive side: on primitive characters `tau_q(chi)/sqrt(q)` is a unitary diagonal phase, so every ordinary positive quadratic large-sieve/spectral-large-sieve norm is literally invariant under retaining it. Exact character inversion simply returns the original reciprocal exponential. G447 finds no spectral/hybrid theorem giving a positive-power M2 substrip and isolates a signed first-moment Gauss-weighted hybrid theorem as the needed input. This is consistent with, and strengthens confidence in, G450's proof-architecture no-free-lunch map; it does not alter the frozen G450 mathematical conclusion.

## 12. Durable completion receipt

Frozen `RESULT.md` SHA-256:
`84a0760370fdabe80361f65775894b81fe0a09b94597c1f298c842cafea6e548`.

LWS `child-complete goldbach-g450-260830` returned:
- `durable_task_status`: `completed`
- `completion_ref`: `sha256:84a0760370fdabe80361f65775894b81fe0a09b94597c1f298c842cafea6e548`
- generation `0`, protocol revision `1`, legacy state `COMPLETED`.

No Lean/lake command was run. No push was performed. All child-created files are under `outputs/G450/`.
