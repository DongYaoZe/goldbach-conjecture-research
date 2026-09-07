# G936 RESULT — literature raid for the M2 fourth moment and signed cross-level Kloosterman covariance

Date: 2026-09-01  
Logical task: `G936`

## Verdict

\[
\boxed{\textbf{NO CURRENT BLACK-BOX THEOREM LOCATED THAT MATCHES THE EXACT }v=1\textbf{ M2 TOP SHELL.}}
\]

The literature raid was carried through current primary records available on 2026-09-01 and compared against the exact hostile-certified M2 state, not against a simplified proxy. Two especially close 2025–2026 Kloosterman-bilinear theorems have genuine local power room in M2-sized blocks, but neither survives the exact interface to the physical full-frequency prime vectors and neither preserves the cross-level Möbius sign through a modulus-by-modulus positive estimate.

The strongest new comparison is Milićević–Qin–Wu, arXiv:2511.07550v1. Their Theorem 1.1 is locally nontrivial on the entire M2 prime-length strip. Nevertheless, after the exact G844 Fourier interface is respected, a positive restoration of all `P`-length frequency blocks leaves a fixed-power excess

\[
\boxed{d^{68/175}\quad\text{to}\quad d^{223/600}}
\]

at the two M2 endpoints. This is enormously larger than a missing logarithm. The more recent Blomer–Pascadi arXiv:2607.24311v1 similarly has an excellent local length range, but frozen G844 already proves that its faithful positive full-vector restoration loses at least

\[
\boxed{d^{53/126}\quad\text{to}\quad d^{5/12}}
\]

across the same strip.

On the spectral side, Hu–Petrow–Young's 2026 generalized PBK formula provides highly flexible local projectors and an optimal positive large sieve for a fixed-conductor automorphic family, while Humphries–Yang's 2026 spectral reciprocity gives precise conductor/test-vector control for Rankin–Selberg moments. Neither published/current theorem is an operator estimate for the exact rough varying squarefree levels with the physical `mu(d)` coefficient, the modulus-dependent centered semiprime Fourier vector, and the short `h` packet. A direct sum of positive level norms is exactly sign-blind by frozen G872/G876.

Thus the sharp surviving alternatives are still:

1. a fixed-`d` prime-weighted ACZ-type centered fourth-moment theorem at diagonal strength; or
2. a genuinely non-diagonal signed cross-level relative-trace/Kloosterman-covariance theorem that creates `d_1 != d_2` coupling before positivity; or
3. a new prime-Fourier compression theorem with near-isometric total block cost, allowing the powerful fixed-modulus Kloosterman bilinear theorems to attach without the current `d^{1-beta}` restoration loss.

No one of these three inputs is supplied by the current literature located in this audit.

\[
\boxed{\textbf{M2 remains OPEN. Binary Goldbach remains OPEN.}}
\]

---

## 1. Exact theorem-facing M2 target

All comparisons below are made at one fixed adversarial sufficiently large even Goldbach target `N`. No average over `N` is used or promoted to a pointwise theorem.

Frozen G871/G878 identify the hard fixed-level arithmetic object as

\[
V_d(b_1,b_2)
=\frac1{\phi(d)}\sum_{\chi\bmod d\atop\chi\ne\chi_0}
 |P_1(\chi)|^2|P_2(\chi)|^2,
\qquad
P_i(\chi)=\sum_{p\asymp P} b_i(p)\chi(p),
\tag{1.1}
\]

where the hard squarefree level satisfies

\[
P=d^{\beta+o(1)},
\qquad \frac47<\beta<\frac7{12},
\qquad P^2=dH,
\qquad H=d^{2\beta-1+o(1)}.
\tag{1.2}
\]

For the same prime weight in both factors, it is enough to bound

\[
M_4^\circ(d;b)
:=\frac1{\phi(d)}\sum_{\chi\ne\chi_0}
\left|\sum_{p\asymp P}b(p)\chi(p)\right|^4.
\tag{1.3}
\]

The exact second moment gives a diagonal lower floor

\[
M_4^\circ(d;b)
\ge
\frac{\phi(d)}{\phi(d)-1}
\left(
\sum_p|b(p)|^2-rac{|\sum_pb(p)|^2}{\phi(d)}
\right)^2.
\tag{1.4}
\]

For a nondegenerate bounded smooth prime cell this is

\[
M_4^\circ(d;b)\gg \frac{P^2}{(\log P)^2}.
\tag{1.5}
\]

Therefore the natural theorem target is not arbitrary logarithmic saving. Under prime-indicator normalization it is

\[
\boxed{
M_4^\circ(d;b)\ll P^2(\log N)^{-B}
\quad\text{for some fixed }0<B\le2,
}
\tag{1.6}
\]

uniformly for every hard squarefree `d` and the actual physical smooth prime weights/masks.

Equivalently, frozen G878 gives the shifted-product identity

\[
V_d=\sum_{|k|\ll H}E_k-rac{|T_{12}|^2}{\phi(d)},
\qquad
p_1p_2-q_1q_2=kd.
\tag{1.7}
\]

The zero shift is only the direct/swapped prime-factorization diagonal. The nonzero shifts must reproduce the much larger principal term. Provisional sibling G932, read only as labeled consistency evidence, further observes the exact thin-shift rigidity `H/P=P/d=o(1)`: after fixing three physical primes, there is at most one admissible `k`. Consequently an uncentered shifted-product proof needs fixed-power relative accuracy, about `L^{4-B}/H`, not merely a logarithmic relative error.

### The `v=1` cross-level alternative

Frozen G872/G876 show that the literal top face already has

\[
v=1,\qquad r=d,\qquad \frac{\mu(r)}{\phi(v)}=\mu(d).
\tag{1.8}
\]

After the exact centered Kloosterman completion, a representative signed family is

\[
\sum_{d\asymp Q}^{\rm sf}
\frac{\mu(d)}d
\sum_{b\bmod d}
B_d^\circ(C_d^{-1}b)
\sum_h a_hS(h,b;d),
\tag{1.9}
\]

with the fixed target, `(h,s)=1` mask, physical prime pair, one-count descendants, and inherited kappa/root-number/localizer data retained linearly until a theorem is applied.

A useful signed theorem must produce genuine cross-level interaction before positivity. If the level spaces are placed in an orthogonal Hilbert direct sum first, multiplication of the `d`-block by `mu(d)` is a unitary sign gauge and every positive operator/Schatten norm is unchanged. Hence a standard positive varying-level large sieve is not a substitute for the desired covariance.

**Classification of Section 1:** frozen/hash-valid project reductions plus explicitly labeled provisional G932 consistency evidence. No new external theorem is used to infer an M2 saving.

---

## 2. Fixed-modulus prime fourth moments and multiplicative energy

### 2.1 Ayyad–Cochrane–Zheng: correct geometry, wrong support

A. Ayyad, T. Cochrane and Z. Zheng, *The Congruence x1 x2 = x3 x4 (mod p), the Equation x1 x2 = x3 x4, and Mean Values of Character Sums*, J. Number Theory 59 (1996), 398–413.

Frozen G871 audited the primary theorem. For a dense interval of length `B` modulo a prime `p`, the nonprincipal character fourth moment has diagonal order up to logarithms,

\[
\frac1{p-1}\sum_{\chi\ne\chi_0}
\left|\sum_{x\in I}\chi(x)\right|^4
\ll B^2\log^2p.
\tag{2.1}
\]

This is precisely the fixed-modulus centered-energy shape one would like, but its coefficient set is a dense interval, not a short prime set. No source-legal transference from (2.1) to (1.6) is present.

**Match grade:** shape match; support mismatch.

### 2.2 Friedlander–Kurlberg–Shparlinski: correct prime products, wrong quantifier

J. B. Friedlander, P. Kurlberg and I. E. Shparlinski, *Products in Residue Classes*, Math. Res. Lett. 15 (2008), 1133–1147.

Frozen G871 audited their prime-product variance. The strong bounds are obtained after averaging moduli. This is highly relevant evidence for typical modulus behavior, but G936 requires every fixed adversarial hard squarefree `d`. No target/modulus averaging is available to transfer that conclusion pointwise.

**Match grade:** support match; fixed-`d` quantifier mismatch.

### 2.3 Shparlinski fixed-modulus unsigned energy: exactly the material `H` loss

The fixed-modulus prime-product energy bound audited in G871 is of the shape

\[
\#\{p_1p_2\equiv q_1q_2\pmod m\}
\ll x^{2+o(1)}\left(\frac{x^2}{m}+1\right).
\tag{2.2}
\]

At `x=P`, `m=d`, this is `P^{2+o(1)}(H+1)`. It is an unsigned energy bound and cannot exploit the principal subtraction in (1.7). Thus it loses exactly the material factor that the centered M2 problem must remove.

**Match grade:** fixed modulus and prime support, but wrong centered scale.

### 2.4 Matomäki–Teräväinen: prime transference starts above the M2 length

K. Matomäki and J. Teräväinen, *Products of primes in arithmetic progressions*, J. Reine Angew. Math. 808 (2024), 193–240; arXiv:2301.07679v3.

The current arXiv record was rechecked on 2026-09-01: v3 is the latest version (15 Feb 2024; referee comments incorporated). Frozen G878 directly read the primary text and records that the relevant multiplicative transference proposition assumes prime length at least `q^{2/3+kappa}`. In M2,

\[
P=d^{\beta+o(1)},\qquad \beta<7/12<2/3.
\tag{2.3}
\]

So that theorem does not reach the required prime length.

**Match grade:** correct arithmetic philosophy; length mismatch.

### 2.5 Evans almost-prime correlations: dense almost-all shifts do not see the sparse multiples of `d`

Natalie Evans, *Correlations of Almost Primes*, Math. Proc. Cambridge Philos. Soc. 174 (2023), 301–344, DOI 10.1017/S0305004122000251.

The current Cambridge primary record was rechecked. Theorem 1.1 supplies an asymptotic for correlations of restricted products of exactly two primes for all but `O(H_0 log^{-eta}X)` shifts in a dense interval `|h|<=H_0`, beginning at a polylogarithmic shift range.

G936 needs only the sparse shifts

\[
h=kd,\qquad |k|\ll H,
\tag{2.4}
\]

inside an ambient additive range of length about `P^2=dH`. An exceptional set that is negligible among all `P^2` shifts can still contain every one of the `O(H)` multiples of `d`. Therefore an almost-all-shift theorem does not transfer to the fixed sparse progression of shifts.

**Match grade:** semiprime correlation shape; sparse-shift quantifier mismatch.

### 2.6 Prime Kloosterman sums: known direct prime ranges are much longer

M. A. Korolev, *Kloosterman sums with primes to composite moduli*, arXiv:1911.09981, gives a nontrivial estimate for a prime reciprocal/Kloosterman sum in a range beginning at roughly

\[
X\ge q^{3/4+\varepsilon}.
\tag{2.5}
\]

The M2 prime length is below `d^{7/12}`. Thus this direct prime-Kloosterman result is far outside the required length range.

**Match grade:** correct prime/inverse flavor; length mismatch.

### Fixed-modulus literature conclusion

No current primary theorem located in this raid proves the every-fixed-squarefree-`d` prime-weighted centered fourth moment (1.6), nor the equivalent sparse shifted-product asymptotic. The closest dense interval theorem has the wrong support; prime-product theorems either average the modulus, lose `H` when unsigned, or require longer prime sums.

---

## 3. 2025–2026 Kloosterman bilinear theorems: local power exists, exact interface fails

This is the most important new literature comparison in G936.

### 3.1 Milićević–Qin–Wu 2025: locally valid on the entire M2 strip

Djordje Milićević, Xinhua Qin and Xiaosheng Wu, *Bilinear forms with Kloosterman sums and moments of twisted L-functions*, arXiv:2511.07550v1, submitted 10 Nov 2025. The current arXiv record on 2026-09-01 still lists only v1.

The primary PDF was inspected directly. Their Theorem 1.1 treats normalized Kloosterman sums and, under

\[
1\le M\le Nq^{1/4},
\qquad M^{7/5}N<q^{3/2},
\qquad MN\le q^{5/4},
\tag{3.1}
\]

gives a relative factor

\[
M^{-1/2}q^{1/6}
+M^{-3/25}N^{-3/10}q^{1/5}
+(MN)^{-3/16}q^{11/64}.
\tag{3.2}
\]

Put `M=N=P=d^beta`. The hypotheses reduce to `beta<5/8` (up to the automatic first condition), so they hold throughout

\[
\frac47<\beta<\frac7{12}<\frac58.
\tag{3.3}
\]

The three saving exponents are

\[
\frac\beta2-\frac16,
\qquad
\frac{21\beta}{50}-\frac15,
\qquad
\frac{3\beta}{8}-\frac{11}{64}.
\tag{3.4}
\]

On the whole M2 strip the middle branch is the bottleneck. Hence

\[
\delta_{\rm MQW}(\beta)
=\frac{21\beta}{50}-\frac15,
\tag{3.5}
\]

with endpoint values

\[
\delta_{\rm MQW}(4/7)=\frac1{25},
\qquad
\delta_{\rm MQW}(7/12)=\frac9{200}.
\tag{3.6}
\]

So, viewed only as a `P x P` Kloosterman block theorem, MQW has a genuine power saving everywhere in M2.

#### Why it still does not attach to G936

Frozen G844 proves that the exact centered incidence-to-Kloosterman transform of a physical prime box produces a **full additive Fourier vector modulo `d` in each prime variable**. Prime interval support does not imply Fourier support of length `P`.

Partitioning a full `d`-frequency vector into blocks of length `P=d^beta` creates

\[
R=\frac dP=d^{1-\beta}
\tag{3.7}
\]

blocks per variable. Restoring the two-dimensional block family by positive Cauchy costs `R`, not a bounded constant. Therefore the net exponent after spending the MQW local power saving is

\[
1-\beta-\delta_{\rm MQW}(\beta)
=\frac65-\frac{71\beta}{50}.
\tag{3.8}
\]

At the M2 endpoints this is

\[
\boxed{
\frac{68}{175}
\quad\text{and}\quad
\frac{223}{600},
}
\tag{3.9}
\]

i.e. about `0.389` and `0.372`. Thus faithful positive full-Fourier restoration turns the attractive local theorem into a large fixed-power loss.

There is a second independent mismatch: applying the fixed-modulus theorem separately for each `d` replaces the physical cross-level `mu(d)` by positive bounds before it can interfere with other levels.

**G936 classification:** **NEW RANGE AUDIT / CLOSEST LOCAL KLOOSTERMAN CANDIDATE; DOES NOT BLACK-BOX ATTACH.**

### 3.2 Blomer–Pascadi 2026: even newer and locally excellent, same interface wall

Valentin Blomer and Alexandru Pascadi, *Bilinear forms with Kloosterman sums via quadratic characters*, arXiv:2607.24311v1, submitted 27 Jul 2026. The arXiv record was rechecked on 2026-09-01 and still lists v1 only.

The paper proves all-modulus bilinear Kloosterman bounds, including a `c^{-1/32}` saving at square-root length and nontriviality in a range that overlaps the M2 `P=d^beta` blocks. Frozen G844 read the current primary TeX and performed the exact physical restoration audit. For block length `P=d^beta`, its theorem-plus-positive-restoration deficit is at least

\[
d^{11/18-\beta/3},
\tag{3.10}
\]

which ranges from

\[
\boxed{d^{53/126}\ \text{to}\ d^{5/12}}
\tag{3.11}
\]

across the M2 endpoints. This is again a fixed-power excess, not a missing logarithm. The fixed-modulus application also erases `mu(d)`.

**G936 classification:** current and numerically relevant; exact full-vector/cross-level interface mismatch already frozen and proved in G844.

### 3.3 Pascadi 2026 non-abelian amplification

Alexandru Pascadi, *Non-Abelian Amplification and Bilinear Forms with Kloosterman Sums*, arXiv:2511.08445v2; Geom. Funct. Anal., published online 21 Aug 2026, DOI 10.1007/s00039-026-00746-0.

The current arXiv record was checked on 2026-09-01: v2, revised 21 Jun 2026, contains revisions/minor corrections following referee comments; the Springer paper is now published. The theorem gives strong fixed-modulus bilinear Kloosterman estimates, particularly near square-root lengths and for useful composite factorizations.

It does not supply either missing interface theorem: it does not assert prime-Fourier concentration/compression of the physical vectors, and its positive fixed-level large-sieve applications do not create signed `d_1 != d_2` covariance.

**Match grade:** powerful local ingredient; not the required global operator.

### 3.4 Bettin–Chandee / Wright branch remains transverse

Frozen G824 already audited the direct joint `h x p_1 x p_2` Bettin–Chandee route and the current Wright papers:

- Thomas Wright, *Trilinear Kloosterman fractions I: partially fixed moduli and unbalanced convolutions*, arXiv:2604.25177v2, revised 7 Aug 2026;
- Thomas Wright, *Trilinear Kloosterman fractions II: subdyadic intervals and nearly balanced convolutions*, arXiv:2608.27732v1, submitted 27 Aug 2026.

Their current arXiv status was rechecked on 2026-09-01. G824 proves that these results do not close the literal `E=1` top collar; the best direct BC branch still leaves a fixed-power excess `Q^{4eta/5-1/20}`. Thus they cannot be appended as a one-log correction to the Parseval/fourth-moment route.

---

## 4. Varying-level PBK and spectral reciprocity

### 4.1 Hu–Petrow–Young 2026 generalized PBK

Yueke Hu, Ian Petrow and Matthew P. Young, *A generalized PGL(2) Petersson/Bruggeman-Kuznetsov formula for analytic applications*, Forum of Mathematics, Sigma 14 (2026), e27, published online 24 Feb 2026, DOI 10.1017/fms.2026.10176.

The current publisher record and the accepted primary TeX were inspected directly. The paper develops generalized PBK formulas with specified nonarchimedean local components, including newform projectors and narrowly supported supercuspidal/principal-series local families.

Its abstract optimal large sieve theorem, under the paper's trace/local Fourier/conductor hypotheses, has the positive form

\[
\sum_{\pi\in\mathcal F}
\left|\sum_{n\le X}a_n\lambda_\pi(n)\right|^2
\ll
(|\mathcal F|+X)(XqT)^\varepsilon
\sum_{n\le X}|a_n|^2,
\tag{4.1}
\]

for a family `F` whose members have the same finite conductor `q`.

This is a major architectural advance, but it is not G872-RT. The exact G936 family has a moving rough squarefree level `d~Q`, an external arithmetic coefficient `mu(d)`, a different centered semiprime Fourier vector `B_d^circ` at each modulus, and target/lift/short-`h` data correlated with `d`. No theorem in the inspected source identifies that physical arithmetic sum with one fixed local projector family in a way that generates cross terms between different absolute levels before positivity.

Applying (4.1) after forming an orthogonal direct sum of levels falls exactly under frozen G872's sign-gauge obstruction.

**Match grade:** very strong PBK architecture; no black-box signed varying-level covariance.

### 4.2 Humphries–Yang 2026 spectral reciprocity

Peter Humphries and Liyang Yang, *Rankin–Selberg Subconvexity via Spectral Reciprocity*, arXiv:2606.11451v1, submitted 9 Jun 2026.

The current primary source was inspected. Their main theorem gives an explicit GL(2) x GL(2) Rankin–Selberg subconvex bound and their regularized spectral reciprocity has detailed conductor and local-test-vector control. The reciprocity relates automorphic spectral moments and dual central-`L`-value moments for specified automorphic input data.

G936 instead needs an operator estimate uniform over a rough family of physical levels and modulus-dependent semiprime vectors, with `mu(d)` retained linearly until the saving is produced. No current theorem statement located in the source accepts this arbitrary moving physical coefficient class. Formal passage to a spectral basis without a new estimate is only a unitary reparameterization of the same centered norm.

**Match grade:** methodologically close cross-spectrum technology; theorem object mismatch.

### 4.3 Pascadi varying-level large-sieve remarks do not supply signed covariance

Pascadi's current composite-level large-sieve work includes variants where one averages levels and may allow the coefficient sequence to depend on the level. Such positive averaged-level estimates are not the same statement as

\[
\sum_d \mu(d)\,\mathcal T_d^\circ(C_d)
\tag{4.2}
\]

with a non-diagonal `d_1,d_2` kernel. They also do not turn an averaged modulus estimate into the required fixed adversarial target theorem.

**Cross-level literature conclusion:** current PBK/reciprocity machinery makes the successor theorem plausible as an automorphic construction, but no audited theorem statement already proves the signed rough-level M2 covariance.

---

## 5. Why L-function fourth moments are not the missing prime fourth moment

There are extremely strong fixed-modulus results for fourth moments of Dirichlet `L`-functions, including current work on general/fixed moduli and twisted fourth moments. These are tempting because an approximate functional equation also produces character Dirichlet polynomials.

They are not a source-legal substitute for (1.3). The M2 object is a fourth moment of a **short prime-supported Dirichlet polynomial of length `d^beta`, beta<7/12`**, with the actual physical smooth weights and all nonprincipal/imprimitive characters required for composite squarefree `d`. An `L(1/2,chi)` fourth-moment asymptotic has a special approximate-functional-equation coefficient, dual symmetry and conductor-length structure. No theorem inspected supplies a transference principle replacing that coefficient by the M2 prime vector at diagonal error.

Accordingly G936 does not promote any `L`-function fourth-moment theorem to a prime-character fourth-moment theorem.

---

## 6. Sharp successor theorems after the raid

The search failure can be stated positively as three precise targets.

### Target A — fixed-modulus prime-ACZ fourth moment

For every hard squarefree `d`, every legal M2 physical prime weight `b`, and

\[
P=d^{\beta+o(1)},\qquad 4/7<\beta<7/12,
\tag{6.1}
\]

prove for some fixed `0<B<=2`

\[
\boxed{
\frac1{\phi(d)}\sum_{\chi\ne\chi_0\ (d)}
\left|\sum_{p\asymp P}b(p)\chi(p)\right|^4
\ll P^2(\log N)^{-B}.
}
\tag{6.2}
\]

The theorem must include composite squarefree `d` and therefore the imprimitive character slices. A prime-modulus-only or almost-all-modulus theorem is insufficient.

Equivalently, prove the aggregate sparse shifted-product asymptotic in (1.7) with absolute error `O(P^2L^{-B})` while retaining the principal cancellation.

### Target B — signed rough-level M2 relative trace

For the exact `v=1` top family, before taking a positive level-direct-sum norm, construct a common trace/relative-trace realization with genuine off-diagonal level kernel and prove a fixed logarithmic saving, schematically

\[
\boxed{
\left|\sum_{d\asymp Q}^{\rm sf}\mu(d)W_d\mathcal T_d^\circ(C_d)\right|
\ll Q^2H\,L^{-\delta}
}
\tag{6.3}
\]

with enough fixed logarithmic margin to pay the inherited restoration budget. The precise theorem must retain the physical target/lift/one-count/mask data and cannot replace `mu(d)` by absolute values first.

### Target C — prime-Fourier compression compatible with MQW/BP

For the actual physical prime vectors modulo `d`, prove a structured decomposition of the full additive Fourier vectors into Kloosterman-bilinear admissible blocks whose **total restoration/nuclear cost is only `d^{o(1)}` (or carries a fixed negative logarithm)** rather than the generic

\[
d/P=d^{1-\beta}.
\tag{6.4}
\]

Such a theorem would create a genuine interface to the powerful 2025–2026 fixed-modulus Kloosterman bounds. It is not a consequence of smooth physical prime support; frozen G844 proves that support alone gives no Fourier truncation.

---

## 7. Literature/current-status ledger

| Source / route | Current status checked | M2 relation | Verdict |
|---|---|---|---|
| Ayyad–Cochrane–Zheng 1996 | frozen primary audit | fixed-modulus diagonal energy for dense intervals | wrong support |
| Friedlander–Kurlberg–Shparlinski 2008 | frozen primary audit | prime-product variance | averaged modulus, wrong quantifier |
| Shparlinski fixed-modulus prime energy | frozen primary audit | exact prime-product congruence support | unsigned, loses `H` |
| Matomäki–Teräväinen 2301.07679 | v3 current; 15 Feb 2024 | prime-character transference | starts at `q^{2/3+kappa}`; too long |
| Evans 2023 | current Cambridge record | two-almost-prime shifted asymptotics | almost-all dense shifts, not sparse `kd` |
| Korolev 1911.09981 | current arXiv record | prime reciprocal/Kloosterman sum | needs about `q^{3/4+eps}` |
| Milićević–Qin–Wu 2511.07550 | v1 current; 10 Nov 2025 | local block theorem covers all M2 lengths | **closest new local match; full-Fourier restoration still power-losing** |
| Pascadi 2511.08445 | v2 current; published GAFA 21 Aug 2026 | powerful all/composite-modulus Kloosterman bilinear | no prime-Fourier compression; positive level treatment |
| Blomer–Pascadi 2607.24311 | v1 current; 27 Jul 2026 | excellent local length overlap | frozen G844 full-vector restoration no-go |
| Wright I 2604.25177 | v2, 7 Aug 2026 | trilinear fixed-factor improvements | G824 top shell remains |
| Wright II 2608.27732 | v1, 27 Aug 2026 | subdyadic trilinear improvement | G824 top shell remains |
| Hu–Petrow–Young 2026 PBK | published FMS e27, 24 Feb 2026 | local projectors + optimal spectral large sieve | positive fixed-family theorem, not signed varying-level covariance |
| Humphries–Yang 2606.11451 | v1 current, 9 Jun 2026 | explicit spectral reciprocity | `L`-moment/fixed automorphic data, not G872 operator |

No correction/withdrawal located in the current records above that changes the stated match verdicts. Pascadi's arXiv source did change from v1 to v2 before publication; G936 uses the current v2/publication status rather than the older cached-v1 metadata.

---

## 8. Claim ledger

| Claim | G936 status |
|---|---|
| exact fixed-`d` M2 fourth-moment target (1.1)–(1.6) | frozen/hash-valid G871/G878 input |
| `v=1` forces physical cross-level coefficient `mu(d)` | frozen/hash-valid G872 input |
| positive level-direct-sum norms cannot exploit `mu(d)` | frozen/hash-valid G872/G876 theorem |
| exact prime Kloosterman completion produces full Fourier vectors | frozen/hash-valid G844 theorem |
| MQW Theorem 1.1 applies locally at `M=N=P=d^beta` throughout M2 | **NEW primary-source range audit** |
| MQW bottleneck saving on M2 is `21 beta/50-1/5` | **NEW exact exponent calculation** |
| positive full-vector block restoration leaves `d^{68/175}` to `d^{223/600}` | **NEW exact theorem-interface obstruction** |
| Blomer–Pascadi local theorem closes full vector after restoration | **NO; frozen G844 refutes direct positive attachment** |
| HPY generalized PBK theorem is already a signed rough varying-level M2 covariance | **NO** |
| Humphries–Yang reciprocity is already G872-RT | **NO** |
| current literature supplies fixed-`d` prime diagonal fourth moment (6.2) | **NO THEOREM LOCATED** |
| current literature supplies signed cross-level theorem (6.3) | **NO THEOREM LOCATED** |
| current literature supplies prime-Fourier compression (Target C) | **NO THEOREM LOCATED** |
| M2 closed | **NO** |
| binary Goldbach proved | **NO — OPEN** |

---

## Bottom line

The literature situation is more informative than simply “nothing found.” The 2025–2026 Kloosterman literature now has ample **local power** at the numerical M2 lengths. In particular, Milićević–Qin–Wu works locally throughout the entire M2 strip, and Blomer–Pascadi is also numerically strong. The remaining failure is therefore increasingly an **interface/structure problem**, not merely a shortage of fixed-modulus exponent strength.

The exact physical object requires either preservation of the large full additive Fourier vectors without paying `d/P` blocks, or preservation of the cross-level `mu(d)` coefficient inside a genuinely coupled level trace before positivity. Current positive fixed-modulus and fixed-family theorems do neither. On the character side, the equivalent fixed-`d` prime fourth moment still asks for a diagonal-strength ACZ analogue for primes, with a fixed-power-precision sparse shifted-product asymptotic hidden inside it.

That is the sharp G936 obstruction and successor target.

\[
\boxed{\textbf{Goldbach remains OPEN.}}
\]
