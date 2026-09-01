# G809 RESULT — Independent primary-source audit of every modern distribution theorem used by Bado

Cutoff: **2026-09-01**  
Target regime: one adversarial sufficiently large **fixed even integer** `N` throughout.  
Task status: **COMPLETE source/interface audit**.  
Main verdict: **the modern distribution interfaces used by Bado are compatible after one localized citation repair; as printed, one Type-II truncation step cites the wrong Lichtman lemma.**  
Global status: **Goldbach remains OPEN.** This task audits imported theorems and interfaces only; it does not certify all of Bado's internal sieve bookkeeping or numerical work.

## 1. Primary-source dependency graph

The object audited is Idriss Olivier Bado, *Restricted almost-prime representations in the binary Goldbach problem*, author-uploaded preprint dated 19 Aug 2026, DOI `10.13140/RG.2.2.17384.64003`.

Reading Bado itself rather than a project summary gives the following positive modern dependency graph.

1. **Runbo Li, Theorem 1.1** supplies the fixed-target total `p+P_2` lower bound
   \[
   D_{1,2}(N)\ge 1.9728\,C(N)\frac{N}{(\log N)^2}.
   \]
2. **Jared Duker Lichtman, Proposition 5.2** is used twice: first for Bado Proposition 4.1 (the baseline bad-semiprime distribution cell), and again for the Type-II branch of Bado Proposition 4.5.
3. **Lichtman, Proposition 3.2** is used for the complementary two-large-variable branch of Bado Proposition 4.5.
4. **Lichtman, Definition 1.3 and §6.1** supply the well-factorable-weight notion and the modified Iwaniec upper/lower weights used to split Bado's sieve modulus.
5. **Lichtman, equation (6.2)** supplies the anatomy-dependent level function which Bado specializes at `alpha=1`, `theta=7/32`.
6. **Lichtman, Lemmas 4.1 and 4.3** are needed in combination for the divisor-bounded-to-1-bounded truncation in Bado's Type-II cell. Bado cites only Lemma 4.3 there; that citation is insufficient as printed.
7. **Lichtman, Lemma 3.3** is the Heath–Brown identity used for factor bookkeeping. The displayed sign in the current arXiv v1 has an apparent typo; Bado uses the algebraically correct sign.

No positive Bado distribution cell uses a Pascadi theorem. Pascadi enters Runbo Li's paper for the almost-prime-twin theorem, not for Li's Goldbach Theorem 1.1. Bado also explicitly says that his Proposition 4.5 is **not** a formal invocation of Lichtman's Proposition 6.6; he reconstructs the required two branches from Propositions 5.2 and 3.2.

## 2. Source/status ledger

### 2.1 Bado

Primary source: Idriss Olivier Bado, *Restricted almost-prime representations in the binary Goldbach problem*, ResearchGate preprint, 19 Aug 2026, DOI `10.13140/RG.2.2.17384.64003`.

At the cutoff it is an unpublished author preprint. The source itself names Lichtman Propositions 5.2 and 3.2 as the two distribution results it requires. No later arXiv/journal/correction/withdrawal version was found in the cutoff status check.

### 2.2 Lichtman

Primary source: Jared Duker Lichtman, *Primes in arithmetic progressions to large moduli, and Goldbach beyond the square-root barrier*, arXiv:`2309.08522`, current arXiv version **v1**, submitted 30 Aug 2023.

No later arXiv revision, correction, or withdrawal was present at the cutoff. Therefore the exact v1 theorem text was used, including two source-text issues noted below.

### 2.3 Runbo Li

Primary sources checked:

- Runbo Li, *On Chen's theorem, Goldbach's conjecture and almost prime twins II*, arXiv:`2405.05727`, current **v4**, last revised 31 May 2025;
- the 2026 published journal manifestation in *Mathematical Reports* 28(78), nos. 1–2 (2026), pp. 39–61, DOI `10.59277/mrar.2026.28.78.1.2.39`.

Bado cites the arXiv version, but the imported theorem is now also published. No correction/withdrawal affecting Theorem 1.1 was found at the cutoff.

### 2.4 Pascadi

Primary source: Alexandru Pascadi, *On the exponents of distribution of primes and smooth numbers*, arXiv:`2505.00653`, current **v2**, 29 Jun 2025. The arXiv record says v2 corrects a few typos.

It is included here because Runbo Li's paper uses Pascadi elsewhere and Bado's modern-input chain could therefore look ambiguous from a secondary summary. Reading Li's own theorem dependency resolves the ambiguity: Pascadi is used for Li's almost-prime-twin Theorem 1.3, whereas Li explicitly attributes the distribution input for the Goldbach Theorem 1.1 to Lichtman. Hence Pascadi is a **no-edge** for Bado's imported Goldbach lower bound.

## 3. Theorem-by-theorem legal interfaces and Bado-cell map

| Primary input | Exact legal variable/coefficient interface relevant here | Bado cell | Verdict |
|---|---|---|---|
| Runbo Li Thm. 1.1 | `N` is a sufficiently large even integer; `D_{1,2}(N)` counts prime `p` for which `N-p` has at most two prime factors; lower bound `1.9728 C(N)N/log^2N` | Global one-count lower input | **PASS**; fixed-target quantifier matches exactly |
| Lichtman Prop. 5.2 | `NM \asymp x`; three dyadic modulus factors `Q1,Q2,Q3`; `Q1<N x^{-eps}`; `N^2 Q2 Q3^2<x^{1-8eps}`; `a^theta N Q1 Q2^5 Q3^2<x^{2-15eps}`; `(NQ3/Q2)^{2theta}NQ1Q2^5Q3^2<x^{2-15eps}`; short sequence `alpha_n` and long sequence `beta_m` are both **1-bounded**; `alpha` is Siegel–Walfisz and `z0`-rough; modulus coefficients are 1-bounded; supremum over `0<|a|<x^{1+eps}` | Bado Prop. 4.1 baseline | **PASS** |
| Lichtman Prop. 5.2 | Same interface | Bado Prop. 4.5 Type-II branch | **PASS after local truncation repair**; exponent/factor/residue conditions pass, but Bado's printed Lemma 4.3 citation does not itself justify making divisor-bounded `beta` 1-bounded |
| Lichtman Prop. 3.2 | `N1,N2 >= x^{3eps}`, `N1 N2 M \asymp x`; `Q <= (x/M)^{2/3-3eps}`; `alpha_m` may satisfy `|alpha_m|<=tau(m)^{B0}`; the two large `n_i` are rough and carry no arbitrary coefficient; optional factor `log n1` is explicitly allowed; supremum over every nonzero residue `a` | Bado Prop. 4.5 two-large-variable branch | **PASS**, including coefficient class after Heath–Brown provenance is tracked |
| Lichtman Def. 1.3 | A well-factorable sequence of level `Q` must factor for every `Q=Q1Q2` as `lambda=gamma1*gamma2` with the factors 1-bounded and supported in the corresponding ranges | Bado lower/upper sieve-modulus splitting | **PASS** with Lichtman's modified Iwaniec weights |
| Lichtman §6.1 | Modified Iwaniec upper/lower weights retain the required sieve majorant/minorant role while being well-factorable; original classical weights are not being silently assumed well-factorable | Bado Prop. 4.5 modulus factorization | **PASS** |
| Lichtman (6.2) | `vartheta_alpha(t)=min{(1+t)/2, [1-(3/2-2theta)t]/(1+theta), 1-(alpha theta+3t)/2}` | Bado anatomy function | **PASS**; specialization checked exactly |
| Lichtman Lemma 4.3 | For a divisor-bounded rough **Siegel–Walfisz** sequence, truncation by a divisor-function threshold preserves the Siegel–Walfisz property | Bado Type-II coefficient truncation | **INSUFFICIENT ALONE**; it does not prove the discarded large-coefficient tail is negligible |
| Lichtman Lemma 4.1 | Gives divisor-function bounds in arithmetic progressions when the interval is sufficiently long relative to the modulus | Missing tail estimate in Bado Type-II cell | **SUPPLIES LOCAL REPAIR** together with the proof pattern of Lichtman Prop. 3.1 |
| Lichtman Lemma 3.3 | Heath–Brown identity with `m_i` restricted to the one-third scale in the `k=3` use | Bado Lemma 4.4 | **INTERFACE PASS; SOURCE SIGN TYPO** in Lichtman's displayed v1 formula; Bado uses the correct sign |
| Lichtman Prop. 6.6 | Anatomy-dependent packaged theorem | Bado Remark 4.6 | **NOT IMPORTED**; Bado expressly reconstructs from Props. 5.2 and 3.2 |
| Pascadi Thm. 1.3 | Fixed nonzero residue `a`; implied constants depend on `a`; levels `Q<=x^{5/8-eps}` for triply-well-factorable weights or `Q<=x^{3/5-eps}` for upper-bound well-factorable linear-sieve weights | None | **NO EDGE**; not a legal substitute for a growing adversarial Goldbach residue `a=N` anyway |

The remainder of this result expands the nontrivial rows.

## 4. Baseline cell: Bado Proposition 4.1 versus Lichtman Proposition 5.2

Bado takes the short prime variable at scale
\[
U=x^\rho,
\]
and assigns, up to harmless `x^{O(eta)}` slack,
\[
Q_1=x^{\rho-2\eta},\qquad Q_2=x^{1-2\rho-10\eta},\qquad Q_3=1.
\]
The coefficient on the short prime variable is a prime indicator, hence 1-bounded, Siegel–Walfisz and supported on `z0`-rough integers. The long prime indicator is also 1-bounded. Thus the coefficient classes match Proposition 5.2 directly.

The four legal inequalities reduce as follows.

1. `Q1<U x^{-eta}` is immediate from the chosen `-2eta` margin.
2. `U^2 Q2 Q3^2=x^{1-10eta}`.
3. The third principal exponent requires
   \[
   \theta+5-8\rho<2,
   \]
   hence
   \[
   \rho>\frac{3+\theta}{8}=\frac{103}{256}
   \]
   for `theta=7/32`.
4. The fourth constraint gives the weaker threshold
   \[
   \rho>\frac{3-2\theta}{8-6\theta}=\frac{41}{107}.
   \]

Bado works with `rho_0>103/256`, so there is genuine epsilon slack.

The residue is the fixed but growing Goldbach target `a=N`. Lichtman's Proposition 5.2 takes a supremum over `0<|a|<x^{1+eps}`. In the Bado cell the analytic scale is comparable with the Goldbach scale (up to powers of `log N`), hence the adversarial target `N` lies in the legal supremum range. No averaging over Goldbach targets is being substituted.

**Verdict: PASS.**

## 5. Type-II cell: exact interface and the one printed citation defect

In Bado's Type-II branch one Heath–Brown factor `u` has
\[
N^\varepsilon\ll U=N^\nu\ll N^{1/3-\varepsilon},
\]
while all remaining factors are grouped into a long variable `v`. The short coefficient `alpha_u` is `1` or `mu(u)` (after removing at most one logarithm by partial summation), so it is 1-bounded, rough and Siegel–Walfisz. The grouped coefficient `beta_v` is only divisor-bounded a priori,
\[
|\beta_v|\ll \tau(v)^B.
\]

For the sieve modulus Bado factors the well-factorable lower weight and separates the outer prime `ell`, obtaining scales equivalent to
\[
Q_1=x^{\nu-2\varepsilon},\qquad Q_2=x^s,\qquad
Q_3=x^{\vartheta_*(s)-s-\nu+2\varepsilon}.
\]
Substitution in Lichtman Proposition 5.2 gives the three principal restrictions
\[
2\vartheta_*(s)-s<1,
\]
\[
\theta+2\vartheta_*(s)+3s<2,
\]
and
\[
2\theta(\vartheta_*(s)-2s)+2\vartheta_*(s)+3s<2,
\]
which are exactly the conditions encoded in Bado's displayed admissibility region. The short-range condition `Q1<Ux^{-eps}` also has explicit slack. Thus the **range and modulus-factorization algebra pass**.

### 5.1 What is wrong as printed

Lichtman Proposition 5.2 requires **both** `alpha` and `beta` to be 1-bounded. Bado's grouped `beta_v` is divisor-bounded. Bado says, in effect, that Lichtman Lemma 4.3 permits truncation to a polylogarithmic bound with arbitrarily large logarithmic saving.

That is not what Lemma 4.3 states. Lemma 4.3 says that, for a divisor-bounded rough Siegel–Walfisz sequence, a divisor-function truncation **preserves the Siegel–Walfisz property**. It does not itself prove that the discarded large-divisor tail contributes `O_A(x log^{-A}x)`; moreover in Bado the long `beta` is not the sequence for which a Siegel–Walfisz hypothesis is needed.

Lichtman's own proof of Proposition 3.1 separates these two operations: he first uses **Lemma 4.1** to discard terms on which the divisor-bounded coefficients exceed a large polylogarithmic threshold, and only then uses **Lemma 4.3** to retain Siegel–Walfisz for the truncated short sequence.

Therefore the printed Bado citation is a genuine source-interface defect.

### 5.2 Local repair from the same primary source

The defect is repairable without importing any new theorem.

Let
\[
T=(\log x)^C.
\]
Since `|beta_v|<=tau(v)^B`, on the bad tail `|beta_v|>T` one has
\[
|\beta_v|\mathbf 1_{|\beta_v|>T}
\le T^{-1}\tau(v)^{2B}.
\]
For each fixed short variable and modulus, `v` lies in one residue class. Its interval length is
\[
V=x/U\ge x^{2/3+\varepsilon}
\]
in the Type-II branch, whereas the total modulus is at most the anatomy level
\[
q\le x^{153/256+o(1)}.
\]
The exponent gap is the fixed positive quantity
\[
\frac23-\frac{153}{256}=\frac{53}{768}>0.
\]
Consequently the long interval is longer than `q x^{delta}` for a fixed `delta>0` after choosing the bookkeeping epsilons sufficiently small. Lichtman Lemma 4.1 therefore bounds the divisor-function tail in the required progression. Summing the dyadic modulus factors and short variable introduces only polylogarithmic losses, which are absorbed by taking `C` large. The retained `beta/T` is 1-bounded, and the normalizing factor `T` is absorbed by asking Proposition 5.2 for a correspondingly larger logarithmic saving.

This is precisely the tail-removal architecture used in Lichtman's own Proposition 3.1 proof. The short `alpha` is already `1` or `mu`, so in this Bado cell no Lemma 4.3 invocation is actually needed after the tail has been removed.

**Verdict: AS PRINTED, CITATION DEFECT; AFTER THE EXPLICIT LEMMA-4.1 REPAIR, THE PROP.-5.2 INTERFACE PASSES.**

This is a source-interface repair only. It does not certify any unrelated Bado step.

## 6. Two-large-variable cell: Bado Proposition 4.5 versus Lichtman Proposition 3.2

Bado expands each prime weight with the `k=3` Heath–Brown identity. In the complementary branch to Type II, exactly two factors are larger than roughly `N^{1/3}` and the product of all remaining factors is `M<=N^{O(eps)}`.

Lichtman Proposition 3.2 allows
\[
N_1,N_2\ge x^{3\varepsilon},\qquad N_1N_2M\asymp x,
\]
with
\[
Q\le (x/M)^{2/3-3\varepsilon},
\]
a divisor-bounded coefficient `alpha_m` on the small grouped variable, no arbitrary coefficient on the two large rough variables, and optionally a factor `log n_1`.

A possible hidden mismatch would occur if one of Bado's two large variables carried a Möbius coefficient from Heath–Brown, because Proposition 3.2 does not supply arbitrary `mu(n_i)` coefficients there. Tracking the identity rules this out. In the `k=3` Heath–Brown expansion, every Möbius-bearing factor is one of the truncated `m_i`, whose size is at most the cube-root cutoff of the prime scale. Since the prime scales in the relevant Bado region are strictly below the full `N` scale, those `m_i` are far below Bado's `N^{1/3-eps}` large-factor threshold. Therefore both genuinely large variables are `n`-type variables and carry coefficient `1`, with at most the single logarithm already permitted by Proposition 3.2. The small grouped coefficient may be divisor-bounded, exactly as Proposition 3.2 allows.

For the modulus range Bado has
\[
Q\le x^{\vartheta_*(s)-c\varepsilon}
\le x^{153/256-c\varepsilon}.
\]
Because `M<=x^{O(eps)}` and
\[
\frac23-\frac{153}{256}=\frac{53}{768},
\]
there is fixed room inside the `Q<=(x/M)^{2/3-3eps}` hypothesis for sufficiently small bookkeeping epsilons.

Finally, Proposition 3.2 takes a supremum over every nonzero residue `a`; it therefore permits the adversarial growing Goldbach residue `a=N` without a fixed-residue loophole.

**Verdict: PASS.**

## 7. Anatomy level and well-factorable weights

Lichtman's equation (6.2) gives
\[
\vartheta_\alpha(t)=\min\left\{
\frac{1+t}{2},
\frac{1-(3/2-2\theta)t}{1+\theta},
1-\frac{\alpha\theta+3t}{2}
\right\}.
\]
For Bado's `alpha=1` and Kim–Sarnak `theta=7/32`, this becomes
\[
\vartheta_*(s)=\min\left\{
\frac{1+s}{2},
\frac{32-34s}{39},
\frac{57}{64}-\frac{3s}{2}
\right\}.
\]
The balance point is
\[
\mu=\min\left\{
\frac{1-\theta}{4-3\theta},\frac{1-\theta}{4}
\right\}=\frac{25}{128},
\]
and hence
\[
\vartheta_*(\mu)=\frac{153}{256}.
\]
These identities were independently checked with exact rational arithmetic.

Lichtman's Definition 1.3 requires a well-factorable level-`Q` sequence to factor for every decomposition `Q=Q_1Q_2` into convolution factors supported at the corresponding levels with 1-bounded coefficients. His §6.1 constructs modified Iwaniec upper/lower weights with the needed sieve inequalities and well-factorability. Bado's modulus splitting is therefore licensed by the actual modified weights; it does not rely on falsely declaring the unmodified classical beta-sieve weights well-factorable.

**Verdict: PASS.**

## 8. Lichtman Lemma 3.3: source sign typo, not a Bado sign failure

The displayed Heath–Brown identity in the current Lichtman arXiv v1 uses the sign `(-1)^j` in the coefficient as rendered in Lemma 3.3. A one-line algebraic sanity test shows that this cannot be correct as written: take `k=1` and `n` prime. Only `j=1` contributes, and the displayed sign would produce `-log n` rather than `Lambda(n)=+log n`.

Bado writes the coefficient with sign
\[
(-1)^{j-1}\binom{3}{j},
\]
which passes this sanity test and is the standard Heath–Brown sign. Thus the current primary source appears to contain a display typo, while Bado's actual use has the correct physical sign.

This matters for the project sign rule: the sign is not being erased by an absolute value and later resurrected. It is a source-text correction detectable before any positivity step.

**Verdict: SOURCE TYPO; BADO'S SIGN IS CORRECT.**

## 9. Why Pascadi is not a Bado input

Pascadi's Theorem 1.3 is a strong modern distribution theorem, but its exact quantifiers are materially different from Lichtman's Goldbach-uniform convolution estimates. It fixes a nonzero residue `a`, permits the implied constant to depend on `a`, and gives the prime-progression estimate for either

- triply-well-factorable weights with `Q<=x^{5/8-eps}`, or
- upper-bound well-factorable linear-sieve weights with `Q<=x^{3/5-eps}`.

That theorem cannot simply be specialized to the moving adversarial Goldbach residue `a=N` without an additional uniformity theorem.

More importantly, it is not needed to audit Bado: Runbo Li's own paper states that the distribution results used for his Goldbach Theorem 1.1 come from Lichtman, while Pascadi is invoked for Li's separate almost-prime-twin Theorem 1.3. Hence there is no transitive Pascadi dependency hidden inside Bado's use of Li's `1.9728` Goldbach lower bound.

**Verdict: NO EDGE / COMPARISON ONLY.**

## 10. Cell-by-cell closure ledger

The modern-theorem cells actually appearing in the Bado route close as follows.

- **Global Li lower bound:** PASS; every sufficiently large fixed even `N`.
- **Baseline bad-semiprime cell (Bado Prop. 4.1):** PASS against Lichtman Prop. 5.2, including growing residue and coefficient classes.
- **Type-II cell (Bado Prop. 4.5):** exponent and factorization hypotheses PASS; printed coefficient-truncation citation is incomplete; explicit Lemma-4.1 tail repair restores the 1-bounded `beta` hypothesis.
- **Two-large-variable cell (Bado Prop. 4.5):** PASS against Lichtman Prop. 3.2 after tracking which Heath–Brown variables can carry Möbius coefficients.
- **Anatomy level:** PASS; exact specialization gives `25/128` and `153/256`.
- **Well-factorable modified sieve weights:** PASS from Lichtman §6.1.
- **Heath–Brown identity:** Lichtman v1 display has an apparent sign typo; Bado uses the correct sign.
- **Pascadi:** no Bado dependency; no fixed-target substitution is made.
- **Lichtman Prop. 6.6:** not imported by Bado.

## 11. What G809 establishes and what remains open

### Established by this audit

`proved_lemma` / source-interface level:

1. Bado's positive modern distribution dependency graph is exhausted by the items above; there is no hidden Pascadi import in the Goldbach lower-bound chain.
2. The fixed-target residue quantifiers in the two Lichtman propositions used by Bado are legal for the growing adversarial target `N`.
3. Bado's baseline and two-large-variable theorem mappings satisfy the primary-source variable ranges and coefficient classes.
4. The Type-II branch contains one real citation defect, but its missing tail estimate can be supplied from Lichtman Lemma 4.1 using the same truncation pattern appearing in Lichtman's Proposition 3.1 proof. The fixed exponent margin `53/768` makes the progression-length condition legal.
5. Bado's Heath–Brown sign is correct despite an apparent sign typo in Lichtman's current v1 display.

### Not established by this audit

This task did **not** independently verify Bado's entire Buchstab/sieve derivation, singular-series normalization, one-count subtraction chronology, endpoint handling, or the final numerical enclosure for `1.768`. Those are separate Wave34 audit tasks. Therefore G809 does not promote Bado's theorem from candidate status by itself.

## 12. Final verdict

**Modern-source audit verdict: CONDITIONAL PASS WITH ONE EXPLICIT LOCAL REPAIR.**

Every modern distribution theorem that Bado actually uses positively was checked against a primary source and mapped to the relevant Bado cell. Runbo Li's fixed-target lower bound is legal and now published. Lichtman Propositions 5.2 and 3.2 cover Bado's baseline, Type-II, and two-large-variable regimes with the stated residue and factor ranges. The only substantive source-interface defect found is Bado's attribution of the Type-II divisor-bound truncation to Lichtman Lemma 4.3 alone; the necessary tail estimate belongs to Lemma 4.1 and can be inserted with fixed exponent room. Pascadi is not an input to the imported Goldbach theorem.

**Goldbach remains OPEN.**
