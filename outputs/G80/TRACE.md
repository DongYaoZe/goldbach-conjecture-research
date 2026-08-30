# G80 TRACE — low-complement-modulus remainder after reciprocal high-divisor pairing

Date: 2026-08-29
Durable child: `goldbach-g80-260829`
Logical session: `s_b611dadc8252682b6001db4a`

Scope discipline: only `outputs/G80` was written. No Lean/lake command was run. No push was performed.

## 1. Inputs read

Protocol and task packet:

- `00_RESEARCH_PROTOCOL.md`
- `tasks/G80.md`

Parent routes / audits:

- `synthesis/PARENT_ROUTE_006_BV_signed_scalar_criterion.md`
- `synthesis/PARENT_ROUTE_011_high_k_BV_wedge.md`
- `synthesis/PARENT_ROUTE_018_unique_divisor_shell_obstruction.md`
- `synthesis/PARENT_ROUTE_019_FI_neutralization_and_trilinear_core.md`
- `synthesis/PARENT_ROUTE_035_canonical_omega4_two_dimensional_upper_sieve.md`
- `synthesis/PARENT_ROUTE_042_F4_one_sided_bridge_obstruction.md`
- `synthesis/PARENT_ROUTE_042_F4_root_minus_log_BV.md`
- `synthesis/PARENT_ROUTE_053_reciprocal_high_divisor_log_difference.md`
- `synthesis/PARENT_ROUTE_010_exact_joint_margin_extremizer.md`
- `synthesis/PARENT_ROUTE_014_budgeted_one_hole_extremizer.md`
- `synthesis/PARENT_ROUTE_026_semiprime_true_order_large_sieve_log_budget.md`
- `synthesis/PARENT_ROUTE_027_family_size_diagonal_barrier.md`
- `synthesis/PARENT_ROUTE_043_iwaniec_prime_LS_F4_endpoint.md`
- `outputs/G54/RESULT.md`
- `outputs/G57/RESULT.md`
- `outputs/G70/RESULT.md`

Primary theorem text checked:

1. Assing–Blomer–Li, *Uniform Titchmarsh divisor problems*, local TeX `literature/assing_blomer_li_2005.13915.tex`:
   - Theorem `thm-a`: uniform dual Titchmarsh divisor formula with a nonzero main term and `O_A(X log^{-A}X)` error.
   - Theorem `PrimeAp`: prime AP distribution slightly beyond the square-root level with large uniformity in the residue parameter.
2. Maynard, *Primes in arithmetic progressions to large moduli III: Uniform residue classes*, local source archive `literature/maynard_2006.08250_source.tar`, `Uniform.tex`:
   - Lemma `lmm:DoubleDivisor`: for two interval variables with product `~x`, uniform distribution modulo `q<=x^{2/3-epsilon}` with error `O_A(x/(q log^A x))`.
3. Fouvry–Radziwill, local TeX `literature/fouvry_radziwill_1811.08672/FouvryRadzi7.tex`:
   - Corollary `corollary4`: averaged AP distribution of integers with exactly `k>=2` prime factors up to level `x^{17/33-epsilon}`; the paper explicitly separates this from the prime (`k=1`) problem.
   - Proposition `pr:prep`: dispersion for multiplicative convolutions when one sequence is Siegel–Walfisz.
4. Iwaniec, *The large sieve with prime moduli*, Rev. Mat. Iberoam. 38 (2022), Theorems 2 and 4, checked from the EMS primary PDF:
   - Theorem 2 gives a true-order prime-modulus quadratic constant `Q^2/log D` away from the endpoint under rough-support hypotheses, `D=Q/sqrt(N)`.
   - Theorem 4 reaches `Q^2/log Q` at `N=Q^2` only with the crop `1-log n/log N`.

## 2. Exact low-k algebra

Work in the canonical ordered squarefree `Omega=3` complement

`m=p1 p2 p3`, with `p1<p2<p3`, `p1,p2 ~ N^(1/4)`, `p3 ~ N^(1/2)`, and with both `p1p2` and `p3` above Route006's cutoff

`alpha=sqrt(N)/(log N)^L`.

For a Route006 physical ordered factorization `m=kd`, the coefficient is

`-mu(d) log d`.

The reciprocal mutual-high pair is:

- `k=p3, d=p1p2`: coefficient `-log(p1p2)`;
- `k=p1p2, d=p3`: coefficient `+log p3`.

Their sum is `log(p3/(p1p2))`, as in Route053.

The remaining low complementary moduli are exactly `k=1,p1,p2`:

- `k=1, d=m`: `+log(p1p2p3)`;
- `k=p1, d=p2p3`: `-log(p2p3)`;
- `k=p2, d=p1p3`: `-log(p1p3)`.

Hence the three physical terms combine exactly to

`-log p3`.

Therefore the canonical low remainder is

`L_low(N) = - sum Lambda(N-p1p2p3) log p3`,

with the exact canonical/order/squarefree/moving-endpoint restrictions retained.

This is sign-definite: every proper-prime reflected tuple contributes negatively. The Möbius phase has disappeared after the three low complementary moduli are legally recombined.

## 3. Moving endpoint audit

In the critical geometry the low terms are not endpoint-thinned:

- for `k=1`, high divisor `d=m ~ N`;
- for `k=p1`, high divisor `d=p2p3 ~ N^(3/4)`;
- for `k=p2`, high divisor `d=p1p3 ~ N^(3/4)`.

All three are `>>alpha`. Thus the exact triangular condition `k<m/alpha`, equivalent to `d>alpha`, is automatically satisfied with power room.

The reciprocal root pair additionally needs `p1p2>alpha` and `p3>alpha`; both hold in the canonical root band. No illicit rectangularization is being used.

## 4. Direct two-prime sieve test

Fix `p1,p2` and put `A=p1p2`. The remaining proper-prime condition is

`t=p3 prime`, `N-At prime`.

For `(A,N)=1`, the two linear forms have the exact local root counts

- `rho(2)=1`;
- for odd `ell`, `rho(ell)=2` if `ell` does not divide `AN`, and `rho(ell)=1` if `ell|AN`.

Thus the standard two-dimensional Selberg/Brun upper sieve has singular factor

`2 C2 product_{ell|AN, ell>2} (ell-1)/(ell-2)`.

The two large prime factors in `A` change this by `1+o(1)`; the `N`-part is the usual Goldbach singular correction and can be as large as `O(log log N)`.

On a fixed root dyadic box, the sieve gives

`# {p3: p3 prime, N-Ap3 prime} << S(A,N) P3/log^2 P3`.

Restoring both physical logarithms, `log p3` and `Lambda(N-Ap3)`, costs `~log^2 N`. Summing the two quarter-scale prime variables costs their two prime-density factors `1/log^2 N`. Net result:

`|L_low(box)| << S(A,N) N/log^2 N`.

This is exactly the critical scale, not a little-o. Unlike the canonical `Omega=4` Route035/G57 cell, there is no fourth explicit prime factor to provide the spare logarithm.

Proper reflected prime powers and sectors sharing a large prime with `N` can be separated by the same CRT/root-count logic as G57; here `A~sqrt(N)` rather than `>sqrt(N)`, but the number of possible prime-power roots per fixed pair is still only polylogarithmic, hence their total is `N^(1/2+o(1))` and is power-negligible. They do not create the critical term.

## 5. Stronger obstruction: uniform little-o is actually false

A pointwise lower bound for a fixed arbitrary `N` would be parity-hard. It is unnecessary for testing the claimed *uniform* little-o. Vary `N` and construct it from independent primes.

For large `X`, take primes in the fixed-ratio intervals

- `p1 in [0.60 X^(1/4), 0.61 X^(1/4)]`,
- `p2 in [0.70 X^(1/4), 0.71 X^(1/4)]`,
- `p3 in [0.45 X^(1/2), 0.46 X^(1/2)]`,
- `q  in [1.00 X, 1.01 X]`,

and define

`N=p1p2p3+q`.

Then

`0.189 X <= p1p2p3 <= 0.199226 X`,

so

`1.189 X <= N <= 1.209226 X`.

For all sufficiently large `X` (with fixed `L`):

- all four primes are odd, so `N` is even;
- `p1<p2<p3`, and the three complement factors are distinct;
- `p1p2 in [0.42,0.4331] sqrt(X)` and `p3 in [0.45,0.46] sqrt(X)`, hence both are above `alpha(N)`;
- every low high-divisor `m,p2p3,p1p3` is far above `alpha(N)`;
- `q>X>m`, hence `(m,N)=(m,q)=1` and the reflected value is a genuine proper prime;
- the mutual-high logarithm is already bounded by a fixed constant because `1.039 < p3/(p1p2) < 1.096`.

Every such quadruple therefore contributes exactly

`-(log p3)(log q)`

to the canonical low remainder of its resulting even `N`.

Summing over all even `N` in `[1.189X,1.209226X]` and using the PNT in fixed-ratio intervals gives

`sum_N (-L_low(N))`

`>= (#I1 primes)(#I2 primes)(sum_{p3 in I3} log p3)(sum_{q in Iq} log q)`

`= (1.6e-7+o(1)) X^2/log^2 X`.

There are only `(0.010113+o(1))X` even integers in that `N` interval. Pigeonhole therefore yields some even `N` in the interval with

`-L_low(N) >= (1.58e-5+o(1)) X/log^2 X`.

Since `N~X`, a conservative fixed `c>0` gives, for infinitely many distinct even `N`,

`L_low(N) <= -c N/log^2 N`.

Thus

`L_low(N)=o(N/log^2 N)` uniformly in even `N`

is **refuted**, not merely unproved.

The selected mutual-high paired term is only `O(1)` per tuple instead of `~log N`; its average over these `N` is one logarithm smaller. Hence this construction sharply exhibits Route053's transport phenomenon: the derivative-sized mass genuinely resides in the low-complement remainder.

## 6. AP / divisor-switching / dispersion audit

### Ordinary sub-root AP distribution

The moduli `p1,p2~N^(1/4)` are individually far below the BV barrier, but the canonical restriction is not merely the condition `n≡N (mod p1)`. It additionally forces the quotient `(N-n)/p1` to have the ordered prime factorization `p2p3`, and the reflected value itself is prime. Ordinary BV estimates a centered full progression; it does not make this positive physical subfamily disappear.

The `k=1` term is a hard obstruction to a treatment that acts on the low moduli separately: it has no AP modulus at all. Only the exact cross-k combination converts the three terms to `-log p3`, and that combination is already sign-definite.

### Titchmarsh / divisor switching

Assing–Blomer–Li's dual Titchmarsh theorem is extremely uniform in the shift but produces an explicit nonzero main term for `Lambda` convolved with `tau`; divisor switching changes the representation and improves the error, not the existence of the main density. The G80 canonical prime-factor cell is more restrictive than `tau`, and there is no theorem there saying this cell is little-o.

### Maynard DoubleDivisor

Maynard's `lmm:DoubleDivisor` gives excellent distribution for a product of two interval variables modulo `q<=x^(2/3-epsilon)`. It is exactly useful for Route042/F4 because two remaining integer factors can be treated as a divisor-like sequence. In G80, after fixing `p1,p2`, the problem is instead simultaneous primality of `p3` and `N-p1p2p3`; inserting primality sieves returns the same dimension-two critical scale.

### Fouvry–Radziwill semiprime dispersion

Their `Omega=2` AP theorem controls the *centered distribution* of semiprimes averaged over moduli, with a nonzero density main term. The G80 expression is a fixed-target shifted correlation with a prime on the reflected side, not a bare semiprime AP count. It also cannot touch the `k=1` term separately.

### Prime-modulus true-order large sieve

Iwaniec's true-order prime-modulus large sieve is a quadratic discrepancy tool. At its natural endpoint the strongest theorem requires a logarithmic crop, and away from the endpoint its gain is `1/log D`. More fundamentally, even an ideal true-family-size quadratic theorem controls fluctuations around a mean; it cannot cancel the sign-definite physical main-density obstruction above. Route027's point-mass test already forbids extracting an additional generic logarithm merely by lowering a quadratic family constant.

## 7. Mean / centering discipline

No factor-restricted centered mean was introduced. Route053/G70's legal order was retained:

1. the whole relevant block mean is handled globally by Route011/Huang–Li in the root band;
2. only the physical sum is reorganized by complementary divisors;
3. the canonical `Omega=3` low remainder is then examined.

The average obstruction concerns that physical remainder. It cannot be subtracted by inventing a mean for the selected factor cell.

## 8. Final classification reached in this child

- Exact low-k coefficient `k=1,p1,p2 -> -log p3`: **proved algebraically**.
- Moving endpoint removes any of these three terms in the critical root geometry: **false**.
- Canonical low remainder has a surviving Möbius sign available for FI-style cancellation: **false**; it is sign-definite after recombination.
- Standard two-linear-form upper sieve gives a spare logarithm as in `Omega=4`: **false**; it lands at the critical `N/log^2 N` scale after all weights are restored.
- Uniform `o(N/log^2 N)` for this physical low remainder: **refuted by the PNT average construction**.
- Existing sub-root AP / Titchmarsh / DoubleDivisor / semiprime-dispersion / prime-modulus large-sieve theorems give an adequate universal one-sided constant for this isolated remainder: **not obtained**.
- A sufficiently sharp one-sided constant might still exist after exploiting additional cross-sector structure: **open**.
- Goldbach conjecture: **open**.
