# G65 TRACE — localized F4 root-endpoint tau2×tau2 audit

Date: 2026-08-29  
Durable child: `goldbach-g65-260829`  
Logical session: `s_6c3fd7474cd776a34ca75549`

## 1. Setup and inherited state

Started a new Local Shell MCP durable Goal session and bound `goldbach-g65-260829` to `s_6c3fd7474cd776a34ca75549`. Read `00_RESEARCH_PROTOCOL.md`, `tasks/G65.md`, G61/G62/G63 RESULT+TRACE, Routes026/027/041/042/043/045/048/049, and the exact Route006 triangular/signed formulations. Also checked Route037/G58 and G56/G59 because the present endpoint is the four-factor all-gap survivor and because the available pre-Cauchy dispersion interfaces matter.

Inherited facts kept explicit:

- G61: four effective long factors are the first stable HB survivor; a robust survivor is not restricted to the exact quarter point (e.g. `.18,.18,.32,.32`), and pure F4 has stable coefficient `-1`.
- G62: no published uniform-residue root-scale theorem already closes localized F4 on balanced semiprime moduli.
- G63: `sum_{s>=4}(-1)^{s-1}F_s=-Lambda*H^3` is useful only when cross-s recombination precedes factor localization; a bare AP theorem is not automatically a theorem for the actual Route006 reflected weight.
- Route042 covers root-minus-polylog F4 distribution. Route043-Iwaniec shows the direct endpoint prime-modulus tensor route is cropped. Routes048/049 keep the low-divisor main term and expose the higher-Titchmarsh/Goldbach coupling rather than making it a small error.
- Route037/G58 removes the medium-prime sector and leaves a four-factor all-gap sector with current one-factor sieve density approximately `rho=(log x)^(-9/10)`, giving the physical absolute benchmark `x/log^(8/5)x` after the HB logarithm and Route006 logarithm.

All new artifacts are confined to `outputs/G65`. No Lean/lake and no push.

## 2. Primary-source checks

### Iwaniec 2022

Local primary PDF: `literature/iwaniec_2022_large_sieve_prime_moduli.pdf`  
SHA-256: `86C22DD08687EFFB6E458E45C33EF4220F3F02860575EB488D87BE6DB29A568B`.

Checked Theorems 2 and 4. Theorem 2 has `D=Q/sqrt(N)` and a true-order factor of the shape `Q^2/log D`, but assumes a root-minus-log range including `N<=Q^2(log Q)^(-8)`. The exact endpoint theorem is Theorem 4: at `N=Q^2` it gives the prime-family order `Q^2/log Q` only for the cropped coefficients

`a_n(1-log n/log N)`.

The theorem also has the source support condition (1.8). The current Route037 medium-gap support is not the same as small-prime roughness; I do not silently identify them. The crop no-go below remains even if this support issue is granted away.

### Maynard Uniform

Source tar: `literature/maynard_2006.08250_source.tar`  
SHA-256: `C7AD67993081A9901AE8C7A6C2D6641AFAB3B3E645BB1DBF2CDFCB73F0550AF0`.

Read `lmm:DoubleDivisor`, `prpstn:Triple`, and surrounding discussion. `Triple` has three smooth displayed variables plus one arbitrary residual under a strict residual-size condition. The primary source explicitly says that the uniform machinery still cannot handle the terms with four factors each of length `x^(1/4+O(delta))`; there is no hidden exact-root four-quarter theorem here.

### Assing–Blomer–Li

Primary TeX/source tar: `literature/assing_blomer_li_2005.13915.*`  
source-tar SHA-256: `F59123EDC1609F9B14A9201619624573C8CBD759439332D5E56438C13BDE05C5`.

Checked the Type-II and dispersion interfaces. Sequence variables may carry arbitrary divisor-bounded coefficients, but the moving modulus variables are not a black-box slot for an arbitrary balanced-semiprime weight. G56's repaired BC endpoint is reached only after a specialized short-prime dispersion reorganization; its proven short factor range does not extend to a quarter-scale `P=x^(1/4)` factor.

### Motohashi 1976

Primary PDF: `literature/motohashi_1976_induction_BV.pdf`, Yoichi Motohashi, *An Induction Principle for the Generalization of Bombieri's Prime Number Theorem*, Proc. Japan Acad. 52 (1976), 273–275.  
SHA-256: `C07DB13F6AE4750E8FFF4FB7122F2A44374669CA484CAFD1151B4B3E370F096C`.

Property (C) is a Bombieri–Vinogradov/root-minus-log averaged progression discrepancy condition and the induction principle gives convolution closure. It explains the root-minus-log divisor-function coverage but does not create an exact-root prime-pair logarithm or delete the progression main term.

### 2025–26 Kloosterman inputs

Checked the current primary statements:

- A. Pascadi, *Non-abelian amplification and bilinear forms with Kloosterman sums*, arXiv:2511.08445v2. For balanced semiprime fixed modulus `c=pq` and square-root lengths, Theorem 1.2 yields the strong fixed-modulus relative saving `c^(-1/12)`; Corollary 7.9 averages over moduli divisible by one fixed large divisor.
- V. Blomer–A. Pascadi, *Bilinear forms with Kloosterman sums via quadratic characters*, arXiv:2607.24311v1. Theorems 5.2/5.5/5.7 give fixed-modulus bilinear Kloosterman bounds; the general critical headline is weaker (`c^(-1/32)`) than Pascadi in the balanced semiprime specialization. Local source SHA-256: `8F4F462836983626796B5C1DAE20C4AFF30C881CADAD4B6795AB54D1F358DE91`.

The direct transport test below restores the outer F4 pair and shows that these fixed-modulus gains do not survive the full normalization.

## 3. Exact localized F4 cell and sharp pair norms

Let `P=x^(1/4)` and `L=log P` in the symmetric endpoint model. For smooth dyadic weights and the distinguished logarithm on the first factor,

`F_W(n)=sum_{b1b2b3b4=n, bi>1} (log b1) product_i W_i(b_i/B_i)`.

Group `2+2`:

`A(u)=sum_{b1b2=u}(log b1)W_1(b1/B1)W_2(b2/B2)`,

`C(v)=sum_{b3b4=v}W_3(b3/B3)W_4(b4/B4)`,

so `F_W=A*C` exactly. In the quarter model `u,v~P^2`; in the `.18,.32,.18,.32` survivor, pairing one short and one long factor on each side again gives pair length `x^(1/2)` and the same logarithmic orders.

For the hard dyadic model

`C_P(u)=#{P<=a,b<2P: ab=u}`,

one has

`sum_u C_P(u)^2 = Theta(P^2 log P)`.

A direct parameterization proves this: write `a=gr`, `c=gs`, `(r,s)=1`; then `ab=cd` forces `b=sh`, `d=rh`. For comparable coprime `r,s` with `max(r,s)=m`, both `g` and `h` have `Theta(P/m)` choices, and there are `Theta(m)` such coprime pairs. Summing gives `P^2 sum_{m<=P}1/m`.

Hence, for a standard positive smooth cell,

`||C||_1 ~ P^2`, `||C||_2^2 ~ P^2 L`,

and because `log b1` is a fixed positive multiple of `L`,

`||A||_1 ~ P^2 L`, `||A||_2^2 ~ P^2 L^3`.

This multiplicative-energy logarithm is a real **cost**, not a hidden saving. `pair_energy_probe.py/.txt` gives a finite sanity check and also shows that merely requiring the individual factors to be squarefree does not supply a free logarithm. Requiring the product pair itself to be squarefree is a much stronger artificial condition and is not present in pure F4.

## 4. Exact character/CRT form and the family diagonal

For `(a,q)=1`, character orthogonality gives

`Delta_W(a;q)=1/phi(q) sum_{chi mod q, chi!=chi0} conjugate(chi(a)) A(chi)C(chi)`,

with

`A(chi)=S_1^log(chi)S_2(chi)`, `C(chi)=S_3(chi)S_4(chi)`.

For `q=pr`, CRT gives the direct quartic form over `chi_p chi_r`. The number of balanced prime-pair moduli is

`# {q=pr} ~ P^2/L^2`.

This is the entire prime-family density. Sequentially extracting one `1/L` from p and one from r merely reproduces this `1/L^2`; multiplying another prime-pair density is double counting.

For a positive pair coefficient B, define the centered variance

`V_q(B)=1/phi(q) sum_{chi!=chi0}|B(chi)|^2`.

Exactly,

`V_q(B)=sum_{u==u' (mod q),(uu',q)=1}B(u)B(u')-|sum_(u,q)=1 B(u)|^2/phi(q)`.

For the unrestricted localized tau2 pair, the equality diagonal has size `P^2L` for C and `P^2L^3` for A, while the principal subtraction is respectively only `P^2` and `P^2L^2`. Removing nonunits changes no log order. Thus

`V_q(C) >= cP^2L`, `V_q(A) >= cP^2L^3`

on the standard positive cell. Summing over the prime-pair family forces

`sum_q V_q(C) >= cP^4/L`, `sum_q V_q(A) >= cP^4L`.

Therefore any route that first separates the two pair quadratic forms and then applies Cauchy has diagonal-sharp **bare F4** scale `P^4`, even if a perfect true-family-size semiprime large sieve is granted. The physical Route006 coefficient contributes one more `L`, giving `P^4L`.

The parent's local physical target is `o(P^4/L^2)`, so a bare F4 theorem at this layer would need `o(P^4/L^3)`. For the unrestricted pair cell, the separated quadratic architecture is therefore short by three logarithms once the actual multiplicative-energy and distinguished-log norms are restored. Route026's simpler budget deliberately suppressed such fixed divisor-log powers.

As a cross-check, four-factor Holder before 2+2 grouping gives the same obstruction: the fourth moment of one length-P factor has the multiplicative-energy equality diagonal `P^2L` per modulus; across the prime-pair family it is `P^4/L`. The log slot is larger by `L^4`. The four fourth roots again multiply to `P^4`, so factor-level Holder does not beat the pair formulation.

## 5. The current all-gap sector: a real but insufficient benchmark improvement

Route037/G58 leaves factors in sets of one-variable density `rho`. For the displayed `y=exp((log x)^(1/10))`, `rho~L^(-9/10)` up to harmless constant/polyloglog conversion.

The present physical absolute-value bound is

`P^4 L^2 rho^4 = P^4/L^(8/5)`.

For pair coefficients supported on such sets, equality of the same ordered pair alone gives

`||C_gap||_2^2 >= P^2rho^2`,

`||A_gap||_2^2 >= P^2L^2rho^2`.

Now grant the strongest favorable hypothesis compatible with a separated quadratic architecture: suppose an exact-root semiprime theorem gives an upper bound at precisely this diagonal scale. After the `P^2/L^2` modulus family and Cauchy, the **bare** benchmark becomes

`P^4 rho^2/L`,

and after the physical Route006 logarithm

`P^4 rho^2`.

At `rho=L^(-9/10)` this is

`P^4/L^(9/5)`.

Thus the special pair organization could, in the best diagonal-sharp separated-quadratic scenario, improve the existing `L^(-8/5)` benchmark by `L^(-1/5)`. It still misses `o(P^4/L^2)` by `L^(1/5)`, and no published theorem currently provides even this exact-root diagonal-sharp upper bound.

More generally, with Route037's `y=exp((log x)^eta)`, `rho~L^{-(1-eta)}` and the optimistic physical benchmark is

`P^4/L^(2-2eta)`.

It approaches the required endpoint from the wrong side as `eta->0+`; at the formal `rho=L^-1` endpoint it is merely `O(P^4/L^2)`, not little-o. Exact log arithmetic is preserved in `log_budget_audit.py/.txt`.

## 6. Primality, squarefreeness, roughness

Hostile disposition:

- Prime modulus factors provide exactly the already-counted `P^2/L^2` family density.
- The `p=r` diagonal is negligible and gives no extra log.
- Nonunit cases, where a modulus prime divides a quarter-scale original factor, have only O(1) multiples in the dyadic factor interval; removing them changes no displayed log order.
- Squarefree modulus `q=pr` does not imply squarefree pair variables u,v. Pure F4 carries no `mu^2(u)` or `mu^2(v)`.
- The actual all-gap condition excludes a medium interval but permits primes below y; it is not Iwaniec's small-prime roughness condition.
- Even if one artificially imposed fixed-power roughness giving factor density `rho~1/L`, the diagonal-sharp physical benchmark would only be `O(P^4/L^2)`, not little-o. Such density also cannot be inserted without an exact sieve/Buchstab partition of the full F4 identity.

## 7. Iwaniec crop: exact F4 no-go

For a symmetric localized pair, swapping the two factor labels gives the exact identity

`2A_sym(u)=(log u)C(u)`.

Let the endpoint parameter be `N0~P^2` and set

`w(u)=1-log u/log N0`.

Then

`A_sym(u)=(log N0/2)[C(u)-w(u)C(u)]`.

Iwaniec Theorem 4 controls the cropped piece `wC`. Recovering the desired logarithmic pair leaves the dominant **uncropped** C term with coefficient `log N0/2`; that is exactly the missing endpoint object. On a fixed multiplicative interval below N0, `w(u)~1/L`, so the alternative of feeding `A/w` to the theorem inflates the coefficient L2 norm by `L^2`, overwhelming its single `1/L` true-order gain.

For the fully symmetrized four-factor log, `log n=log u+log v`; replacing both pair logs by the crop produces two controlled cropped pieces plus a nonzero constant multiple of the uncropped `C(u)C(v)` term. No derivative/partial-summation identity cancels this boundary term. Theorem 2 also does not apply at `N~Q^2` because its root-minus-log hypothesis fails.

## 8. Pre-Cauchy fixed-modulus Kloosterman test

For fixed `q~P^2`, Poisson completion of one two-variable pair progression gives schematically

`T_q(A)=(P^2/q^2) sum_{|m|,|h|<=q/P} alpha_m beta_h S(m,hA;q)+degenerate terms`.

Here `q/P~P` and `P^2/q^2~q^-1`. Pascadi's strongest balanced-semiprime fixed-q estimate at lengths P,P gives

`sum alpha_m beta_h S(m,hA;q) << ||alpha||||beta|| q^(1-1/12+o(1)) << q^(17/12+o(1))`,

so `T_q(A)<<q^(5/12+o(1))` after Poisson. But the untouched first F4 pair has L1 mass `~qL`; restoring it by triangle gives per q

`q^(17/12+o(1))L`,

which is a power worse than the elementary pair-character/Cauchy scale. Hence the attractive fixed-modulus `q^-1/12` gain does not survive the missing outer pair and normalization. Blomer–Pascadi's general fixed-modulus gain is weaker in this specialization.

Pascadi Corollary 7.9 averages over moduli divisible by a fixed large divisor. Restricting that all-cofactor family afterward to prime cofactors does not create a second `1/L`, and the untouched F4 pair remains outside. A direct insertion is again insufficient.

A useful pre-Cauchy theorem would have to retain and average the outer F4 pair/twist together with the moving balanced prime-pair modulus before triangle/Cauchy. No checked 2025–26 theorem has this interface.

## 9. Exact Route006 transport

The exact triangular Route006 term is

`sum_{k<K}mu(k) sum_{n<Y_k,n==N (mod k)} Lambda(n)mu(N-n)log(k/(N-n))`.

Put `N-n=kh`. On nonzero squarefree support, `(k,h)=1` and `mu(kh)=mu(k)mu(h)`. Hence for squarefree k, in particular `k=pr`,

`mu(k)mu(N-n)log(k/(N-n))=-mu(h)log h`.

Thus the balanced semiprime layer is exactly of the shape

`-sum_{p,r~P} sum_{h>alpha,(h,pr)=1}mu(h)log h Lambda(N-prh)`

before HB expansion, and a pure-F4 piece becomes schematically

`-sum_{p,r~P} sum_h mu(h)log h F_W(N-prh)`.

This quotient weight is `mu((N-n)/q)log((N-n)/q)` and depends jointly on q and the total four-factor product. It destroys the clean `A(chi)C(chi)` factorization. Therefore the following are distinct theorem interfaces and must not be conflated:

1. bare primitive-residue localized F4 AP discrepancy;
2. root-adjacent balanced-semiprime F4 discrepancy with the physical outer logarithm/support;
3. the actual Route006 reflected/quotient-Mobius coupling.

The current 2+2 route fails to close levels 1–2 with published inputs; even a future theorem closing level 2 would still need an exact transport to level 3 or must include the quotient-Mobius coefficient itself.

## 10. Weakest useful new theorem exposed by G65

For the current all-gap cutoff `rho=L^(-9/10)`, write the direct quartic semiprime form

`Q4=sum_{p,r~P} lambda_pr/phi(pr) sum_{chi!=chi0 mod pr} conjugate(chi(a)) product_{i=1}^4 S_i(chi)`,

where one `S_i` contains the actual HB logarithm, all four contain the smooth/gap localizations, and `|lambda_pr|<=1` may encode the parent support/coprimality/fine weights.

A safe **bare-F4** sufficient estimate is

`Q4=o(P^4/L^3)`.

After the one physical Route006 logarithm this is `o(P^4/L^2)`. The optimistic separated diagonal benchmark at the current cutoff is `P^4/L^(14/5)`, so a genuinely pre-Cauchy quartic estimate must beat that benchmark by slightly more than `L^(-1/5)`. More generally, with `rho=L^{-(1-eta)}`, the benchmark is `P^4/L^(3-2eta)`; any fixed extra `L^-delta` direct quartic saving could close the bare AP level for `eta<delta/2`, provided the medium-prime machinery remains uniform.

For a theorem that is actually Route006-safe, the coefficient class must further retain

`h=(N-b1b2b3b4)/(pr)`, `mu(h)log h`, `(h,pr)=1`,

and the moving endpoint, and directly deliver the parent's `o(x/log^2x)` local bound. No checked theorem supplies this coupled form.

## 11. Final hostile verdict

The localized `tau2×tau2` structure does **not** supply the missing root-endpoint logarithm with current theorems. Sharp norms expose a multiplicative-energy log cost. In the actual all-gap survivor, an ideal diagonal-sharp separated quadratic theorem would improve the existing physical benchmark from `x/log^(8/5)x` to `x/log^(9/5)x`, but still misses the target by `log^(1/5)x`; the ideal theorem itself is not currently published. Iwaniec's endpoint crop leaves the uncropped boundary term, fixed-modulus 2025–26 Kloosterman savings lose their advantage when the untouched pair is restored, and exact Route006 transport adds a quotient-Mobius coupling not present in a bare AP theorem.

Goldbach remains open.
