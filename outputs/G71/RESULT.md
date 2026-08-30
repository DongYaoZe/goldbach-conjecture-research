# G71 RESULT — fresh 2024–2026 theorem hunt finds one stronger missed Kloosterman input, but no endpoint closure

Date: 2026-08-29  
Durable child: `goldbach-g71-260829`  
Logical session: `s_8f0505829646ccb824b5117e`

## Executive verdict

**NO: no published/current 2024–2026 theorem found in this hostile search closes the Goldbach root endpoint.**

The search did find a genuine missed improvement to the local analytic input used in G59:

> Milićević–Qin–Wu, arXiv:2511.07550v1, Theorem 2.1, applies directly to the pre-`a^theta` Kloosterman bilinear form in the favorable G59 reduction and improves the best previously recorded fixed-internal-modulus relative saving from `x^(-1/60+o(1))` to **`x^(-1/20+o(1))`**.

This is real progress in the local exponent ledger, but it still does not survive the outer moving-modulus normalization. G59 showed that a theorem used pointwise in the internal modulus must save `x^(-1/5+o(1))`. With MQW the restored bound is

`W_off << x^(3/2+o(1))`,

while the required internal target is

`W_4 << x^(27/20-o(1))`.

The remaining fixed-power gap is therefore **`x^(3/20+o(1))`**.

So G59's structural diagnosis survives: a pointwise fixed-modulus theorem is not enough. One needs a theorem retaining cancellation across the specific moving family `c=n_1 s_0`, or a pre-Cauchy/recombination argument that avoids paying that family absolutely.

A second important current candidate, Thomas Wright's August-2026 revision of *Trilinear Kloosterman fractions I*, is much closer to the final AP-discrepancy language: it proves arbitrary-log `L^1` modulus-average bounds for unbalanced convolutions beyond the square-root level. It nevertheless misses the Goldbach survivor in three independent ways: its short convolution factor is far too short, it uses one common integer residue `a` rather than the Route006 modulus-dependent representative of the large Goldbach target, and it has no reflected `mu(N-n)` / Route050 binary Möbius kernel.

A superficially stronger January-2026 Kloosterman-fraction preprint by Dong–Robles–Zeindler is withdrawn; the authors state that a missing `L^2` factor destroys the claimed improved bound. It must not be used.

**Goldbach remains open.**

---

## 1. Exact endpoint interface being hunted

The mandatory G59/G62/G63 and Routes026/027/042/043/046/048/049/050 reduce the useful literature target to one of three narrow interfaces.

### 1.1 Localized F4 / `2+2` endpoint

A safe sufficient local theorem would control localized four-effective-factor coefficients with

- `n_i = x^(1/4+o(1))`,
- `q=pr=x^(1/2+o(1))`,
- `p,r=x^(1/4+o(1))`,

for the specified Goldbach residue, with aggregate error `o(x/log^2 x)` after the actual outer weights. Generic complete `d_4`, generic character large sieve, or residue-averaged `d_4` is insufficient.

### 1.2 Stable-tail / long-`Lambda` endpoint

After exact cross-layer recombination the pure stable tail is `-Lambda*H^3`, but a relative-open bare-AP survivor remains near

`(a,b_1,b_2,b_3)=(0.18,0.18,0.32,0.32)`.

The actual Route006 problem is harder because it carries the reflected factor

`mu(N-n) log(k/(N-n))`

and a moving endpoint.

### 1.3 Route050 non-circular endpoint

After the positive-`m` cross-`j` cancellations, the first `Omega=4` survivor is a binary fixed-target Möbius kernel of schematic form

`sum_A c_U(A) sum_R beta_4(R) log(R) K_{N,alpha}(N-AR)`,

or physically `AR+kh=N`. A theorem for a ternary additive average, or for a standard independent convolution, does not automatically control this object.

These distinctions drive every rejection below.

---

## 2. Rank 1 — Milićević–Qin–Wu 2025: a real missed improvement, still not enough

Source: D. Milićević, X. Qin, X. Wu, *Bilinear forms with Kloosterman sums and moments of twisted L-functions*, arXiv:2511.07550v1 (10 Nov 2025).

### 2.1 Theorem 2.1

For `s|q` and arbitrary dyadic `l^2` coefficient sequences, Theorem 2.1 gives, relative to the normalized Weil/trivial scale, the factor

`M^(-1/2)s^(1/2) + q^(-1/4)s^(1/4) + N^(-1/2)q^(1/4)s^(-1/4)`.

The relevant phase multiplier must be coprime to `q`; G59 already isolated the rough/gcd exceptional sets and, for the strongest hostile test, granted exactly this favorable unit reduction.

### 2.2 Exact G59 map

At the only relevant `nu=3/10` pre-`a^theta` insertion, G59 obtained

- internal modulus `q_int=c ~ x^(11/20)`,
- known divisor `s_0 ~ x^(1/4)`,
- Kloosterman lengths `M_K ~ x^(7/20)` and `N_K ~ x^(1/4)`.

Set `q=x^(11/20)`, `s=s_0=x^(1/4)`, `M=x^(7/20)`, `N=x^(1/4)` in Theorem 2.1. The three relative exponents are

`-1/20, -3/40, -1/20`.

Hence the theorem gives the relative saving

**`x^(-1/20+o(1))`.**

The choice `s=s_0` is also optimal among the evident divisor scales. Using the complementary `x^(3/10)` factor worsens the maximum term to `x^(-1/40)`; `s=1` or `s=q` loses a power saving. The continuous minimax of the three displayed exponents is attained at divisor exponent `1/4`, exactly the available `s_0`.

### 2.3 Restore the outer factors

G59's exact ledger gives, for a pointwise fixed-internal-modulus relative gain `x^(-delta)`,

`W_off << x^(31/20-delta+o(1))`,

whereas the target is `x^(27/20)`. Thus one needs `delta>1/5`.

MQW has `delta=1/20`, so

`W_off << x^(31/20-1/20+o(1)) = x^(3/2+o(1))`,

and the remaining exponent gap is

`3/2 - 27/20 = 3/20`.

This improves G59's Pascadi gap `11/60` to **`3/20`**, but does not close the power barrier.

### 2.4 Theorem 1.1 is weaker in this exact geometry

MQW Theorem 1.1 is uniform for arbitrary modulus `q`, under

- `1 <= M <= N q^(1/4)`,
- `M^(7/5) N < q^(3/2)`,
- `MN <= q^(5/4)`,

and has relative factor

`M^(-1/2)q^(1/6) + M^(-3/25)N^(-3/10)q^(1/5) + (MN)^(-3/16)q^(11/64)`.

With the favorable orientation `(M,N)=(x^(1/4),x^(7/20))`, the three exponents are

`-1/30, -1/40, -23/1280`,

so the dominant saving is only `x^(-23/1280)`. The factor-sensitive Theorem 2.1 is strictly better for the actual G59 geometry.

### Verdict on MQW

**Closest genuinely missed theorem and a valid local improvement. No endpoint closure.** The surviving obstruction is the uncoupled moving `c` family, not merely Ramanujan/exceptional-spectrum loss.

---

## 3. Rank 2 — Wright 2026: closest new final-discrepancy theorem, but three fatal mismatches

Source: Thomas Wright, *Trilinear Kloosterman fractions I: partially fixed moduli and unbalanced convolutions*, arXiv:2604.25177v2 (7 Aug 2026).

Wright's Corollary 2.2 controls the `L^1` modulus average of the centered AP discrepancy for a two-sequence convolution with divisor-bounded coefficients and one Siegel–Walfisz sequence, with arbitrary logarithmic saving. The current v2 parameter alternatives include:

- branch (i): `N <= Q^(-33/28) X^(17/28-eps)` and `1<=|a|<=X/12`;
- branch (ii): `N <= X^(7/90-eps)`, `Q <= X^(45/89-eps)`, and `1<=|a|<=X/12`;
- branch (iii): `N <= X^(101/630-eps)`, `Q <= X^(45/89-eps)`, but with only a tiny allowed residue.

### 3.1 Factor-length mismatch

At exact root scale `Q=X^(1/2)`, branch (i) gives

`N <= X^(-33/56+17/28-eps) = X^(1/56-eps)`.

Branch (ii) permits only

`N <= X^(7/90-eps) ≈ X^0.0778`.

This is far below every critical survivor now on the parent line:

- symmetric F4: smallest displayed factor `X^(1/4)`;
- G63 long-`Lambda` witness: smallest factor `X^0.18`;
- G59 `j=2` endpoint: natural factors `X^0.2` and `X^0.3`.

No regrouping helps: a `2+2` pair is near `X^(1/2)`, and attaching factors only lengthens the short side.

### 3.2 Goldbach residue mismatch

Route006 requires, for every fixed large even target `N_0`, the progression

`n ≡ N_0 (mod k)`

for a whole moving modulus family `k`, with moving endpoint `Y_k=N_0-alpha k`. Wright's theorem uses one common integer `a` in the whole `q`-average and assumes `|a|<=X/12` (Theorem 2.3 reaches `X/3`).

The Goldbach target is of order `X`, so it does not satisfy that size restriction. Replacing `N_0` by its least residue modulo each `k` does not repair the theorem interface, because the representative then depends on `k`, whereas Wright requires one common `a` across the modulus family.

### 3.3 Reflected-coefficient mismatch

Even disregarding the first two failures, Route006 carries

`mu(N_0-n) log(k/(N_0-n))`,

which depends jointly on the prime-side integer and the Goldbach target. Route050 is still more specialized: its surviving weight is a binary Möbius convolution/kernel. Neither is represented by one independent Siegel–Walfisz coefficient sequence.

### Verdict on Wright

**Very close architecture, not a usable endpoint theorem.** It shows that partially-fixed-denominator Kloosterman-fraction technology is moving in a relevant direction, but the present exponent window and residue/coefficient interface are much too restrictive.

---

## 4. Rank 3 — Yang 2026: arbitrary-log convolution BV, wrong modulus weight and residue interface

Source: Zhiyuan Yang, arXiv:2608.13299 (13 Aug 2026), *Convolution-type Bombieri-Vinogradov theorem with well-factorable Weights, and its applications*.

Theorems 1.1/1.2 give arbitrary logarithmic saving for a convolution of an `l`-variable with a prime, against well-factorable modulus weights; the stated level functions reach at least `4/7`, and an upper-bound linear-sieve variant reaches at least `3/5` in the advertised range.

This does not give the required black box:

1. the literal balanced-semiprime indicator `q=pr`, `p,r~x^(1/4)`, is not supplied as a well-factorable weight of the needed type;
2. the coefficient is an `l*p` convolution, not localized F4, not the entire `Lambda*H^3` long region, and not Route050's binary Möbius kernel;
3. the formulation is in a fixed-integer-residue regime, not a theorem uniform in the growing Goldbach target/residue geometry.

**Reject direct closure.** It remains a useful comparison theorem if a future reorganization first manufactures a genuinely well-factorable modulus weight.

---

## 5. Rank 4 — Grimmelt–Merikoski 2025: strong fixed-residue `d_2` AP distribution, wrong complexity

Source: J. Grimmelt and J. Merikoski, arXiv:2508.17979v2, *The divisor function along arithmetic progressions and binary cubic polynomials*.

Theorem 1.3 provides a factorable AP theorem for the ordinary divisor function with an average over a small squarefree factor `u`. At the `X^(2/3)` frontier its power-saving conditions include

- `s^3 U^6 < X^(2-eps)`,
- `r <= X^(1/3-eps)`,
- `U > X^eps`,
- `r^12 s^9 U^6 < X^(8-eps)`.

This is genuinely strong and the residue can be fixed in the theorem's stated regime. But it estimates `d_2`, and its gain uses an additional factor average/almost-all-modulus structure near a different exponent geometry. It does not yield a localized `d_2*d_2` F4 endpoint theorem, a balanced-semiprime character theorem, or the Route050 reflected kernel.

**Reject.**

---

## 6. Rank 5 — recent shifted-divisor technology: structurally suggestive, wrong shifted weight

Two relevant primary sources are:

- Grimmelt–Merikoski, arXiv:2404.08502, *Twisted correlations of the divisor function via discrete averages of SL2 Poincaré series*;
- Cheuk Fung Lau, arXiv:2509.07556, *Smoothed Shifted Convolutions of Generalised Divisor Functions*.

Lau proves power-saving asymptotics for smoothed shifted convolutions `d_k(n)d(n+h)` over long shift ranges, using determinant/Kloosterman technology related to the 2024 paper. This is one of the closest methodological templates to a future pre-Cauchy treatment of a fixed-reflection product equation.

But the Goldbach endpoint does not have `d_2` on the shifted side. The missing objects are a prime/`Lambda`–ternary-divisor centered correlation or, better, Route050's signed Möbius derivative/kernel. No theorem label in these papers supplies that substitution.

**Reject as an existing black box; retain as a methodological lead.**

---

## 7. Other candidates explicitly rejected

### 7.1 Parry `d_4`

Tomos Parry, arXiv:2404.04749 / 2026 publication, raises the `d_4` exponent of distribution to `4/7` **when averaging over the residue `a mod q`**. This fails the distinguished Goldbach residue requirement and treats complete `d_4`, not the localized F4 coefficient. No change from G62.

### 7.2 Zhong–Zhang prime-power moduli

Zhong–Zhang, arXiv:2505.10341, obtains pointwise divisor AP results beyond classical barriers for prime-power moduli. A rough balanced semiprime `pr` is not a prime power, and the coefficient is `d_2`. Reject.

### 7.3 Banks–Shparlinski multiple Möbius sums

Banks–Shparlinski, arXiv:2506.08787 / QJM 2026, prove nontrivial multiple-Möbius estimates in ternary-type additive geometries. Their primary abstract explicitly says the binary analogues remain out of reach. Route050's `AR+kh=N` endpoint is binary after either multiplicative product is collapsed. Reject direct use.

### 7.4 Pascadi / Blomer–Pascadi

These remain valid and important, but G59 already audited their exact insertion. In the G59 geometry they give weaker pointwise gains than MQW Theorem 2.1. MQW therefore supersedes the **local numerical best bound** in the G59 comparison, not the structural conclusion.

---

## 8. Withdrawn false positive — Dong–Robles–Zeindler 2026

Source: Anji Dong, Nicolas Robles, Dirk Zeindler, arXiv:2601.00292v2, *Bilinear forms with Kloosterman fractions and applications*.

The v1 abstract advertises an improved balanced Kloosterman-fraction bound and would look highly relevant. The current arXiv record is explicitly **withdrawn**. The authors state that they missed a factor `L^2` in equation (2.53), changing `L^5` to `L^7`; after correction, the argument no longer gives the claimed improved bound.

Therefore this paper must not be cited as an available stronger theorem. This was a useful adversarial check because a search based only on titles or old abstract snippets can produce a false positive.

---

## 9. Ranked closest interfaces

| Rank | Primary result | What matches | Exact fatal mismatch |
|---|---|---|---|
| 1 | MQW 2025, Thm 2.1 | exact G59 pre-`a^theta` Kloosterman insertion; arbitrary coefficients; known divisor of modulus | `x^-1/20` vs required `x^-1/5`; no coupled moving-`c` average |
| 2 | Wright 2026 v2, Cor. 2.2 / Thm 2.3 | final `L^1` AP discrepancy; arbitrary log saving; beyond root for unbalanced convolution | short side `<=X^(7/90)` (root branch about `X^(1/56)`), common small `a`, no reflected Möbius coefficient |
| 3 | Yang 2026, Thms 1.1/1.2 | convolution BV with arbitrary log saving | well-factorable modulus weight, fixed-residue regime, wrong coefficient class |
| 4 | Grimmelt–Merikoski 2025, Thm 1.3 | fixed-residue factorable divisor AP estimate | `d_2`, small-factor average, wrong root/F4 geometry |
| 5 | Lau 2025 shifted convolution | fixed-shift determinant/Kloosterman machinery | shifted `d_2`, not prime/`Lambda` or Möbius kernel |
| 6 | Parry `d_4` | right divisor complexity and beyond-root exponent | averages residue; complete `d_4`; wrong localization/modulus interface |

The withdrawn Dong–Robles–Zeindler preprint is excluded from the valid ranking.

---

## 10. What changed relative to the parent mainline

One quantitative line should be updated:

**Best currently found direct fixed-`c` gain in the exact G59 geometry: `x^(-1/20+o(1))` from MQW Theorem 2.1, not `x^(-1/60+o(1))`.**

Correspondingly, the pointwise-internal-modulus power gap shrinks from `11/60` to **`3/20`**.

This does not improve the already-valid complete-cell logarithmic estimate, because the direct insertion still fails the internal `W_4` target by a fixed power. It therefore cannot be appended as a new cell-level saving without a moving-modulus theorem.

The qualitative research target is sharpened rather than changed:

1. **Moving-modulus Kloosterman target.** Couple the family `c=n_1s_0` at the G59 pre-Cauchy stage. A pointwise theorem, even MQW, still pays the full outer family.
2. **Unbalanced-convolution target.** Wright shows a viable route to arbitrary-log AP discrepancy if a genuinely short Siegel–Walfisz factor exists. To touch the known long-`Lambda` survivor, a future theorem would have to push the short side from `7/90≈0.0778` at root scale to at least about `0.18`, and simultaneously solve the Goldbach-residue/reflected-weight problem.
3. **Binary fixed-reflection target.** Route050 remains the least circular exact endpoint: a fixed-target additive theorem for two structured multiplicative products, preserving `mu*mu` and complementary-divisor Möbius signs. Current multiple-Möbius literature is ternary, not binary.

---

## 11. Explicit yes/no answers

- Did the fresh search find a previously missed current theorem with a genuinely closer interface? **YES — MQW Theorem 2.1.**
- Does it improve the local exponent ledger? **YES — `x^-1/60` becomes `x^-1/20` in the exact G59 fixed-`c` geometry.**
- Does it close G59's pre-`a^theta` endpoint after all outer factors? **NO — fixed power gap `x^(3/20+o(1))` remains.**
- Does Wright 2026 close the localized F4 or long-`Lambda` root endpoint? **NO — its short-factor range is far too small, and the Goldbach residue/reflected coefficient do not match.**
- Does any screened complete `d_4` theorem close the endpoint? **NO — residue averaging/localization/error interfaces fail.**
- Did a new true-order balanced-semiprime character large sieve beating the Route027 family-size barrier turn up? **NO.**
- Did a fixed-target prime–`d_3` or binary Möbius shifted theorem matching Route048/050 turn up? **NO.**
- Is the January-2026 Dong–Robles–Zeindler claimed improvement usable? **NO — withdrawn after a missing-factor error.**
- Is Goldbach proved by this search? **NO.**

---

## 12. Primary-source provenance and reproducibility

Primary literature checked in the fresh search includes:

- Milićević–Qin–Wu, arXiv:2511.07550v1 — Theorems 1.1, 2.1, 2.2.
- Thomas Wright, arXiv:2604.25177v2 — Theorem 2.1, Corollary 2.2, Theorem 2.3.
- Zhiyuan Yang, arXiv:2608.13299 — Theorems 1.1/1.2 and defining convolution estimates.
- Grimmelt–Merikoski, arXiv:2508.17979v2 — Theorems 1.1, 1.3, 1.4.
- Grimmelt–Merikoski, arXiv:2404.08502.
- Cheuk Fung Lau, arXiv:2509.07556 — Theorems 1.1/1.2.
- Tomos Parry, arXiv:2404.04749 / 2026 publication.
- Zhong–Zhang, arXiv:2505.10341.
- Banks–Shparlinski, arXiv:2506.08787 / QJM 2026.
- Dong–Robles–Zeindler, arXiv:2601.00292v2 — withdrawn; explicitly excluded as a valid improvement.
- Pascadi arXiv:2511.08445v2 and Blomer–Pascadi arXiv:2607.24311, cross-checked against G59 rather than re-promoted as discoveries.

Task-local files:

- `outputs/G71/TRACE.md`
- `outputs/G71/RESULT.md`
- `outputs/G71/mqw_exponent_audit.txt`

No Lean/lake command was run. No push was performed.
