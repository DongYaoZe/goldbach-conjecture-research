# G221 TRACE

Date: 2026-08-30  
Durable child task: `goldbach-g221-260830`  
Logical session: `s_34ef05a22ea8cd9b3ce3ed9d`  
Active run used for research: `r_5354b5d412180bae327b4aff`

## Scope and constraints followed

- Read `00_RESEARCH_PROTOCOL.md` and `tasks/G221.md` first.
- Wrote only under `outputs/G221/`.
- No Lean/lake/lean command was run.
- No git push was run.
- No destructive workspace operation was run.
- Computational checks below are treated as finite diagnostics, not proof of an infinite statement.

## Project sources read

Required by task:

- `synthesis/PARENT_ROUTE_083_hyperbolic_recombination_before_localization_rule.md`
- `synthesis/PARENT_ROUTE_085_full_centered_minor_only_reduction.md`
- `synthesis/PARENT_ROUTE_086_symmetric_two_Mobius_coupled_minor_coordinate.md`
- `synthesis/PARENT_ROUTE_100_low_boundary_union_physical_parity_candidate.md`
- `synthesis/PARENT_ROUTE_101_negative_parity_mass_no_go.md`
- `tasks/G214.md`
- `tasks/G215.md`

Directly relevant adjacent project sources also read:

- `synthesis/PARENT_ROUTE_082_subpower_rough_Mobius_Davenport_candidate.md`
- `synthesis/PARENT_ROUTE_097_Maynard_factorable_modulus_corridor_candidate.md`
- `synthesis/PARENT_ROUTE_102_truncated_mu_log_boundary_compression.md`
- `outputs/G183/RESULT.md`
- `outputs/G191/RESULT.md`
- `outputs/G196/RESULT.md`
- `outputs/G197/RESULT.md`
- `outputs/G219/RESULT.md`
- `tasks/G220.md`, `tasks/G222.md`, `tasks/G223.md` for neighboring research context.

## Primary sources independently checked

1. James Maynard, local primary TeX:
   `outputs/G127/sources/maynard_III/Uniform.tex`
   SHA-256 `E7C53EAF47783EC05F6A589A677038831CFD131E17DE91E9B8AB81AD87133DE1`.

   Checked directly:
   - Siegel-Walfisz definition and the statement that `mu(n)` satisfies it;
   - Proposition `prpstn:Zhang`;
   - hypotheses `Q_1^7 Q_2^12 < x^(4-10 epsilon)` and `x^(2 delta+epsilon)Q_1 < N < x^(1-epsilon)/Q_1`;
   - the theorem sums the full `q_1,q_2` family in an `L^1` discrepancy form.

2. Zhiyuan Yang 2026, local primary TeX:
   `outputs/G191/sources/recent2.tex`
   SHA-256 `9BB792063F09F3537455C657E1D8BBDF909D3B1DAC479ECD71BE6ACD09B5C86A`.

   Checked directly:
   - definition of well-factorability: factorization for every split `Q=Q_1Q_2`;
   - convolution form (1.2);
   - Theorem 1.2 condition `0<theta<nu-epsilon`;
   - implied constants written with dependence on fixed residue `a`;
   - proof-level use of Pascadi estimates retaining fixed-`a` dependence.

3. Murty-Vatwani, *A remark on a conjecture of Chowla*, cached PDF:
   `literature/murty_vatwani_chowla.pdf`
   SHA-256 `8C24673584E4BF71975467B39B33B48806A1DCE410510A262D4B81D102E6257E`.

   Extracted Proposition 3 directly from PDF text (no OCR): for every `A`, an averaged Möbius Bombieri-Vinogradov bound through `x^(1/2)/(log x)^B`, with maxima over all residue classes and all `y<=x`.

## Mathematical exploration trace

### Step 1 — fixed-prime toggle

For fixed `p|rad(y)`, decomposed every squarefree divisor as `m` or `pm`. For internal `m>R`, exact pair contribution is

`mu(m) log(y/m) + mu(pm) log(y/(pm)) = mu(m) log p`.

This falsifies the naive hope that one involution cancels to zero.

Derived exact one-toggle formula:

`Q_R(y) = - sum_{m|rad(y)/p, m<=R<pm} mu(m) log(y/(pm)) + log p * sum_{m|rad(y)/p,m>R} mu(m)`.

### Step 2 — second toggle

Fixed `q != p`, `q|rad(y)`. On the residual `p`-free Möbius tail, paired `n` and `qn`. Internal high pairs cancel exactly because the weight is now constant. Derived

`sum_{m|rad(y)/p,m>R} mu(m) = -sum_{n|rad(y)/(pq),n<=R<qn} mu(n)`.

Substitution gives the exact two-toggle boundary identity reported as (G221.1).

### Step 3 — canonical ordering

Observed that a fixed ordered pair `(p,q)` already gives disjoint involutions. Therefore choosing largest/second-largest or least/second-least primes globally for fixed `y` avoids any dynamic-tree double counting.

### Step 4 — all-crossings multiplicity

Defined `kappa_R(c)=#{p|c prime: c/p<=R}`. Averaged the exact two-toggle identity over all ordered distinct prime choices and derived the symmetric formula (G221.8). For squarefree `y`, it simplifies to (G221.9).

### Step 5 — boundary multiplicity lemma

If two distinct primes cross from the same `c`, then each is at least `c/R`; their product divides `c`, forcing `c<=R^2`. Hence all macroscopic crossings have multiplicity one and their unique crossing prime is `P^+(c)`.

### Step 6 — exact collars

Derived:

- prime powers: `Q_R(p^e)=0` for `p<=R`, and `-(e-1)log p` for `p>R`;
- if `omega(y)>=2` and `P^-(y)>R`, `Q_R(y)=-log y`;
- if exactly one distinct prime `p<=R` divides `y`, `Q_R(y)=-log p`;
- if the two smallest distinct primes are both `<=R`, the least-prime two-toggle formula uses only crossing divisors `<=R^2`;
- if `y=p^e s`, `p>R`, `(p,s)=1`, `rad(s)<=R`, then `Q_R=-Lambda(s)` for `s>1`, and the prime-power formula for `s=1`.

### Step 7 — centered Route086 atom

Used exact identity

`Q_R^G(y)=Q_R(y)+S(N)mu(y)1_{y>R}`.

For squarefree `y>R`, sorted primes increasingly and stopped at the first prefix product crossing `R`. This assigns the centered atom to a unique boundary `c_*`, with residual `mu(h)` and `P^-(h)>P^+(c_*)`. Concluded: boundary support is exact, but Möbius parity remains.

### Step 8 — theorem interfaces

- Maynard: macroscopic boundary `c=pm`, `m<=R=N^o(1)` has no divisor in Route097's fixed-power factorability window; no complete match.
- Yang: giant-prime boundary fails the arbitrary-slot length alternative or the every-split well-factorability alternative; growing-residue issue remains.
- Möbius-BV: all multiple-crossing / two-small-prime boundary moduli `<=R^2` lie safely below square-root level, giving a legitimate discrepancy interface but not a full double-convolution estimate.
- Route082: centered rough residuals match one-variable rough-Möbius cancellation locally; ordinary rough `Q_R` has already lost the Möbius sign and becomes deterministic, and subpower stopping-family aggregation remains unresolved.

## Finite diagnostics

### Diagnostic A — direct numerical identity

Checked the canonical largest/second-largest two-toggle identity against the direct divisor definition for all

- `2 <= y <= 400`,
- `1 <= R < 40`.

Total: 15,561 `(y,R)` pairs. Mismatches: **0**.

Representative values included:

- `y=77,R=5`: exact boundary value equals direct `Q_R`;
- `y=231,R=10`: exact boundary value equals direct `Q_R`;
- `y=210,R=20`: exact boundary value equals direct `Q_R`;
- giant-prime/low-radical examples agree with the collar formulas.

### Diagnostic B — formal prime-log coefficient check

To avoid floating-point ambiguity, represented every side as an integer linear combination of formal `log p` basis elements and compared coefficients prime-by-prime for all

- `2 <= y < 1200`,
- `1 <= R < 80`.

Total: 94,642 `(y,R)` pairs. Mismatches: **0**.

### Diagnostic C — symmetric multiplicity identity

Checked (G221.8) against direct `Q_R` for

- `2 <= y < 800`,
- `1 <= R < 60`.

Total: 47,082 pairs. Mismatches: **0**.

## Final research status

The ordinary truncated `mu-log` coefficient admits the exact cutoff-crossing telescoping requested by G221. The decisive correction is that it is depth two, not a single involution. The full Route086 centered coefficient has an extra top-corner Möbius atom; a canonical Buchstab stop boundaryizes that atom but does not eliminate its parity. Current distribution inputs do not close the resulting additive boundary convolution.

Goldbach remains open.

## Final artifact hash

`RESULT.md` SHA-256: `F1ABA6D6E6A22CB25542EE8AD0071A7C074FF25B5748CCD926B9E509AFB42126`.
