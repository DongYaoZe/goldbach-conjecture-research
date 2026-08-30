# G90 TRACE — moving-modulus MQW pre-Cauchy attack

Date: 2026-08-29  
Durable child: `goldbach-g90-260829`  
Logical session: `s_becf57fbc86a825241f523b0`  
Goal run: `r_e9e28c3cdd2bc7eb28dd9735`

## Scope and hard constraints

Hostile independent audit of whether the G59/G71 pre-`a^theta` Kloosterman insertion can retain the moving internal modulus before Cauchy/absolute values. Only `outputs/G90` may be written. No Lean/lake. No push. Any conclusion must restore the diagonal, all outer normalizations, the large Goldbach residue, the reflected-Mobius/quotient weight where the Route006 transport requires it, and the exact moving endpoint.

## 1. Mandatory local reading

Read:

- `00_RESEARCH_PROTOCOL.md`
- `tasks/G90.md`
- `outputs/G59/RESULT.md`
- `outputs/G65/RESULT.md`
- `outputs/G69/RESULT.md`
- `outputs/G71/RESULT.md` and `TRACE.md`
- `outputs/G72/RESULT.md`
- `outputs/G73/RESULT.md`
- `outputs/G75/RESULT.md`
- Routes 021, 024, 027, 050, 051, 053 under `synthesis/`.

Starting endpoint from G59/G71:

- relevant Lichtman endpoint `nu=3/10`, with `Q=x^(1/4), R=1, S=x^(1/4), N=x^(3/10), M=x^(7/10)`;
- after the G59 fixed-`c` Poisson insertion: `B=x^(3/10)`, `C=x^(11/20)`, `Z=x^(1/2)`, `F=x^(1/20)`, `H=x^(1/20)`, `Y=x^(7/20)`, and dual Kloosterman length `M_K=x^(1/4)`;
- G71 maps MQW Theorem 2.1 at fixed internal `c` using the favorable divisor `s_0=x^(1/4)` and obtains relative saving `x^(-1/20+o(1))`;
- after restoring the outer fixed-`c` family, `W_off << x^(31/20-delta+o(1))`, so a pointwise theorem needs `delta>1/5`; MQW gives `W_off<<x^(3/2+o(1))`, still above the `W4` target `x^(27/20-o(1))` by `x^(3/20+o(1))`.

## 2. Lichtman primary source reopened before deciding where the moving modulus was lost

Read `literature/lichtman_2309.08522_source.tar`, member `primesAPGold2.tex`, directly with `tar -xOf` (no extraction/write).

The decisive source-level chronology is:

1. Lemma `Factorable` first has the full variables `q,r_1,r_2,s_1,s_2,n_1,n_2,h` and phase after `fdq=n_1-n_2`
   `e(a h f overline(r_1 s_1 n_2)/(n_1 r_2 s_2))` (source lines about 961--967).
2. At source line about 992 Lichtman explicitly applies Cauchy--Schwarz in `f,n_1,n_2,r_1,r_2,s_2`.
3. The resulting `W3` is a positive sum over those outer variables of the square of the remaining `s_1,h` sum. Thus the sign/phase between different `s_2`/`n_1` modulus factorizations has already been discarded at this point.
4. Next the congruence `n_1==n_2 (mod df)` is dropped for an upper bound and the products are combined as
   `b=n_2 r_1`, `c=n_1 r_2 s_2`, with only divisor-bound multiplicity retained.
5. The resulting `W4` is
   `sum_b sum_c g(b,c) sum_f |sum_{s_1,h} lambda'_{s_1} e(a h f overline(b s_1)/c)|^2`.
6. Expanding the square and writing `k=h_1s_1-h_2s_2`, then `y=fk`, `z=s_1s_2`, gives the off-diagonal joint moving-modulus exponential fraction
   `sum_{z,y} b_{z,y} |sum_b sum_c g(b,c)e(a y overline(zb)/c)|`.
   Lichtman applies DI12 directly to this *joint* `(b,c)` sum.
7. The diagonal `k=0` is separated before DI12 and is harmless provided `N^2 R^2 S < x^(1-7epsilon)`; at `nu=3/10,R=1,S=x^(1/4)` the exponent is `17/20`, leaving a fixed power margin.

This produces an important correction to a loose description of G59. The internal `c` was never intrinsically fixed in Lichtman's source: the original spectral input already sees a moving `c`-family. The fixed-`c` route is an alternative Poisson/MQW insertion that *breaks* this joint sum into individual moduli. Therefore G90 must ask whether one can retain the pre-Cauchy factorization `c=n_1 r_2 s_2` and get an MQW-strength gain while still summing those moduli jointly.

At the relevant `R=1` orientation this factorization is `c=n_1 s_2`, with `n_1~x^(3/10)` and `s_2~x^(1/4)`. But after the source Cauchy step the outer `s_2` coefficient has disappeared into a positive square, and after product-combination even the representation `c=n_1s_2` is retained only through a divisor-bound majorant. Hence a genuine moving-factor attack must enter no later than `W2`, before source line ~992, rather than merely replacing DI12 at `W4`.

## 3. First architecture test

MQW Theorem 2.1 is a theorem for one fixed modulus `q` with a chosen divisor `s|q`, albeit uniform in that fixed `q`. Therefore using it independently for each `c` and then combining the estimates by triangle or Cauchy supplies no theorem-level cross-`c` correlation. It recovers the G71 outer-family deficit.

The residual gap after the fixed-`c` MQW saving is exactly `x^(3/20)`. For a fixed divisor factor `s_2~x^(1/4)`, the remaining cofactor family `n_1~x^(3/10)` has cardinality `x^(3/10+o(1))`. A formal square-root cancellation across only that cofactor family is therefore `x^(-3/20+o(1))`: it reaches the `W4` power boundary exactly and leaves no epsilon/little-o margin. Thus a generic one-parameter moving-level large-sieve gain of square-root strength, even if it could be combined losslessly with MQW, would still be insufficient for the source target `x^(27/20-6epsilon)`; it would need an additional logarithmic/power gain, or simultaneous useful averaging in the divisor factor `s_2`.

This numerical equality is provisional until the MQW primary proof and any related moving-level spectral statements are checked directly.

## 4. MQW primary-source interface: fixed modulus is structural

Fetched the primary arXiv source of Milićević--Qin--Wu, arXiv:2511.07550, temporarily under `outputs/G90` and read `twistedmoment-arXiv.tex`.

Theorem `thmBKs` (source lines about 200--211) says: fix `s,q` with `s|q`; for arbitrary dyadic coefficient sequences and an integer scalar coprime to `q`, bound one bilinear Kloosterman form modulo that `q`. The phrase “uniform over all moduli q” in the introduction means the estimate is valid for every fixed `q`, not that the theorem averages `q`.

The proof structure makes this more rigid. Source lines about 296--305 first apply Cauchy--Schwarz to one bilinear variable for a fixed `q`; the favorable-factor proof then applies Weyl differencing inside that fixed ring. The key intermediate Theorem `lemSumMK` (lines about 321--328) still fixes `s|q` and bounds a positive square for that fixed `q`. Its proof has an explicit diagonal before the off-diagonal analysis (about lines 526--536).

Consequently, conditioning on each internal `c`, invoking MQW, and then recombining the moduli only by triangle/Cauchy cannot create a cross-`c` gain. If all dyadic fixed-`c` bounds are of comparable size `B`, triangle gives `#c * B`, while Cauchy plus the same pointwise theorem gives `sqrt(#c) * sqrt(#c B^2)=#c * B`. This is exactly the G71 restoration mechanism, not a new moving-modulus estimate.

Numerically, after MQW's local `x^(-1/20)` the G71 bound is `x^(3/2+o(1))`, while `W4` requires `x^(27/20-o(1))`; the remaining deficit is exactly `x^(3/20+o(1))`. Fixing the visible divisor factor `s_2~x^(1/4)` leaves a cofactor family `n_1~x^(3/10)`. Even the optimistic *linear random-phase benchmark* of square-root cancellation in this entire cofactor family is only `x^(-3/20)`, i.e. it reaches the power boundary with no epsilon margin. This is not claimed as a universal lower bound for special coefficients; it is a sharp benchmark showing that a one-parameter hybrid “MQW + square-root in n_1” would still need an extra logarithmic/power improvement (or useful simultaneous averaging in `s_2`).

## 5. Pascadi 2026 horizontal/level averaging: close, but it attacks the wrong theta

Fetched the primary source of Pascadi, arXiv:2404.04239 (published Forum Math. Pi 2026), and read the large-sieve and multilinear Kloosterman sections.

This paper genuinely has the kind of horizontal structure G90 asks about:

- its multilinear corollaries average complete Kloosterman sums over the modulus `c` with a smooth weight;
- Corollary `kloosterman-averaging-qmnc` also averages over varying spectral levels `q`, with arbitrary outer weights `w_q` and a `q`-dependent second coefficient sequence;
- the proof uses the Deshouillers--Iwaniec level-average large sieve on one spectral factor.

However, the source is explicit about what is improved. The new large sieves temper the **Archimedean exceptional Maaß spectrum**, i.e. factors `X^(2 theta_j)` coming from eigenvalues `<1/4`. In the proof of the level-averaged corollary, the regular spectrum is still treated pointwise in `q`; the level-average input is applied to the exceptional spectral factor.

Most decisively, the discussion immediately before the technical sections states that an *extension* to forms exceptional at finite places “should improve the dependency on the scalar a when aN>q”; it suggests either following ABL to factor out `a` and then applying Kim--Sarnak at primes dividing `a`, or developing a finite-place analogue of the new large sieve. That extension is not one of the proved theorems.

This is precisely the G59 obstruction. Lichtman's failing condition at `nu=3/10` is the finite-place factor `a^theta` (with the Hecke/Ramanujan exponent), not merely the Archimedean exceptional-spectrum factor. Thus Pascadi's very relevant horizontal average does not remove the blocker.

The local Blomer--Pascadi arXiv:2607.24311 primary source was also reopened. Its main bilinear theorem is again for one fixed modulus `c`; its large-sieve application is explicitly for exceptional Maaß eigenvalues `lambda_j<1/4`, hence again Archimedean. It does not state the missing finite-place scalar-`a` level-average theorem.

## 6. Wright 2026 partially-fixed-denominator theorem: direct W2 exponent audit

Fetched Thomas Wright, arXiv:2604.25177, and read Theorem `BCimprovement` in the primary TeX. It bounds
`B(M,N,A;R)=sum alpha_m beta_n nu_a e(theta a overline(m)/(nR))`
with a fixed denominator factor `R`, under `M << N^2`.

The exact pre-Cauchy Lichtman phase at the relevant `R_Lichtman=1` endpoint is
`e(a_G h f overline(s_1 n_2)/(n_1 s_2))`.
The most favorable direct mapping fixes `s_2` and sets

- Wright inverse-variable length `M_W = |s_1 n_2| = x^(11/20)`;
- denominator-cofactor length `N_W = |n_1| = x^(3/10)`;
- numerator-variable length `A_W = |hf| = x^(1/10)`, because `H=F=x^(1/20)`;
- fixed denominator factor `R_W = s_2 = x^(1/4)`;
- fixed scalar `theta = a_G`, with worst-case `|a_G|=x^(1+o(1))`.

The condition `M_W << N_W^2` is satisfied at exponent level (`11/20 < 3/5`). The five relative terms in Wright's bracket have exponents

`-3/80, -11/160, -13/400, -2/25, -13/80`,

so the dominant term is `x^(-13/400)`. The theorem also carries `R_W^(1/4)=x^(1/16)`. Therefore even if the large scalar factor were artificially set to `1`, the net relative exponent would be

`1/16 - 13/400 = 3/100 > 0`,

already worse than the L2-trivial benchmark. In the actual Goldbach-sized scalar range,
`|theta| A_W/(M_W N_W)=x^(1/4+o(1))`, so Wright's factor `(1+|theta|A/(MN))^(1/4)` contributes another `x^(1/16)`. The net relative loss is

`1/16 + 1/16 - 13/400 = 37/400`.

This audit is deliberately optimistic: it ignores the nonseparable congruence `n_1 == n_2 (mod df)`, the window tying `(n_1-n_2)/(df)` to the original modulus interval, coprimalities, and the moving endpoint. Since Wright's stated theorem is already non-saving on the relaxed separable envelope, it cannot supply the G90 gain by this direct mapping. The alternative choice fixing `n_1` as `R_W` would require `M_W=x^(11/20) << (x^(1/4))^2=x^(1/2)`, which fails the theorem's `M<<N^2` hypothesis.

## 7. Exact Goldbach transport: the FI sign becomes nonseparable before the internal modulus is formed

G75 is essential here. In the physical `q=pb` orientation, squarefree support gives the exact factorized modulus coefficient
`sum_{pb=q} (log p) mu(b) = -mu(q) log q`, with no cancellation among representations of one fixed `q`. The `q`-slice also has the exact moving endpoint
`K_-(q)=ceil(H)`, `K_+(q)=min(ceil(2H)-1,floor((N-1)/q))`; replacing this wedge by a rectangle is not legal without an error estimate. In the alternative `k`-modulus orientation, the same sign becomes the reflected quotient weight
`mu((N-w)/k) log((N-w)/k)` with endpoint `Y_k=N-alpha k`.

This arithmetic sign does **not** become a harmless coefficient of the later internal Kloosterman modulus `c=n_1s_2`. In Lichtman's change of variables one has
`f d q = n_1-n_2`, hence the original modulus is
`q=(n_1-n_2)/(df)`.
Therefore an exact FI weight on the original modulus becomes
`-mu((n_1-n_2)/(df)) log((n_1-n_2)/(df))`
(on its squarefree support), coupled simultaneously to `n_1,n_2,f`; the exact modulus window is the retained condition
`Qdf <= n_1-n_2 <= Q'df`.

Thus a pre-Cauchy theorem that hopes to exploit the FI sign must retain this difference/quotient coefficient jointly. The source Cauchy at line ~992, and especially the subsequent dropping of the congruence/window plus product-combination into generic `b,c`, erases precisely this information. Conversely, a theorem stated only for arbitrary smooth weights on the later `c`-family does not by itself exploit the reflected-Mobius sign required by Routes050/051/053 and G75.

This gives two distinct levels of obstruction:

1. **bare Lichtman cell:** the original moving-`c` spectral machinery is already strong enough except for the finite-place scalar-`a` loss;
2. **exact Goldbach transport:** to claim a gain from arithmetic signs, the theorem must act before the Cauchy that turns the FI/reflected coefficient into a norm, and it must preserve the moving endpoint.

## 8. Sharpest new theorem isolated by G90

At `nu=3/10`, Lichtman's failing finite-place condition is
`a^theta N R^2 S^5 Q < x^2`.
With `R=1`, `N=x^(3/10)`, `S=Q=x^(1/4)`, the exponent **before** the scalar factor is

`3/10 + 5/4 + 1/4 = 9/5`.

The finite-place Kim--Sarnak/Hecke exponent in this part of the argument is `theta=7/32`, so in the worst Goldbach-sized scalar range `a=x^(1+o(1))` the exponent becomes

`9/5 + 7/32 = 323/160 = 2 + 3/160`.

Hence the current architecture misses by only `x^(3/160+o(1))` at this exact condition. All other G59/Lichtman conditions at `nu=3/10` have already been checked to survive; the `k=0` diagonal has the much larger margin `N^2S=x^(17/20)` versus `x`.

Therefore a much weaker theorem than Ramanujan, and much weaker than a full moving-MQW hybrid, would suffice at the analytic-cell level:

> **FPLS-FI(eta), sufficient new spectral input.** For the exact pre-Cauchy dispersion sequence at the `nu=3/10` root endpoint, with the large Goldbach scalar `a`, the moving internal modulus/factorization retained, and (for the exact Route006 transport) the FI/reflected-Mobius weight and physical endpoint retained until after the oscillatory estimate, prove the same nonzero-frequency bound used by Lichtman except that the effective finite-place scalar factor in MainProp condition C is `a^kappa` for some fixed `kappa <= 1/5-eta` rather than `a^(7/32)`, with no compensating loss in the regular-spectrum or diagonal terms.

Since `7/32-1/5=3/160`, any fixed improvement beyond `3/160` in the scalar exponent is enough. Pascadi's 2026 source explicitly identifies a finite-place analogue of its exceptional-spectrum large sieve as a possible route to improving the scalar `a`; no published theorem checked here proves FPLS-FI.

For comparison, a theorem that insists on using MQW as a local fixed-modulus input would be stronger. G71 gives local `x^(-1/20)` but leaves a family-restoration deficit `x^(3/20)`. Thus an **MQW-MOV(eta)** theorem would need a genuine signed cross-modulus gain `x^(-3/20-eta)` beyond the fixed-`c` MQW benchmark (or an equivalent joint `(c,m,y)` operator estimate). Conditioning on `c` and using only triangle/Cauchy cannot supply this. The FPLS-FI target asks for a far smaller new power and is therefore the sharper architecture target.

## 9. Status classification

- “The G59 internal modulus is intrinsically fixed”: **refuted**. Lichtman's original `W4`/DI12 input sums `c` jointly; fixing `c` was the alternative MQW insertion.
- “Apply MQW for every `c` and Cauchy over `c` to gain square root”: **refuted as a black-box deduction**. Pointwise bounds plus Cauchy restore the full dyadic family cost.
- “MQW Theorem 2.1 itself averages moduli because it is uniform in `q`”: **refuted by primary source**. `q` and `s|q` are fixed throughout the theorem/proof.
- “Pascadi 2026 horizontal/level averaging solves the large scalar”: **refuted by primary source**. The proved gain concerns Archimedean exceptional Maaß forms; finite-place scalar improvement is explicitly discussed only as an extension.
- “Blomer--Pascadi 2026 supplies the missing moving family theorem”: **refuted**. Main bilinear estimate is fixed-modulus; its large-sieve application is again Archimedean exceptional spectrum.
- “Wright 2026 partially fixed moduli directly fits and saves at W2”: **refuted quantitatively**. Best direct mapping loses `x^(3/100)` even with the large scalar suppressed and `x^(37/400)` in the actual worst scalar range, before nonseparable constraints are restored.
- `k=0` diagonal at the relevant endpoint: **harmless with fixed power margin**.
- Reflected/FI Möbius sign survives as a separable weight on `c=n_1s_2`: **refuted**; it becomes a coupled difference/quotient weight before `c` is formed.
- A legal current theorem giving the missing moving-family gain while preserving all exact weights/endpoints: **none verified**.
- FPLS-FI with any `kappa<1/5`: **conditional sufficient input at the analytic-cell level**, and the narrowest new spectral target found here once exact Goldbach transport is included in its hypotheses.
- MQW-MOV with extra cross-modulus `x^(-3/20-eta)`: **also sufficient but strictly stronger as a power target**.
- Goldbach conjecture: **open**.

## 10. Primary-source provenance

Temporary primary archives were downloaded only under `outputs/G90` and will be deleted before finalization. SHA-256 values:

- MQW arXiv:2511.07550 source archive: `FC8B7D99111A07E4A5137A517839805BCD5C4A3FB320643803F8699319AC5DEF`.
- Pascadi arXiv:2404.04239 source archive: `E6DF71E819EC09477659DBAF8D2523AD1D08A7CDF9E2D9F8D882D7411DFCE65C`.
- Wright arXiv:2604.25177 source archive: `DC6D5309D2A5CFC87E6F5FD02D1A39855683FB15E330928E46B39E053917A3E2`.
- local Blomer--Pascadi 2607.24311 `main.tex`: `77E8455FE4CC18F7D58AA0DA9950023F093A8A300EF5538DA92682473E840400`.
- local Lichtman 2309.08522 source archive: `A9DDB5EB9B402AA9B934DFDF5CF8F347BEA64DBD2C82B6DD58299AC144A8425F`.

No Lean/lake command has been used. No push has been performed.
