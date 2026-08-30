# G165 TRACE

Date: 2026-08-29  
Durable child: `goldbach-g165-260829`  
Logical session: `s_08fe06870e27a632bf9470ff`

## Scope and protocol

- Read `00_RESEARCH_PROTOCOL.md` and `tasks/G165.md` before analysis.
- Bound this fresh Goal-mode logical session to `goldbach-g165-260829`.
- Wrote only under `outputs/G165/`.
- No Lean/lake, no push, no destructive repository operation.
- Treated Route088 as a theorem candidate to falsify, not as an accepted step.

## Project sources read

Full or relevant sections were read from:

- `synthesis/PARENT_ROUTE_070_preCauchy_additive_product_interface.md`
- `synthesis/PARENT_ROUTE_076_isolated_semiprime_shell_main_obstruction.md`
- `synthesis/PARENT_ROUTE_080_mixed_subpower_one_third_coordinate_bridge.md`
- `synthesis/PARENT_ROUTE_083_hyperbolic_recombination_before_localization_rule.md`
- `synthesis/PARENT_ROUTE_085_full_centered_minor_only_reduction.md`
- `synthesis/PARENT_ROUTE_086_symmetric_two_Mobius_coupled_minor_coordinate.md`
- `synthesis/PARENT_ROUTE_087_fixed_small_factor_Mobius_binary_diagnostic.md`
- `synthesis/PARENT_ROUTE_088_symmetric_Poisson_Bettin_Chandee_candidate.md`
- prior adversarial outputs G144–G153 where present (`G149/RESULT.md` was absent), and G161/G162.

Important inherited constraints retained:

- Route085/G151: local principal/zero terms cannot be dropped; global major cancellation is a recombination statement.
- Route076/080/083: sectorwise mains can be large and cross-sector/full-hyperbola recombination is mandatory.
- G162: Route086 is globally reversible; `d=1` and fixed odd `d=3` remain genuine boundary obstructions even if an interior box improves.

## Primary literature checked

### Bettin–Chandee

Local file: `literature/bettin_chandee_1502.00769_source`.

The file is gzip-compressed TeX. It was decompressed in memory only. I extracted and checked:

- Theorem `thm:boundTri`;
- Remark `ptrmk` (smooth phase perturbation);
- Corollary `c1`;
- Section `Proof of Corollary c1`.

Exact theorem structure checked:

`B(M,N,A) = sum alpha_m beta_n nu_a e(vartheta a bar(m)/n)` over `(m,n)=1`, with bound

`||alpha||||beta||||nu|| (1+|vartheta|A/(MN))^(1/2)` times

`(AMN)^(7/20+eps)(M+N)^(1/4) + (AMN)^(3/8+eps)(AN+AM)^(1/8)`.

Remark `ptrmk` permits an extra phase `f` with derivative bounds, replacing the conductor numerator by `|vartheta|A+X`.

Corollary `c1` is printed for positive dyadic variables satisfying

`m1 n2 - m2 n1 = Delta`,

with the determinant main plus error

`(eta R)^(3/2)||alpha||||beta||(N1N2)^(7/20)(N1+N2)^(1/4+eps)(M1M2)^eps`.

The proof explicitly says it proceeds as DFI95 and applies `thm:boundTri`; it does not print a positive-variable plus-sign version.

### DFI

Checked the primary 1997 Duke–Friedlander–Iwaniec PDF *Bilinear forms with Kloosterman fractions*, Invent. Math. 128 (1997), 23–43. Theorem 2 gives the predecessor exponent `3/8` and `11/48`; the paper also states a smooth weighted corollary with derivative control.

Located the primary bibliographic record for Duke–Friedlander–Iwaniec, *Representations by the determinant and mean values of L-functions*, LMS LNS 237 (1997), chapter 6, pp. 109–115/116. The accessible preview did not expose a theorem text beyond bibliographic/preview material, so I did not infer a plus-sign extension from it. Bettin–Chandee's own proof and comparison to DFI95 were used only as explicitly stated.

## Independent derivation log

### 1. Gcd/sign

On nonzero Mobius support, `a,c` are squarefree. For `g=(a,c)`, write `a=ga0,c=gc0`. Then `g,a0,c0` pairwise coprime and

`mu(a)mu(c)=mu(a0)mu(c0)`.

The equation forces `g|N`; set `N0=N/g`:

`a0 b + c0 d = N0`.

Since `(a0,c0)=1`, exactly

`d = N0 bar(c0) mod a0`.

No sign defect found.

### 2. Exact lattice endpoints

Choose a residue representative `d_*`. Then

`d=d_*+a0 k`, `b=(N0-c0 d_*)/a0-c0 k`.

For sharp intervals the exact `k` interval is the intersection of the floor/ceiling conditions from both `b` and `d`. With compact smooth weights extended by zero, Poisson over all integers has no endpoint/floor error.

### 3. Poisson

For

`F(x)=W_D(x/D) W_B((N0-c0 x)/(a0 B)) log((N0-c0x)/a0) log x`,

using `hat F(xi)=int F(x)e(-xi x)dx`,

`sum_{d=r mod a0}F(d)=a0^{-1} sum_h hat F(h/a0)e(hr/a0)`

with `r=N0 bar(c0)`. Hence phase

`e((N/g)h bar(c0)/a0)`.

This is exactly reciprocal/Kloosterman-fraction shape.

### 4. True frequency length

The simultaneous `b` cutoff varies on scale `a0 B/c0`, while the `d` cutoff varies on scale `D`. Thus

`L_eff^{-1} ~ D^{-1}+c0/(a0B)`,

not universally just `D^{-1}`.

In a macroscopic interior with `AB~N`, `CD~N`, these scales are comparable, so `L_eff~D` and `H0~a0/D~AC/(gN)` up to fixed geometry constants.

This is an important domain restriction, not a power loss inside that domain.

### 5. Amplitude legality

After `x=Dy`, `a0=(A/g)u`, `c0=(C/g)v`,

`b/B = [N/(AB) - (CD/AB) v y]/u`.

In an interior box all normalized variables lie in fixed compact sets. Thus the amplitude is smooth with natural-scale derivatives and log-size only from `log b log d`.

Two legal implementations checked:

- repeated partial summation / compact Fourier-Mellin separation in `(u,v,h/H_j)`;
- keep the `y` integral and use BC Remark `ptrmk` for the extra phase `-hDy/a0`, with `X~hD(C/g)`. At natural `h<=A/(gD)`, `X<=AC/g^2 * N^{o(1)}`, the same order as `MN`.

No hidden power loss found.

### 6. BC substitution

For fixed `g`:

- theorem `m=c0 ~ C/g`;
- theorem `n=a0 ~ A/g`;
- theorem averaging variable `x=|h|`;
- `vartheta=+/- N/g` after splitting signs of `h`;
- theorem coprimality `(m,n)=1` is exact `(c0,a0)=1`.

For natural `H0=A/(gD)` and `CD~N`, conductor `|vartheta|H0/(MN)~N/(CD)=O(1)`.

### 7. Main `g=1` exponents

Direct substitution gave

`E1=3/20 + 7/10(alpha+gamma)+1/4 max(alpha,gamma)`,

`E2=7/8(alpha+gamma)+1/8 max(alpha,gamma)`.

Exact rational checks:

- central `(1/2,1/2)`: `E1=39/40`, `E2=15/16`;
- root endpoint `(3/5,2/5)`: `E1=1`, `E2=19/20`, hence open `(2/5,3/5)`;
- symmetric `t=17/33`: `E1=1`, `E2=85/88`, hence direct threshold `17/33`.

No arithmetic error found.

### 8. Short-H defect and repair

Route088's use of `sqrt(H0)` is invalid when `H0<1`.

Repair:

- if `H0` is power-small, use Fourier decay directly;
- otherwise apply BC to the actual block with `H_*=1`.

On `AC~N`, the corrected short-H bounds keep the same N exponents but weaken g-decay from the long-H formulas to roughly `g^{-9/20}` and `g^{-3/8}` after the conductor. Divisor sums of these are `N^{o(1)}`, harmless under any fixed open power margin.

For `AC>N`, splitting at `G=AC/(CD)` shows the large-g `H<1` tail is no worse than the `g=1` long-H contribution.

### 9. Zero mode

Kept explicitly:

`M_g=sum mu(a0)mu(c0)/a0 int F`.

The density `1/a0=g/a` equals the determinant density `(a,c)/(ac)` after changing product variable `X=cd`: `(g/(ac))dX=(g/a)dd`.

So no algebraic mismatch was found between Poisson and determinant local mains. No claim was made that a single box main equals the Route085 global major; recombination remains required.

### 10. Determinant fallback

If one formally extends Corollary c1 to a plus equation, the error is

`(AC)^(17/20)(A+C)^(1/4)N^{o(1)}`,

giving central `39/40`, root `(2/5,3/5)`, symmetric threshold `20/39`.

But the printed corollary is a difference determinant with positive variables. A direct substitution for `ab+cd=N` needs a negative variable. I therefore mark the fallback as **not certified as written**. The direct trilinear route avoids it.

### 11. Aggregation/boundaries

- fixed number of smooth partition shapes plus `log^{O(1)}N` dyadic/partial-summation losses are absorbed by any fixed power margin;
- `g|N` sum costs at worst `N^{epsilon}` in the corrected short-H range;
- `b=1` vanishes;
- `d=1` is the exact centered atom and is not covered;
- small fixed `d` including G162's `d=3` survivor not covered;
- additive endpoints not covered unless their true `L_eff` and conductor are separately audited;
- no local main was discarded;
- proper prime powers remain part of exact Lambda until the standard global correction.

## Final hostile verdict

Could not refute the core smooth-interior Poisson→BC estimate. I did refute two over-broad formulations:

1. using `H=AC/(gN)` as a literal BC length when it is `<1`;
2. invoking the printed determinant Corollary `c1` directly for the plus equation without a sign-extension proof.

After repairing (1), the claimed N-exponent region survives. Repair (2) is unnecessary for the direct trilinear proof. The result is therefore a genuine but local interior advance, not a Goldbach closure.
