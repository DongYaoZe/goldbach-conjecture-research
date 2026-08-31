# G537 TRACE — M2 mixed same-character sub-BDH / large-prime-factor projector

Date: 2026-08-31  
Durable child: `goldbach-g537-260831`  
Logical session: `s_718afcc88c3d41d34548bbb1`  
Session run: `r_13ca0af668ddb91d329ec6f0`

## Constraints observed

- All writes were confined to `outputs/G537/`.
- No Lean/lake command was run.
- No git push/reset/clean/rebase was run.
- Fixed adversarial target `N` was preserved throughout; no target averaging was introduced.
- Principal/zero components were kept explicitly. In particular the additive-ratio transform retains the exact `1/q - 1/(q-1)` correction.
- The outer signed Route194 `mu(q)` / exact Gauss structure was not silently converted into a positive statement. G537 works only on the already-defined positive G518 variance coordinate when stated as such.
- Component estimates are labeled as component estimates; no Vaughan Type-I Fourier saving is promoted to a whole-M2 variance saving.

## Local inputs and hashes

- `00_RESEARCH_PROTOCOL.md`  
  SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`
- `tasks/G537.md`  
  SHA-256 `742616ff38acb17b5deb802b9f95d26b29caecee18274e94e7d3141ea5ae49eb`
- Route225  
  `synthesis/PARENT_ROUTE_225_M2_incidence_proper_projector_and_mixed_variance_frontier.md`  
  SHA-256 `971edaed58c2c0f6637cd5d6500f9b44e090a73644613ce5e50680ab3a52276b`
- Route218  
  SHA-256 `2d7124e02209cf6ef2af2fe83d549b0efa7401f293310083c1a2066fcf942096`
- Route194  
  SHA-256 `e7565d430c0b32ffcaec57a0212ba554d604c8e875ac080107af9b6567b54a58`
- Route125  
  SHA-256 `353b9bb5db297026a632df367fc4c7d6c4829ac9a7f8602ca799938e681ba085`
- `outputs/G477/RESULT.md`  
  SHA-256 `f8d6c016ab58837aea4b5bf030ab88fc4be89bb459b62d78000a8897a4ace02f`
- `outputs/G494/RESULT.md`  
  SHA-256 `8896d604417d1a8f543fe83edcbf88451e7cd25a50f98beac765b3f80a207317`
- `outputs/G495/RESULT.md`  
  SHA-256 `805a3c78232575a0ab3d1ed1f403930ee6442baac36d8b9296f0fb74613fbab3`
- `outputs/G518/RESULT.md`  
  SHA-256 `afa23892a58a1f3564aba62e181463fb923769eb2c41f0492b62183188d572cd`
- `outputs/G518/TRACE.md`  
  SHA-256 `997686563d59db468d3ec18a35dc6ab913a68d11d464c81504c272d7ba3c9d18`
- `outputs/G518/checker.py`  
  SHA-256 `94035908bce6ba20c603e182415a95e630bfe343097de60775495c8b066c3356`

`outputs/G149/RESULT.md` was not relevant to this child. No sibling independent-duplicate restriction was present in G537.

## Primary/current literature checked

### Adam J. Harper — low moments of character sums

Adam J. Harper, *The typical size of character and zeta sums is o(sqrt(x))*, arXiv:2301.04390.

Exact item checked: Theorem 1 and surrounding discussion. For prime modulus `r`, `0<=q<=1`, the low moments of ordinary character sums have a conjecturally sharp better-than-square-root upper bound; for fixed `0<q<1` the visible saving is of `log log L` type. The paper also treats bounded multiplicative twists such as Mobius.

Use in G537: only as a scale audit. It does **not** state the prime-supported mixed same-character second moment required here, and its visible gain is subpower. Therefore it cannot be promoted to `N^{-eta}`.

### Friedlander--Kurlberg--Shparlinski — products in residue classes

John B. Friedlander, Par Kurlberg, Igor E. Shparlinski, *Products in Residue Classes*, Math. Res. Lett. 15 (2008), arXiv:0708.1562.

G518 had already audited their Theorem 1 in the exact power form

`R_pi(x,M) << (M^{-1}x^4 + M x^2)(log x)^{-2}`.

G537 re-used that exact theorem only for the power ledger. At `x=P`, `M=Q`, the dominant term is `Q P^2=Q^2H`; attaching the short factor by its pointwise square `H^2` misses the G518 aggregate target by one exact factor `H`.

### Alexandru Pascadi — triple convolution / exponent of distribution

- Alexandru Pascadi, *Smooth numbers in arithmetic progressions to large moduli*, Compositio Math. 161 (2025), arXiv:2304.11696.
- Alexandru Pascadi, *On the exponents of distribution of primes and smooth numbers*, arXiv:2505.00653.

The latter reaches `x^(5/8-o(1))` with triply-well-factorable weights for primes and corresponding smooth-number distribution. These are first-moment arithmetic-progression / convolution results with special modulus weights. They do not give the centered quadratic large-prime-factor autocorrelation at physical divisor scale `Q=X^(3/4..7/9)` in G537.

### Runbo Li — shifted primes with a large prime factor

Runbo Li, *An average Brun--Titchmarsh theorem and shifted primes with a large prime factor*, arXiv:2508.18285.

Checked as current Titchmarsh/large-prime-factor context. It applies recent triple-convolution machinery to a shifted-prime large-prime-factor problem. No theorem statement in that work matches the fixed-adversarial-`N`, four-variable centered difference projector of G537.

### Blomer--Pascadi 2026 — complete bilinear Kloosterman sums

Valentin Blomer, Alexandru Pascadi, *Bilinear forms with Kloosterman sums via quadratic characters*, arXiv:2607.24311v1 (27 Jul 2026).

Exact items checked:

- Theorem 1.1:
  for equal interval lengths `L<=q`, arbitrary coefficient sequences, the complete Kloosterman bilinear form has the three displayed saving terms; at `L=sqrt(q)` it saves `q^{-1/32}`.
- Remark 1.2 and Theorem 5.5:
  unequal lengths are allowed with an explicit saving function.
- Theorem 1.1 beats the best trivial bound for equal lengths in `q^(13/28+eps)<L<q^(7/12-eps)`.

For `L=P=q^beta` on M2, the worst factor in Theorem 1.1 is

`q^(2 beta/3 - 7/18)`,

so the component saving is

`delta_BP(beta)=7/18-2 beta/3=(7-12 beta)/18`.

This is positive on every compact substrip of `beta<7/12` and is `1/126` at `beta=4/7`; it tends to zero at the upper endpoint.

This theorem is used only after a legal Vaughan Type-I smooth-cofactor completion. It is **not** applied to the rough prime coefficient directly.

## Step A — exact G518 grouping to two same-character spectra

Start with G518's exact identity

`E_q=(q-1)^-1 sum_{chi != chi0}|H_chi|^2|P1_chi|^2|P2_chi|^2`.

Set `x=h p_1`. The G495 scale ledger gives

`H=Q^(2 beta-1)`, `P=Q^beta`, `H<P`,

and the dyadic product `hp_1` is injective on each legal localizer. Define the grouped coefficient `alpha(x)` and the remaining prime coefficient `gamma(p)`.

Then exactly

`A_chi=H_chi P1_chi`

for a separated localizer, or equivalently `A_chi` is the multiplicative transform of the grouped legal coefficient. Therefore

`E_q=(q-1)^-1 sum_{chi != chi0}|A_chi|^2|P_chi|^2`.

No inequality is used. This is the first simplification beyond G518: the missing theorem is genuinely two-spectrum.

## Step B — exact additive-ratio transform

For the grouped coefficient define

`R_A(t)=sum_{x1/x2=t} alpha(x1) conjugate(alpha(x2))`

and for the remaining prime coefficient

`R_P(t)=sum_{p2/p1=t} gamma(p2) conjugate(gamma(p1))`.

The physical product congruence is equivalent to equality of these ratios. Therefore

`E_q=sum_t R_A(t)R_P(t) - (sum R_A)(sum R_P)/(q-1)`.

Extend both functions by zero to `t=0`. Additive Fourier inversion on `F_q` yields

`sum_t R_A(t)R_P(t) = q^-1 sum_a X_q(a)Y_q(-a)`

with

`X_q(a)=sum alpha(x1)conj(alpha(x2)) e_q(a x1/x2)`

and

`Y_q(a)=sum gamma(p2)conj(gamma(p1)) e_q(a p2/p1)`.

The `a=0` term contributes the product of totals divided by `q`, whereas the multiplicative principal term uses `q-1`. Hence the exact identity is

`E_q=q^-1 sum_{a != 0}X_q(a)Y_q(-a)
     - |sum alpha|^2 |sum gamma|^2/[q(q-1)]`.

This was finite-checked with complex coefficients for primes `q=17,19,23`; maximum numerical discrepancy was below `2.5e-15`.

This exact correction is important: dropping it would silently change the principal subtraction.

## Step C — simultaneous large-values test

Separate Parseval gives natural marginal means of order `R` and `P`. The G518 target after normalization requires their product under the **same character measure** to be `N^{-2eta}` smaller than the product of the separate means.

A theorem merely saying

`#{chi: |A_chi| or |P_chi| is exceptionally large}`

is small does not imply this. If the exceptional tails are deleted and both factors remain on their ordinary RMS scales, their product still sits at the critical power `RP=X`.

This is why Harper's low moments, even if one could legally transfer them to one of the current coefficient sequences, would at most suggest subpower/logarithmic bulk improvement and not the required fixed power.

The missing property is **spectral anti-correlation**, not just scarcity of extremes.

## Step D — FKS prime-product test

Insert `P^2=QH` into FKS:

`Q^{-1}P^4 = QH^2`,
`QP^2 = Q^2H`.

The second dominates. If the short same-character factor is maximized independently, its square is `H^2`, producing

`Q^2H^3`.

G518 needs

`QX = Q(HP^2)=Q^2H^2`.

The exact miss is `H=Q^(2beta-1)`, a fixed positive power everywhere in M2. Replacing the pointwise `H^2` by average `H` is precisely the forbidden same-character decorrelation step.

This calculation is encoded in `checker.py`.

## Step E — Titchmarsh / large-prime-factor test after grouping

The exact G518 projector is rewritten with

`d=x_1p_1-x_2p_2`.

Since `X=RP<Q^2`, every nonzero difference has at most one prime divisor `q~Q`. The centered theorem still needs

`sum_d C_{A,P}(d)(omega_Q(d)-lambda_Q) << QX N^{-2eta}`.

The relevant divisor size is

`Q=X^theta`, `3/4<theta<7/9`.

Current triple-convolution and shifted-large-prime-factor results do not state a centered quadratic autocorrelation theorem in this range and do not preserve the exact structured coefficient. No black-box attachment found.

## Step F — Vaughan before complete Kloosterman: detailed component calculation

This is the new positive component result.

### F1. Legal prime realization

G477 defines `b_2(p)` as one legal separated smooth localizer. On `p~P` it can be extended smoothly and represented, up to polylogarithmic normalization, through

`sum_p b_2(p) (...) = sum_n Lambda(n) w(n/P)(...) + prime-power correction`.

The prime-power correction has at most `P^(1/2+o(1))` denominator terms and is power-smaller at the component level.

### F2. Vaughan parameters

Use

`U=V=sqrt(H)`.

For the first Type-I term the small convolution factor is at most `U`; for the second Type-I term it is at most `UV=H`. Thus every Type-I dyadic small factor satisfies `M<=H`.

For a fixed dyadic `m~M`, the smooth cofactor has length

`L_M=P/M`.

The relevant denominator-prime ratio Fourier phase is

`e_q(a p overline(mn))=e_q(a overline(m) p overline(n))`.

### F3. Elementary saving for `M` below `H`

For fixed `m`, Cauchy in `n`, extension of the inverse residues to all units mod `q`, and additive Parseval in the numerator prime variable give

`|sum_{n,p} ...| <= (L_M q P)^(1/2) N^{o(1)}`.

Summing the `M` small factors trivially gives

`Y_{I,M}(a) <= P sqrt(qM) N^{o(1)}`.

Using `P^2=qH`, divide by raw `P^2` to get

`Y_{I,M}(a)/P^2 <= sqrt(M/H) N^{o(1)}`.

Hence a fixed-power drop of `M/H` is already a fixed-power pointwise saving.

### F4. Critical Type-I face `M=H`

Now

`L=P/H=Q/P`.

The reciprocal completion formula is

`sum_n w(n/L)e_q(A overline(n))
 = (L/q) sum_s what(sL/q) S(A,s;q)`.

The smooth transform is rapidly negligible outside

`|s| <= (q/L) N^{o(1)} = P N^{o(1)}`.

For `s!=0`, prime `q` and `p,s<q` satisfy the required Kloosterman coprimality. Split positive/negative dyadic `s` intervals. The multiplier `A=a overline(m)` is a unit uniformly in `m`, so Blomer--Pascadi Theorem 1.1 applies with both complete variable lengths equal to `P`.

In the whole M2 open strip the third factor in their equal-length bound is the weakest:

`P^(2/3)/q^(7/18)=q^(2beta/3-7/18)`.

Therefore

`delta_BP=(7-12beta)/18`.

Coefficient `L2` norms give `sqrt(P)sqrt(P)=P`. The BP complete form is therefore

`<= P q^(1-delta_BP+o(1))`.

The completion prefactor is

`L/q=(Q/P)/Q=1/P`,

so each fixed `m` is

`<= q^(1-delta_BP+o(1))`.

Summing `m~H` gives

`H q^(1-delta_BP)=P^2 q^(-delta_BP)`.

The `s=0` Ramanujan term is much smaller: its fixed-`m` scale is at most `LP/q=N^{o(1)}`, hence after `m` summation only `H N^{o(1)}`.

For `M/H=q^{-o(1)}`, Blomer--Pascadi Theorem 5.5 is continuous in the power parameters and keeps a fixed margin on compact `beta` substrips away from `7/12`. For a fixed exponent drop from `H`, the elementary bound in F3 already saves a power.

This proves a genuine pointwise Type-I Fourier component gain.

### F5. Why the component gain is not the variance theorem

The natural additive-ratio Fourier RMS scale of the prime autocorrelation is `P`, not `P^2`. To bound the mixed correlation by taking `sup_a |Y(a)|`, the Type-I estimate would have to cross essentially the full factor `P`.

But the certified BP saving is only

`P^2 q^-delta_BP`,

with `delta_BP<beta`. Thus it remains larger than `P` by `q^(beta-delta_BP)`.

If one instead Cauchys in `a`, the `L2` norm of `Y` and the `L2` norm of `X` are exactly the separate ratio-energy/fourth-moment quantities whose ideal scale already gave G518's critical `X`.

So Type-I completion is a real component advance but not a mixed-energy deletion.

## Step G — exact Vaughan Type-II geometry

The Type-II Vaughan term is grouped as `r s~P`, with both variables exceeding `U,V` and bounded above by `P/V,P/U`. With `U=V=sqrt(H)` and `P^2=QH`,

`P/sqrt(H)=sqrt(Q)`.

Thus

`sqrt(H)<r,s<sqrt(Q)`, `rs~P`.

Writing `r=Q^u`, `s=Q^v`,

`(2beta-1)/2 < u,v < 1/2`, `u+v=beta`.

These are rough divisor/prime-convolution coefficients. If one completes a rough factor, the dual Fourier array is full length `q`; if one Mellin-separates and applies independent positive character moments, the generalized Holder ledger is again critical. No current complete-Kloosterman theorem automatically gives the required same-frequency covariance.

`checker.py` verifies the endpoint identities exactly with rational arithmetic.

## Step H — weakest missing theorem

The triple factor theorem is reduced to the exact grouped two-factor theorem.

Let

`W_q(chi)=|A_{q,chi}|^2`.

The cleanest sufficient statement is the `hp`-energy-weighted prime spectral-avoidance inequality

`sum_q (q-1)^-1 sum_{chi!=1} W_q(chi)|P_{q,chi}|^2
 <= N^{-2eta} P * sum_q (q-1)^-1 sum_{chi!=1}W_q(chi)`.

The right side has scale `QRP N^{-2eta}=QX N^{-2eta}`. This formulation asks for exactly one new fact: the remaining prime-character energy is fixed-power smaller under the measure induced by the legal `hp` spectrum.

Equivalent formulations are:

1. the joint additive-ratio estimate `sum_{q,a!=0}q^-1 X_q(a)Y_q(-a)` with the exact principal correction;
2. the centered four-variable large-prime-factor projector for `x_1p_1-x_2p_2`.

No theorem found proves any equivalent form on a nonempty fixed-power M2 subrange.

## Computational checks

Created `outputs/G537/checker.py`, SHA-256 at creation:

`d047a24b958bdd3e2c7addb98a0f3a808ff64d8f1745e0a0d9a13628ae3fa3ff`

It checks:

- exact centered additive-ratio identity with complex weights;
- scale identities `P^2=QH`, `P/sqrt(H)=sqrt(Q)`;
- Type-I critical cofactor / dual alignment `L=Q/P`, `q/L=P`;
- exact BP saving values at `beta=4/7,23/40,7/12`;
- FKS miss exactly `H`;
- Type-II exponent corridor.

Run output:

```text
PASS exact centered additive-ratio Fourier identity; maxerr 2.4444217419384486e-15
beta 4/7 H,P,R,X= 1/7 4/7 5/7 9/7 sqrtH= 1/14 TypeI L,dual= 3/7 4/7 BP delta= 1/126 FKS miss= 1/7
beta 23/40 H,P,R,X= 3/20 23/40 29/40 13/10 sqrtH= 3/40 TypeI L,dual= 17/40 23/40 BP delta= 1/180 FKS miss= 3/20
beta 7/12 H,P,R,X= 1/6 7/12 3/4 4/3 sqrtH= 1/12 TypeI L,dual= 5/12 7/12 BP delta= 0 FKS miss= 1/6
PASS M2/Vaughan/BP/FKS exponent ledger
beta 4/7 TypeII exponent window [ 1/14 , 1/2 ], u+v= 4/7
beta 23/40 TypeII exponent window [ 3/40 , 1/2 ], u+v= 23/40
beta 7/12 TypeII exponent window [ 1/12 , 1/2 ], u+v= 7/12
PASS Vaughan Type-II window geometry
ALL G537 STRUCTURAL CHECKS PASS
```

The exact endpoint `beta=7/12` is printed only as a stress test; the theorem claim is on compact subsets of the **open** M2 strip, so a fixed positive BP margin is always retained.

## Final audit classification

- Exact two-factor grouping: **proved_lemma**.
- Exact additive-ratio Fourier/principal identity: **proved_lemma**, finite sanity check passed.
- Extreme-large-value-only route: **insufficient architecture**.
- FKS stand-alone prime-product route: **fixed-power miss `H`**.
- Current Titchmarsh / large-prime-factor route: **no legal theorem attachment found**.
- Vaughan-before-completion Type-I Fourier block: **positive literature-dependent component estimate**.
- Restoration of common additive frequency / whole G518 variance: **OPEN**.
- Vaughan Type-II mixed corridor: **OPEN**.
- Spectral-avoidance theorem: **OPEN, sharp successor interface**.
- Whole M2 deletion: **not proved**.
- Goldbach conjecture: **OPEN**.

## Continuation / finalization handoff

The initial worker turn ended after writing the mathematical result but before the requested freeze/hash/durable-completion sequence. The same logical session was resumed with takeover as run `r_20bb82ac3ff22fa39957056b`. The resumed worker re-read the complete `RESULT.md`, `TRACE.md`, and `checker.py` before finalization; no mathematical correction to RESULT was required. Final checker, scope, secret, hash, read-only, and durable-child checks are recorded by the completion workflow after this TRACE append.
