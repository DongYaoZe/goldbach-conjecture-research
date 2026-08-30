# G71 TRACE — 2024–2026 exact-root-endpoint theorem hunt

Date: 2026-08-29  
Durable child: `goldbach-g71-260829`  
Logical session: `s_8f0505829646ccb824b5117e`  
Goal run: `r_7d35da960ac1bc8520bccd9e`

## Scope and hard constraints

Fresh hostile primary-literature hunt for the theorem interface now needed by the Goldbach mainline. Only `outputs/G71` is written. No Lean/lake was run. No push was performed.

## 1. Mandatory local reading completed

Read before screening candidates:

- `00_RESEARCH_PROTOCOL.md`
- `tasks/G71.md`
- `outputs/G59/RESULT.md`
- `outputs/G62/RESULT.md`
- `outputs/G63/RESULT.md`
- Routes 026, 027, both 042 notes, both 043 notes, 046, 048, 049, 050 under `synthesis/`.
- Route006/Route010 residue geometry was additionally reopened when testing Wright 2026.

The target distilled from those files has four simultaneous requirements:

1. balanced semiprime/root-adjacent modulus geometry, or a proved pre-Cauchy transform of it;
2. localized four-factor `tau_2 x tau_2`, `Lambda*H^3`, or Route050 signed-kernel coefficients;
3. the specified/fixed Goldbach target with sufficient residue uniformity, not an average over residue classes;
4. enough aggregate saving after restoring the outer modulus family and Route006 logarithmic normalization.

## 2. Exact new primary-source candidates

### 2.1 Milićević–Qin–Wu, arXiv:2511.07550v1 (2025)

Primary source: *Bilinear forms with Kloosterman sums and moments of twisted L-functions*. Theorem 1.1 is uniform for arbitrary modulus `q`; Theorem 2.1 exploits a divisor `s|q`.

Theorem 2.1 states, for dyadic arbitrary `l2` coefficients, a relative factor
`M^{-1/2}s^{1/2} + q^{-1/4}s^{1/4} + N^{-1/2}q^{1/4}s^{-1/4}`.

Map into the G59 pre-`a^theta` Poisson stage at `nu=3/10`: internal modulus `q=c=x^(11/20)`, known divisor `s=s0=x^(1/4)`, lengths `M=x^(7/20)`, `N=x^(1/4)`. The three relative exponents are `-1/20, -3/40, -1/20`, hence the theorem gives `x^(-1/20+o(1))`.

G59 proved that a theorem used pointwise in the moving internal modulus needs `x^(-1/5+o(1))` after restoring all outer factors. MQW therefore changes the optimistic bound to `W_off << x^(3/2+o(1))`, while the required target is `x^(27/20-o(1))`; the remaining fixed-power gap is `x^(3/20+o(1))`. This is a genuine improvement over G59’s best Pascadi `x^-1/60`, but not a closure theorem. Exact fraction arithmetic is in `mqw_exponent_audit.txt`.

Theorem 1.1 is weaker in this exact unequal-length geometry: with `(M,N)=(x^(1/4),x^(7/20))` its three relative exponents are `-1/30,-1/40,-23/1280`, so the dominant saving is only `x^-23/1280`.

**Disposition:** strongest newly found direct insertion; **reject closure** because it remains pointwise in `c` and the outer moving-modulus sum costs a fixed power.

### 2.2 Thomas Wright, arXiv:2604.25177v2 (7 Aug 2026)

Primary source: *Trilinear Kloosterman fractions I: partially fixed moduli and unbalanced convolutions*. Corollary 2.2 gives an `L^1` modulus-average AP discrepancy with arbitrary logarithmic saving for a two-sequence convolution, one sequence Siegel–Walfisz. Its current v2 conditions include:
- `(i)` `N <= Q^(-33/28) X^(17/28-eps)`, `|a|<=X/12`;
- `(ii)` `N <= X^(7/90-eps)`, `Q<=X^(45/89-eps)`, `|a|<=X/12`;
- `(iii)` `N <= X^(101/630-eps)`, `Q<=X^(45/89-eps)`, but only tiny `a`.

At `Q=X^(1/2)`, branch (i) forces `N<=X^(1/56-o(1))`; branch (ii) allows only `N<=X^(7/90-o(1))`. Thus it cannot take even the smallest factor `X^0.18` in the G63 long-Lambda survivor, much less a quarter factor in symmetric F4. Any `2+2` grouping is still worse.

There are two independent interface failures. Route006 uses the common target `n ≡ N_target (mod k)` with `N_target~X` and moving endpoint `Y_k=N_target-alpha k`; replacing the target by a least residue would make the residue depend on `k`, whereas Wright’s theorem uses one common integer `a` through the whole modulus sum. Moreover Route006 has the reflected coefficient `mu(N_target-n) log(k/(N_target-n))`, and Route050 has a binary signed Möbius kernel; neither is a convolution with one independent Siegel–Walfisz factor.

**Disposition:** closest new final-AP-discrepancy architecture, but **reject closure** by exponent, residue, and coefficient mismatches.

### 2.3 Zhiyuan Yang, arXiv:2608.13299 (13 Aug 2026)

Primary source: convolution-type Bombieri–Vinogradov with well-factorable weights. Theorems 1.1/1.2 give arbitrary-log savings for an `l*p` convolution with well-factorable modulus weights, with level functions reaching at least `4/7` (and `3/5` for an upper-bound sieve variant). The source’s constants depend on a fixed integer residue `a`.

**Mismatch:** a literal balanced-semiprime modulus indicator is not supplied as a well-factorable weight; the coefficient is `l*p`, not localized F4 or Route050; and there is no theorem uniform in the growing Goldbach target residue. **Reject closure.**

### 2.4 Grimmelt–Merikoski, arXiv:2508.17979v2 (2025)

Theorem 1.3 gives factorable arithmetic-progression distribution for `d_2`, averaged over a small squarefree factor `u`, with conditions at its `X^(2/3)` frontier including `s^3 U^6<X^(2-eps)`, `r<=X^(1/3-eps)`, `U>X^eps`, and `r^12 s^9 U^6<X^(8-eps)`. The paper notes that a full maximum over residue classes would require more work.

**Mismatch:** only binary divisor weight, small-factor/almost-all-modulus averaging, wrong coefficient and modulus geometry for the localized F4/Route050 root endpoint. **Reject.**

### 2.5 Lau, arXiv:2509.07556 (2025), and Grimmelt–Merikoski, arXiv:2404.08502 (2024)

Lau proves smoothed shifted convolutions `d_k(n)d(n+h)` with power saving over long shift ranges, using determinant-equation/Kloosterman machinery related to Grimmelt–Merikoski 2024. This is structurally relevant to a future pre-Cauchy fixed-reflection attack.

**Mismatch:** the shifted factor is a divisor weight, not a prime/von-Mangoldt or the complementary Möbius derivative; there is no theorem for the fixed Goldbach prime–ternary-divisor correlation or the Route050 equation `AR+kh=N`. **Reject as black box.**

### 2.6 Parry, arXiv:2404.04749 / 2026 publication

Reconfirmed from the primary abstract: `d_4` reaches exponent `4/7` only when averaging over the residue `a mod q`. It is also a complete `d_4` result rather than a localized F4 cell. **Reject exactly as G62 did.**

### 2.7 Zhong–Zhang, arXiv:2505.10341 (2025)

Pointwise divisor distribution beyond classical barriers is for prime-power moduli and `d_2`; a rough balanced semiprime `pr` is outside the modulus class. **Reject.**

### 2.8 Banks–Shparlinski, arXiv:2506.08787 / QJM 2026

The primary abstract emphasizes that their multiple-Möbius results are ternary-Goldbach analogues while the binary versions remain out of reach. This agrees with Route050’s theorem-level mismatch: the endpoint is a fixed-target binary additive equation between multiplicative products. **Reject direct closure.**

## 3. Adversarial false positive: withdrawn 2026 paper

Anji Dong–Nicolas Robles–Dirk Zeindler, arXiv:2601.00292v2, *Bilinear forms with Kloosterman fractions and applications*, looks on its v1 abstract like a stronger Bettin–Chandee input. The current arXiv record is withdrawn. Its comment states that an omitted `L^2` factor changes `L^5` to `L^7`; the rest of the argument no longer gives the claimed improved bound. It is therefore not admissible evidence and is excluded from the ranking.

## 4. Negative targeted searches

Targeted 2024–2026 searches for a fixed-shift prime/`Lambda`–`d_3` theorem, a binary fixed-target Möbius additive theorem, and a true-order balanced-semiprime character large sieve found no newer primary theorem matching the exact endpoint. Search results continued to return the older Matomäki–Radziwiłł–Tao *almost-all shifts* theorem and Fouvry–Kowalski–Michel ternary-divisor AP results, neither of which has the fixed-target Goldbach interface. This is a negative search report, not a novelty claim.

## 5. Provisional ranking and endpoint status

1. MQW Theorem 2.1 — exact G59 insertion and best new numerical local gain; fixed-power shortfall remains.
2. Wright Corollary 2.2 / Theorem 2.3 — strongest new result closest to final L1 AP-convolution language; factor lengths, common-residue geometry, and reflected coefficients fail.
3. Yang Theorems 1.1/1.2 — arbitrary-log convolution BV but well-factorable-modulus/fixed-residue/coefficient mismatch.
4. Grimmelt–Merikoski Theorem 1.3 — strong fixed-residue divisor AP with special factor averaging, but `d_2`/wrong geometry.
5. Lau shifted-divisor machinery — useful architecture, wrong shifted arithmetic weight.
6. Parry `d_4` — right divisor complexity but fatal residue average and no localization.

**Provisional answer: no published 2024–2026 theorem screened here closes the Goldbach root endpoint.**

## 6. Finalization

- RESULT.md SHA-256: `3b7dcf38be5bf5d69f29227fcc1d9b105da421e26ab94582f540bc2b090463cc`.
- LWS `child-complete` returned durable task status `completed`, generation 1, protocol revision 4, with that SHA-256 completion reference.
- Final output directory contains only `TRACE.md`, `RESULT.md`, and `mqw_exponent_audit.txt`.
- No Lean/lake. No push.
