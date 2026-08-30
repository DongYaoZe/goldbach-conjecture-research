# G290 RESULT — primary-source mining: 2023--2026 multiplicative/polynomial uniformity

## Verdict

**No audited 2023--2026 theorem closes any nonempty *surviving hard* Route117/121 region at the required fixed-even-`N` strength.** The closest legal theorem is Matomäki--Shao--Tao--Teräväinen, *Higher uniformity I: All intervals* (2023), Theorem 1.1(i): it is genuinely uniform in the interval start and gives arbitrary powers of `log` for Möbius on every arithmetic progression contained in a sufficiently long interval. Thus it passes the first fixed-`N` test. But when it is applied to the reflected progression

\[
 n=N-ab\qquad (b\sim B,\ a\ \text{fixed}),
\]

its bound is normalized by the **ambient span** `H \asymp aB`, not by the `B` progression points. Consequently, after summing over `a\sim A` without inventing cancellation in the outer `\mu(a)`, it gives only

\[
  \sum_{a\sim A}\left|\sum_{b\sim B}\mu(N-ab)\log b\right|
  \ll_C A^2B\,\log^{1-C}N
\]

on interior dyadic boxes where the theorem's scale hypotheses hold (and with harmless changes for smooth dyadic cutoffs). For a hard box `AB\asymp N`, the desired contribution is `o(N/\log N)`, so the displayed estimate is sufficient only when `A` is bounded by a fixed power of `\log N` after choosing `C` correspondingly. That is a small-actual-modulus/Type-I sector already removed in Routes118/117; for polynomial-sized `A` the factor `A` cannot be absorbed by any fixed logarithmic power.

All other audited results fail earlier at the theorem interface:

- **MTW 2026** has arbitrary-log quantitative cancellation for polynomial Möbius patterns, but retains an averaged common base variable and only gives almost-all control of fixed fibers; it does not certify the prescribed Goldbach target `N`.
- **MRTTZ 2023** gives powerful averaged short-interval/polynomial results, including multivariate polynomial parameters, but still averages the common base and is qualitative at the key polynomial-pattern interface; freezing that base is precisely Chowla-strength territory.
- **MRSTT 2026** improves short-interval exceptional-set bounds dramatically, but still permits exceptional starts; an adversarial prescribed even `N` can lie there. Its higher Gowers norm conclusion for Möbius is intentionally qualitative.
- **KKL 2026** gives quantitative deterministic box-norm control for multidimensional polynomial *additive shifts* `x+P(z)`. The reflection `N-ab` either requires a shift depending on the base point (outside the theorem) or a sparse codimension-one embedding whose density is below the theorem's usable `N\ge C\delta^{-C}` / `K\ge C\delta^{-C}` scale and whose selector itself accounts for the box norm.
- **Leng / Tao--Teräväinen quantitative Gowers uniformity** supplies enough decay in legitimate global additive configurations (Leng even gives pseudopolynomial decay for the Siegel-corrected function; MTW upgrades pure Möbius to arbitrary-log), but a small one-variable `U^s` norm does not by itself bound a specified convolution coefficient or the two-variable composite `(a,b)\mapsto\mu(N-ab)`.
- **Logarithmic/Cesàro Chowla interfaces** average an additive base variable (and often also a short shift). They do not control a fixed-sum reflected coefficient. MRTTZ explicitly notes that taking the short shift bounded in its averaged Chowla corollary would amount to settling Chowla.

So the first exact surviving obstruction remains a **fixed-target signed bilinear two-Möbius estimate**, not a lack of logarithmic rate:

\[
T_N(A,B)
 :=\sum_{a\sim A}\sum_{b\sim B}\mu(a)\mu(N-ab)\log b,
\]

with `N` fixed even and with polynomially sized `A,B` in surviving dyadic sectors. A genuinely useful new theorem must keep this fixed target (or give a per-progression bound normalized by the number of progression points rather than its ambient span) and produce normalized cancellation at least `o(\log^{-2}N)` on hard boxes `AB\asymp N`.

Goldbach remains **OPEN**.

---

## Averaging source

The audited papers obtain cancellation from four distinct averaging mechanisms. Keeping these separate is essential because none can be silently exchanged for the fixed Goldbach target.

### 1. Averaging the interval start / common additive base

MRTTZ and MTW control quantities of the schematic form

\[
 \mathbb E_m\left|\mathbb E_n\prod_i f(n+P_i(m))\right|,
\]

or averages of short-interval Gowers norms over the interval start `x`. This is genuine cancellation after averaging over `n` or `x`; it is **not** a theorem for every fixed value of that variable.

For Route117/121 the relevant target is not free to move: `N` is the fixed even integer under attack. Replacing the averaged common base by a delta mass at `n=N` costs the entire size of the common-base range and destroys the useful normalization. Markov's inequality only says that most fibers are good; it does not identify the prescribed Goldbach fiber.

### 2. Almost-all interval starts with tiny exceptional sets

MRSTT 2026 proves arbitrary-log exceptional-set savings for Möbius short-interval discorrelation. This is substantially stronger than the earlier qualitative exceptional-set statement, but the theorem still has the form

> the estimate holds for all `x\in[X,2X]` **outside** a small exceptional set.

No arithmetic property proved in the paper excludes the specific start generated by the fixed target `N` from that exceptional set. Hence an `O_A(X\log^{-A}X)` exceptional set, however small, cannot be deleted in a theorem required for **every** even `N`.

### 3. All interval starts, but an ambient-span normalization

MSTT 2023 is the important exception. Its maximal sum convention is

\[
\left|\sum_{n\in I} f(n)\right|^*
 =\sup_{P\subset I}\left|\sum_{n\in P}f(n)\right|,
\]

where `P` ranges over **all arithmetic progressions** in `I`. Theorem 1.1(i) then gives, for `H\ge X^{5/8+\varepsilon}`,

\[
\sup_g\left|\sum_{X<n\le X+H}\mu(n)\overline{F(g(n)\Gamma)}\right|^*
 \ll_{A,\varepsilon,d,D}\delta^{-O(1)}H\log^{-A}X.
\]

There is no exceptional start and no primitive-residue restriction. Thus, fixing `a` and reversing the order of the progression `N-ab`, the theorem does control the inner `b`-sum whenever its values lie in an admissible interval.

But the normalization is `H`, the containing interval's length. A `B`-term progression with spacing `a` has `H\asymp aB`; the theorem therefore pays the modulus `a`. This is the precise reason the all-interval result does not cross the Route117/121 barrier.

### 4. Deterministic additive polynomial counting operators

KKL does not obtain cancellation from arithmetic averaging of Möbius at all. It proves an implication: if a multidimensional polynomial counting operator

\[
 \sum_x \mathbb E_z f_0(x)\prod_j f_j(x+P_j(z))
\]

is large, then one of the functions has a large explicitly directed box norm. This is a powerful quantitative generalized-von-Neumann/concatenation interface, but its geometry is additive: `P_j(z)` is independent of `x`.

For `N-ab`, setting the base point equal to `a` makes the desired shift depend on `a`, so the theorem does not apply. Embedding the multiplication into a two-dimensional test function is possible only by imposing a sparse slice, discussed below; that loses the density scale before any Möbius uniformity can help.

---

## Fixed-`N` audit

### A. Exact hard object and required scale

On a dyadic rectangle, write

\[
T_N(A,B)
 =\sum_{a\sim A}\sum_{b\sim B}\mu(a)\mu(N-ab)\log b,
\]

with the usual support restrictions (for example `ab<N`) and, when invoking short-interval theorems, localize to an interior region where `N-ab\asymp X` for a dyadic `X`.

The trivial size is

\[
 |T_N(A,B)|\ll AB\log N.
\]

On a hard rectangle `AB\asymp N`, obtaining `o(N/\log N)` therefore requires a normalized saving

\[
 o(\log^{-2}N)
\]

relative to the unweighted number `AB` of pairs. This two-log margin is the quantitative benchmark used below.

### B. MSTT all-interval theorem: legal fixed-`N` application, but only redundant Type-I coverage

Fix `a\sim A`. As `b` runs through an interval of `B` consecutive integers,

\[
 n_b=N-ab
\]

runs through an arithmetic progression with common difference `a`, contained in an interval of length `H_a\asymp aB`. The maximal-star definition in MSTT Theorem 1.1 allows this progression with no coprimality condition on the residue class or difference.

Take the nilsequence to be constant. The theorem gives, whenever the local scale is admissible,

\[
 \max_{B'\le B}
 \left|\sum_{b\in[B,B+B']}\mu(N-ab)\right|
 \ll_C aB\log^{-C}X.
\]

Partial summation against `\log b` costs at most one logarithm, hence

\[
 \left|\sum_{b\sim B}\mu(N-ab)\log b\right|
 \ll_C aB\log^{1-C}X.
\]

The outer coefficient `\mu(a)` is signed, but the theorem provides no correlation estimate coupling different moduli `a`; mandatory signed-sum discipline therefore permits only

\[
 |T_N(A,B)|
 \le \sum_{a\sim A}
 \left|\sum_{b\sim B}\mu(N-ab)\log b\right|
 \ll_C A^2B\log^{1-C}N.
\]

For `AB\asymp N` this is

\[
 \ll_C A N\log^{1-C}N.
\]

To beat `N/\log N` one needs `A=o(\log^{C-2}N)`. Since `C` is arbitrary but fixed, this handles every fixed polylogarithmic modulus range `A\le(\log N)^K` after choosing `C>K+2`; it does **not** handle `A=N^\alpha`, or even general super-polylogarithmic `A=N^{o(1)}`.

Moreover, comparing with the trivial `B` bound for the inner unweighted progression shows the same breakpoint directly:

\[
 aB\log^{-C}N < B
 \quad\Longleftrightarrow\quad
 a<\log^C N.
\]

Thus MSTT's only useful reflected-progression sector is exactly small actual modulus. Route118 already deletes the actual-modulus Type-I sector via maximal all-residue Möbius distribution; Route117 likewise isolates the remaining reflected-quotient barrier beyond this range. **Therefore MSTT adds no new surviving hard region.**

No Cauchy--Schwarz shortcut repairs this: applying Cauchy after only pointwise bounds for the inner sums recovers the same order, while any nontrivial mean square over `a` would itself be a new bilinear theorem not supplied by MSTT.

### C. MTW polynomial Möbius theorem: strong rate, wrong fiber

MTW Theorem 1.2 proves arbitrary-log cancellation for

\[
 N^{-(d+1)}\sum_{n\le N^d}\sum_{m\le N}
 \prod_i\mu(n+P_i(m))
\]

under a degree-separation condition. Theorem 1.3 strengthens this to `L^1` control of either one-dimensional fiber after averaging over the other variable. This is far stronger quantitatively than the two-log target: arbitrary `\log^{-C}` would absorb all fixed logarithmic losses.

However:

1. the common additive base `n` is still averaged;
2. the theorem only implies that **almost all** fixed `n` fibers are good;
3. the polynomials are fixed one-variable integer polynomials, independent of the large parameter;
4. the paper explicitly notes that its quantitative generalized-von-Neumann input is not established for multivariate polynomial parameters.

The tempting encoding of the target as a polynomial pattern cannot pass these conditions. For example, an expression using parameters `(a,b)` and a common base would require both a multivariate parameter and an `N`-dependent shift to manufacture `N-ab`; freezing the common base at the desired `N` then throws away the averaging source. MTW's theorem therefore does not certify the target fiber.

MTW Proposition 3.1 makes the loss explicit: it controls a fully averaged polynomial counting operator by a Gowers norm. Replacing the common-base function by a Kronecker delta selecting one `n=N` loses the entire common-base normalization. The result becomes worse than the trivial scale for the desired fiber.

### D. MRTTZ: multivariate parameters do not cure a frozen common base

MRTTZ Theorem 1.10 allows fixed multivariate polynomials `P_i(m_1,\dots,m_r)` and obtains

\[
 \mathbb E_{\mathbf m\in[X^\varepsilon]^r}
 \left|\mathbb E_{n\le X}
 \prod_i\lambda(n+P_i(\mathbf m))\right|=o(1).
\]

This is an important structural near miss because the polynomial parameter may be multivariate. But the base `n` is still Cesàro-averaged, the polynomials are fixed independently of `X`, and the rate is merely qualitative. An attempted formal encoding such as using a polynomial `-ab` still leaves the fixed Goldbach translation `N` outside the theorem unless one freezes `n` or builds `N` into a polynomial coefficient. Both operations violate the theorem interface.

Its Corollary 1.11 gives an averaged Chowla statement

\[
 \mathbb E_{h\le X^\varepsilon}
 \left|\mathbb E_{n\le X}
 \prod_i\lambda(n+a_i h)\right|=o(1),
\]

and the paper explicitly states that taking `h` bounded would amount to settling Chowla's conjecture. This is a useful warning against interpreting a short auxiliary average as fixed-shift control.

### E. MRSTT 2026: exceptional starts remain fatal

MRSTT Theorem 1.1(i) gives, for `H\ge X^{1/3+\varepsilon}`, arbitrary-log Möbius/nilsequence discorrelation for every interval start `x\in[X,2X]` outside a set of measure

\[
 O_A(\delta^{-O(1)}X\log^{-A}X).
\]

Part (iv) reaches `H\ge X^\varepsilon` with a bound `\eta H`, again outside an arbitrarily log-thin exceptional set. Theorem 1.3(ii) yields short-interval Möbius Gowers uniformity for `H\ge X^\varepsilon`, also outside such a set, but the norm decay itself is qualitative `o(1)`; the authors remark that tracking a quantitative decay would likely be weak (perhaps triple-logarithmic).

For an average over many targets, this exceptional-set saving is excellent. For a theorem about every fixed even `N`, it is insufficient: no result in the paper proves that the interval(s) induced by `N` avoid the exceptional set. Thus MRSTT cannot replace the all-interval theorem in the fixed-target argument.

Theorem 1.5 in the same paper makes the logical boundary especially clear: an `\ell`-point Hardy--Littlewood asymptotic with one averaging variable is obtained for a proportion `1-o(1)` of shifts, while the paper notes that allowing the shift scale to be fixed would roughly correspond to the Hardy--Littlewood prime-tuples conjecture.

### F. KKL: the multiplication cannot be hidden inside an additive-shift theorem at useful density

KKL Theorem 1.1 treats patterns

\[
 \mathbf x,\ \mathbf x+\mathbf P_1(z),\dots,\mathbf x+\mathbf P_\ell(z),
\]

where each polynomial shift depends on `z` only. Theorem 1.6 allows controlled growing coefficients (`\le V`) provided the parameter length `K` satisfies

\[
 C\delta^{-C}\le K\le T(N/V)^{1/d}.
\]

Two mappings fail:

**Direct one-dimensional mapping.** If `x=a` and `z=b`, representing `N-ab` as `x+P(z)` requires `P` to depend on `x`; this is outside the hypothesis.

**Two-dimensional sparse embedding.** One may take `\mathbf x=(a,c)`, shift by `(0,b)`, and define a bounded function such as

\[
 F(a,v)=\mu(N-av),
\]

while another factor enforces the slice `c=0` and carries `\mu(a)`. On that slice the desired factor is `F(a,b)=\mu(N-ab)`. But the target then lives on only one `c`-slice of an `L\times L` ambient box. If `A\asymp B\asymp L`, a target of natural hard size `\asymp L^2/\log^2N` contributes only density

\[
 \delta\asymp \frac{1}{L\log^2N}
\]

relative to KKL's `N^D\asymp L^2` normalization (up to harmless identification of local scales). KKL requires an ambient/parameter scale at least a fixed power of `\delta^{-1}`; with `C>1`, the inequality `L\gtrsim\delta^{-C}` fails catastrophically for `\delta\asymp L^{-1}\log^{-2}N`. The sparse selector also has large structured box norm by itself, so the theorem's conclusion would not isolate Möbius cancellation even before this density failure.

Hence KKL's growing-coefficient flexibility does not produce a fixed-target bivariate Möbius estimate.

### G. Quantitative one-variable Gowers uniformity: rate is not the bottleneck

Tao--Teräväinen Theorem 1.4 gives, for fixed `k\ge2`,

\[
 \|\mu\|_{U^k[N]}\ll (\log\log N)^{-c},
\]

while Leng's current arXiv version (Theorem 7; cited as Theorem 6 in the MTW version, a numbering drift) gives the much stronger effective Siegel-corrected estimate

\[
 \|\mu-\mu_{\rm Siegel}\|_{U^{s+1}[N]}
 \ll \exp(-\log(N)^{c_s}).
\]

MTW Proposition 4.1 combines the modern quantitative inverse theory with the Siegel-correction input to obtain, for every fixed `k` and every `A>0`,

\[
 \|\mu\|_{U^k[N]}\ll_A \log^{-A}N.
\]

If a legal generalized-von-Neumann theorem converted the fixed reflected form to one of these norms with only fixed-power/logarithmic losses, the MTW rate would be more than sufficient. The missing input is that legal conversion. A one-dimensional Gowers norm controls additive parallelepiped configurations; it does not give a uniform bound for the individual convolution coefficient `\sum_a\mu(a)\mu(N-ab)` nor for the nonlinear two-variable pullback `\mu(N-ab)`.

The older Tao--Teräväinen doubly-log rate is also quantitatively too weak for the direct hard-box target even if one pretended the geometry matched: `(\log\log N)^{-c}` is not `o(\log^{-2}N)`.

---

## Quantitative ledger

| Source/interface | Averaging / domain | Length or coefficient range | Quantitative saving | Fixed prescribed `N`? | Against `o(N/log N)` hard-box target |
|---|---|---|---|---|---|
| MSTT 2023 Thm 1.1(i), maximal all-interval Möbius discorrelation | Every interval; supremum over APs inside interval | `H\ge X^{5/8+eps}` (longer range discussed by splitting); arbitrary AP difference | `H log^{-C}X` for every fixed `C` | **Yes**, no exceptional start | Legal, but an AP `N-ab` costs `H\asymp aB`; outer summation gives `A^2B log^{1-C}`. Useful only for polylog `A`, already Type-I-deleted. |
| MSTT 2023 Thm 1.1(iv) | Every interval / AP | `H\ge X^{3/5+eps}` | `H log^{-1/4}X` | Yes | Even weaker; cannot absorb the modulus factor except tiny ranges. |
| MRTTZ 2023 Thm 1.5 / Cor. 1.1 and Thm 1.10 | Average over interval starts, or common base `n`, plus polynomial parameter | Short intervals `H\ge X^theta` for fixed positive `theta`; polynomial parameter box `X^eps` | Mainly qualitative `o(1)` at these interfaces | **No**: base/start averaged | No fixed fiber; qualitative rate also does not certify the two-log margin. |
| MTW 2026 Thm 1.2/1.3 | Common base `n` and polynomial parameter `m`; `L^1` average of fibers | Fixed one-variable integer polynomials; coefficients in GVNT controlled relative to leading coefficient | Arbitrary `log^{-C}` | **No**: fixed fiber only almost all | Rate sufficient, geometry/fiber illegal. |
| MTW 2026 Prop. 4.1 | Global one-variable Gowers norm | fixed order `U^k[N]` | arbitrary `log^{-C}` | Norm itself global | Rate sufficient only after a legal fixed-target GVNT, which is absent. |
| Leng 2023/current arXiv Thm 7 | Global one-variable Gowers norm of Siegel-corrected functions | fixed order | `exp(-log^{c_s}N)` effective | Global norm, not coefficient | Very strong rate, wrong geometry. |
| TT quantitative Gowers Thm 1.4 | Global one-variable Gowers norm | fixed order | `(log log N)^{-c}` | Global norm, not coefficient | Too weak for a direct `log^{-2}` margin, besides geometry mismatch. |
| MRSTT 2026 Thm 1.1(i) | Short intervals, **almost all starts** | `H\ge X^{1/3+eps}` | `H log^{-C}X`; exceptional measure `O_C(X log^{-C}X)` up to nilsequence complexity factor | **No**: prescribed start can be exceptional | Rate sufficient off exceptional set, but cannot prove every fixed `N`. |
| MRSTT 2026 Thm 1.1(iv), Thm 1.3(ii) | Almost all starts | `H\ge X^eps` | `eta H` / qualitative `o(1)` Gowers norm; arbitrary-log exceptional measure | No | Does not certify target fixed fiber or two-log quantitative margin. |
| KKL 2026 Thm 1.1 | Deterministic additive polynomial counting operator in `Z^D` | fixed bounded polynomial coefficients; ambient `N\ge C delta^{-C}` | polynomial implication `delta -> delta^C` to box norm | No direct target notion | `N-ab` is not `x+P(z)`; sparse 2D embedding has `delta~L^{-1}log^{-2}N`, below usable density scale. |
| KKL 2026 Thm 1.6 | Same, with growing coefficients | coefficients `<=V`; `C delta^{-C}<=K<=T(N/V)^{1/d}` | polynomial box-norm control | No direct target notion | Coefficient flexibility does not repair x-dependent product geometry or sparse-slice loss. |

### Moduli / residue-class audit

The relevant fixed-`N` all-interval theorem (MSTT 2023) is unusually favorable here: because its starred norm takes a supremum over **all arithmetic progressions** contained in the interval, it does not require the residue class to be primitive and does not impose a separately stated modulus range. This avoids a common primitive/nonprimitive loophole. The price is exactly the ambient `H` normalization, which reintroduces the modulus as the spacing-to-cardinality factor.

MRSTT's nilsequence theorem is a contiguous-interval statement with a starred maximal convention inherited from the same framework, but the exceptional-start set remains. MTW/MRTTZ polynomial progression theorems are not residue-class distribution theorems and do not provide a uniform prescribed-modulus fixed-fiber bound. KKL's `V,K` restrictions are coefficient/parameter restrictions for additive polynomial systems, not arithmetic progression moduli for Möbius.

---

## Primary-source ledger

Only theorem interfaces actually used in the audit are listed. Page numbers below are pages of the downloaded current arXiv PDFs in `outputs/G290/sources/`.

1. **Kaisa Matomäki, Xuancheng Shao, Terence Tao, Joni Teräväinen, “Higher uniformity of arithmetic functions in short intervals I. All intervals,” arXiv:2204.03754 (published 2023).**
   - **Theorem 1.1, p.3**: all-interval maximal nilsequence discorrelation. Part (i): Möbius, `H\ge X^{5/8+eps}`, arbitrary log-power saving. Part (iv): `H\ge X^{3/5+eps}`, `log^{-1/4}` saving.
   - Immediately before Theorem 1.1 on p.3, equation defining the starred maximal sum: supremum over **all arithmetic progressions** `P` inside the interval. This is the basis of the exact reflected-AP application and the ambient-span loss.

2. **Kaisa Matomäki, Maksym Radziwiłł, Terence Tao, Joni Teräväinen, Tamar Ziegler, “Higher uniformity of bounded multiplicative functions in short intervals on average,” arXiv:2007.15644 (Annals-era 2023 paper).**
   - **Theorem 1.5, p.6**: non-pretentious multiplicative functions are Gowers uniform on short intervals **on average** over the start; Liouville corollary gives `o(1)` averaged short-interval Gowers norm.
   - **Theorem 1.10, p.10**: fixed multivariate polynomial parameters, but with a Cesàro average over the common base `n`, qualitative `o(1)`.
   - **Corollary 1.11, p.10**: Chowla with a short averaged shift `h\le X^eps`; the text immediately after states that bounded `h` would amount to Chowla.

3. **Lilian Matthiesen, Joni Teräväinen, Mengdi Wang, “Quantitative asymptotics for polynomial patterns in the primes,” arXiv:2405.12190 (current v2; subsequently Mathematika 2026).**
   - **Theorem 1.2, p.2**: quantitative polynomial patterns with Möbius weight, arbitrary `log^{-A}` saving, fixed one-variable polynomials and an averaged common base.
   - **Theorem 1.3, p.3**: `L^1` average of either one-dimensional fiber; gives almost-all, not every, fixed fiber.
   - **Proposition 3.1, p.6**: quantitative generalized von Neumann theorem for the fully averaged one-variable polynomial progression; includes polynomial coefficient loss and does not survive delta-localization to one common-base value.
   - **Proposition 4.1, p.9**: for fixed `k` and every `A>0`, `||mu||_{U^k[N]} <<_A log^{-A}N`.
   - Introductory remark near Theorem 1.1/1.2: a multivariate quantitative extension would require extending their Proposition 3.1; it is not claimed.

4. **James Leng, “Efficient equidistribution of nilsequences,” arXiv:2312.10772, current source.**
   - **Theorem 7, p.32 in the current PDF**: effective `U^{s+1}` bounds `exp(-log(N)^{c_s})` for `mu-mu_Siegel` and `Lambda-Lambda_Siegel`.
   - Version note: the MTW source cites this result as **[12, Theorem 6]**; the current arXiv PDF numbers the displayed Möbius/von-Mangoldt Gowers theorem as **Theorem 7**. This is theorem-number drift, not a different interface.

5. **Terence Tao, Joni Teräväinen, “Quantitative bounds for Gowers uniformity of the Möbius and von Mangoldt functions,” arXiv:2107.02158.**
   - **Theorem 1.4, p.4**: quantitative higher-order pure Möbius/von-Mangoldt Gowers uniformity at doubly-logarithmic scale.
   - **Theorems 2.5--2.6, p.9**: logarithmic uniformity of Siegel corrections and doubly-log uniformity after subtraction, respectively. These are inputs/background for later stronger estimates, not fixed-target convolution theorems.

6. **Noah Kravitz, Borys Kuca, James Leng, “Quantitative concatenation for polynomial box norms,” arXiv:2407.08636 (Advances in Mathematics 2026).**
   - **Theorem 1.1, p.4**: box-norm control for multidimensional additive polynomial progressions with bounded coefficients, under `N\ge C\delta^{-C}`.
   - **Theorem 1.6, p.6**: growing-coefficient version, with coefficients bounded by `V` and `C\delta^{-C}\le K\le T(N/V)^{1/d}`.
   - These theorems are deterministic generalized-von-Neumann/concatenation results, not Möbius arithmetic estimates.

7. **Kaisa Matomäki, Maksym Radziwiłł, Xuancheng Shao, Terence Tao, Joni Teräväinen, “Higher uniformity of arithmetic functions in short intervals II. Almost all intervals,” arXiv:2411.05770 (Inventiones Mathematicae 2026).**
   - **Theorem 1.1, p.3**: Möbius/nilsequence discorrelation in `H\ge X^{1/3+eps}` with arbitrary log-power saving outside an exceptional set of measure `O_A(X log^{-A}X)` up to displayed complexity dependence; part (iv) reaches `H\ge X^eps` with fixed `eta H` saving, still almost all starts.
   - **Theorem 1.3, p.8**: short-interval Gowers uniformity; Möbius in `H\ge X^eps` outside an arbitrary-log-thin exceptional set, but the Gowers norm decay is qualitative. The following quantitative remark explains why they leave it qualitative.
   - **Theorem 1.5 (applications subsection)**: Hardy--Littlewood with one averaging variable for almost all shifts; accompanying text notes the fixed-shift endpoint is prime-tuples-strength.

### Primary-source cache

Downloaded TeX/PDF/text copies used for this audit are retained under `outputs/G290/sources/`. They are evidence/cache files only; no sibling result was used as a substitute for the primary theorem statements.

---

## Reusable statement

### G290 fixed-target uniformity no-go lemma

Let `N` be a fixed even integer and let

\[
T_N(A,B)=\sum_{a\sim A}\sum_{b\sim B}\mu(a)\mu(N-ab)\log b
\]

be an interior dyadic piece with `AB\asymp N` (or any comparable hard scale after the Route117/121 localizations). Among the audited 2023--2026 uniformity theorems:

1. **All-start one-variable Möbius discorrelation** can be legally applied to the inner reflected progression only with a bound proportional to its ambient span `aB`; after an outer absolute summation this gives `A^2B` times the available normalized saving. Hence an arbitrary log-power theorem advances only fixed polylogarithmic `A`, a sector already contained in existing Type-I/small-actual-modulus deletion.
2. **Averaged or almost-all-base theorems** cannot be specialized to the prescribed Goldbach target without either paying the whole averaging range or assuming the target avoids an exceptional set.
3. **Additive polynomial generalized-von-Neumann/box-norm theorems** do not encode `N-ab` as `x+P(z)` with `P` independent of `x`; sparse higher-dimensional embeddings fall below their quantitative density scale and introduce a structured selector.
4. **Global one-variable Gowers uniformity** supplies ample rate in some cases but no theorem-interface bridge to the individual reflected convolution coefficient.

Therefore a theorem that genuinely advances the surviving Route117/121 hard region must provide at least one of the following **uniformly for each fixed even `N`**:

- a signed bilinear estimate
  \[
  T_N(A,B)=o(N/\log N)
  \]
  on polynomial-sized hard boxes, with no average over `N` or exceptional-target set; or
- a reflected-progressions theorem whose cost is proportional to the **number of progression points `B`**, not the ambient span `aB`, uniformly over polynomially large differences `a`, together with enough uniformity to sum against the signed outer coefficient `\mu(a)`; or
- an equivalently strong fixed-fiber generalized-von-Neumann theorem for the nonlinear pullback `(a,b)\mapsto\mu(N-ab)` with normalized error `o(\log^{-2}N)` after all coefficient/weight losses.

Anything weaker either lands in the already-deleted Type-I collar, averages away the fixed target, or recreates an unproved Chowla/Hardy--Littlewood-strength statement.

**Final status: no closure; Goldbach remains OPEN.**
