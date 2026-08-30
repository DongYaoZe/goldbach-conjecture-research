# G26 TRACE — pretentious methods for fixed Goldbach correlation

## 2026-08-28 19:40 +08 — initialization
- Durable Local Shell session started: `s_44316d046a932ab2f08eb8d2`; active run `r_7d3457fd4024cf180a62f9f3`.
- Bound to LWS child `goldbach-g26-260828` from the LWS repository as required.
- Goal mode started with six steps: protocol/task read; trace/shared-note inspection; mathematical analysis; primary-literature verification; final result; hash/closeout.
- Read `00_RESEARCH_PROTOCOL.md` and `tasks/G26.md` before substantive analysis.
- Write-scope decision: the shared protocol normally requests an audit-log entry, but this child task explicitly grants write access only to `outputs/G26/` and forbids editing the shared audit log. Therefore all substantive steps will be recorded here and nowhere shared.
- Hard constraints adopted: no local Lean commands; no huge computation; no Goldbach-proof claim without rigorous infinite control and stress tests for averaging/parity/uniformity/sign/convergence/finite exceptions.

## 2026-08-28 19:44 +08 — shared-note discovery
- Attempted to use `rg` for filename-level keyword discovery, but `rg` is not installed/available in this shell (`CommandNotFoundException`). This is an infrastructure-only failure; no mathematical conclusion depends on it.
- Decision: fall back to PowerShell `Get-ChildItem` + `Select-String`, and read only a small number of hits directly relevant to pretentious/multiplicative/character/parity methods.

## 2026-08-28 19:49 +08:00 — first mathematical pass: character geometry and pretentious reformulations

### A. Exact target-aligned character correlation
Let Dirichlet characters be extended by zero off the units and define
`J_N(chi,psi;q)=sum_{a mod q} chi(a) psi(N-a)`.

- **[proved_lemma] If `q|N`, then**
  `J_N(chi,psi;q)=psi(-1) sum_{a mod q} chi(a)psi(a)`.
  Hence `J_N=psi(-1) phi(q)` if `chi*psi` is the principal character on the units, and `J_N=0` otherwise. Proof: `N-a == -a (mod q)` and use character orthogonality on `(Z/qZ)^*`.
- **[proved_lemma] If `q` is prime and `q` does not divide `N`, then** changing variables `a=Nx` gives
  `J_N(chi,psi;q)=chi(N)psi(N) J(chi,psi)`, where `J(chi,psi)=sum_x chi(x)psi(1-x)` is the classical Jacobi sum.
- **[literature]** For nontrivial `chi,psi,chi psi` modulo a prime, the classical Jacobi-sum formula gives `|J(chi,psi)|=sqrt(q)`; when `psi=bar(chi)` and `chi` is nontrivial, `J(chi,bar(chi))=-chi(-1)`, of modulus 1. The exact elementary `q|N` formula above is sufficient for the obstruction and does not rely on this magnitude theorem.

**Decision / implication.** Target divisibility can turn a character pair which is only square-root correlated for generic residues into a maximally correlated pair of size `phi(q)`. Therefore a uniform pretentious theorem for the reflected sum cannot simply declare character-like components negligible: target-aligned characters with conductor dividing (or arithmetically tied to) `N` are genuine structured main terms. This mirrors the conductor-alignment phenomena already seen in G12's generalized singular-series/Siegel-zero analysis.

### B. Mangerel 2024 as a moving-conductor inverse theorem
Primary source inspected: Alexander P. Mangerel, *On a Goldbach-type problem for the Liouville function*, arXiv:2404.12117 (submitted 2024-04-18; revised 2024-05-02; later IMRN 2024). Theorem 1.2 proves, ineffectively, that for all sufficiently large `N`, `|sum_{1<=n<N} lambda(n)lambda(N-n)|<N-1`.

For prime target `N=p`, the proof analyzes the hypothetical extremal equality. Equality forces `lambda(m)lambda(p-m)` to have a constant sign for every `m`; through a dilation identity on the finite Fourier transform, Mangerel derives `lambda(n)=chi_p(n)` for all `1<=n<p`, where `chi_p` is the quadratic character modulo `p`, and then contradicts Siegel's lower bound for `L(1,chi_p)`.

- **[proved_lemma, reinterpretation]** In that extremal prime-target scenario, the finite-scale pretentious distance is literally zero:
  `D(lambda,chi_p;p)^2 = sum_{ell<p prime} (1-Re(lambda(ell) overline{chi_p(ell)}))/ell = 0`,
  because the forced identity agrees at every prime `ell<p`.
- **[open]** This is a *moving-conductor* obstruction: the mimicking character has conductor exactly the target `p`, not a fixed/small conductor. Standard pretentious Elliott theorems are designed around fixed linear forms/shifts and fixed or controlled character obstructions; they do not by themselves exclude such a target-dependent conductor uniformly for every `N`.
- **[candidate idea, status open]** A quantitative stability version — near-extremal fixed-sum Liouville correlation implies small pretentious distance to a target-aligned character — could sharpen the full-support fixed-sum problem. No such theorem was located in this pass, and even such a result would still not isolate the thin prime/P2 support required for Goldbach.

### C. An exact prime-generating completely multiplicative family
Define for `|z|<=1`
`f_z(n)=z^{Omega(n)}` (and `f_z(1)=1`). This is completely multiplicative and 1-bounded.

- **[proved_lemma]** For every integer `n>=2`,
  `d/dz f_z(n)|_{z=0} = 1_P(n)`.
  Indeed the derivative of `z^k` at zero is 1 exactly for `k=1`, and `Omega(n)=1` exactly when `n` is prime.
- Consequently, with
  `C_N(z,w)=sum_{1<=n<N} z^{Omega(n)} w^{Omega(N-n)}`,
  the unweighted ordered Goldbach count satisfies the exact coefficient-extraction identity
  `G(N)=partial_z partial_w C_N(z,w)|_{z=w=0}`.

This is an exact way to put Goldbach inside a family of bounded completely multiplicative fixed-sum correlations, so it is directly relevant to pretentious methods rather than merely analogy.

**Obstacle 1: scale.** For any fixed `z` with `Re z<1`,
`D(f_z,1;x)^2=(1-Re z) sum_{p<=x}1/p ~ (1-Re z) log log x`,
so the family is nonpretentious to the principal character at fixed `z!=1`. But a generic Elliott-type conclusion of the form `C_N(z,w)=o(N)` is far too coarse to control the coefficient of `zw`, whose conjectural size is only `~ N/(log N)^2`. Cauchy coefficient extraction on a fixed bidisc preserves only the `o(N)` scale. To infer Goldbach one would need an analytic expansion with error `o(N/log^2 N)` (or direct positivity of the `zw` coefficient), uniformly for every target `N`.

**Obstacle 2: geometry.** Existing strong pretentious-correlation theorems inspected concern fixed shifts or fixed-height affine forms averaged over boxes. The pair `(n,N-n)` has a coefficient `-1`, a translation of size `N`, and is a codimension-one reflected slice depending on the target. One cannot directly substitute it into those fixed-form theorems with uniform constants.

**Obstacle 3: approaching `z=0`.** The prime indicator is a derivative at a singular endpoint of density. Uniformity only for each fixed nonzero `z,w` is not enough; differentiation requires uniform analytic control in a neighborhood of zero with constants precise at the prime-density scale.

### D. A second exact generating identity for von Mangoldt weights
Let `d_z(n)` be the multiplicative coefficients of `zeta(s)^z`, so analytically for `Re(s)>1`,
`zeta(s)^z = sum_n d_z(n)n^{-s}`.
Differentiating at `z=0` gives
`log zeta(s)=sum_{n>=2} Lambda(n)/(log n) n^{-s}`.
Therefore
- **[proved_lemma]** `partial_z d_z(n)|_{z=0}=Lambda(n)/log n` for `n>=2`.
Hence the weighted Goldbach convolution is a mixed coefficient/derivative of a fixed-sum generalized-divisor correlation after inserting the factors `log n log(N-n)`.

**Decision.** This reformulation is exact but does not simplify the hard analysis: `d_z` is not uniformly 1-bounded for general complex `z`, and estimating `sum d_z(n)d_w(N-n)` uniformly in fixed `N` is an additive-divisor-type problem. It moves the difficulty from prime detection to a high-precision fixed-sum additive-divisor asymptotic rather than resolving it by pretentious distance alone.

### E. Möbius decomposition + character orthogonality attempt
Using `Lambda(a)=sum_{dm=a} mu(d) log m`,
`R_Lambda(N)=sum_{dm+ek=N} mu(d)mu(e) log m log k` exactly.
For fixed `d,e`, write `g=(d,e)`. Solutions exist only if `g|N`; after division `d=gd'`, `e=ge'`, `N=gN'`, one has `(d',e')=1` and
`d'm + e'k = N'`.
When additionally `(N',e')=1`, `m` lies in the unit residue class `N' (d')^{-1} (mod e')`, so Dirichlet-character orthogonality detects the congruence:
`1_{m == a (mod e')} = (1/phi(e')) sum_{chi mod e'} chi(m) overline{chi(a)}`
for unit `a,m`.

This creates genuinely multiplicative twists such as `mu(d)chi(d)` and suggests applying Halasz/pretentious-distance bounds to internal variables.

**[open] Exact obstruction.** The modulus `e'` is itself an internal summation variable and can be power-sized. A pointwise Halasz estimate for one fixed character does not remain useful after summing over all characters and all such moduli; one needs large-sieve/dispersion control uniform in the moving modulus. Moreover the companion factor `log((N'-d'm)/e')` remains additive/nonmultiplicative, and regions with `(N',e')>1` carry additional local factors. Thus the attempted character decomposition recreates the fixed-`N` signed bilinear/dispersion problem isolated independently in G11 rather than bypassing it.

### F. Preliminary synthesis
The strongest concrete new diagnosis is not that pretentious theory is irrelevant. Rather:
1. it cleanly identifies structured character-like obstructions;
2. fixed-sum geometry makes target-aligned/moving-conductor characters especially strong (`q|N` can produce maximal local correlation);
3. exact generating families place prime detection inside multiplicative correlations, but the required coefficient-scale precision is `N/log^2 N`, much finer than qualitative `o(N)` decorrelation;
4. after Möbius/Vaughan-type decompositions, character orthogonality introduces many moving moduli, so a uniform large-sieve/dispersion theorem is still required.
No Goldbach proof or `candidate_breakthrough` is claimed.


## 2026-08-28 19:55 +08:00 — primary-literature verification and corrections

### Finite sanity check
Created `outputs/G26/sanity_check.py` and `outputs/G26/sanity_check.txt`.
- **[finite_verified]** For quadratic characters modulo each prime `p in {3,5,7,11,13,17,19}`, verified the character-correlation formula for every `1<=N<=2p`: when `p|N`, the sum is `chi(-1)(p-1)`; when `p` does not divide `N`, it is `-chi(-1)`.
- **[finite_verified]** For every even `4<=N<=200`, verified that the coefficient `[zw] C_N(z,w)` equals the ordered prime-pair count.
These computations are only sign/corner-case checks; the identities themselves were proved algebraically above and no infinite inference is made from the computation.

### Correction to the Mangerel 2024 record
The first pass used the older arXiv version, which stated an ineffective sufficiently-large-`N` theorem. The **published journal version is stronger and supersedes that statement**:
- Alexander P. Mangerel, *On a Goldbach-Type Problem for the Liouville Function*, **International Mathematics Research Notices** 2024(16), 11865–11877; published 2024-07-03; DOI `10.1093/imrn/rnae149`; arXiv `2404.12117`; URLs `https://academic.oup.com/imrn/article/2024/16/11865/7704606` and `https://arxiv.org/abs/2404.12117`.
- **[literature] Theorem 1.2 (published version):** if `N>=11`, then `|L_lambda(N)|<N-1`; equality occurs iff `N in {2,3,5,10}`. Remark 1 explicitly says the older version had an ineffective `N0`, while the published proof became effective/elementary.
- The prime-target rigidity mechanism remains present in the published proof strategy: Proposition 2.4 gives the dilation identity for `S_lambda`, and Lemma 2.5 shows (under the extremal hypothesis and a primitive root) that `lambda(n)=chi_p(n)` for all `n<p`. Thus the moving-conductor pretentious reinterpretation remains valid, but the earlier statement about ineffectivity is obsolete and will **not** appear in RESULT.md.

### Quantitative stability already exists in Fourier-dilation form
A second primary source changes the status of the speculative stability idea:
- Alexander P. Mangerel, *On Shusterman's Goldbach-type problem for sign patterns of the Liouville function*, arXiv `2412.17199v1`, submitted 2024-12-23; arXiv DOI `10.48550/arXiv.2412.17199`; URL `https://arxiv.org/abs/2412.17199`.
- **[literature] Theorem 1.2:** assuming GRH, every sufficiently large even `N` has `a+b=N` with `lambda(a)=lambda(b)=-1`.
- **[literature] Proposition 1.4:** assuming GRH, for prime `N` every Liouville sign pattern occurs `>> N exp(-C(log log N)^6)` times.
- **[literature] Proposition 2.1:** sparsity of the exceptional set where a chosen relation between `lambda(n)` and `lambda(N-n)` fails forces an *approximate dilation symmetry* of the finite Fourier coefficients. Proposition 2.2 (GRH) then finds primes at which the needed dilation symmetry fails, using character orthogonality and prime character-sum bounds.

**Decision / corrected status.** A quantitative *Fourier-rigidity* stability mechanism for near-extremal fixed-sum Liouville correlation is therefore already in the literature. What was not located is a theorem converting that stability into a sufficiently strong **pretentious-distance bound on the thin prime/P2-supported correlation**, nor an unconditional estimate at the Goldbach scale. The GRH sign-pattern theorem is explicitly weaker than binary Goldbach; its introduction notes that GRH itself is not known to imply binary Goldbach.

### Pretentious-correlation literature ledger
1. **Terence Tao**, *The logarithmically averaged Chowla and Elliott conjectures for two-point correlations*, arXiv `1509.05422`, submitted 2015-09-17, arXiv DOI `10.48550/arXiv.1509.05422`, URL `https://arxiv.org/abs/1509.05422`.
   - **[literature]** Proves logarithmically averaged cancellation for two **fixed distinct affine forms/shifts**, and a logarithmically averaged Elliott theorem for bounded multiplicative functions.
   - **Obstacle:** the Goldbach reflection has a target-sized moving shift and needs an unweighted pointwise coefficient for every `N`.

2. **Terence Tao and Joni Teräväinen**, *The structure of logarithmically averaged correlations of multiplicative functions, with applications to the Chowla and Elliott conjectures*, arXiv `1708.02610`, submitted 2017-08-08; Duke Math. J. 168(11) (2019), 1977–2027; DOI `10.1215/00127094-2019-0002`; URL `https://arxiv.org/abs/1708.02610`.
   - **[literature]** Their correlation sequence is periodic/character-isotypic when the product weakly pretends to a Dirichlet character, and vanishes when it does not weakly pretend to any character.
   - **Obstacle:** it is a logarithmically averaged fixed-shift structural theorem, not a uniform fixed-sum theorem with conductor allowed to move with `N`.

3. **Oleksiy Klurman**, *Correlations of multiplicative functions and applications*, arXiv `1603.08453`, submitted 2016-03-28; Compositio Math. 153(8) (2017), 1622–1657; DOI `10.1112/S0010437X17007163`; URL `https://arxiv.org/abs/1603.08453`.
   - **[literature] Theorem 1.3 / Corollary 1.4:** local-to-global asymptotics for bounded pretentious functions evaluated on fixed polynomials/linear forms with nonzero resultant.
   - **[literature] Theorem 1.5:** if `f` pretends to `chi(n)n^{it}`, fixed-shift autocorrelations have explicit local factors; in particular the mean is `o(1)` unless the conductor is arithmetically compatible with the shift (`q | d product_{p|q} p` in the paper's formulation).
   - **[literature] Theorem 1.9 (Brüdern):** binary additive representation asymptotic for **multiplicative sets of positive density**.
   - **Obstacle:** the prime set has zero density, and the Goldbach form has target-dependent height/resultant. Theorem 1.5 is conceptually supportive of the target/conductor alignment found above, but it concerns a fixed shift `d`.

4. **Oleksiy Klurman and Alexander P. Mangerel**, *Effective Asymptotic Formulae for Multilinear Averages of Multiplicative Functions*, arXiv `1708.03176`, submitted 2017-08-10; arXiv DOI `10.48550/arXiv.1708.03176`; URL `https://arxiv.org/abs/1708.03176`.
   - **[literature] Theorem 1.2:** explicit local-to-global formula for 1-bounded multiplicative functions on a primitive system of affine forms of bounded height. The forms are defined with **non-negative integer coefficients**, pairwise linear independence, and the height bound is part of the quantitative hypotheses.
   - **[literature] Proposition 1.6:** quantitative vanishing when one function is suitably nonpretentious, again for bounded-height fixed affine systems.
   - **Obstacle:** `(n,N-n)` is not directly an admissible uniformly bounded-height system in this formulation; more importantly, the theorem averages a box of independent variables rather than a single target-dependent reflected slice.

5. **Oleksiy Klurman, Alexander P. Mangerel, Joni Teräväinen**, *On Elliott's conjecture and applications*, arXiv `2304.05344v2`, submitted 2023-04-11, revised 2023-05-26; arXiv DOI `10.48550/arXiv.2304.05344`; listed by Joni Teräväinen as forthcoming in *Proceedings of the London Mathematical Society*; URL `https://arxiv.org/abs/2304.05344`.
   - **[literature] Theorem 1.2:** for a nonpretentious multiplicative function, fixed-shift two-point correlations vanish along a set of scales of full upper logarithmic density.
   - **[literature] Theorem 1.6:** moderately nonpretentious functions satisfy Elliott correlations at almost all scales, again for fixed shifts.
   - **Obstacle:** “almost all scales” and “fixed shifts” do not yield every fixed Goldbach target; Proposition 1.3 also shows that exceptional-scale behavior can be essentially extremal for general nonpretentious functions, warning against silently upgrading dense-scale results to all scales.

### Current-literature search decision
Targeted arXiv searches for 2025–2026 work on pretentious/multiplicative `N-n` correlations surfaced Mangerel's 2024 fixed-sum paper and the 2024 GRH sign-pattern sequel as the directly relevant fixed-sum results; no later direct pretentious fixed-sum theorem was surfaced by those searches. This is a search result, **not** a proof that no such paper exists.


## 2026-08-28 20:01 +08:00 — strongest pretentious-distance reduction found

### G. Uniform strong nonpretentiousness of the prime-generating circle
Fix `0<r<1` and put `z=r exp(i theta)`. Recall `f_z(n)=z^{Omega(n)}`. For any Dirichlet character `chi` (of any modulus, including a modulus depending on `x` or the target) and any real `t`, compare `f_z` to `g(n)=chi(n)n^{it}`.

At every prime `p`, `|g(p)|` is either `1` (if `p` is coprime to the conductor/modulus) or `0` (if the character vanishes there). Hence
`Re(f_z(p) overline{g(p)}) <= |f_z(p)| |g(p)| <= r`.
Therefore, term by term,
`1-Re(f_z(p) overline{g(p)}) >= 1-r`.
Summing gives the exact uniform bound

`D(f_z, chi(n)n^{it}; x)^2 >= (1-r) sum_{p<=x} 1/p`.

Using Mertens' theorem for primes,
`D^2 >= (1-r) log log x + O(1)`.

- **[proved_lemma]** For each fixed `r<1`, the entire circle `{f_z: |z|=r}` is quantitatively strongly nonpretentious **uniformly over all Dirichlet characters, all moduli, and all real Archimedean twists `t`**. No small- or fixed-conductor caveat is needed for this lower bound.
- This is stronger, for this specially chosen family, than merely knowing nonpretentiousness to the principal character.

**Important decision.** The moving-conductor obstruction from the Liouville extremal problem disappears at the level of this damped generating family because `|f_z(p)|=r<1` leaves a uniform radial gap from every unimodular character twist. Consequently, if a sufficiently strong fixed-sum Elliott theorem existed whose hypothesis were only this pretentious-distance divergence, the family would satisfy its structural hypothesis uniformly. The remaining failure is therefore not lack of pretentious distance; it is the absence of a theorem in the **reflected, target-dependent geometry at prime-density precision**.

### H. Exact coefficient integral over strongly nonpretentious multiplicative functions
Because `C_N(z,w)` is a finite polynomial, Cauchy's coefficient formula on the bidisc of any fixed radius `r in (0,1)` gives

`G(N)=[zw] C_N(z,w)`
`= (1/(2pi)^2 r^2) integral_0^{2pi} integral_0^{2pi}`
`    C_N(r e^{i theta}, r e^{i phi}) e^{-i(theta+phi)} dtheta dphi`.

Thus the Goldbach count is **exactly a Fourier coefficient of fixed-sum correlations of uniformly strongly nonpretentious, 1-bounded, completely multiplicative functions**.

- **[proved_lemma]** This is an exact reduction; no limit or heuristic is involved.
- **[proved_lemma: precision requirement]** Suppose one has an analytic model `M_N(z,w)` on `|z|,|w|<=r` and a boundary estimate
  `sup_{|z|=|w|=r} |C_N(z,w)-M_N(z,w)| <= E_N`.
  Then Cauchy's formula gives
  `|[zw]C_N-[zw]M_N| <= E_N/r^2`.
  Hence, if the model's `zw` coefficient is of Hardy–Littlewood size `asymp N/log^2 N`, a sufficient uniform error is `E_N=o(N/log^2 N)` (or any explicit smaller-than-main-term bound). A qualitative `E_N=o(N)` does not suffice.

This quantifies the scale mismatch in a way that directly uses pretentious functions: current Elliott/Chowla-type decorrelation statements naturally target normalized `o(1)` or `o(N)` errors, whereas coefficient extraction for primes requires two extra logarithms of precision and a correctly computed local main coefficient.

### I. Character-twisted prime-generating family
For a Dirichlet character `chi`, define
`f_{z,chi}(n)=chi(n) z^{Omega(n)}`.
This is multiplicative and 1-bounded for `|z|<=1`, and
`partial_z f_{z,chi}(n)|_{z=0} = chi(n) 1_P(n)`.
Therefore character-twisted Goldbach sums are also exact `zw` coefficients of multiplicative fixed-sum correlations.

When a character modulus `q` divides the target `N`, every prime pair `p+(N-p)=N` with both primes coprime to `q` obeys
`chi(p) overline{chi(N-p)} = overline{chi(-1)}`,
because `N-p == -p (mod q)` and `|chi(p)|=1` on units.

- **[proved_lemma]** A target-aligned opposite-character twist is constant-phase on all unit-supported Goldbach representations. Up to the finitely many possible representations involving primes dividing `q`, it is just `overline{chi(-1)}` times the ordinary prime-pair sum.
- **Decision.** Such a twist does not manufacture cancellation or positivity; it diagonalizes the local reflection and shows again that conductor alignment is structural. Character twists are useful for organizing local factors, not as a standalone source of a pointwise Goldbach lower bound.

### J. Exact blocker distilled
The route now has a particularly sharp form:
1. `G(N)` is an exact coefficient integral of correlations `C_N(z,w)` of strongly nonpretentious completely multiplicative functions on any fixed circle `|z|=|w|=r<1`.
2. Pretentious distance is uniformly large against **all** character/Archimedean twists on that circle.
3. Existing fixed-shift pretentious theorems cannot be applied because `N-n` is a target-sized reflected shift/slice.
4. Even a hypothetical qualitative reflected theorem `C_N(z,w)=o(N)` uniformly on the circle would be quantitatively too weak; coefficient extraction needs a local main-term expansion with error `o(N/log^2 N)` for every even `N`.
5. At that precision, one is effectively confronting the same singular-series/minor-arc or additive-divisor information as binary Goldbach itself.

This is the best constructive reduction found in G26. It is labeled **[proved_lemma + open analytic bridge]**, not `candidate_breakthrough`.


## 2026-08-28 20:08 +08:00 — newest fixed-sum literature: 2025 rigidity and 2026 Corradi–Kátai progress

### K. Mangerel 2025 makes target-character rigidity quantitative
Primary source verified: Alexander P. Mangerel, *On a rigidity property for quadratic Gauss sums*, arXiv `2502.16014`, submitted 2025-02-22; URL `https://arxiv.org/abs/2502.16014`. The author's current publication page lists it as **Mathematika (to appear)**; no journal DOI was located in this turn.

- **[literature] Theorem 1.1.** For prime `N`, `c>1/4`, and a `±1`-valued multiplicative `f`, if the finite Fourier sums `S_f(a)=sum_{n<N}f(n)e(na/N)` obey a nontrivial approximate dilation law
  `max_{p<=N^c} (1/N) sum_{a mod N}|S_f(ap)-g(p)S_f(a)|^2 <= N/M`,
  then `f` agrees with a real character modulo `N` at all but `O(N/sqrt(M))`-scale many integers (the paper gives the precise quantitative conclusion), with stronger identification when `M` is large.
- **[literature] Corollary 1.2.** Applied to Liouville, an `o(N)` version of this approximate dilation symmetry for all primes `p<=N^c`, `c>1/4`, forces the quadratic `L`-function modulo `N` to have a real zero within `O(1/log N)` of `1`.
- **[literature] Theorem 1.3.** Under a stated Littlewood-type zero-free hypothesis, the rigidity is extended to any fixed `c>0` outside a sparse prime set.
- **[literature] Remark 4.** Extending the method from `±1`-valued functions to general `S^1`-valued functions or higher-order roots, or from prime to composite `N`, presents substantial additional challenges and is not handled by the paper.

**Decision.** The moving-character phenomenon is now not merely an extremal curiosity: a quantitative inverse theorem exists for a specific Fourier-dilation signature. It is highly relevant to fixed-sum Liouville correlations. But it does not provide the direct theorem G26 would need: our damped generating functions `z^{Omega}` are complex-valued with modulus `<1`, and the theorem neither estimates their reflected sum nor gives the `N/log^2 N` coefficient-scale asymptotic required for prime extraction.

### L. Correction: a direct binary Liouville paper appeared on 2026-08-13
The earlier TRACE sentence saying targeted searches had surfaced no later direct fixed-sum theorem is superseded by the following current primary source:

- **Krishnarjun Krishnamoorthy**, *On a conjecture of Corradi and Katai*, arXiv `2608.13266v1`, submitted **2026-08-13**, URL `https://arxiv.org/abs/2608.13266`.
- The arXiv abstract was accessible, but the web full-text endpoint was not. To avoid relying on a secondary summary, the exact arXiv source archive was downloaded from `https://export.arxiv.org/e-print/2608.13266` into `outputs/G26/lit2608/`, extracted locally, and the TeX theorem statements were read directly. This stayed entirely within G26's write scope.
- A first PowerShell `Select-String` regex used to locate theorem text failed because `\_` was parsed as an invalid regex escape. This was an infrastructure/search failure only; the source was then searched successfully with a short Python text reader. No mathematical inference used the failed command.

**[literature] Main theorem for `k>=3`.** With
`G_k(N)=sum_{a_1+...+a_k=N} lambda(a_1)...lambda(a_k)`, the paper proves, for every fixed `k>=3` and every `A>0`,
`|G_k(N)| <<_{A,k} N^{k-1}/log^A N` pointwise as `N->infinity`.

**[literature] Binary theorem — crucially averaged, not pointwise.** For `delta>0` define
`K(delta)={N: |G_2(N)|>delta N}`.
The paper's binary theorem states, for every `A>0`,
`|K(delta) cap [1,X]| <<_A delta^{-2} X/log^A X`.
It concludes only
`liminf_{N->infinity}|G_2(N)|/N=0`.
The paper explicitly says the Corradi–Kátai conjecture `|G_2(N)|=o(N)` remains conjectural and that the binary theorem is a partial result.

**[literature] Exact hidden averaging mechanism.** Proposition “Two norm average” proves
`sum_{n<=X} |G_2(n)/n|^2 <<_A X/log^A X`.
The proof passes through the fourth moment of the Liouville exponential sum and Parseval, using Davenport's uniform exponential-sum bound. The exceptional-set theorem then follows by dropping nonnegative terms and Chebyshev/Markov-type counting:
`|K(delta) cap [X]| delta^2 <= sum_{n in K(delta)} |G_2(n)/n|^2`.

**Decision / relevance.** This is the newest direct progress located on exactly the reflected binary Liouville correlation, and it sharply confirms G26's uniformity diagnosis: even very strong Fourier cancellation for Liouville yields an excellent density estimate only after averaging the squared fixed-sum coefficients over the target `N`. It does **not** give `G_2(N)=o(N)` for every target. Therefore it cannot supply the pointwise reflected theorem needed for the `z^{Omega}` coefficient route, much less the stronger `o(N/log^2 N)` prime-density precision.

### M. Updated literature frontier
The relevant progression now looks like:
1. fixed-shift pretentious/Elliott theorems: strong cancellation/structure, but fixed translation and/or logarithmic/dense-scale averaging;
2. Mangerel 2024: any nontrivial cancellation for the full-support reflected Liouville convolution at **every** `N`, exactly classifying equality;
3. Mangerel 2024 sign-pattern sequel: under GRH, many every-pattern solutions in fixed-sum geometry for sufficiently large prime/even targets, still not prime support;
4. Mangerel 2025: quantitative inverse/rigidity theorem turning approximate Fourier dilation symmetry into a target-modulus real character obstruction;
5. Krishnamoorthy 2026: arbitrary log-power cancellation for `k>=3`, and arbitrary log-power density bounds for exceptional targets in the binary `k=2` case — but **not** pointwise `o(N)`.

None of these supplies the uniform boundary asymptotic for `C_N(z,w)` at error `o(N/log^2 N)` for every even `N` required by the exact prime-generating reduction.


## 2026-08-28 20:14 +08:00 — sharpened direct interface to the von Mangoldt correlation

### N. Correction/sharpening: the generalized-divisor family is 1-bounded on the unit disk
Earlier in Section D I noted that `d_z` is not uniformly 1-bounded for general complex `z`. That is true without a restriction on `z`, but the relevant coefficient extraction can be done on any fixed circle `|z|=r<1`, where a stronger fact holds.

Let `d_z` be defined by `zeta(s)^z=sum_n d_z(n)n^{-s}` for `Re(s)>1`. At a prime power,
`d_z(p^k)=z(z+1)...(z+k-1)/k!` for `k>=1`.
If `|z|<=1`, then
`|z+j| <= |z|+j <= j+1`,
so every local coefficient has `|d_z(p^k)|<=1`; multiplicativity gives `|d_z(n)|<=1` for all `n`.

- **[proved_lemma]** `d_z` is a 1-bounded multiplicative function throughout the closed unit disk.
- Since `d_z(p)=z`, for fixed `|z|=r<1` the same termwise argument as for `z^{Omega}` gives, uniformly in every Dirichlet character `chi` of arbitrary modulus and every real `t`,
  `D(d_z, chi(n)n^{it};x)^2 >= (1-r) sum_{p<=x}1/p`.
Thus the direct generalized-divisor family tied to `Lambda` is also uniformly strongly nonpretentious on every fixed inner circle.

### O. Exact normalized-von-Mangoldt coefficient identity
Differentiating `zeta(s)^z` at `z=0` gives
`partial_z d_z(n)|_{z=0}=Lambda(n)/log n` for every `n>=2`.
Define the finite additive convolution
`H_N(z,w)=sum_{2<=n<=N-2} d_z(n)d_w(N-n)`.
Then

`[zw] H_N(z,w) = partial_z partial_w H_N(0,0)`
`= sum_{2<=n<=N-2} Lambda(n)Lambda(N-n)/(log n log(N-n)) =: Q(N)`.

- **[proved_lemma]** `Q(N)` is an exact mixed coefficient of fixed-sum correlations of 1-bounded multiplicative functions which are uniformly strongly nonpretentious on any chosen coefficient-extraction circle `|z|=|w|=r<1`.
- If `n=p^a`, then `Lambda(n)/log n=1/a`; otherwise it is zero. Hence `Q(N)` is a nonnegative weighted count of representations of `N` by two prime powers, and every true prime-prime representation has weight exactly `1`.

Let `G(N)` denote the ordered prime-prime count. The contamination `Q(N)-G(N)` comes only from representations in which at least one summand is a proper prime power `p^a`, `a>=2`. There are `O(sqrt(N) log N)` proper prime powers below `N` by the elementary bound obtained by summing `N^{1/a}` over `2<=a<=log_2 N`; each determines at most one complementary summand. Since all weights are at most `1`,

`0 <= Q(N)-G(N) = O(sqrt(N) log N)`.

- **[proved_lemma]** Any pointwise lower bound `Q(N) >= c N/log^2 N` with fixed `c>0` for all sufficiently large even `N` implies Goldbach for all sufficiently large even `N`, because `sqrt(N)log N=o(N/log^2 N)`. A finite closure would still be required for the remaining `N`.

This connects G26 directly to the user's target `Lambda(n)Lambda(N-n)`: `Q(N)` is the logarithmically normalized version of that fixed additive correlation, encoded as a coefficient of multiplicative functions. If desired, the full `Lambda` weights can be reinserted through the deterministic factors `log n log(N-n)`; the normalized form is analytically cleaner and already sufficient for Goldbach at the expected scale.

### P. Cauchy reduction for `Q(N)`
For any fixed `0<r<1`, Cauchy's formula gives

`Q(N) = (1/(2pi)^2 r^2) integral integral H_N(r e^{i theta},r e^{i phi}) e^{-i(theta+phi)} dtheta dphi`.

Therefore a sufficient analytic theorem would be a uniform local-to-global model `M_N(z,w)` on the torus `|z|=|w|=r` such that
1. the model coefficient satisfies `[zw]M_N >= c N/log^2 N` for every sufficiently large even `N`, with the expected positive local factor; and
2. `sup_{|z|=|w|=r}|H_N(z,w)-M_N(z,w)|=o(N/log^2 N)` uniformly in every such `N`.

Then `Q(N)>=cN/(2log^2N)` eventually, after adjusting constants, and the proper-prime-power contamination is lower order.

- **[conditional, sufficient theorem]** The two boundary-model conditions above imply strong Goldbach for all sufficiently large even `N`, and an explicit finite check below the threshold would imply the full conjecture.
- **[open]** No current pretentious-correlation theorem located here supplies these conditions. The pretentious-distance hypothesis is exceptionally favorable — uniformly divergent against every character/twist — but the known theorems lose on reflected geometry, target averaging, and/or quantitative precision.

### Q. Why this does not secretly prove Goldbach
This reduction stress-tests the tempting inference “strongly nonpretentious on the boundary => small reflected convolution => coefficient control.” The inference is invalid for three independent reasons:
- Pretentious distance is a one-variable multiplicative statistic; a pointwise additive Fourier coefficient can remain large even when all one-variable means are small.
- Known binary fixed-sum Liouville work in 2026 reaches strong **mean-square over targets**, not pointwise decorrelation for each target.
- Even pointwise qualitative decorrelation `H_N=o(N)` would not isolate a coefficient whose natural scale is only `N/log^2 N`; two logarithms of quantitative precision plus the correct local main term are needed.

Thus the new generating-function interface is a rigorous reformulation/sufficient criterion, not a candidate proof.


## 2026-08-28 20:18 +08:00 — final synthesis checkpoint before hashing
- `RESULT.md` has been replaced with the final self-contained G26 conclusion and sanity-checked for placeholder remnants and unexpected control characters.
- Final claim status remains **`open`**; no proof/disproof of binary Goldbach and no `candidate_breakthrough` claim.
- Best internally proved contribution: exact prime / normalized-von-Mangoldt coefficient families (`z^{Omega}` and `d_z`) whose boundary functions on every fixed inner circle are uniformly strongly nonpretentious against all Dirichlet characters of arbitrary modulus and all `n^{it}` twists.
- Exact remaining analytic bridge: derive a correct local main term for the reflected correlation for **every** even target with uniform boundary error `o(N/log^2 N)` (or a comparably strong one-sided coefficient estimate). Current pretentious/fixed-shift theory does not provide this.
- Ranked unresolved blockers to report: pointwise reflected transfer; prime-density precision; parity/thin prime support; target-aligned local character structure; moving-modulus signed bilinear summation; elimination of exceptional targets; eventual effectivity/finite closure.
- Newest primary-source boundary checked: Krishnamoorthy, arXiv:2608.13266v1 (2026-08-13), whose binary theorem is derived from `sum_{n<=X}|G_2(n)/n|^2 <<_A X/log^A X` and hence leaves an exceptional set rather than proving pointwise `G_2(N)=o(N)`.
- Durable session remains `s_44316d046a932ab2f08eb8d2`, run `r_7d3457fd4024cf180a62f9f3`, Goal plan `d88d7ae9a0aa476793c63cc6ccd288a5`; steps 1–5 completed, closeout step active.
- Next operations are mechanical only: compute SHA-256 of the now-frozen `RESULT.md`, append the digest here, mark the LWS child complete with `sha256:<digest>`, then finish Goal/session status. `RESULT.md` will not be modified after hashing.

## 2026-08-28 20:20 +08:00 — RESULT hash
- Frozen `RESULT.md` SHA-256: `95d7d03a42f620445b67ef88d4218cfee12962f4770f8f14066ce8ee50d0cdb0`.
- Completion reference to use for LWS: `sha256:95d7d03a42f620445b67ef88d4218cfee12962f4770f8f14066ce8ee50d0cdb0`.

