# G29 RESULT — Lean-oriented Goldbach formalization specification only

## Status and scope

- **Overall status: `open`.** This task does **not** prove the binary Goldbach conjecture. It specifies a formalization architecture, proves/isolates elementary interfaces, and exposes the genuinely open analytic nodes.
- **Compilation status:** no Lean/Lake/local formalization command was run. The snippets below are Lean-oriented specifications/pseudocode, not compile-certified source.
- **Write scope respected:** only `outputs/G29/` was written.
- **Upstream API snapshot:** current mathlib documentation checked on 2026-08-28; relevant declarations exist for `Nat.Prime`, `Even`, `Nat.primeFactors`, `ArithmeticFunction.vonMangoldt`, `HasProd`/`Multipliable`/`tprod`, and Dirichlet L-series.

## 1. Core propositions

### 1.1 Prime and even

**[`literature`]** Reuse mathlib's predicates rather than redefining them:

```lean
-- intended imports include Nat prime/parity files
abbrev IsPrime (n : ℕ) : Prop := Nat.Prime n
abbrev IsEven  (n : ℕ) : Prop := Even n
```

Useful current API includes `Nat.Prime`, its decidability instance, `Nat.Prime.even_iff`, and `Nat.even_iff : Even n ↔ n % 2 = 0`.

A project-local theorem should pin the arithmetic interpretation without making downstream code depend on a particular normal form:

```lean
lemma isEven_iff_mod_two_eq_zero (n : ℕ) : IsEven n ↔ n % 2 = 0 := ...
```

### 1.2 Goldbach

**[`proved_lemma`]** Recommended definitions:

```lean
def GoldbachRep (N : ℕ) : Prop :=
  ∃ p q : ℕ, Nat.Prime p ∧ Nat.Prime q ∧ p + q = N

def GoldbachAt (N : ℕ) : Prop :=
  4 ≤ N ∧ Even N → GoldbachRep N

def StrongGoldbach : Prop :=
  ∀ N : ℕ, GoldbachAt N
```

Equivalent bounded-witness form, often easier for finite checking:

```lean
def GoldbachRepBounded (N : ℕ) : Prop :=
  ∃ p ≤ N, Nat.Prime p ∧ Nat.Prime (N - p)
```

For `N ≥ 4`, `GoldbachRep N ↔ GoldbachRepBounded N`: from `p+q=N`, clearly `p≤N` and `q=N-p`; conversely set `q=N-p` and use the bound to remove truncation ambiguity.

## 2. Finite-reduction interfaces

### 2.1 Pure logical stitching

**[`proved_lemma`]**

```lean
def GoldbachUpTo (B : ℕ) : Prop :=
  ∀ N : ℕ, 4 ≤ N → N ≤ B → Even N → GoldbachRep N

def GoldbachAbove (B : ℕ) : Prop :=
  ∀ N : ℕ, B < N → Even N → GoldbachRep N

theorem strongGoldbach_of_upTo_of_above (B : ℕ)
    (hfin : GoldbachUpTo B) (hinf : GoldbachAbove B) :
    StrongGoldbach := by
  -- For an even N≥4, split on N≤B versus B<N.
  ...
```

This theorem is logically trivial but should be the **only** place where a finite computation and an infinite analytic argument are stitched together.

### 2.2 Finite search object

**[`proved_lemma`]** Define a finite prime-pair count over `Finset.range (N+1)`:

```lean
def primePairWeightlessCount (N : ℕ) : ℕ :=
  ((Finset.range (N+1)).filter
    (fun p => Nat.Prime p ∧ Nat.Prime (N-p))).card

lemma goldbachRep_iff_primePairCount_pos (N : ℕ) :
  GoldbachRep N ↔ 0 < primePairWeightlessCount N := ...
```

This is a good soundness target for any external certificate checker.

### 2.3 Certificate trust boundary

**[`open`]** The literature verification to `4·10^18` is not automatically a Lean-kernel theorem. A rigorous formal project must choose one of these interfaces:

1. **Chunked witness certificate:** for every even `N` in a chunk, store or reconstruct a prime `p` with `N-p` prime; prove a checker sound.
2. **Verified interval algorithm:** formalize a segmented-sieve/search checker and verify compact chunk certificates.
3. **Axiomatized literature import:** shortest but adds a non-kernel trust assumption; unsuitable for a fully formal proof claim.

Do **not** pretend that citing a paper makes `GoldbachUpTo (4*10^18)` a kernel-checked proposition.

**[`literature`]** Tomás Oliveira e Silva, Siegfried Herzog, Silvio Pardi verified every even integer `≤4·10^18` computationally. Exact citation is in §8 below.

## 3. Singular series: definitions chosen for formalization

The classical binary Goldbach singular series for even `N` is

`𝔖(N) = 2 C₂ ∏_{p|N, p>2} (p-1)/(p-2)`,  
`C₂ = ∏_{p>2 prime} (1 - 1/(p-1)^2)`.

### 3.1 Closed-form definition

**[`proved_lemma`]** This is the recommended *definition* for the project because only the constant is an infinite product; the `N`-dependent correction is finite via `Nat.primeFactors`:

```lean
def twinPrimeConstant : ℝ :=
  ∏' p : ℕ,
    if Nat.Prime p ∧ 2 < p then
      (1 - 1 / (((p : ℝ) - 1)^2))
    else 1

def goldbachCorrection (N : ℕ) : ℝ :=
  ∏ p in N.primeFactors.filter (fun p => 2 < p),
    (((p : ℝ) - 1) / ((p : ℝ) - 2))

def goldbachSingularSeries (N : ℕ) : ℝ :=
  if Even N then 2 * twinPrimeConstant * goldbachCorrection N else 0
```

### 3.2 Local-density formulation

For a prime `p`, let

`ν_p(N)=1` if `p|N`, and `ν_p(N)=2` otherwise,

and define

`σ_p(N)= p(p-ν_p(N))/(p-1)^2`.

The combinatorial meaning is that `ν_p(N)` is the number of residues `a mod p` for which `a(N-a)≡0 mod p`: the bad residues are `0` and `N`, which coincide iff `p|N`.

**[`proved_lemma`] Local factor cases.** For prime `p`:

- if `p|N`, `σ_p(N)=p/(p-1)`;
- if `p∤N`, `σ_p(N)=p(p-2)/(p-1)^2 = 1-1/(p-1)^2`;
- at `p=2`, `σ_2(N)=2` when `N` is even and `σ_2(N)=0` when `N` is odd.

The proof is direct substitution. The parity case is especially important: it prevents accidentally assigning a positive singular series to odd targets.

### 3.3 Exact finite factorization

For a cutoff `z≥2`, let

`𝔖_z(N)=∏_{p≤z, p prime} σ_p(N)` and  
`C₂(z)=∏_{2<p≤z, p prime}(1-1/(p-1)^2)`.

**[`proved_lemma`]** For even `N`:

`𝔖_z(N)=2 C₂(z) ∏_{p≤z, p|N, p>2}(p-1)/(p-2)`.

Reason: for an odd prime divisor `p|N`, the ratio between the divisibility factor `p/(p-1)` and the generic factor `p(p-2)/(p-1)^2` is exactly `(p-1)/(p-2)`; all nondividing odd primes remain in `C₂(z)`. A small exact-rational Python check was performed only as a sign/parity sanity test; it is not used as proof.

### 3.4 Convergence and positivity of `C₂`

**[`proved_lemma`]** Mathematical proof specification:

Set

`u_p = -1/(p-1)^2` for prime `p>2`, and `u_p=0` otherwise.

1. `∑ |u_p|` converges, since termwise it is bounded by the convergent shifted `p`-series `∑_{n≥3}1/(n-1)^2`.
2. For every prime `p>2`, `-1<u_p<0`, hence `1+u_p>0`.
3. Absolute summability gives summability of `log(1+u_p)` via current mathlib's `Real.summable_log_one_add_of_summable` (or equivalently a standard infinite-product theorem).
4. `Real.hasProd_of_hasSum_log` identifies the product with `exp(∑ log(1+u_p))`, which is strictly positive.

Therefore `0 < C₂`.

Lean-facing API checked: `Real.summable_log_one_add_of_summable`, `Real.hasProd_of_hasSum_log`, `Real.multipliable_of_summable_log`, `tprod_one_add_ne_zero_of_summable`.

### 3.5 Uniform floor

**[`proved_lemma`]** For every even `N≥4`, every odd-prime correction factor satisfies

`(p-1)/(p-2) > 1`.

Hence

`goldbachSingularSeries N ≥ 2*C₂ > 0`.

This is a **pointwise uniform floor**. No averaging in `N` occurs here.

## 4. Von Mangoldt weighted bridge

Reuse mathlib's `ArithmeticFunction.vonMangoldt` (`Λ`). Current API includes `vonMangoldt_apply_prime`, `vonMangoldt_ne_zero_iff`, `vonMangoldt_nonneg`, and `vonMangoldt_le_log`.

Define finite sums

`RΛ(N)=∑_{m=0}^N Λ(m)Λ(N-m)`

and

`Rpp(N)=∑_{m=0}^N 1_{Prime(m)∧Prime(N-m)} log(m)log(N-m)`.

Let `Epp(N)` be the complementary finite sum, i.e. the contribution where at least one positive-Λ argument is a higher prime power rather than a prime.

### 4.1 Exact decomposition

**[`proved_lemma`]**

`RΛ(N)=Rpp(N)+Epp(N)`, with `Rpp(N)≥0` and `Epp(N)≥0`.

This follows from partitioning the finite index set according to whether both arguments are prime and using nonnegativity of Λ.

### 4.2 Positivity-to-Goldbach bridge

**[`proved_lemma`]**

`RΛ(N) > Epp(N)  ->  GoldbachRep N`.

Proof: the decomposition gives `Rpp(N)>0`. It is a finite sum of nonnegative terms, so at least one term is positive; by construction that term has both arguments prime, yielding a Goldbach representation.

This lemma is the safe way to prevent a false proof caused by confusing “prime powers” with “primes”.

### 4.3 Coarse elementary contamination bound

**[`proved_lemma`]** A deliberately nonoptimized bound is enough for a specification. For `N≥4`, every higher prime power `p^k≤N` has `k≥2`, `p≤√N`, and `k≤⌊log₂ N⌋`. Thus the number of higher prime powers up to `N` is at most

`⌊√N⌋ · ⌊log₂ N⌋`.

Every contamination pair has a higher prime power in at least one coordinate, so there are at most twice that many candidate indices. Using `Λ(n)≤log N` for `1≤n≤N`, one gets

`Epp(N) ≤ 2 ⌊√N⌋ ⌊log₂ N⌋ (log N)^2`.

Thus `Epp(N)=O(√N log^3 N)`, which is negligible compared with any uniform positive multiple of `N` for sufficiently large `N`. Exact integer-safe constants can be frozen only after the eventual analytic threshold is known.

## 5. Exact circle-method identity

Define `e(x)=exp(2π i x)` and the finite exponential sum

`S_N(α)=∑_{m=0}^N Λ(m)e(αm)`.

### 5.1 Unit-interval orthogonality

**[`proved_lemma`]** For integer `k`,

`∫_0^1 e(kα) dα = 1` if `k=0`, and `0` otherwise.

This is elementary complex integration/Fourier orthogonality.

### 5.2 Convolution identity

**[`proved_lemma`]** Expanding a finite square and interchanging only finite sums with the integral gives

`RΛ(N) = ∫_0^1 S_N(α)^2 e(-Nα) dα`.

No convergence issue is hidden here because `S_N` is finite.

A Lean implementation may use an integral over `[0,1]⊂ℝ`; no quotient-circle formalism is required initially.

## 6. Major/minor-arc dependency graph

The analytic layer should be represented as explicit theorem interfaces, not as opaque prose.

```text
F0  Nat.Prime / Even / finite sums / complex integral API
 |
 +--> F1  GoldbachRep, finite pair count, GoldbachUpTo/Above
 |        |
 |        +--> F2  finite-certificate soundness ------------------+
 |                                                               |
 +--> S0  local density σ_p(N)                                   |
 |        |
 |        +--> S1 finite Euler factorization                     |
 |        +--> S2 C₂ converges and C₂>0                          |
 |        +--> S3 uniform singular-series floor 𝔖(N)≥2C₂>0       |
 |                                                               |
 +--> V0  von Mangoldt finite convolution                        |
 |        +--> V1 exact prime/prime-power decomposition          |
 |        +--> V2 Epp(N)=O(√N log^3 N)                           |
 |                                                               |
 +--> C0  Fourier orthogonality                                  |
          +--> C1 exact circle identity RΛ(N)=∫ S²e(-Nα)          |
                   |
                   +--> A0 measurable major/minor partition       |
                        |                                         |
                        +--> A1 binary major-arc asymptotic -------+
                        |     main = 𝔖(N)*M(N), uniform in N       |
                        |                                         |
                        +--> A2 fixed-N oscillatory minor bound ---+
                              (NOT merely a pointwise |S| bound)   |
                                                                  |
A1 + A2 + S3 --> A3 uniform lower bound RΛ(N) > Epp(N) -----------+
                                                                  |
A3 + V1 --> A4 GoldbachAbove(B)                                   |
                                                                  |
F2 + A4 --> FINAL StrongGoldbach                                  |
```

### Node statuses

- `F0,F1,S0,S1,S2,S3,V0,V1,V2,C0,C1`: **`proved_lemma`** at the mathematical-specification level; no Lean compilation was attempted.
- `F2`: **`open`** as a kernel-level certificate implementation for a huge bound; **`literature`** if used only as an external verified fact.
- `A0`: **`proved_lemma`** once concrete arc parameters are chosen; it is mainly set/measurability bookkeeping.
- `A1`: **`open`** for the binary problem in the needed explicit, pointwise, fully uniform form.
- `A2`: **`open`**, and the principal conceptual blocker.
- `A3`: **`conditional`** on explicit inequalities from `A1/A2` beating both analytic errors and `Epp`.
- `A4`: **`conditional`** on `A3`.
- `FINAL`: **`open`**.

## 7. Required analytic interfaces and stress tests

### 7.1 Major arc interface

**[`open`]** A useful theorem shape is:

```lean
BinaryMajorArcEstimate (N : ℕ) :
  Even N → N ≥ N0 →
  ‖MajorIntegral N - goldbachSingularSeries N * MainScale N‖
    ≤ MajorError N
```

with `MainScale N` explicitly positive and of order `N` for the Λ-weighted convolution.

**Mandatory checks:**

- pointwise in every even `N`, not only averaged over `N`;
- all constants explicit enough to compare with the minor-arc and prime-power errors;
- no hidden exceptional-zero assumption;
- sign of the main term fixed and positive;
- smoothing, if any, must have nonnegative weights and a support/unsmoothing theorem that preserves existence of an actual representation.

### 7.2 Minor arc interface

**[`open`]** The graph should demand directly something like

```lean
BinaryMinorArcEstimate (N : ℕ) :
  Even N → N ≥ N0 →
  ‖∫ α in minorArcs N, S_N α ^ 2 * e (-N*α)‖ ≤ MinorError N
```

with `MinorError N = o(N)` or an explicit bound small enough for the final margin.

**Why a ternary pointwise bound is insufficient:** for the binary integral, replacing the oscillatory integrand by `|S_N(α)|²` yields an `L²` quantity naturally about `N log N`; no `o(N)` saving follows just from a good `sup |S|` bound. This is precisely where one must not smuggle in hidden averaging or cancellation.

### 7.3 Final margin interface

**[`conditional`]** A sufficient explicit closing inequality for all even `N>B` is

`2*C₂*MainScale(N) - MajorError(N) - MinorError(N) > Epp(N)`.

Together with `S3`, this implies `RΛ(N)>Epp(N)`, hence a genuine prime+prime representation.

The threshold `B` must then be covered by a finite certificate.

## 8. Literature and upstream references

### 8.1 Current mathlib API

**[`literature`]** Documentation pages checked 2026-08-28:

- `Nat.Prime`: https://leanprover-community.github.io/mathlib4_docs/Mathlib/Data/Nat/Prime/Defs.html
- prime lemmas: https://leanprover-community.github.io/mathlib4_docs/Mathlib/Data/Nat/Prime/Basic.html
- parity: https://leanprover-community.github.io/mathlib4_docs/Mathlib/Algebra/Group/Nat/Even.html
- `Nat.primeFactors`: https://leanprover-community.github.io/mathlib4_docs/Mathlib/Data/Nat/PrimeFin.html
- von Mangoldt: https://leanprover-community.github.io/mathlib4_docs/Mathlib/NumberTheory/ArithmeticFunction/VonMangoldt.html
- Dirichlet/L-series infrastructure: https://leanprover-community.github.io/mathlib4_docs/Mathlib/NumberTheory/LSeries/Dirichlet.html
- primes in AP: https://leanprover-community.github.io/mathlib4_docs/Mathlib/NumberTheory/LSeries/PrimesInAP.html
- log/infinite-product tools: https://leanprover-community.github.io/mathlib4_docs/Mathlib/Analysis/SpecialFunctions/Log/Summable.html

### 8.2 Explicit circle-method precedent

**[`literature`]** H. A. Helfgott, **“Major arcs for Goldbach's problem.”** Submitted 13 May 2013; arXiv v4 revised 14 Apr 2014. arXiv:1305.2897 [math.NT]. DOI: `10.48550/arXiv.1305.2897`. URL: https://arxiv.org/abs/1305.2897

- Theorem 1.1: explicit Gaussian-smoothed von Mangoldt/Dirichlet-character major-arc estimate.
- Theorems 1.2 and 1.4: related smoothed variants.
- **Applicability warning:** this paper is part of the ternary Goldbach proof; it is an architectural/technical precedent, not a binary Goldbach theorem.

**[`literature`]** H. A. Helfgott, **“Minor arcs for Goldbach's problem.”** Submitted 23 May 2012; arXiv v4 revised 30 Dec 2013. arXiv:1205.5252 [math.NT]. DOI: `10.48550/arXiv.1205.5252`. URL: https://arxiv.org/abs/1205.5252

- §1.1 **Main Theorem** (unnumbered): explicit bound for a smoothed von Mangoldt exponential sum on minor arcs.
- **Applicability warning:** again ternary. It must not be substituted for the fixed-`N` binary oscillatory integral bound `A2`.

### 8.3 Finite verification

**[`literature`]** Tomás Oliveira e Silva, Siegfried Herzog, Silvio Pardi, **“Empirical verification of the even Goldbach conjecture and computation of prime gaps up to 4·10^18.”** *Mathematics of Computation* 83 (2014), no. 288, 2033–2060; published electronically 18 Nov 2013. DOI: `10.1090/S0025-5718-2013-02787-1`.

- Author publication page: https://sweet.ua.pt/tos/bib/4.12.html
- Project page: https://sweet.ua.pt/tos/goldbach.html
- Reported result: every even integer `≤4·10^18` was tested successfully.
- No theorem number is relied on here; this is the paper's global computational conclusion.

A surfaced 2023 claim of a `9·10^18` verification was **not adopted** because comparably strong independent/primary validation was not established during this task.

## 9. Unresolved blockers

1. **[`open`] Binary minor arcs:** a pointwise-in-`N` oscillatory bound strong enough to make the minor integral `o(N)` or otherwise beat the singular-series main term.
2. **[`open`] Binary explicit major arcs:** a fully explicit, uniform theorem with constants compatible with the same weighting/smoothing and with no hidden zero/exception assumptions.
3. **[`open`] Finite verification inside Lean:** convert a trusted external range result (e.g. `4·10^18`) into a kernel-checkable certificate without prohibitive resources.
4. **[`open`] Parameter matching:** once A1/A2 exist, freeze the exact arc widths, smoothing functions, threshold `B`, and numerical margin; until then the coarse prime-power bound should remain deliberately nonoptimized.
5. **[`open`] No completed infinite proof:** the final dependency path contains open analytic nodes, so there is no candidate proof of strong Goldbach here.

## 10. Recommended formalization order

1. Core `GoldbachRep` / `GoldbachUpTo` / `GoldbachAbove` and finite pair-count equivalences.
2. `Nat.primeFactors`-based singular-series closed form.
3. Local-density factors and exact finite Euler factorization.
4. `C₂` convergence/positivity using current `tprod` + real-log summability tools.
5. Von Mangoldt finite convolution, exact prime-power contamination decomposition, and the coarse `Epp` bound.
6. Unit-interval Fourier orthogonality and exact finite circle identity.
7. Abstract structures/axioms **only as theorem interfaces** for `BinaryMajorArcEstimate` and `BinaryMinorArcEstimate`; do not assert them as facts.
8. Certificate checker interface for finite ranges.
9. Only after explicit A1/A2 are available, instantiate numerical parameters and prove the final margin/stitching theorem.

This ordering maximizes formally reusable progress while keeping the unproved binary analytic content visible and isolated.
