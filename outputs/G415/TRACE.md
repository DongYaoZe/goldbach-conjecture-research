# G415 TRACE — blind hostile duplicate of Baker Type-II residual absorption

Date: 2026-08-30
Durable child: `goldbach-g415-260830`
Logical session: `s_1a6e5a6d62709b5c7c6ffb36`

## Scope / blind discipline

G415 is a blind promotion audit of G404. The task explicitly forbids reading `outputs/G404/*`, Route172, or synthesis derived from G404 before freezing `PROVISIONAL.md`.

Before the blind freeze, G415 read only:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G415.md`;
- Parent Routes153, 158, 162, 170;
- older permitted interface Routes125 and 156;
- `outputs/G381/RESULT.md`;
- `outputs/G396/RESULT.md`;
- `outputs/G403/RESULT.md`;
- Roger C. Baker, *Kloosterman sums with prime variable*, Acta Arith. 156 (2012), 351–372, DOI `10.4064/aa156-4-4`, from the IMPAN primary PDF.

No G404 file and no Route172 file was opened, searched, grepped, or otherwise read before provisional freeze.

## Primary Baker source audit

Primary PDF source locations independently checked:

- Theorem 2, printed p.352: for `Q^(1/2) <= x <= 2Q`,
  `sum_{q~Q} max_{(a,q)=1}|S_q(a;x)| << (Q^(11/10)x^(4/5)+Q x^(11/12))Q^eps`.
- Heath–Brown decomposition, printed p.361, equations (2.24)–(2.25): `O((log x)^6)` Type I / Type I' / Type II sums, with Type II parameter `lambda in (0,1/3]`.
- For Theorem 2 Baker takes `lambda=1/3`, printed p.362. After the harmless swap of the two Type-II factors this gives a smaller HB factor `M` and larger factor `L` with
  `x^(1/3) << M <= x^(1/2)`, `x^(1/2) <= L << x^(2/3)`, `ML~x`.
- Lemma 9, printed p.363:
  `S_II(q,a) << q^(1/8+eps/4)(MN)^(1/2) J_M(q)^(1/8)J_N(q)^(1/8)` for both lengths `<=q` and primitive numerator.
- Lemma 10, printed p.363:
  `sum_{q~Q}J_K(q) << (K^2 Q+K^4)K^eps`.
- Lemma 11, printed p.363, is Baker's simplified consequence under `M<=N<=Q`, `MN~x`. G415 re-expanded Lemmas 9–10 before the simplification because residual absorption changes the relative factor lengths.
- Proof of Theorem 2, printed pp.363–364, was checked directly to recover the pre-envelope Type-I terms.

Screenshots of printed pp.361–364 were inspected from the primary PDF; the text extraction agrees with the displayed formulas.

## Starting geometry

Inherited post-Route170 primitive-squarefree one-medium collar:

`7/13 < beta < 13/24`,
`1-beta <= tau <= 12 beta-6`,

with

`Q=N^(1/2)`, `P=N^tau`, `R=N^rho`, `rho=beta-tau`, `PR=N^beta`.

The one medium prime is unique; the residual can be prime and no internal factorization of `r` may be assumed.

The Route125 material nonzero-frequency phase has reciprocal denominator `q~Q` and argument of the shape

`e_q(K_j * overline{p r})`.

The material frequency length is `H=N^(beta-1/2+o(1))`; the original Poisson prefactor is `H^(-1)` at power scale. Fixed adversarial target `N` remains inside `K_j`.

## Reopening the prime sum

To use Baker's pre-envelope proof rather than Theorem 2 as a black box, replace the prime sum by the corresponding `Lambda`-weighted smooth sum and apply Baker's Heath–Brown decomposition with `lambda=1/3`. The prime-power subtraction is handled separately.

A Type-II block may be ordered so that the smaller HB factor is `m~M=P^theta`, the larger is `n~L=P^(1-theta)`, with

`1/3 <= theta <= 1/2`.

The signed residual coefficient is denoted `gamma_r`; it contains `mu^2(r)kappa(r)`, residual support, and any Route158 selector multiplier. Uniformly,

`|gamma_r| <= tau(r) N^o(1)`.

## Exact coefficient collision after absorbing r

Correct orientation: absorb `r` into the smaller HB factor,

`u=r m`, `U=RM`, `V=L`.

For any separated smooth/Mellin parameter, the new coefficient has the form

`c_u = sum_{r m=u} gamma_r a_m * bounded_twists(r,m)`.

The HB coefficients are divisor-bounded up to polylogarithms, `gamma_r` is divisor-bounded, and the number of representations `rm=u` is at most `tau(u)`. Hence

`|c_u| <= tau(u)^C (log N)^C = N^o(1)`

uniformly in the smooth/Mellin parameters, modulus and material frequency.

The exact Route125 total-product smooth dependence becomes a function of `un=pr`. A separate smooth `p=mn` localization is Mellin-separated before the collision; its `m` twist becomes `u^{it}r^{-it}` and is absorbed into `c_u`, while `n^{it}` remains on the other HB variable. Therefore no hidden `n`-dependence is created in `c_u`. Total-product bounded variation is handled exactly as the product cutoff in Baker's `S_II`; all Mellin/BV norms are polylogarithmic.

This addresses the main possible representation/smooth-weight obstruction.

## Re-deriving the exact four-term q-average

Apply Baker Lemma 9 to `(U,V)`, then Hölder and Lemma 10 without imposing `U<=V`:

`sum_{q~Q} max |S_II^abs(q)|`

is bounded, up to `N^o(1)`, by

1. `Q^(9/8)(UV)^(3/4)`,
2. `Q U^(3/4)V`,
3. `Q U V^(3/4)`,
4. `Q^(7/8)UV`.

Here `UV=PR=N^beta`.

This is the exact four-term energy that Baker's Lemma 11 compresses in the original two-factor geometry.

## Source-length audit

For the correct orientation,

`log_N U = rho + theta tau <= beta-tau/2 <= (3 beta-1)/2 < 5/16`,

and

`log_N V = (1-theta)tau <= 2tau/3 < 1/3`.

Thus both absorbed variables are far below `Q=N^(1/2)` throughout the open collar.

For the reverse orientation `u=r n`, source lengths also remain below `Q`, so failure of that orientation is not a source-length issue; it is an exponent/gain issue.

## Optimize the two absorption choices

Let

`s(theta)=min(rho+theta tau, (1-theta)tau)`

for absorption into the smaller HB factor. The larger of the two cross terms is

`Q(PR) * N^(-s(theta)/4)`.

Over `theta in [1/3,1/2]`,

`s_* = min(tau/2, rho+tau/3)`.

The crossover is `rho=tau/6`.

If the residual is instead absorbed into the larger HB factor, the smaller reciprocal-energy variable remains `M=P^theta`. At the HB endpoint `theta=1/3`, the cross term is exactly

`Q P^(11/12) R`,

so the reverse orientation has **zero residual gain**. It cannot prove the desired collar deletion uniformly.

Hence a valid proof must orient every Type-II block so that `r` is convolved with the smaller HB factor.

## Uniform R^(-11/48) gain

Baker's critical second term after restoring `r` absolutely is

`B2 = Q P^(11/12) R`.

For the correct absorption:

- if `rho >= tau/6`, the cross-term ratio to `B2` is `P^(-1/24)=R^(-tau/(24rho))`. On the collar,
  `tau/rho >= (1-beta)/(2beta-1) > 11/2`, with limiting equality `11/2` at `beta=13/24`, `tau=11/24`. Hence this is at most `R^(-11/48)`;
- if `rho <= tau/6`, the ratio is `R^(-1/4)`, stronger than `R^(-11/48)`.

The two non-cross terms also satisfy the same extracted gain. Writing `sigma=11/48`, one obtains the exact residual margins

`B2 - sigma*rho - T1 = (beta+7tau-3)/48`,

`B2 - sigma*rho - T4 = (-11beta+7tau+3)/48`,

and for the weaker cross branch

`B2 - sigma*rho - Tcross = (-11beta+13tau)/48`.

All are nonnegative on the inherited collar; the last becomes equality only at the limiting corner `(beta,tau)=(13/24,11/24)`.

Therefore the whole absorbed Type-II q-average obeys

`T_II << N^o(1) R^(-11/48) Q P^(11/12) R`.

This improved exponent is itself `<1` throughout the closed limiting polygon up to `beta=13/24`; at `beta=13/24`, `tau=1/2` it is `1141/1152`. The inherited strict beta boundary is instead forced by Type I below.

## Type-I audit from Baker's pre-envelope proof

Baker's pp.363–364 proof gives, before replacing terms by the final Theorem-2 envelope, the Type-I q-average terms

`Q^(11/10)P^(4/5)`

and, in the second case,

`Q^(9/8)P^(3/4)`.

Restoring the residual absolutely costs `R`, so the physical exponents are

`E_I1 = 11/20 + beta - tau/5`,

`E_I2 = 9/16 + beta - tau/4`.

On `tau>=1-beta`,

`E_I1 <= 7/20 + 6beta/5 < 1` exactly for `beta<13/24`;

`E_I2 <= 5/16 + 5beta/4 < 95/96` at the upper limiting beta.

Thus Type I is power-saving throughout every fixed-margin G415 cell. The first term becomes exactly critical at `(beta,tau)=(13/24,11/24)`, so the strict upper-beta boundary is genuine in this architecture. Type-I' is reduced by Baker's partial summation and costs only logarithms.

## Prime-power subtraction

The `Lambda` extension introduces prime powers in the `p` variable. Summing them absolutely over `q~Q` and `r~R` costs at most

`Q R P^(1/2) N^o(1)`,

with exponent

`1/2 + beta - tau/2 <= 3beta/2 < 13/16`.

Thus prime powers are harmless.

## Nonprimitive descent

For a material frequency let `D=(K_j,q)`, `q=Dq'`, `K_j=DK'_j`. Then

`e_q(K_j overline{uv})=e_{q'}(K'_j overline{uv})`, `(K'_j,q')=1`.

For exact divisor layers with `U,V<=Q/D`, the four energy terms improve by powers `D^(-9/8)`, `D^(-1)`, `D^(-1)`, `D^(-7/8)` respectively. The restricted `q'` family is enlarged to the full dyadic family at no positive-power cost.

If `Q/D<max(U,V)`, use the trivial descended-family bound `(Q/D)UV`. Let `s=min(Uexp,Vexp)`. Failure of the source length implies

`lambda=log_N D > 1/2-beta+s`.

Throughout the correct absorbed HB range, `s>=s_*>4beta-2>2beta-1`, hence `lambda>beta-1/2`; therefore the trivial descended-family exponent `1/2-lambda+beta` is strictly `<1`.

For fixed material frequency the exact gcd values are divisors of `K_j`, hence `N^o(1)` many; averaged over all material frequencies this remains `N^o(1)` after the original `H^(-1)` Poisson prefactor.

No target average is used; Baker's maximum over primitive numerators supplies uniformity for the fixed descended numerator.

## Material-frequency restoration

The source theorem is applied frequency by frequency. The material family has length `H=N^(beta-1/2+o(1))` and the original Poisson prefactor is `H^(-1)` at power scale. Truncating at `HN^eta` costs only `N^eta`, chosen below the fixed exponent margin. The remaining tail is absolutely summable by arbitrary-order smooth Fourier decay. Descent does not change the original frequency length or prefactor.

The inherited `j=0` zero-mode layer is not redefined by this absorption; G415 audits the Route170 material nonzero-frequency reciprocal residual.

## Selector promotion

The new Type-II theorem is uniform for every divisor-bounded residual sequence. Hence the Route158 equal-weight theorem-good-prime selector remains legal after replacing `gamma_r` by

`gamma_r/(1+Omega_G(r))`.

In the one-medium anatomy the selected medium prime is unique and the residual has no medium prime in the selected good set, so the selector factor is in fact `1` on the relevant decomposition. Thus there is no selector-dependent coefficient collision.

## Finite exact checker

`outputs/G415/check_g415.py` checks:

- 36,982 exact rational `(beta,tau,theta)` cells in the inherited polygon;
- all four absorbed Type-II exponents and the extracted `R^(-11/48)` gain;
- source lengths;
- Type-I and prime-power exponents;
- deep-descent overlap;
- exact limiting sharpness at `(13/24,11/24,1/2)`;
- exact reverse-orientation no-gain at the HB `theta=1/3` boundary;
- 20,000 finite coefficient-collision divisor bounds.

Output: `G415 finite exact checks: PASS`.

## Blind conclusion before reading G404

Independent conclusion: **POSITIVE WITH A NECESSARY ORIENTATION QUALIFIER.** Reopening Baker's HB proof and absorbing the signed residual into the *smaller* Type-II factor gives a legal two-variable reciprocal-energy estimate and a uniform `R^(-11/48)` improvement of Baker's critical residual-restored second term. Type I, prime powers, smooth weights, exact coefficient collisions, complete q-family, material frequencies and nonprimitive descent are all power-saving on every fixed-margin cell of the Route170 collar.

The reverse absorption direction is not uniformly useful and must not be presented as an equivalent option.

This conclusion is to be frozen in `PROVISIONAL.md` before any G404/Route172 comparison.

Goldbach remains OPEN.

## Post-freeze unblind comparison with G404 / Route172

Blind `PROVISIONAL.md` was frozen read-only first, SHA-256
`05718b27f322fc3e7dd66f7e2454822179208ba42992d290dd4688a8a85e0757`.
Only after that freeze did G415 read `outputs/G404/RESULT.md`, `outputs/G404/TRACE.md`, and the actual current Route172 file `synthesis/PARENT_ROUTE_172_wave10_live_obstruction_map.md`.

The comparison finds exact substantive agreement:

1. **Same orientation.** G404 explicitly absorbs `r` into the shorter HB factor. Therefore G415's blind warning that the reverse orientation has no uniform residual gain is a clarification of necessity, not a correction to G404.
2. **Same Baker inputs.** Both use HB `lambda=1/3`, Baker Lemmas 9–10, and reopen the pre-envelope Type-I proof rather than treating Theorem 2 as indivisible.
3. **Same exact four-term q-average:**
   `Q^(9/8)(UV)^(3/4) + Q U^(3/4)V + Q U V^(3/4) + Q^(7/8)UV`.
4. **Same envelope after HB optimization:**
   `Q^(9/8)(PR)^(3/4) + QP^(11/12)R^(3/4) + QP^(7/8)R + Q^(7/8)PR`.
5. **Same uniform residual gain:** `R^(-11/48)` relative to `QP^(11/12)R`, with exact limiting sharpness at `(beta,tau)=(13/24,11/24)`.
6. **Same Type-I ledger:** `Q^(11/10)P^(4/5)R` and `Q^(9/8)P^(3/4)R`; the first is exactly critical only at the excluded upper limiting corner.
7. **Same prime-power bound:** `QRP^(1/2)N^o(1)`.
8. **Same literal source-length conclusion:** both absorbed reciprocal variables are well below `Q=N^(1/2)`.
9. **Same smooth/coefficient conclusion:** `c_u=sum_{rm=u}kappa(r)a_m*(weights)` remains divisor-bounded after legal tensor/Mellin separation; no hidden dependence on the other HB variable is created.
10. **Same nonprimitive descent conclusion:** source-legal layers improve; deep layers are trivial-power-saving; fixed `N` is never averaged.
11. **Same scope:** complete deletion only of the post-Route170 primitive-squarefree one-medium collar; all-tiny/H5/global Goldbach remain open.

One difference is only expository. G404 parameterizes the larger HB factor exponent `eta` and then envelopes it; G415 parameterizes the smaller factor exponent `theta` and explicitly optimizes both possible residual-absorption orientations. These are algebraically equivalent. G415's orientation audit explains why G404's choice of the shorter factor is essential.

Both exact checkers were run after unblinding and passed. G415's checker scans 36,982 exact rational exponent cells plus 20,000 finite divisor-collision values. G404's checker independently validates the absorption identity, limiting energy landmarks and the same `11/48` constant.

### Final hostile classification

**PASS.** No hidden representation multiplicity, smooth/BV coupling, source-length failure, q-family loss, prime-power term, material-frequency loss, nonprimitive descent branch, or Type-I term invalidates G404's theorem-interface lemma on its stated open collar.

G404 may be promoted from “candidate component closure; hostile duplicate required” to **hostile-certified primitive-squarefree one-medium collar closure**, subject to the inherited Route170/Route162 starting interfaces and transition collars.

Goldbach remains OPEN.

## Final freeze / scope metadata

- Blind PROVISIONAL SHA-256: `05718b27f322fc3e7dd66f7e2454822179208ba42992d290dd4688a8a85e0757`, read-only.
- Final RESULT SHA-256: `1ce1f75b306771683b6ef4b5afa03b9ef0ced10ed29e8a28bf61ca65fd3c5a00`, read-only.
- Exact G415-owned file set: `check_g415.py`, `PROVISIONAL.md`, `RESULT.md`, `TRACE.md`.
- Secret scan: no findings.
- No Lean/lake; no push.
