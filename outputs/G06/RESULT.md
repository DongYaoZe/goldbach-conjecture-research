# G06 RESULT — modern parity-breaking and binary Goldbach

## Executive conclusion

**[open]** I found no established modern Liouville/Möbius parity-breaking theorem that currently yields the binary Goldbach conjecture, either unconditionally or under GRH. The main mismatch is structural: the strongest Liouville results control fixed/small translations or averages over translations/interval centers, whereas binary Goldbach requires a **reflected fixed-sum relation** `p + (N-p) = N`, **prime support in one variable**, and a conclusion **for every even target N**.

**[proved_lemma]** There is, however, a clean exact interface between Liouville parity and a Chen-type `prime + P2` setup. On any nonnegative weighted family supported on prime `p` with `Omega(N-p)<=2`, Liouville distinguishes prime complements from semiprime complements *exactly*. Thus a one-sided Liouville bias on that P2-supported family is a rigorous sufficient condition for Goldbach. This isolates the missing parity-breaking input without pretending it is known.

**[proved_lemma]** A second exact interface uses rough numbers: if `z>N^(1/3)`, then among `z`-rough integers `<N`, the sign `lambda=-1` is equivalent to primality. This gives an exact rough-set Goldbach identity, again reducing the conjecture to a one-sided Liouville estimate on the correct prime-shifted, fixed-sum support.

**[proved_lemma]** Combining either criterion with the Matomäki–Radziwiłł–Tao averaged Goldbach theorem yields a hybrid reduction: a new parity-breaking argument only has to handle the thin exceptional targets left by their theorem, but it must still handle **each exceptional N pointwise**.

No item below is a proof of Goldbach. No `candidate_breakthrough` status is asserted.

---

## 1. What the modern parity-breaking theorems actually provide

### 1.1 Helfgott–Radziwiłł: expansion and two-point Liouville

**[literature]** Harald Andrés Helfgott and Maksym Radziwiłł, *Expansion, divisibility and parity*, arXiv:2103.06853v2, submitted 2021-03-11, revised 2021-04-13.

- URL: https://arxiv.org/abs/2103.06853
- arXiv DOI: 10.48550/arXiv.2103.06853
- Main theorem: an almost-Ramanujan spectral bound for a centered divisibility adjacency operator on `(N,2N]`, using prime steps `q` in a range `[H0,H]` after removal of a small exceptional vertex set.
- Corollary 1.1: the corresponding bilinear centered-divisibility estimate.
- Application: quantitative logarithmic cancellation in `lambda(n)lambda(n+1)` and unweighted cancellation at almost all scales.

**[open] Relevance gap.** The moving edge `n -> n±q` is tied to small prime divisibility of the current integer and to a local translation geometry. Goldbach instead fixes a large target `N` and reflects `p -> N-p`. The theorem gives no uniform estimate of a prime-supported reflected sum such as

`sum_{p<N, p prime} lambda(N-p) W_N(p)`

for every prescribed even `N`.

### 1.2 Pilatte: stronger logarithmic Chowla bounds

**[literature]** Cédric Pilatte, *Improved bounds for the two-point logarithmic Chowla conjecture*, arXiv:2310.19357v3, submitted 2023-10-30, revised 2026-08-25; accepted in the *Journal of the American Mathematical Society*.

- URL: https://arxiv.org/abs/2310.19357
- arXiv DOI: 10.48550/arXiv.2310.19357
- JAMS DOI: 10.1090/jams/1084
- Theorem 1.1: for some absolute `c>0`,
  `sum_{n<=x} lambda(n)lambda(n+1)/n << (log x)^(1-c)`.
- Methodologically, the expander/divisibility framework is strengthened by using structured composite/rough steps rather than only prime steps.

**[open] Relevance gap.** This remains a translation-correlation theorem. The extra spectral strength does not supply pointwise control of the reflected prime convolution at an arbitrary `N`.

### 1.3 Pilatte 2026: short-interval Fourier uniformity

**[literature]** Cédric Pilatte, *Improved bounds for the Fourier uniformity conjecture*, arXiv:2604.26564v1, submitted 2026-04-29.

- URL: https://arxiv.org/abs/2604.26564
- arXiv DOI: 10.48550/arXiv.2604.26564
- Theorem 1.2: for every `epsilon>0`, whenever
  `H >= exp((log X)^(2/5+epsilon))`, one has
  `sum_{X<=x<2X} sup_alpha |sum_{x<=n<x+H} lambda(n)e(n alpha)| = o(HX)`.

**[open] Relevance gap.** The theorem averages over interval starting points `x`. It does not eliminate exceptional centers, does not impose the complementary prime support `N-n in P`, and does not turn a statement valid for almost all local intervals into one for every fixed Goldbach target.

### 1.4 Lichtman: Möbius on shifted primes

**[literature]** Jared Duker Lichtman, *Averages of the Möbius function on shifted primes*, arXiv:2009.08969v2, revised 2021-10-20; *Quarterly Journal of Mathematics* 73(2) (2022), 729–757.

- URL: https://arxiv.org/abs/2009.08969
- arXiv DOI: 10.48550/arXiv.2009.08969
- Journal DOI: 10.1093/qmath/haab054
- Theorem 1.1: if `H<X` and `log H/log_2 X -> infinity`, then
  `sum_{h<=H} |sum_{p<=X} mu(p+h)| = o(H pi(X))`, with a quantitative logarithmic saving when `H=X^theta`.
- Theorem 1.3 and Corollaries 1.4–1.5: averaged Hardy–Littlewood–Chowla correlations involving Möbius shifts and prime tuples; Remark 1.7 extends the relevant conclusions to Liouville.

**[open] Relevance gap.** This is the closest established theorem with an explicit prime variable, but the cancellation is averaged over additive shifts `h` in the orientation `p+h`. Goldbach needs the reflected value `N-p`, with `N` itself the large target, and requires a theorem for every `N`. The average-over-shifts theorem cannot be promoted to the required pointwise reflected statement.

### 1.5 Mangerel: Liouville in the correct fixed-sum geometry

**[literature]** Alexander P. Mangerel, *On a Goldbach-type problem for the Liouville function*, arXiv:2404.12117; *International Mathematics Research Notices* 2024(16), 11865–11877, published 2024-07-03.

- URL: https://arxiv.org/abs/2404.12117
- arXiv DOI: 10.48550/arXiv.2404.12117
- Journal DOI: 10.1093/imrn/rnae149
- Theorem 1.2: for every `N>=11`,
  `|sum_{1<=n<N} lambda(n)lambda(N-n)| < N-1`;
  equality occurs only at `N in {2,3,5,10}`.
- The paper explicitly explains that methods for bounded multiplicative functions with fixed/small shifts are ill-suited to the `N`-sized reflected shift in this convolution.

**[literature]** Alexander P. Mangerel, *On Shusterman's Goldbach-type problem for sign patterns of the Liouville function*, arXiv:2412.17199v1, submitted 2024-12-23.

- URL: https://arxiv.org/abs/2412.17199
- arXiv DOI: 10.48550/arXiv.2412.17199
- Theorem 1.2 (assuming GRH): every sufficiently large even `N` has `a+b=N` with `lambda(a)=lambda(b)=-1`.
- Theorem 1.3 (assuming GRH): a friability dichotomy leading, in the second case, to all four sign patterns for `(lambda(a),lambda(N-a))`.
- Proposition 1.4 (assuming GRH): for prime `N`, the fixed-sum Liouville correlation is bounded away from extremality by at least `N exp(-C(log log N)^6)`, yielding many occurrences of every sign pattern.

**[refuted] Shortcut “(-1,-1) means two primes.”** It is false. For example `20=8+12`, while `Omega(8)=Omega(12)=3`, hence `lambda(8)=lambda(12)=-1`, but neither number is prime. Thus even the GRH-conditional sign-pattern theorem is strictly weaker than Goldbach.

### 1.6 Matomäki–Radziwiłł–Tao: the correct prime-prime convolution, but only almost all targets

**[literature]** Kaisa Matomäki, Maksym Radziwiłł and Terence Tao, *Correlations of the von Mangoldt and higher divisor functions I. Long shift ranges*, arXiv:1707.01315v3, revised 2019-02-18; *Proceedings of the London Mathematical Society* 118 (2019), 284–350.

- URL: https://arxiv.org/abs/1707.01315
- arXiv DOI: 10.48550/arXiv.1707.01315
- Journal DOI: 10.1112/plms.12181
- Theorem 1.3(iv), “Averaged Goldbach conjecture”: with `sigma=8/33`, `X^(sigma+epsilon)<=H<=X^(1-epsilon)`, for all but `O_{A,epsilon}(H log^{-A}X)` integers `N in [X,X+H]`,
  `sum_n Lambda(n)Lambda(N-n) = S(N)N + O_{A,epsilon}(X log^{-A}X)`.

For even nonexceptional `N`, the singular series is positive and bounded below by a positive absolute constant, so this gives Goldbach for all sufficiently large nonexceptional even targets.

**[open] Relevance gap.** The theorem already has the correct fixed-sum and prime-prime geometry. What it lacks is exactly what binary Goldbach lacks: removal of the exceptional set.

---

## 2. Rigorous sufficient lemmas for Goldbach

### Lemma A — P2-supported Liouville parity certificate

**[proved_lemma]** Fix an even integer `N`. Let `c_N(p)>=0` be finitely supported weights on primes `p<N`, with the property that whenever `c_N(p)>0`,

- `m=N-p>1`, and
- `Omega(m)<=2`.

Define

`A_N = sum_p c_N(p)`,

`B_N = sum_p c_N(p) lambda(N-p)`,

`G_N = sum_p c_N(p) 1_P(N-p)`.

Then the exact identity

`G_N = (A_N-B_N)/2`                                             (A)

holds. In particular, if `A_N>0` and `B_N<A_N`, then `N` is a sum of two primes. More quantitatively, if `B_N <= (1-delta)A_N` for some `delta>0`, then `G_N >= delta A_N/2>0`.

**Proof.** On the support, `m=N-p>1` and `Omega(m)` is either 1 or 2. The case `Omega(m)=1` is exactly “m is prime,” and then `lambda(m)=-1`; the case `Omega(m)=2` has `lambda(m)=+1`. Hence pointwise on the support

`1_P(m)=(1-lambda(m))/2`.

Multiplying by `c_N(p)` and summing proves (A). ∎

**Interpretation.** A Chen-type almost-prime argument can be viewed as creating mass with `Omega(N-p)<=2`. The *entire remaining parity obstruction* is then the failure to prove that this mass is not concentrated exclusively on `Omega=2`. A one-sided Liouville estimate is exactly the needed discriminator.

**Important sign check.** One does **not** need `|B_N|=o(A_N)`. The one-sided inequality `B_N<A_N` suffices; a large negative `B_N` is favorable.

### Lemma B — exact rough-set identity

**[proved_lemma]** Let `P^-(m)` be the least prime factor, with `P^-(1)=+infinity`. Fix even `N`, choose `z>N^(1/3)`, and let `w(p)>=0` be weights supported on primes `p<N`. Define

`A_w(N,z)=sum_p w(p) 1_{P^-(N-p)>z}`,

`B_w(N,z)=sum_p w(p) lambda(N-p) 1_{P^-(N-p)>z}`,

`R_w(N,z)=sum_p w(p) 1_P(N-p) 1_{P^-(N-p)>z}`.

Then

`R_w(N,z)=(A_w(N,z)-B_w(N,z))/2`.                              (B)

Therefore `B_w(N,z)<A_w(N,z)` implies a Goldbach representation whenever the difference is positive.

**Proof.** If `m<N` is `z`-rough and had at least three prime factors counted with multiplicity, then `m>z^3>N`, impossible. Thus `Omega(m)<=2`. For `m=1`, `lambda(1)=+1` and both sides of the pointwise identity below vanish. For `m>1`, the same parity argument as Lemma A gives

`1_P(m)1_{P^-(m)>z}=1_{P^-(m)>z}(1-lambda(m))/2`.

Summation gives (B). ∎

**[proved_lemma] Variant at `z>N^(1/4)`.** A `z`-rough `m<N` has `Omega(m)<=3`. If `T_{3,w}` is the weighted count of those with `Omega(N-p)=3`, then exactly

`R_w=(A_w-B_w)/2-T_{3,w}`,

so `A_w-B_w>2T_{3,w}` is sufficient for Goldbach.

### Lemma C — exceptional-set hybrid criterion

**[proved_lemma]** Fix any `epsilon>0`, choose `H` in the Matomäki–Radziwiłł–Tao range `X^(8/33+epsilon)<=H<=X^(1-epsilon)`, and let `E_X` denote the exceptional targets in their Theorem 1.3(iv). Suppose that for every sufficiently large `X` and every even `N in E_X`, one can verify either Lemma A's criterion `A_N>0, B_N<A_N` or Lemma B's criterion. Then every sufficiently large even integer is the sum of two primes.

**Proof.** For even `N`, the singular series satisfies `S(N)>=2 Pi_2>0`. Hence Theorem 1.3(iv) gives a von Mangoldt convolution `>>N` for every sufficiently large `N` outside `E_X` (take any fixed `A>1`). Terms in which at least one summand is a proper prime power contribute only `O(sqrt(N) log^2 N)`: there are `O(sqrt(N))` proper prime powers below `N`, and each product of von Mangoldt weights is `O(log^2 N)`. After removing those terms, a positive prime-prime contribution remains. Every even target in `E_X` has a prime-prime representation by the assumed exact Liouville criterion. These cases exhaust the interval. Cover all sufficiently large integers by such intervals; only finitely many initial even integers remain. ∎

This criterion is not circular: it sharply identifies where an exceptional-free parity-breaking theorem would need to act. But no current theorem surveyed here supplies that pointwise estimate on all `N in E_X`.

---

## 3. Why the known parity-breaking results do not prove the sufficient lemmas

### 3.1 Fixed translation versus reflected fixed sum

**[open]** Bounds for `lambda(n)lambda(n+1)` or `lambda(n)lambda(n+h)` with fixed/small `h` do not control `lambda(N-p)` while `p` ranges and `N` is fixed. In the latter expression, the “shift” relative to `p` varies with `p` and is of the same scale as `N`.

Mangerel's work confirms this is not a cosmetic change: the fixed-sum geometry requires different ideas, and logarithmic averaging loses the key scale symmetry available for `n,n+h`.

### 3.2 Average shift/center versus every target

**[open]** Lichtman's theorem is average over shifts; Pilatte's short-interval theorem is average over interval starting points; Matomäki–Radziwiłł–Tao leaves a sparse exceptional set of `N`. Goldbach is pointwise in every even `N`. None of these exceptional sets can simply be discarded.

### 3.3 Full-support Liouville versus prime/P2-supported Liouville

**[open]** Mangerel gives information on all `1<=n<N`. Lemmas A/B require the same parity information after imposing a very thin arithmetic support: one summand is prime and the other is restricted to `P2` or to a deep rough set. Cancellation on the ambient set need not survive this restriction.

### 3.4 The parity barrier reappears in the support construction

**[open]** Lemma A deliberately separates the usual sieve achievement `p+P2` from the missing parity discrimination `P2 -> prime`. Lemma B makes the same issue visible through roughness: the depth `z>N^(1/3)` is strong enough that Liouville parity becomes primality, but obtaining enough such prime-shifted rough candidates uniformly is itself beyond what an unassisted lower-bound sieve automatically supplies.

### 3.5 Von Mangoldt caution

**[proved_lemma / methodological caution]** If one replaces the prime-supported weights `c_N(p)` by the full von Mangoldt function `Lambda(p)`, prime powers enter. Positivity of the resulting convolution can then represent a prime power rather than a prime. Any proposed use of `Lambda` must explicitly bound and subtract prime-power contamination. The MRT asymptotic has a main term of order `N` and prime-power contamination is lower order, so their nonexceptional implication is safe; a merely tiny positive weighted expression would not be safe without such a check.

---

## 4. Stress tests required by the research protocol

- **Hidden averaging — passed for the stated reductions.** The proved lemmas are pointwise finite identities. Averaged literature results are never promoted to “every N”; their exceptional sets are displayed explicitly.
- **Parity — passed for the stated reductions.** On `Omega<=2` support or sufficiently deep rough support, the relationship between Liouville sign and primality is an exact finite statement.
- **Uniformity — unresolved in the literature bridge.** The required one-sided estimate must hold for each target under consideration, especially each exceptional target of the averaged Goldbach theorem. Current surveyed theorems do not provide this.
- **Sign — passed.** The criterion is correctly one-sided: `B<A`. Requiring an absolute correlation saving is sufficient but stronger than necessary.
- **Convergence/rearrangement — passed.** All sufficient-lemma sums are finite. No infinite interchange or conditionally convergent series is used.
- **Finite exceptions — unresolved operationally, not conceptually.** A sufficiently-large-`N` theorem would still require a finite verification below its threshold. No such threshold theorem was proved here, so no finite computation is presented as completing Goldbach.
- **Prime powers — explicitly separated.** Prime-supported formulations avoid them; use of full `Lambda` needs a contamination estimate.

A small reproducible script `check_rough_identity.py` verifies the pointwise rough identities for every `4<=N<=500`, every `1<=m<N`, and verifies `2R=A-B` for every even `N<=500`. This is only a corner-case check; the identities are proved algebraically above.

---

## 5. A surfaced preprint that should not be counted as an established result

**[conditional]** N. A. Carella, *Results for the Mobius Function and Liouville Function over the Shifted Primes*, arXiv:2206.12956v3 (2022), URL https://arxiv.org/abs/2206.12956, arXiv DOI 10.48550/arXiv.2206.12956, states very strong fixed-shift bounds.

On inspection, its Theorems 1.1 and 1.2 assume its Hypothesis 2.1, which is itself a Bombieri–Vinogradov-type distribution hypothesis for `lambda(p+a)` / `mu(p+a)` in arithmetic progressions over shifted primes. The proof of its fixed-shift theorem invokes that hypothesis directly. Therefore I do **not** treat this as an unconditional parity-breaking theorem or as evidence that the fixed-shift problem is solved.

---

## 6. Unresolved blockers, ranked

1. **[open] Pointwise reflected prime-supported parity estimate.** Need a theorem for every relevant even `N` controlling Liouville/Möbius on `N-p`, not merely fixed `p+h`, average `h`, average interval center, or almost every `N`.
2. **[open] Compatibility with P2/rough sieve support.** The parity cancellation must survive the arithmetic restriction that makes `lambda=-1` equivalent to primality.
3. **[open] Exceptional-set elimination.** MRT already handles almost all targets in short intervals; a new theorem must specifically reach the remaining exceptional `N` rather than merely improve their density.
4. **[open] Quantitative strength.** Full-support sign changes such as Mangerel's do not suffice; the needed signed saving must be relative to the mass of the thin candidate support.
5. **[open] Finite threshold.** Even after a sufficiently-large theorem, all smaller even targets require a certified finite verification.

---

## 7. Bottom line

**[proved_lemma]** The most useful output of G06 is the exact identity

`prime among P2 candidates = (unweighted candidate mass - Liouville-signed candidate mass)/2`,

and its rough-set analogue. These are rigorous sufficient lemmas that state exactly what a genuine parity-breaking advance would need to prove in the Goldbach geometry.

**[literature]** Modern expansion/Fourier-uniformity work demonstrates increasingly strong control of Liouville parity in translation geometries, and Lichtman demonstrates substantial averaged control on shifted primes. Mangerel demonstrates that the reflected fixed-sum Liouville problem can be attacked directly, even quantitatively under GRH. MRT demonstrates that the prime-prime fixed-sum convolution is already understood for almost all nearby targets.

**[open]** What remains missing is the intersection of all three properties: **fixed-sum pointwise uniformity + prime/P2 support + parity-breaking strength**. No surveyed theorem currently provides that intersection, so Goldbach remains unproved by this route.
