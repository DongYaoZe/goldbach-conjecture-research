# G26 RESULT — pretentious multiplicative-function methods for fixed binary Goldbach correlation

## Overall status

**`open` — no proof or disproof of the strong Goldbach conjecture is claimed. No `candidate_breakthrough` is claimed.**

This child found a useful exact reformulation and a sharp diagnosis of what pretentious distance does and does not buy for the fixed reflected correlation

\[
R_\Lambda(N)=\sum_{1\le n<N}\Lambda(n)\Lambda(N-n).
\]

The strongest internally proved facts are:

1. **`proved_lemma` — exact prime-generating multiplicative family.** If
   \[
   f_z(n)=z^{\Omega(n)},\qquad |z|\le1,
   \]
   then `f_z` is completely multiplicative and
   \[
   \partial_z f_z(n)|_{z=0}=1_{\mathbb P}(n)\quad(n\ge2).
   \]
   Hence the ordered Goldbach count is exactly the `zw` coefficient of
   \[
   C_N(z,w)=\sum_{1\le n<N}f_z(n)f_w(N-n).
   \]

2. **`proved_lemma` — uniform pretentious-distance information genuinely survives moving conductors.** Fix any `0<r<1`. For every `|z|=r`, every Dirichlet character `chi` of **arbitrary modulus** (even one depending on `N`), and every real `t`,
   \[
   \mathbb D(f_z,\chi n^{it};x)^2
   \ge (1-r)\sum_{p\le x}\frac1p
   =(1-r)\log\log x+O(1).
   \]
   The same statement holds for the generalized-divisor coefficients `d_z` of `zeta(s)^z`. Thus these coefficient-extraction families are uniformly strongly nonpretentious against all character and Archimedean twists; small/fixed conductor is not required.

3. **`proved_lemma` — direct interface to a normalized von Mangoldt convolution.** Let
   \[
   \zeta(s)^z=\sum_{n\ge1}d_z(n)n^{-s}\qquad(\Re s>1).
   \]
   For `|z|<=1`, `d_z` is multiplicative and 1-bounded, and
   \[
   \partial_z d_z(n)|_{z=0}=\frac{\Lambda(n)}{\log n}\quad(n\ge2).
   \]
   Thus
   \[
   H_N(z,w)=\sum_{2\le n\le N-2}d_z(n)d_w(N-n)
   \]
   satisfies
   \[
   [zw]H_N=Q(N):=
   \sum_{2\le n\le N-2}
   \frac{\Lambda(n)\Lambda(N-n)}{\log n\log(N-n)}.
   \]
   Proper-prime-power contamination obeys
   \[
   0\le Q(N)-G(N)=O(\sqrt N\log N),
   \]
   where `G(N)` is the ordered prime-prime representation count. Therefore any uniform lower bound
   \[
   Q(N)\gg \frac{N}{\log^2N}
   \]
   for all sufficiently large even `N` would imply Goldbach for all sufficiently large even `N`.

4. **`proved_lemma` — exact coefficient-scale requirement.** On any fixed circle `|z|=|w|=r<1`, Cauchy's formula expresses `G(N)` or `Q(N)` exactly as a double Fourier coefficient of the corresponding reflected multiplicative correlation. If a model `M_N(z,w)` satisfies a uniform boundary error `E_N`, then the coefficient error is at most `E_N/r^2`. Since the desired coefficient has scale `N/log^2N`, a qualitative reflected decorrelation `o(N)` is **not enough**: one needs the correct local main term and error `o(N/log^2N)` (or another inequality that directly forces a positive coefficient) for every target.

5. **`proved_lemma` — target-aligned characters can be maximally structured.** For Dirichlet characters extended by zero off the units,
   \[
   J_N(\chi,\psi;q):=\sum_{a\bmod q}\chi(a)\psi(N-a).
   \]
   If `q|N`, then
   \[
   J_N(\chi,\psi;q)=\psi(-1)\sum_{a\bmod q}\chi(a)\psi(a),
   \]
   so it equals `psi(-1)phi(q)` when `chi*psi` is principal on the units and vanishes otherwise. Thus a character pair can be maximally correlated precisely when its modulus is aligned with the target. Pretentious theory must retain such structured pieces rather than discard them.

The central negative conclusion is correspondingly sharp:

> **`open`** Pretentious distance itself is not the missing input. For the exact generating families above, the distance is already uniformly large against every character/twist. What is missing is a theorem converting that one-variable nonpretentiousness into a **pointwise, reflected, target-dependent two-variable correlation asymptotic at the `N/log^2 N` scale**.

That bridge is not supplied by current fixed-shift Elliott/Chowla theory, by current fixed-sum Liouville rigidity theory, or by the newest 2026 binary Liouville mean-square result.

---

## 1. Exact multiplicative reformulations

### 1.1 Prime indicator as a derivative of a completely multiplicative family

Define
\[
f_z(n)=z^{\Omega(n)},\qquad f_z(1)=1.
\]
Because `Omega(mn)=Omega(m)+Omega(n)`, `f_z` is completely multiplicative. For `n>=2`,
\[
\left.\frac{d}{dz}z^{\Omega(n)}\right|_{z=0}
=
\begin{cases}
1,&\Omega(n)=1,\\
0,&\Omega(n)\ne1,
\end{cases}
=1_{\mathbb P}(n).
\]
The equality `Omega(n)=1 iff n is prime` is exact, including multiplicity.

Hence, for
\[
C_N(z,w)=\sum_{1\le n<N}z^{\Omega(n)}w^{\Omega(N-n)},
\]
we have
\[
\boxed{G(N)=[zw]C_N(z,w)=\partial_z\partial_wC_N(0,0).}
\]

This is not a heuristic, limiting identity, or sieve approximation. It places the strong Goldbach count itself inside a family of bounded multiplicative correlations.

### 1.2 Uniform strong nonpretentiousness on every inner coefficient circle

Fix `r in (0,1)` and `|z|=r`. Using the standard pretentious distance
\[
\mathbb D(f,g;x)^2
=\sum_{p\le x}\frac{1-\Re(f(p)\overline{g(p)})}{p},
\]
let `g(n)=chi(n)n^{it}` for any Dirichlet character `chi` and real `t`. At a prime `p`, `|g(p)|` is `0` or `1`, while `|f_z(p)|=r`. Therefore
\[
\Re(f_z(p)\overline{g(p)})\le r
\]
term by term, so
\[
\boxed{
\mathbb D(f_z,\chi n^{it};x)^2
\ge(1-r)\sum_{p\le x}\frac1p.
}
\]
Mertens' theorem for primes gives divergence like `(1-r)log log x`.

**Status: `proved_lemma`.** The bound is uniform over `chi`, its modulus, and `t`. In particular, allowing the conductor to move with the target does not weaken this specific lower bound.

This is the cleanest answer G26 found to the user's request for “pretentious distance [giving] useful uniform information”: it gives exceptionally strong uniform information, but that information alone does not control the reflected additive coefficient.

### 1.3 Direct normalized-`Lambda` family

Let `d_z` be the multiplicative coefficients of `zeta(s)^z`. At prime powers,
\[
d_z(p^k)=\frac{z(z+1)\cdots(z+k-1)}{k!}.
\]
If `|z|<=1`, then `|z+j|<=j+1`, so `|d_z(p^k)|<=1` and hence `|d_z(n)|<=1` multiplicatively.

Differentiating `zeta(s)^z` at `z=0`,
\[
\log\zeta(s)=\sum_{n\ge2}\frac{\Lambda(n)}{\log n}n^{-s},
\]
which proves
\[
\partial_zd_z(n)|_{0}=\Lambda(n)/\log n.
\]
Also `d_z(p)=z`, so the identical uniform pretentious-distance lower bound applies to `d_z` on `|z|=r<1`.

Therefore
\[
\boxed{Q(N)=[zw]\sum_{n=2}^{N-2}d_z(n)d_w(N-n)}
\]
with `Q(N)` as defined above.

For a prime power `p^a`, `Lambda(p^a)/log(p^a)=1/a`; otherwise it is zero. Consequently `Q(N)` is a positive weighted count of prime-power pairs, with true prime-prime pairs having weight `1`. The number of proper prime powers below `N` is `O(sqrt(N)log N)`, giving the stated contamination bound.

The full `R_Lambda(N)` can also be recovered by adding the deterministic logarithmic factors `log n log(N-n)` (equivalently via mixed parameter derivatives), but `Q(N)` is cleaner and already sufficient at the Hardy–Littlewood scale.

---

## 2. Cauchy coefficient extraction exposes the exact quantitative gap

For any fixed `r in (0,1)`, since `C_N` and `H_N` are finite polynomials,
\[
[zw]F_N(z,w)=\frac{1}{(2\pi)^2r^2}
\int_0^{2\pi}\int_0^{2\pi}
F_N(re^{i\theta},re^{i\phi})e^{-i(\theta+\phi)}\,d\theta\,d\phi.
\]

Thus Goldbach is an exact Fourier coefficient of reflected correlations of uniformly strongly nonpretentious multiplicative functions.

Suppose one could prove a model formula
\[
H_N(z,w)=M_N(z,w)+E_N(z,w)
\]
uniformly on `|z|=|w|=r`, with
\[
\sup|E_N(z,w)|=o(N/\log^2N)
\]
and a positive model coefficient
\[
[zw]M_N(z,w)\ge c\frac{N}{\log^2N}
\]
uniformly for every large even `N`. Cauchy's formula would give `Q(N)>>N/log^2N`; after subtracting proper-prime-power contamination, `G(N)>0` for every sufficiently large even `N`.

**Status: `conditional`.** This is a rigorous sufficient theorem.

**Status: `open`.** No theorem located here establishes it. The difficulty is not checking the pretentious-distance hypothesis: that part is already uniform and elementary. The difficulty is the fixed reflected Fourier coefficient, its local main term, and two logarithms of additional precision.

A merely qualitative theorem
\[
H_N(z,w)=o(N)
\]
would leave an error potentially much larger than `N/log^2N` after coefficient extraction and therefore would not imply Goldbach.

---

## 3. Character/twist decompositions and the moving-modulus obstruction

### 3.1 Exact local character geometry

For
\[
J_N(\chi,\psi;q)=\sum_{a\bmod q}\chi(a)\psi(N-a),
\]
if `q|N` then `N-a congruent -a (mod q)` and
\[
J_N=\psi(-1)\sum_a\chi(a)\psi(a).
\]
Character orthogonality on the unit group proves the maximal/zero dichotomy stated above.

If `q` is prime and `q` does not divide `N`, changing variables `a=Nx` gives
\[
J_N(\chi,\psi;q)=\chi(N)\psi(N)J(\chi,\psi),
\]
where `J(chi,psi)` is the classical Jacobi sum. Thus the local structure changes sharply when the target becomes divisible by the modulus.

For a character-twisted prime-generating family
\[
f_{z,\chi}(n)=\chi(n)z^{\Omega(n)},
\]
we have `partial_z f_{z,chi}|_0=chi(n)1_P(n)`. If `q|N`, then for any prime pair with both primes coprime to `q`,
\[
\chi(p)\overline{\chi(N-p)}=\overline{\chi(-1)}.
\]
So an opposite-character twist has constant phase on the unit-supported Goldbach representations. It organizes local factors but does not create cancellation that proves positivity.

### 3.2 Möbius decomposition of the original von Mangoldt correlation

The exact identity
\[
\Lambda(a)=\sum_{dm=a}\mu(d)\log m
\]
gives
\[
R_\Lambda(N)=
\sum_{dm+ek=N}\mu(d)\mu(e)\log m\log k.
\]
Writing `g=(d,e)` shows immediately that a packet contributes only when `g|N`. After dividing by `g`, with coprime `d',e'`, the equation becomes
\[
d'm+e'k=N'.
\]
When the relevant residue is a unit, Dirichlet-character orthogonality detects the congruence class of `m` modulo `e'`, producing twists such as `mu(d)chi(d)`.

This appears promising from a pretentious viewpoint because `mu*chi` is strongly nonpretentious in many regimes. But the decomposition does **not** decouple into one fixed character problem:

- `e'` is an internal summation variable and can be power-sized;
- one must sum over all characters of many moving moduli;
- the complementary factor remains additively coupled to `N'-d'm`;
- non-unit cases and factors dividing `N` create additional structured local terms;
- applying absolute values destroys exactly the signed cancellation one hopes to exploit.

**Status: `open`.** To make this route useful one needs a uniform large-sieve/dispersion/bilinear theorem after the pretentious one-variable input. This reproduces the fixed-`N` signed bilinear obstacle independently isolated in G11 rather than bypassing it.

---

## 4. What current primary literature actually gives

### 4.1 Fixed shifts: powerful pretentious structure, wrong geometry

**`literature` — Terence Tao**, *The logarithmically averaged Chowla and Elliott conjectures for two-point correlations*, arXiv:1509.05422, submitted 2015-09-17.  
URL: https://arxiv.org/abs/1509.05422  
arXiv DOI: https://doi.org/10.48550/arXiv.1509.05422  
The paper proves logarithmically averaged two-point Elliott/Chowla statements for fixed distinct affine forms. The load-bearing mismatch is that Goldbach uses the reflected pair `(n,N-n)` with translation size comparable to the summation range and requires an unweighted statement for each target.

**`literature` — Terence Tao and Joni Teräväinen**, *The structure of logarithmically averaged correlations of multiplicative functions, with applications to the Chowla and Elliott conjectures*, arXiv:1708.02610, submitted 2017-08-08; *Duke Mathematical Journal* 168(11) (2019), 1977–2027.  
URL: https://arxiv.org/abs/1708.02610  
DOI: https://doi.org/10.1215/00127094-2019-0002  
Their structural theorem shows that logarithmically averaged fixed-shift correlations vanish when the product does not weakly pretend to a character, while character-like cases have periodic/isotypic structure. This is conceptually exactly the pretentious dichotomy one would like, but it is not a pointwise fixed-sum theorem with a target-dependent reflected slice.

**`literature` — Oleksiy Klurman**, *Correlations of multiplicative functions and applications*, arXiv:1603.08453, submitted 2016-03-28; *Compositio Mathematica* 153(8) (2017), 1622–1657.  
URL: https://arxiv.org/abs/1603.08453  
DOI: https://doi.org/10.1112/S0010437X17007163  
Relevant: Theorem 1.3 and Corollary 1.4 (fixed polynomial/linear-form local-to-global asymptotics); Theorem 1.5 (pretentious fixed-shift autocorrelations with conductor/shift compatibility); Theorem 1.9 (Brüdern's binary additive asymptotic for positive-density multiplicative sets). The last theorem highlights another gap: primes have zero density, exactly the coefficient-scale issue exposed above.

**`literature` — Oleksiy Klurman and Alexander P. Mangerel**, *Effective Asymptotic Formulae for Multilinear Averages of Multiplicative Functions*, arXiv:1708.03176, submitted 2017-08-10.  
URL: https://arxiv.org/abs/1708.03176  
arXiv DOI: https://doi.org/10.48550/arXiv.1708.03176  
Relevant: Theorem 1.2 (explicit local-to-global formula for bounded-height primitive affine systems) and Proposition 1.6 (quantitative vanishing from nonpretentiousness). The quantitative hypotheses concern fixed/bounded-height affine systems averaged over boxes; they do not supply uniform control of the single reflected slice as `N` itself grows.

**`literature` — Oleksiy Klurman, Alexander P. Mangerel, Joni Teräväinen**, *On Elliott's conjecture and applications*, arXiv:2304.05344v2, submitted 2023-04-11, revised 2023-05-26; accepted for *Proceedings of the London Mathematical Society* according to the authors' publication pages.  
URL: https://arxiv.org/abs/2304.05344  
arXiv DOI: https://doi.org/10.48550/arXiv.2304.05344  
Relevant: Theorem 1.2 gives fixed-shift cancellation on a full upper-logarithmic-density set of scales; Theorem 1.6 treats moderately nonpretentious functions at almost all scales. Proposition 1.3 warns that exceptional-scale behavior for general nonpretentious functions can still be essentially extremal. Thus “almost all scales” cannot silently be promoted to every Goldbach target.

### 4.2 Fixed-sum Liouville: much closer geometry, still not prime support

**`literature` — Alexander P. Mangerel**, *On a Goldbach-Type Problem for the Liouville Function*, *International Mathematics Research Notices* 2024(16), 11865–11877; published 2024-07-03.  
URL: https://academic.oup.com/imrn/article/2024/16/11865/7704606  
arXiv: 2404.12117, https://arxiv.org/abs/2404.12117  
DOI: https://doi.org/10.1093/imrn/rnae149  
Relevant: Theorem 1.2 proves for every `N>=11`
\[
\left|\sum_{1\le n<N}\lambda(n)\lambda(N-n)\right|<N-1,
\]
with equality exactly for `N in {2,3,5,10}`. The published theorem is effective; Remark 1 notes that an older version had only an ineffective large-`N` statement. The proof's prime-target rigidity, via Proposition 2.4 and Lemma 2.5, forces an extremal Liouville pattern to mimic the quadratic character modulo the target. In pretentious language, the extremal obstruction is a **moving-conductor character**.

**`literature` — Alexander P. Mangerel**, *On Shusterman's Goldbach-type problem for sign patterns of the Liouville function*, arXiv:2412.17199v1, submitted 2024-12-23.  
URL: https://arxiv.org/abs/2412.17199  
arXiv DOI: https://doi.org/10.48550/arXiv.2412.17199  
Relevant: Theorem 1.2 (under GRH) gives `a+b=N` with `lambda(a)=lambda(b)=-1` for every sufficiently large even `N`; Proposition 1.4 gives quantitative occurrence of all four Liouville sign patterns for sufficiently large prime targets. This is fixed-sum and pointwise/conditional, but `lambda=-1` does not mean “prime”: numbers with 3,5,... prime factors also have sign `-1`. Thus it does not solve Goldbach.

**`literature` — Alexander P. Mangerel**, *On a rigidity property for quadratic Gauss sums*, arXiv:2502.16014, submitted 2025-02-22; currently listed by the author as *Mathematika* (to appear).  
URL: https://arxiv.org/abs/2502.16014  
arXiv DOI: https://doi.org/10.48550/arXiv.2502.16014  
Relevant: Theorem 1.1 turns nontrivial approximate finite-Fourier dilation symmetry for a `±1`-valued multiplicative function at prime target `N` into closeness to a real character modulo `N`; Corollary 1.2 connects the Liouville case to a real zero within `O(1/log N)` of `1`; Theorem 1.3 gives a conditional extension under a Littlewood-type zero-free region. Remark 4 explicitly says general `S^1`-valued functions and composite `N` present substantial extra challenges. This is a genuine quantitative inverse theorem for a target-aligned character obstruction, but it is not a reflected correlation estimate for the damped complex families `f_z` or `d_z`.

### 4.3 Newest direct binary result located: strong density theorem, not pointwise

**`literature` — Krishnarjun Krishnamoorthy**, *On a conjecture of Corradi and Katai*, arXiv:2608.13266v1, submitted **2026-08-13**.  
URL: https://arxiv.org/abs/2608.13266  
arXiv DOI: https://doi.org/10.48550/arXiv.2608.13266  
For theorem-level verification, the primary arXiv source archive was downloaded to `outputs/G26/lit2608/` and the TeX was read directly.

Writing
\[
\mathcal G_k(N)=\sum_{a_1+\cdots+a_k=N}\lambda(a_1)\cdots\lambda(a_k),
\]
the first main theorem proves, for every fixed `k>=3` and every `A>0`,
\[
|\mathcal G_k(N)|\ll_{A,k}\frac{N^{k-1}}{\log^A N}
\]
pointwise.

For `k=2`, however, define
\[
\mathcal K(\delta)=\{N:|\mathcal G_2(N)|>\delta N\}.
\]
The binary theorem proves
\[
|\mathcal K(\delta)\cap[1,X]|
\ll_A \delta^{-2}\frac{X}{\log^A X}
\]
for every `A>0`, and only concludes
\[
\liminf_{N\to\infty}\frac{|\mathcal G_2(N)|}{N}=0.
\]
The paper explicitly retains the Corradi–Kátai pointwise assertion `|G_2(N)|=o(N)` as a conjecture.

The exact averaging is visible in its Proposition “Two norm average”:
\[
\sum_{n\le X}\left|\frac{\mathcal G_2(n)}{n}\right|^2
\ll_A \frac{X}{\log^A X}.
\]
It arises from a fourth moment/Parseval argument and Davenport's uniform Liouville exponential-sum bound; the exceptional-set theorem then follows by discarding nonnegative terms.

This 2026 theorem is especially informative for G26: enormous logarithmic savings after **averaging over the target** still do not yield pointwise binary cancellation. Goldbach cannot discard the exceptional targets.

---

## 5. Why pretentious distance does not close the binary Goldbach gap

### Blocker 1 — reflected geometry, not a fixed shift

**`open`.** Standard Elliott/Chowla correlations study `f(n)g(n+h)` with fixed or controlled `h`, or bounded-height affine forms over a growing box. Goldbach fixes the sum and lets the effective shift be of size `N`. Mangerel's 2024 paper explicitly stresses that recent small/fixed-shift multiplicative-correlation methods are ill-suited to this large reflected shift.

### Blocker 2 — every target, not almost every target/scale

**`open`.** The 2026 result is an unusually strong demonstration: even `log^{-A}` exceptional-density bounds for every `A` do not prove a statement for each prescribed target. The same logical issue affects “almost all scales” Elliott theorems.

### Blocker 3 — prime-density coefficient precision

**`open`.** The prime coefficient is only of order `N/log^2N`. Pretentious theory often gives qualitative normalized cancellation (`o(1)`, `o(N)`) rather than an analytic local-main-term expansion with error two logarithms below `N`. Cauchy extraction makes this mismatch exact.

### Blocker 4 — parity / thin support

**`open`.** Full-support Liouville sign cancellation does not survive automatically after restricting one or both variables to primes, `P2`, or deep rough sets. This is the same parity-sensitive thin-support issue identified by G05/G06. The generating family encodes primes exactly, but proving the needed coefficient bound is the unresolved step.

### Blocker 5 — target-aligned structured characters

**`proved_lemma` + `open bridge`.** The local character sum is maximal when the conductor divides the target. Mangerel's rigidity results show that target-modulus characters are genuine inverse objects for near-extremal Liouville behavior. A correct theory must separate such structured local components from genuinely nonpretentious error rather than pretend all characters are negligible.

For the damped generating families this does **not** manifest as a small pretentious distance — their distance is uniformly large against every character. Instead it reappears in the local main term of the additive equation.

### Blocker 6 — character decomposition creates moving internal moduli

**`open`.** Expanding `Lambda` by Möbius/Vaughan-type identities and detecting congruences with characters introduces a family of moduli that themselves range with the internal variables. Halász-style control for each twist must be combined with a large-sieve/dispersion theorem strong enough to sum all packets while preserving sign. No such pointwise fixed-`N` theorem was located.

### Blocker 7 — sign of the final coefficient

**`open`.** Boundary correlations are complex and oscillatory. Strong nonpretentiousness says they should lack simple one-variable multiplicative structure; it does not by itself make the `zw` Fourier coefficient positive. A local model with a manifestly positive Goldbach singular-series coefficient and a smaller pointwise error is still required.

---

## 6. Stress tests required by the research protocol

- **Hidden averaging — blocker explicitly exposed.** No theorem averaged over targets/scales is promoted to “every `N`.” The 2026 primary source was checked down to its second-moment proposition, and its target averaging is explicit.
- **Parity — unresolved.** The prime indicator is encoded exactly by `z^{Omega}`, so there is no algebraic parity ambiguity in the reduction. The analytic theorem needed to estimate that thin coefficient remains precisely parity-sensitive at the prime-density scale.
- **Uniformity — partly passed, globally open.** The pretentious-distance lower bound is uniform over all characters, conductors and Archimedean twists. The missing reflected-correlation estimate is not known uniformly for every target.
- **Sign — unresolved at the analytic bridge.** Cauchy coefficient extraction is exact, but complex boundary cancellation alone does not force a positive coefficient.
- **Convergence/interchange — passed.** `C_N` and `H_N` are finite polynomials. Cauchy coefficient formulas use finite analytic objects; no conditionally convergent infinite interchange is used. `zeta(s)^z` is used only to identify finite multiplicative coefficients and their derivative.
- **Prime powers — explicitly controlled.** In `Q(N)`, every non-prime contamination comes from a proper prime power and totals `O(sqrt(N)log N)`, lower order than `N/log^2N`.
- **Finite exceptions — open operationally.** No sufficiently-large pointwise theorem was proved here, so no finite verification can close Goldbach. Any future effective asymptotic would still need a certified finite check below its threshold.
- **Local Lean compilation — not run.** No `lean`, `lake`, or related command was invoked.

The modest local script `sanity_check.py` verifies the exact character-sum signs for small prime moduli and the `z^{Omega}` coefficient identity for every even `N<=200`. This is only a corner-case check and is not used as evidence for an infinite theorem.

---

## 7. Best sufficient theorem suggested by G26

The most useful research target produced here is the following.

**`conditional` — Reflected pretentious coefficient theorem (sufficient form).** Fix one `r in (0,1)`. For every sufficiently large even `N`, suppose there is a function `M_N(z,w)`, analytic on a neighborhood of `|z|,|w|<=r`, such that uniformly for `|z|=|w|=r`,
\[
H_N(z,w)=M_N(z,w)+o(N/\log^2N),
\]
and
\[
[zw]M_N(z,w)\ge c\,\mathfrak S(N)\frac{N}{\log^2N}
\]
for an absolute `c>0`, where the local factor `mathfrak S(N)` is positive and uniformly bounded below on even `N` (under the chosen normalization).

Then `Q(N)>>N/log^2N`; proper prime powers are lower order; hence every sufficiently large even `N` is a sum of two primes. An effective threshold plus finite verification would give the full strong Goldbach conjecture.

The special point is that the boundary functions `d_z` already satisfy a very strong, conductor-uniform pretentious-distance divergence. Therefore proving this theorem would require a genuinely new **fixed-sum transfer principle** from pretentious nonstructure to a pointwise additive Fourier coefficient, together with local-factor precision. Merely strengthening a Halász mean-value estimate is not enough.

**Status: `open`.** No current theorem found here establishes this bridge.

---

## 8. Unresolved blockers, ranked

1. **`open` — pointwise reflected transfer:** convert strong nonpretentiousness of `d_z`/`z^{Omega}` into a fixed-sum correlation theorem for every target, without averaging over `N`.
2. **`open` — `N/log^2N` precision:** obtain a complete local main term and an error below the prime-density coefficient scale uniformly on a fixed coefficient-extraction circle.
3. **`open` — thin prime/parity support:** ensure the cancellation survives coefficient extraction/restriction to the prime coefficient rather than only the ambient multiplicative family.
4. **`open` — target-aligned local structure:** incorporate conductors dividing or nearly aligned with `N` into the main term with correct sign; do not discard them as “pretentious exceptions.”
5. **`open` — moving-modulus bilinear summation:** after Möbius/Vaughan decomposition, sum character-twist estimates over power-sized internal moduli while retaining signed cancellation.
6. **`open` — remove exceptional targets:** the newest 2026 Liouville theorem gives arbitrary logarithmic savings in exceptional density, but Goldbach requires the remaining exceptional targets too.
7. **`open` — effectivity/finite closure:** even a sufficiently-large theorem would need an explicit threshold and finite verification.

No route here survived these blockers strongly enough to merit `candidate_breakthrough` status.

---

## 9. Reproducibility and task record

- Chronological trace: `outputs/G26/TRACE.md`
- Final result: `outputs/G26/RESULT.md`
- Finite sanity script/output: `outputs/G26/sanity_check.py`, `outputs/G26/sanity_check.txt`
- Newest primary arXiv source inspected locally: `outputs/G26/lit2608/`
- Durable Local Shell session: `s_44316d046a932ab2f08eb8d2`
- Active run used for this research: `r_7d3457fd4024cf180a62f9f3`
- Goal plan: `d88d7ae9a0aa476793c63cc6ccd288a5`
- At the time this RESULT was written: research and literature steps completed; final hashing/LWS closeout remained.
- Shared files modified: **none**.
- Other child outputs modified: **none**.
- Git push: **not performed**.
- Local Lean compilation: **not performed**.

**Final research status: `open`, with the exact generating-family, uniform pretentious-distance, character-alignment, prime-power-contamination, and sufficient-boundary-model statements established above as `proved_lemma`/`conditional` as labeled.**
