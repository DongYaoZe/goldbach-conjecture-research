# Lichtman 接入的继承模块（只读摘录）

# 原件：outputs/G851/RESULT.md

以下是准备任务时的原文摘录，保留原章节编号。原作者的“proved/PASS”是待本批审查的历史状态，不代表本批验收。

## 3. Primary source interfaces independently re-read

### 3.1 Lichtman

Primary local archive:

`literature/lichtman_2309.08522_source.tar`

SHA-256:

`a9ddb5eb9b402aa9b934dfdf5cf8f347bea64dbd2c82b6dd58299ac144a8425f`.

Main TeX: `primesAPGold2.tex`.

The following source interfaces were re-read directly.

**Proposition 3.2, divisor function in progressions** (TeX lines 516--529): if

\[
N_1,N_2\ge x^{3\epsilon},\qquad N_1N_2M\asymp x,
\]

and

\[
Q\le (x/M)^{2/3-3\epsilon},
\]

then the absolute discrepancy sum over `q~Q,(q,a)=1` is `O_A(x log^{-A}x)`, uniformly in every nonzero residue `a`. The statement explicitly permits one factor `log n_1`.

**Lemma 4.1 / divisor-function bound** (TeX lines 647--658): on intervals longer than `q x^epsilon`, divisor powers in one residue class have the needed Shiu-type bound.

**Lemma 4.2 / separation of inequalities** (TeX lines 666--680): finitely many coupled monomial inequalities may be frozen into short independent intervals at arbitrary logarithmic cost, uniformly in the residue.

**Lemma 4.3 / Siegel–Walfisz maintenance** (TeX lines 693--701): a rough divisor-bounded sequence that is already Siegel–Walfisz stays Siegel–Walfisz after a divisor-value cutoff. This lemma is not a tail-negligibility theorem.

**Proposition 5.2, well-factorable estimate for convolutions** (TeX lines 1176--1194): for `UV~x`, 1-bounded `alpha_u,beta_v`, with the short `alpha` rough and Siegel–Walfisz, and 1-bounded modulus arrays supported on factors coprime to the residue, one has arbitrary logarithmic saving if

\[
Q_1<Ux^{-\epsilon},
\]
\[
U^2Q_2Q_3^2<x^{1-8\epsilon},
\]
\[
|a|^\theta UQ_1Q_2^5Q_3^2<x^{2-15\epsilon},
\]
\[
(UQ_3/Q_2)^{2\theta}UQ_1Q_2^5Q_3^2<x^{2-15\epsilon}.
\]

Crucially the statement contains

\[
\sup_{0<|a|<x^{1+\epsilon}},
\]

so the growing fixed Goldbach residue is legal when `a=N` and `x=N^{1+o(1)}`.

**Tail removal in the proof** (TeX lines 1273--1279): Lichtman explicitly uses the divisor-function lemma to discard the set where the coefficient size exceeds a large logarithmic power, normalizes the retained sequences to 1-bounded, and then uses Lemma 4.3 only to preserve the short sequence's Siegel–Walfisz property.

**Modified Iwaniec linear-sieve weights** (TeX lines 1627--1630): the modified upper/lower weights have the same sieve bounds and are well-factorable.

**Anatomy function** (TeX lines 1355--1357): at residue exponent `alpha=1`, `theta=7/32`, the source function is exactly

\[
\vartheta(s)=\min\left\{
\frac{1+s}{2},
\frac{32-34s}{39},
\frac{57}{64}-\frac{3s}{2}
\right\}.
\]

The arXiv primary record checked on 2026-09-01 still exposes the same 2023 manuscript and no corrected/withdrawn replacement was found in the targeted status check.

### 3.2 Maynard

Primary text copy used:

`outputs/G38/maynard_2006.07088.txt`

SHA-256:

`2e0df5ebe4d469cb8261ab9e167f46faa655ebfa81de7d88d48efb03614b2e48`.

This is James Maynard, *Primes in Arithmetic Progressions to Large Moduli II: Well-Factorable Estimates*, now published in *Memoirs of the AMS* 306 (2025), no. 1543.

The key extra check for G851 is the proof of Maynard Proposition 5.2, text lines approximately 834--871. After truncating the divisor-bounded coefficient, Maynard separates the two large rough variables into arbitrary subintervals and then converts them into two smooth factors. He states that a factor `log n_1` merely modifies the smooth functions.

That proof gives the following immediate corollary, needed here and stronger than the displayed one-log sentence:

> **Two-log corollary.** The same Proposition-5.2 discrepancy bound holds with a factor `(log n_1)(log n_2)` at the cost of two fixed powers of `log x`.

Indeed the proof has separate smooth factors for `n_1` and `n_2`; multiplying both by their logarithms only changes the derivative bounds by fixed logarithmic powers. Equivalently, because the post-separation estimate is uniform on arbitrary subintervals in each large variable, two-dimensional Abel summation supplies the same conclusion. This closes the literal double-Heath–Brown log gap found in G800 without inventing a new distribution theorem.

The AMS record checked on 2026-09-01 confirms the published 2025 Memoirs version; no correction or withdrawal affecting this proposition was found.

### 3.3 Bado status boundary

The target manuscript is Idriss Olivier Bado, *Restricted almost-prime representations in the binary Goldbach problem*, August 2026. The current ResearchGate-indexed record still lists it as a full-text preprint. G851 does not treat the preprint itself as established literature.

Because G850 was unavailable, G851 does not claim a line-by-line audit of a nonexistent repaired manuscript. Instead it constructs the corrected theorem below and verifies each positive theorem interface directly.

---


## 6. Unit atoms in the well-factorable split

A hostile detail not isolated in the earlier ledger is the atom `d_i=1`.

Well-factorability permits factors supported on `1<=d_i<=D_i`. Lichtman's dyadic notation `q~Q` means `Q<q<=2Q`, so the integer `1` is not literally contained in a `Q=1` dyadic block.

The repaired proof therefore separates the finitely many cases

\[
d_1=1\quad\text{and/or}\quad d_3=1
\]

before dyadic subdivision. For the non-unit part, ordinary dyadic blocks apply. For a unit atom, suppress that source-factor summation and run the same proof with the factor fixed to `1`; every size inequality becomes weaker. This is a direct lower-dimensional corollary of the source proof, not an appeal to a nonexistent dyadic interval containing `1`.

The same convention repairs any neutral-factor atom in the baseline transfer.

No exponent or main-term cost is introduced.

---

# 原件：outputs/G853/RESULT.md

以下是准备任务时的原文摘录，保留原章节编号。原作者的“proved/PASS”是待本批审查的历史状态，不代表本批验收。

## 2. Repaired two-margin hierarchy

Fix once and for all a source parameter

`0 < δ <= 10^(-4)`

and put

`η = 4δ`.

Here `δ` is the epsilon appearing in the literal Lichtman Propositions 5.2 and 3.2, whereas `η` is the independent Heath--Brown medium-factor threshold.

For `theta=7/32`, define the Bado/Lichtman anatomy function

`vartheta(s) = min{ (1+s)/2, 57/64 - 3s/2, (32-34s)/39 }`.

Use the deliberately lowered distribution level

`vartheta_*(s) = vartheta(s) - 50δ`.

Classify every dyadic factor from the two Heath--Brown expansions as

- small: exponent `<η`;
- medium: exponent in `[η,1/3-η]`;
- large: exponent `>1/3-η`.

The priority rule is:

1. if at least one medium factor exists, use the Type-II branch and select one such factor as `U`;
2. otherwise use the complementary two-large-variable branch.

This is a partition by priority, not a claim that the two geometric descriptions are logically disjoint. Hence no physical representation is counted twice.


## 5. Repaired Type-II branch: all four Proposition 5.2 inequalities

Let a selected medium factor have

`U=X^ν`, `4δ <= ν <= 1/3-4δ`.

Split the well-factorable modulus level as

`Q1 = X^(ν-2δ)`,

`Q2 = X^s`,

`Q3 = X^(vartheta_*(s)-s-ν+2δ)`.

Thus `Q1 Q2 Q3 = X^vartheta_*`.

All displayed powers may be changed by fixed dyadic/polylogarithmic factors in the actual cell. Since every inequality below has a fixed positive exponent reserve for fixed `δ`, these factors are `<X^{cδ}` for sufficiently large `N0` and may be absorbed by retaining, say, half the displayed reserve.

### 5.1 Positivity of the modulus factors

Because `ν>=4δ`,

`log_X Q1 = ν-2δ >= 2δ > 0`.

For `Q3`, using `ν<=1/3-4δ` and the anatomy floor above,

`log_X Q3`
`>= vartheta-s-1/3 -(50-6)δ`
`>= 1/16 - 44δ`.

For `δ<=10^(-4)`, this is at least

`581/10000 = 0.0581`.

Thus the formerly missing first factor is now genuinely nontrivial, and the third factor has a much larger fixed reserve.

### 5.2 Proposition 5.2 condition 1

The source requires

`Q1 < U X^(-δ)`.

The right exponent is `ν-δ`, while the left is `ν-2δ`. Hence the strict exponent slack is exactly

`δ`.

This is the step which fails in the original same-epsilon hierarchy and is repaired here.

### 5.3 Proposition 5.2 condition 2

The source requires

`U^2 Q2 Q3^2 < X^(1-8δ)`.

The left exponent is

`2ν+s+2(vartheta_*-s-ν+2δ)`
`= 2vartheta_* - s +4δ`.

Since `2vartheta-s <=1`,

`2vartheta_* -s+4δ <= 1-96δ`.

Therefore the source exponent `1-8δ` is satisfied with slack

`88δ`.

### 5.4 Proposition 5.2 condition 3

The source requires

`|N0|^theta U Q1 Q2^5 Q3^2 < X^(2-15δ)`.

Because `X=N0 (log N0)^(-O(1))`, for sufficiently large fixed-target scale one has

`|N0| < X^(1+δ)`.

Hence the left exponent is at most

`theta(1+δ) + 2vartheta_* +3s +2δ`
`= theta +2vartheta_*+3s +(theta+2)δ`.

The second anatomy branch gives

`theta+2vartheta+3s <=2`

for `theta=7/32`. Thus the left side is at most

`2 - [100-(theta+2)]δ`.

Compared with `2-15δ`, the exponent slack is

`[100-(17+theta)]δ`
`= (2649/32)δ`.

At the illustrative choice `δ=10^(-4)`, this equals

`2649/320000 = 0.008278125`.

### 5.5 Proposition 5.2 condition 4

The source requires

`(UQ3/Q2)^(2theta) UQ1Q2^5Q3^2 < X^(2-15δ)`.

Its left exponent is

`2theta(vartheta_*-2s) +2vartheta_*+3s +(4theta+2)δ`.

The third anatomy branch is exactly equivalent to

`2theta(vartheta-2s)+2vartheta+3s <=2`.

Replacing `vartheta` by `vartheta-50δ` therefore gives a left exponent at most

`2 - [100(1+theta)-(4theta+2)]δ`.

After comparison with the source right side `2-15δ`, the exponent slack is

`[100(1+theta)-(17+4theta)]δ`.

For `theta=7/32`, this coefficient is exactly `104`. Hence condition 4 has slack

`104δ`,

or `0.0104` when `δ=10^(-4)`.

### 5.6 Type-II conclusion

Every factor newly called medium lies safely inside a legal Proposition 5.2 cell. In particular the entire old interval `ν in [epsilon,2epsilon)` has disappeared from the Type-II obligation: factors below `4δ` are deliberately classified as small and are handled only through the complementary geometry if no genuine medium factor exists.

No artificial `Q1=1` endpoint is needed.
