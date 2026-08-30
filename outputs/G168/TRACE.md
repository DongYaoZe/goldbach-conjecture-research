# G168 TRACE — hostile audit of post-BC high-high modern-Kloosterman attachments

Date: 2026-08-29
Durable child: `goldbach-g168-260829`
Logical session: `s_ed1c4e36a51cfda5f704bcdd`
Session run: `r_c1b7a7b447c4b5abf006470e`

## Constraints observed

- All project writes were kept under `outputs/G168/`.
- No Lean/lake command was used.
- No git push/reset/rebase/clean was used.
- Shared synthesis/routes were read only.
- The protocol's shared activity-log write was not made because the child packet imposes the stricter `outputs/G168`-only rule.

## Source state and provenance

The parent route files changed concurrently during this audit. I therefore re-read the **current** Route088/089 before finalizing.

Current local hashes used at finalization:

- `00_RESEARCH_PROTOCOL.md` — `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`
- `tasks/G168.md` — `7eb1c59e97019c3ef46dd1627d3e29399d576ab5a2884a3f051468e1575c17ac`
- Route085 — `741e96f37a5a77c9107f5be92b237b24f8bf23e248013ada9e54f3c25057c55f`
- Route086 — `0d94e1659f8dac15ff571454916a800c0b46fccc340c921f2c9d831caa29d864`
- Route088 current — `1aad200d0eb6cd86139c06f3ca44b0bb3731e89cdb2b69de58c492b7bd4ee9f6`
- Route089 current — `2362b63ac798318b0e6d64761c437e41111e69d5d93c9619b9f44b3e8bb05a9e`
- Bettin–Chandee cached primary source — `2755e3fdbf4f5e12e5ec1763fb3fcfff2bfc5d5874657e8a105fce8bc49cbb22`
- Wright current local TeX — `c6a06c2815985f94bb9eafdac9cd02242aced193cf3dd6fa7073bd679db28d7f`
- Blomer–Pascadi current local TeX — `77e8455fe4cc18f7d58aa0da9950023f093a8a300ef5538da92682473e840400`
- local Dong–Robles–Zeindler file is **v1 only** — `614cfbc06261ce6ee27d40aa3090ec8ad9b03e4a36438e83c1d7af98795843a8`; it was not treated as current theorem authority after the v2 correction was verified.

Project audits read: G152, G161, G162, G165, current G166 RESULT/TRACE.

Primary/current literature checked:

1. W. Duke, J. Friedlander, H. Iwaniec, *Bilinear forms with Kloosterman fractions*, Invent. Math. 128 (1997), 23–43. Author-hosted UCLA primary PDF inspected. Theorem 2 has the characteristic `(a+MN)^(3/8)(M+N)^(11/48+eps)` bound, and the paper explicitly says its method begins with Cauchy's inequality, `|B| <= ||alpha|| C^(1/2)`.
2. Sandro Bettin, Vorrapan Chandee, *Trilinear forms with Kloosterman fractions*. Cached primary TeX inspected in-memory. Theorem `thm:boundTri` and the arbitrary-coefficient normalization match G165/G166.
3. Thomas Wright, arXiv:2604.25177v2, *Trilinear Kloosterman fractions I: partially fixed moduli and unbalanced convolutions*. Current local source checked; current web metadata identifies v2 in August 2026. The fixed-factor theorem `BCimprovement` and product-AP Corollary `cor1.1.5` were read from the source.
4. Alexandru Pascadi, arXiv:2511.08445v2, *Non-abelian amplification and bilinear forms with Kloosterman sums*. Current arXiv v2 dated 21 June 2026 checked, including Theorems 1.1/1.2 and Corollary 1.4 (short modulus average with a **fixed common large divisor**).
5. Valentin Blomer, Alexandru Pascadi, arXiv:2607.24311v1, *Bilinear forms with Kloosterman sums via quadratic characters*. Current source checked. The balanced theorem, the general unequal-length theorem, and the proof sketch explicitly using two applications of Cauchy–Schwarz were inspected.
6. Anji Dong, Nicolas Robles, Dirk Zeindler, arXiv:2601.00292. Current correction status was checked independently of the original abstract. The current e-print comment says a missing factor `L^2` changes `L^5` to `L^7`; the rest of the argument remains valid but **does not yield the claimed improved bound**. Therefore its advertised post-BC improvement is not an admissible input.

## 1. Exact high-high object being audited

For `d>1`, Route086 gives the exact four-variable packet

`T_{>1}(N) = sum_{ab+cd=N} mu(a)mu(c) log b log d`.

Take a smooth fixed-additive-share macroscopic packet

`a~A, b~B, c~C, d~D`,

with

`AB ~ N`, `CD ~ N`,

and both additive shares bounded away from 0 and 1 by fixed constants. This avoids the additive-endpoint conductor defect already identified by G165/G166.

Let `g=(a,c)`, `a=g a0`, `c=g c0`. On nonzero Möbius support, `a,c` are squarefree, so `g,a0,c0` are pairwise coprime, `g|N`, and

`mu(a)mu(c)=mu(a0)mu(c0)`.

For the hostile post-BC test it is enough to study the **most favorable primitive component**

`g=1`, `(a,N)=1` when a current fixed-modulus Kloosterman-sum theorem needs this extra primitivity.

Failure on this favorable component cannot be blamed on a gcd accident.

Writing

`A=N^alpha`, `C=N^gamma`,

Route088's exact Poisson orientation in `d` gives the nonzero-frequency phase

`e(N h inv(c)/a)`,

frequency length

`H ~ AC/N`,

and Poisson prefactor

`D/A`.

The local `h=0` lattice main is retained throughout this audit. Every estimate below is an **off-zero/discrepancy estimate** only.

## 2. First symmetric post-BC collar

The cleanest stress line is

`A=C=N^t`, `B=D=N^(1-t)`.

Then

`H=N^(2t-1)`.

The certified Route088 direct BC exponents are

`E_BC,1 = 3/20 + 33t/20`,

`E_BC,2 = 15t/8`.

Thus the first term reaches exponent 1 exactly at

`t0 = 17/33 = 0.515151...`.

So the **first genuine post-BC collar** is any fixed compact interval

`t in [17/33 + eta, 17/33 + 2 eta]`

for sufficiently small fixed `eta>0`, still with fixed additive shares. This is the smallest exponent geometry tested below.

If `q~A~C` denotes a reciprocal-phase modulus, then at `t=t0`

`H = q^r`, with

`r = (2t0-1)/t0 = 1/17`.

That extremely short frequency length is the main normalization obstruction to importing modern **complete Kloosterman-sum** estimates.

## 3. Natural orientation audit

### 3.1 Fix `b,d`

After removing `h=(b,d)` one obtains a linear relation

`b0 a + d0 c = N/h`.

For `(b0,d0)=1`, one may write

`a = (N/h) inv(b0) (mod d0)`

or symmetrically for `c` modulo `b0`.

This is an affine two-Möbius correlation. No Kloosterman phase is present. To manufacture one, one must first complete or disperse one signed sequence. The first Cauchy step turns that Möbius sequence into an energy. The current Pascadi/Blomer–Pascadi Kloosterman-sum theorems therefore do not attach directly to this orientation.

### 3.2 Fix one Möbius divisor and one short factor

For example, fix `a,d` with `(a,d)=1`:

`b = N inv(a) (mod d)`,

and

`c=(N-ab)/d`.

The coefficient `mu(c)` is now a Möbius value of an affine quotient. Product-AP dispersion may be attempted, but the Goldbach target appears as a fixed residue. Wright's product-AP Corollary `cor1.1.5` requires a fixed integer residue `a_res` satisfying, in its principal range, `|a_res|<=X/12`, together with a Siegel–Walfisz sequence on one convolution factor. Taking `a_res=N_Goldbach` violates this size condition when `X` is a macroscopic product share. Replacing `N_Goldbach` by a least residue would make the representative depend on the varying modulus, which is not the theorem's fixed-residue setup.

Moreover Wright's proof of the dispersion theorem explicitly applies Cauchy–Schwarz to the outer sequence before the Kloosterman-fraction input. Thus this route does not preserve both Möbius signs as theorem-facing coefficients.

### 3.3 Determinant completion

The direct determinant/Poisson completion is precisely Route088. BC Corollary c1 corroborates the root center after the reflected plus-sign derivation, but direct trilinear BC is stronger on the symmetric `AC>N` side and stops at `t<17/33`.

DFI is strictly weaker in the relevant balanced geometry. Its primary paper begins the deeper estimate with Cauchy's inequality and its balanced exponent is weaker than BC. Thus DFI cannot create a post-BC collar missed by BC.

### 3.4 Reciprocal-phase completion

This is the strongest natural orientation and the one audited in detail below:

`E = (D/A) sum_{a~A} mu(a) sum_{c~C} mu(c) sum_{h~H} nu_h e(N h inv(c)/a)`

up to the already-certified smooth separability and polylog factors of G165/G166.

BC acts directly here and keeps `mu(a),mu(c)` as arbitrary coefficient sequences. Every post-BC attachment must improve on this exact normalization rather than on a schematic Kloosterman slogan.

### 3.5 Modulus switching

For `(a,c)=1`, reciprocity gives

`inv(c)/a + inv(a)/c = 1/(ac) (mod 1)`.

Hence the phase can be switched from denominator `a` to denominator `c`, at the cost of the smooth perturbation `e(Nh/(ac))`. In the symmetric high-high collar this simply exchanges the two long Möbius variables. It does not create a new length regime or a new sign-preserving average.

## 4. Cauchy diagonal audit before invoking modern theorems

A hostile audit should not claim that **every** first Cauchy is already fatal. It is not.

Apply Cauchy in the outer modulus variable `a` to the reciprocal-phase packet:

`|E|^2 <= (D/A)^2 A sum_a |sum_{c,h} ...|^2`.

The exact diagonal `(c1,h1)=(c2,h2)` in the second moment is of size

`A C H`.

After the outer Cauchy factor and Poisson prefactor, the diagonal floor is

`D sqrt(C H)`.

On `A=C=N^t` this has exponent

`(1+t)/2`.

At the BC endpoint `t=17/33`, this is

`25/33 = 0.7575...`,

far below `N/log N`.

**Conclusion:** the first high-high Cauchy diagonal is not itself the obstruction. The obstruction is that after Cauchy/completion the available modern theorem controls an energy with the wrong lengths and/or forces another aggregation that returns the lost power.

This matters because it prevents a false negative argument based only on “Cauchy kills parity.”

## 5. Wright 2026 fixed-factor theorem: exact normalization

Wright's current theorem treats

`B(Mw,Nw,Aw;R) = sum alpha_m beta_n nu_h e(theta h inv(m)/(nR))`

with `(m,nR)=1`, `Mw << Nw^2`, and `R << Mw^A0`, and gives

`Mw^eps ||alpha||||beta||||nu|| (Aw Mw Nw)^(1/2) R^(1/4)
 (1+|theta|Aw/(Mw Nw))^(1/4)`

times

`[ Nw^(-1/8)
 + R^(1/8)Nw^(1/8)/Mw^(1/4)
 + Mw^(1/10)/(R^(3/20)Aw^(1/20)Nw^(3/20))
 + Nw^(3/20)/(Aw^(3/20)Mw^(1/5))
 + Nw^(3/8)/Mw^(1/2) ]`.

To attach it to Route088, factor the **denominator Möbius divisor** as

`a=R n`,

with `R` fixed for one theorem application. On squarefree support and `(R,n)=1`,

`mu(a)=mu(R)mu(n)`.

Use

`Mw=C=N^t`,

`Nw=A/R=N^(t-rho)`,

`Aw=H=N^(2t-1)`,

`R=N^rho`,

`theta=N`.

The conductor is not `O(1)` anymore:

`theta Aw/(Mw Nw) = N^rho = R`,

and Wright's theorem correctly pays its fourth root. Including coefficient norms and the Route088 Poisson prefactor gives five total N-exponents

`W1 = 15t/8 - 3rho/8`,

`W2 = 15t/8 - rho/2`,

`W3 = (37t+1)/20 - rho/2`,

`W4 = (33t+3-13rho)/20`,

`W5 = 15t/8 - 7rho/8`.

This derivation was rechecked with exact rational arithmetic.

At `rho=0`, the binding third term is power-saving only for

`t < 19/37 = 0.51351...`,

which is **strictly weaker** than Route088's `17/33` endpoint.

### 5.1 The tempting thin-slice counterexample

For one fixed factor `R`, the theorem can appear to go beyond BC. For example

`t=13/25=0.52`, `rho=1/25=0.04`

gives

`(W1,W2,W3,W4,W5)=(0.960,0.955,0.992,0.982,0.940)`,

so the fixed-`R` off-zero error is formally `O(N^(124/125+eps) log(N)^O(1))`.

This is **not** a normalized high-high factor box. It is one thin divisibility slice with one fixed integer `R`.

To cover a genuine factor-anatomy box one must let `R` itself range over `R~N^rho`. Wright's theorem has no mean-value theorem over this `R` variable. Triangle inequality costs the full number of `R` values. Even granting, unrealistically favorably, only a square-root aggregation loss `N^(rho/2)`, the binding term becomes

`W3 + rho/2 = (37t+1)/20`,

which is already `>1` for every

`t > 19/37`,

and therefore throughout the first post-BC collar `t>17/33`.

So Wright produces useful **fixed-factor slices**, but no fully aggregated relative-open high-high box beyond BC from the theorem as currently stated. The outer factor Möbius sign `mu(R)` is exactly the sign lost when one tries to aggregate those slices by Cauchy/absolute values.

## 6. Pascadi / Blomer–Pascadi: exact finite-Fourier attachment

The modern Pascadi theorems are for **complete Kloosterman sums** at a fixed modulus. Our Route088 object is an incomplete reciprocal fraction. The exact bridge is a finite Fourier transform.

Fix a favorable primitive modulus `q=a` with `(N,q)=1`. Put

`T_q = sum_{c~C} mu(c) w(c) sum_{h~H} nu_h e(N h inv(c)/q)`.

The exact identity

`e(n inv(c)/q) = (1/q) sum_{m mod q} S(m,n;q) e(-mc/q)`

for `(c,q)=1` gives, after using `(N,q)=1` to move `N` between the Kloosterman arguments,

`T_q = (1/q) sum_{m mod q} A_q(m) sum_{h~H} nu_h S(N^(-1)m,h;q)`,

where

`A_q(m)=sum_{c~C} mu(c)w(c)e(-mc/q)`.

This already exposes the parity loss:

- the `mu(c)` sign is now hidden inside the Fourier coefficient sequence `A_q`;
- every Pascadi/Blomer–Pascadi Type-II theorem sees it only through `||A_q||_2`;
- the outer `mu(q)` is outside the fixed-modulus theorem and is lost when moduli are summed by absolute values/Cauchy.

### 6.1 Parseval energy is genuinely full size

On a subinterval of the `c`-box of length `<q`, Parseval gives exactly

`sum_{m mod q} |A_q(m)|^2 = q sum_c |mu(c)w(c)|^2`.

For a smooth weight nonzero on a positive-proportion squarefree set and `C~q`,

`||A_q||_2 ~ (qC)^(1/2) ~ q`

up to fixed constants. This is not merely a crude upper bound that could hide Möbius cancellation: finite Fourier transform preserves the full L2 energy.

Thus completion has genuinely converted a signed Möbius sequence into an energy of size `q`.

### 6.2 Blomer–Pascadi 2026 general theorem loses normalization near the BC endpoint

Write

`H=q^r`,

and split the full Fourier variable `m mod q` into blocks of length

`M=q^u`, `0<=u<=1`.

There are `q/M` blocks. Summing the block L2 norms costs

`sqrt(q/M) ||A_q||_2`.

Let `H_BP(M,H,q)` denote the multiplicative factor in Blomer–Pascadi's general theorem

`bilinear <= ||alpha||||beta|| q^(1+o(1)) H_BP`.

One explicit term in their theorem is

`(M^(1/3)+H^(1/3))/q^(1/5)`.

Therefore, whatever the other terms do,

`H_BP >= q^(max(u,r)/3 - 1/5)`

at the exponent-bookkeeping level.

After the exact `1/q` Fourier factor, Parseval norm, frequency norm `H^(1/2)`, and block aggregation, the resulting bound divided by the trivial fixed-modulus size `qH` has q-exponent at least

`R_BP(u,r) >= (1/2)(1-u-r) + max(u,r)/3 - 1/5`.

If `u>=r`, this is

`3/10 - u/6 - r/2`,

whose minimum on `u<=1` is attained at `u=1` and equals

`2/15 - r/2`.

If `u<r`, the lower bound is larger.

At the exact BC endpoint `r=1/17`,

`R_BP >= 2/15 - 1/34 = 53/510 > 0`.

Thus the current Blomer–Pascadi **general all-moduli theorem**, after the exact finite-Fourier bridge required by the Route088 phase, gives a bound worse than the trivial fixed-modulus reciprocal-fraction bound by a positive power at the first BC boundary. This remains true on a relative-open post-BC collar by continuity.

This is stronger than merely saying the advertised `q^(-1/32)` critical saving is too small: it audits the actual unequal-length theorem and the unavoidable Fourier-block aggregation.

### 6.3 Pascadi 2025/2026 strongest composite saving does not rescue the short-h geometry

Pascadi v2's favorable factorization theorem can save `q^(-1/12)` at square-root lengths (e.g. `q=p^2` or `pq` with `p~q^(1/2)`). But our second Kloosterman variable has length

`H=q^(1/17)`

at the BC boundary.

Even granting the full `q^(-1/12)` saving on Fourier blocks of length `q^(1/2)`, the exact completion/block aggregation gives a ratio to the trivial reciprocal sum of

`q^(1/6-r/2)`.

At `r=1/17` this is

`q^(7/51)`,

again **worse than trivial**.

So the favorable composite anatomy does not repair the normalization mismatch in this attachment.

Near-prime stress remains useful independently: Pascadi v2 explicitly identifies near-primes as the exception to its strongest composite-modulus mechanism. Blomer–Pascadi 2026 removes the all-moduli exception at fixed modulus, but the preceding exact completion calculation still blocks its use here.

### 6.4 Pascadi modulus-average corollary does not supply the missing outer average

Pascadi Corollary 1.4 does average over moduli `c~C`, but only for moduli divisible by one **fixed common large divisor** `q` whose factorization is supplied to the theorem. It is an L1 average over those moduli.

This can help a thin common-divisor slice. It does not average the common divisor itself. To turn it into a full factor box with `q` varying dyadically, the same missing outer aggregation reappears. In a near-prime anatomy there is no common positive-power divisor shared by the entire modulus family at all.

Hence this corollary is not the missing sign-preserving varying-modulus theorem for Route089.

## 7. Prime / near-prime modulus anatomy stress

The task packet specifically asks not to extrapolate composite-modulus savings through prime-like anatomies.

A robust stress class is the squarefree near-prime anatomy

`a=p r`, with `p > a^(0.9)` and `r<a^(0.1)`,

and similarly after modulus switching if desired. This condition is not power-sparse; it represents a substantial dyadic family, while the Möbius sign remains `mu(a)=-mu(r)` and varies with the cofactor.

- Pascadi's strongest factorization-dependent composite theorem explicitly does not uniformly cover the near-prime mechanism.
- Blomer–Pascadi 2026 does cover each fixed modulus, but the exact reciprocal-to-complete-Kloosterman conversion above still converts the long Möbius variable to full L2 energy and loses normalization.
- Wright can exploit a **fixed** cofactor `r`, but the near-prime class has `r` varying. Restoring the varying cofactor is exactly the missing outer average, and even an optimistic square-root aggregation removes the fixed-factor gain in the first post-BC collar.
- Reciprocity only swaps the two long Möbius variables; it does not change this logic.

Thus prime/near-prime anatomy does not furnish an unexamined escape hatch.

## 8. Dong–Robles–Zeindler correction status

The local workspace contains only a v1 source that advertises a stronger bilinear Kloosterman-fraction bound. I did **not** use that claim.

The current arXiv/e-print status says that equation (2.53) missed a factor `L^2`, changing `L^5` to `L^7`; the argument remains valid but **does not lead to the improved bound as claimed**.

Therefore arXiv:2601.00292 cannot be used as a post-BC theorem attachment in its advertised stronger form. Any route citing its original abstract as a live `1/12` improvement is stale.

## 9. The `d=3` diagnostic and its diagonal

This audit does not promote the fixed-odd-`d` slice to an independent theorem target. As G162 correctly emphasized, whole-`d` cancellation may be essential.

After legal one-side recombination, `d=3` leaves schematically

`U_3 = (log 3) sum_c mu(c) Lambda(N-3c) w(c/N)`.

Direct Cauchy gives

`|U_3|^2 <= (sum_c mu(c)^2 w)(sum_c Lambda(N-3c)^2 w)`

of size at best `~N^2 log N` on the natural scale, hence

`|U_3| <= N sqrt(log N)`

up to constants/log refinements. This is far above `N/log N`.

Unlike the first reciprocal-phase outer-Cauchy diagonal, the fixed-`d` diagnostic diagonal is therefore genuinely fatal at the required target. This supports the interpretation that the residual high-high problem remains a parity/correlation problem, but it does **not** justify deleting or separately estimating the whole `d=3` contribution in the final Goldbach identity.

## 10. No-current-theorem certificate for the first post-BC collar

The audited natural theorem-facing routes give the following picture for a fixed-share symmetric packet with

`t in [17/33+eta,17/33+2eta]`

for sufficiently small fixed `eta>0`:

1. Direct BC is outside its certified power-saving region by definition.
2. DFI is weaker than BC and begins by Cauchy-squaring one arbitrary coefficient family.
3. Wright product-AP dispersion has the wrong fixed-residue interface and uses outer Cauchy.
4. Wright's direct fixed-factor trilinear theorem can beat BC on one **fixed-R thin slice**, but no current theorem averages over the required variable `R`; even granting a square-root aggregation loss makes its binding term `(37t+1)/20>1` throughout this collar.
5. Pascadi / Blomer–Pascadi fixed-modulus Kloosterman-sum theorems require finite Fourier completion. Exact Parseval plus Fourier-block aggregation converts the Möbius sign to full energy; Blomer–Pascadi's current unequal-length theorem is worse than trivial by at least `q^(53/510)` at the BC endpoint, and Pascadi's favorable `q^(-1/12)` square-root saving is also insufficient in the `H=q^(1/17)` geometry.
6. Pascadi's modulus-average corollary averages only moduli with one fixed common divisor and does not supply the missing average over that divisor.
7. The advertised Dong–Robles–Zeindler post-BC improvement is invalidated by its current correction.
8. Reciprocity only exchanges the two long Möbius variables.

This is a **no-current-theorem certificate for the audited natural attachments**, not a mathematical impossibility theorem. It leaves open a genuinely new theorem that averages the reciprocal phase simultaneously over the varying modulus/factor while retaining arithmetic sign information, or a different global recombination that avoids these local completions.

## 11. Smallest surviving exponent/anatomy box

The smallest clean unresolved box isolated by this audit is:

- fixed macroscopic additive shares;
- `g=(a,c)=1` primitive component;
- `A=C=N^t`, `B=D=N^(1-t)`;
- any compact `t`-interval immediately to the right of `17/33`;
- squarefree Möbius support, with near-prime subanatomies retained rather than discarded by a factorization hypothesis;
- exact Poisson zero mode retained for later global recombination;
- theorem target only the `h!=0` reciprocal-phase remainder.

No checked current post-BC theorem gives `o(N/log N)` uniformly on this full relative-open packet after all required coefficient norms and factor/modulus aggregations are restored.

The remaining obstruction is therefore narrower than a generic square-root endpoint: it is a **varying-modulus high-high Möbius parity packet with frequency `H=N^(2t-1)` just beyond the BC `t=17/33` line**, globally coupled to the retained zero modes and ultimately to the Route085 centered atom.

Goldbach remains open.
