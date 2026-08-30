# G173 TRACE — adversarial audit of Route092

Date: 2026-08-29
Durable child: `goldbach-g173-260829`
Logical session: `s_4372045ba98cc10d0f354638`

## Constraints obeyed

- Read-only outside `outputs/G173`.
- No Lean/lake.
- No push.
- New durable Goal session created and bound before substantive work.
- Only `TRACE.md` and `RESULT.md` are created under `outputs/G173`.

## Sources read

1. `00_RESEARCH_PROTOCOL.md`.
2. `tasks/G173.md`.
3. `synthesis/PARENT_ROUTE_083_hyperbolic_recombination_before_localization_rule.md`.
4. `synthesis/PARENT_ROUTE_085_full_centered_minor_only_reduction.md`.
5. `synthesis/PARENT_ROUTE_086_symmetric_two_Mobius_coupled_minor_coordinate.md`.
6. `synthesis/PARENT_ROUTE_088_symmetric_Poisson_Bettin_Chandee_candidate.md`.
7. `synthesis/PARENT_ROUTE_092_polylog_product_endpoint_removal_candidate.md`.
8. `outputs/G161/RESULT.md`.
9. `outputs/G162/RESULT.md`.
10. `outputs/G165/RESULT.md`.
11. `outputs/G166/RESULT.md`.
12. Primary Bettin–Chandee source `literature/bettin_chandee_1502.00769_source`, decompressed in memory only. Exact statements inspected:
   - Theorem `thm:boundTri`;
   - Remark `ptrmk`;
   - Corollary `c1`.

The primary theorem is exactly the trilinear Kloosterman-fraction bound with conductor factor

`(1+|vartheta| A/(MN))^(1/2)`

and exponents `7/20`, `3/8`. Remark `ptrmk` replaces the numerator by `|vartheta|A+X` for a controlled smooth reciprocal-phase perturbation. Corollary `c1` is printed only for the difference determinant `m1 n2 - m2 n1 = Delta`, with smoothness factor `(eta R)^(3/2)` and

`R = M1 N2/(M2 N1) + M2 N1/(M1 N2)`.

Thus the plus-sign caveat recorded by G165/G166 remains real at the level of the printed corollary; Route092 can rely on the already-audited direct Poisson/trilinear route instead.

## Exact algebraic endpoint check

Route086 is

`T_N = sum_{ab+cd=N} mu(a) mu(c) log b G_N(d)`

with `G_N(1)=S(N)` and `G_N(d)=log d` for `d>1`.

The exact split is

`G_N = log + S(N) 1_{d=1}`,

therefore

`mu * G_N = Lambda + S(N) mu`.

Consequently the full product-coordinate form is

`T_N = sum_{x+y=N} Lambda(x) [Lambda(y)+S(N)mu(y)]`.

The `d>1` piece alone is

`T_N^{>1}=sum_{x+y=N} Lambda(x)Lambda(y)`.

So for `x<=X`, the d>1 endpoint packet is exactly

`E_X(N)=sum_{x<=X} Lambda(x)Lambda(N-x)`.

This is legal because the decomposition into `log d` and the exceptional `d=1` atom is coefficientwise exact. But `E_X` is not literally the full Route086 endpoint packet unless the centered atom is explicitly retained.

## Endpoint size check

Use `Lambda(n)<=log N` for `n<N` and Chebyshev/PNT upper bound `psi(X)=sum_{n<=X}Lambda(n)<<X`:

`|E_X(N)| <= log N * psi(X) << X log N`.

With `X=N/log^K N`,

`E_X(N)<<N/log^{K-1}N`.

For both endpoint collars, choose `K` fixed and larger than the requested fixed logarithmic accuracy. This step uses no cancellation and survives hostile checking.

A smooth collar can be used instead of a sharp one: a cutoff supported on `x<=2X` has the same `O(X log N)` absolute bound, leaving a smooth complement. Thus there is no need to introduce a sharp boundary into Route088.

## Re-derivation of non-fixed-share Poisson geometry

Let

`lambda_x = AB/N`, `lambda_y = CD/N`,

with `lambda_x+lambda_y` bounded above and below by constants at the exact additive relation scale, and in the Route092 retained region

`lambda_x,lambda_y >= log^{-K}N`.

For fixed `g=(a,c)`, `a=ga0`, `c=gc0`, the exact Route088 weight in the `d` variable contains both the `d~D` cutoff and the induced `b~B` cutoff. Its derivative scale is

`L_eff^{-1} ~ D^{-1} + c0/(a0 B)`.

Since

`D*c0/(a0 B) ~ CD/(AB) = lambda_y/lambda_x`,

one gets

`L_eff ~ D /(1+lambda_y/lambda_x) ~ D lambda_x`

(up to the harmless fact that `lambda_x+lambda_y~1`).

Therefore the actual natural nonzero Poisson frequency length is

`H ~ a0/L_eff ~ A/(g D lambda_x)`.

This corrects the fixed-share shorthand `H~A/(gD)` when `lambda_x` tends polylogarithmically to zero.

With Bettin–Chandee variables

`m=c0 ~ C/g`, `n=a0 ~ A/g`, `vartheta=N/g`,

its conductor becomes

`1+|vartheta|H/(mn)
 ~ 1 + 1/(lambda_x lambda_y)`.

Hence in the Route092 retained region

`conductor << 1+log^{2K}N`,

and the square-root conductor factor in the BC theorem is `log^{O(K)}N`, not a power of `N`.

This is the main endpoint correction to Route088. It confirms the qualitative Route092 claim but shows that the fixed-share formula `N/(CD)` is no longer the complete expression when the opposite additive share is also allowed to shrink.

## Smoothness / separation check

After normalized substitutions

`a0=(A/g)u`, `c0=(C/g)v`, `d=Dy`,

the induced `b/B` coordinate is

`b/B = [N/(AB) - (CD/AB) v y]/u`

up to fixed dyadic normalization constants. In share notation the coefficients are

`1/lambda_x`, `lambda_y/lambda_x`.

If both shares are at least `log^{-K}N`, every fixed-order derivative of the compact smooth amplitude costs only `log^{O_K(1)}N`. A fixed finite number of derivatives suffices for the Fourier/Mellin separation used in G165/G166, so its total transform mass remains polylogarithmic.

For Bettin–Chandee Remark `ptrmk`, the extra Fourier phase has derivative scale corresponding to

`X_BC/(mn) << log^{O(K)}N`

on the natural frequency blocks. Thus the perturbed conductor also remains polylogarithmic.

For Corollary `c1`, under the Route088 assignment,

`R = AB/(CD)+CD/(AB) = lambda_x/lambda_y + lambda_y/lambda_x << log^K N`.

Any smoothness parameter `eta` generated by a product-share transition can likewise be kept polylogarithmic (and in matched dyadic shells is `O(1)`). Thus the printed c1 error, if one separately supplies the plus-sign reflection argument, receives no polynomial endpoint loss either.

## Power-saving absorption check

The certified Route088 central error is `N^(39/40+eps) log^{O(1)}N`. Multiplying by any fixed `log^{C(K)}N` still gives `o(N/log^A N)` for every fixed `A`, provided `eps<1/40` is chosen with room.

More generally, on any fixed compact exponent subregion where the Route088 BC exponent satisfies `E<=1-delta` with fixed `delta>0`, all fixed polylogarithmic endpoint/smoothness/partition losses are absorbed by `N^{-delta}`.

This does not cover transition collars where `delta->0`; Route092 explicitly excludes them. Also `K` must be fixed (it may depend on the requested logarithmic accuracy), not grow with `N`.

## d=1 and fixed-d hostile check

The centered atom is

`S(N) sum_x Lambda(x) mu(N-x)`.

It is not present in the identity `mu*log=Lambda`; therefore it cannot be silently swallowed into the `Lambda*Lambda` endpoint packet.

However, exact algebraic splitting is legal: analyze the `d>1` packet by full-side convolution and carry the centered atom separately. This does not violate Route083/085 provided the centered atom is retained in the global ledger and is not declared negligible as a whole.

Moreover, the portions of the centered atom that themselves lie in a product collar are trivially small if desired. Using the standard Goldbach singular-series product, the crude elementary bound `S(N)<<log^2 N` suffices. Then:

- for `x<=X`,
  `|S(N) sum_{x<=X} Lambda(x)mu(N-x)| << S(N) X << X log^2N`;
- for `y=N-x<=X`,
  `|S(N) sum_{y<=X} mu(y)Lambda(N-y)| << S(N) X log N << X log^3N`.

Thus with a few extra powers in `K`, even the centered atom's product-collar portions can be removed by support. What remains hard is the macroscopic/interior `d=1` atom, exactly as Route085 requires.

Finally, product endpoint and fixed-factor endpoint are different notions:

- `y=cd<=N/log^K N` is a small product share;
- `d=3` with `c~N/3` has `y~N` and is not touched by Route092;
- `d=1` with `c~N` is likewise product-macroscopic despite the factor being minimal.

Therefore G162's fixed odd `d=3` survivor is not removed by Route092. Route092 must not be cited as a fixed-d theorem.

## Hostile verdict reached

No polynomial loss was found in the product-endpoint extension of the direct Route088 Poisson/Bettin–Chandee lemma. The extension is valid on the region where both additive shares are at least a fixed negative power of `log N`, provided:

1. the non-fixed-share formulas `L_eff~D lambda_x`, `H~A/(gD lambda_x)`, and conductor `1+1/(lambda_x lambda_y)` replace the fixed-share shorthand;
2. all smoothness/separation losses are tracked as `log^{O_K(1)}N`;
3. the argument is restricted to compact exponent regions with a fixed power-saving margin;
4. the `d=1` atom is explicitly split and retained (or only its small product-collar portions are removed trivially);
5. no claim is made about fixed odd `d` strips such as `d=3`.

Classification: Route092 core d>1 product-endpoint lemma **survives**, but the route text should be amended to avoid calling `Lambda*Lambda` the complete Route086 endpoint packet and to state the correct endpoint conductor/length formulas.