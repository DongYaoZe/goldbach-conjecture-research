# G265 RESULT — BDH / large-sieve second moments do not bypass the fixed-target two-Möbius core

Date: 2026-08-30  
Durable child: `goldbach-g265-260830`  
Logical session: `s_694d153e6acee3462322b1d8`

## Verdict

**NEGATIVE CERTIFICATE + SHARP SUFFICIENT INTERFACE.** I found no legal Barban--Davenport--Halberstam or large-sieve second moment that closes the exact fixed-even-`N` parent aggregate.

There are three precise outcomes.

1. On a dyadic hard block
   \[
   H_{A,B}(N)=
   \sum_{a\asymp A}\mu(a)
   \sum_{\substack{b\asymp B\\ab<N}}
   \mu(N-ab)\log b,
   \]
   the weakest direct `a`-second-moment hypothesis furnished by Cauchy that implies
   \(H_{A,B}(N)=o(N/\log N)\) is
   \[
   \boxed{
   \sum_{a\asymp A}
   \left|\sum_{b\asymp B}\mu(N-ab)\log b\right|^2
   =o\!\left(\frac{N^2}{A\log^2N}\right).
   }
   \tag{1}
   \]
   For `AB\asymp N` and power-scale `B`, this requires about a **four-logarithm saving relative to the trivial weighted second moment**.

2. Expanding (1) recreates fixed-target two-Möbius correlations
   \[
   \sum_{a\asymp A}\mu(N-ab_1)\mu(N-ab_2)
   \]
   with the same macroscopic intercept `N`. Thus squaring does not create a standard AP variance with an averaged target; it merely moves the fixed-`N` obstruction into the off-diagonal.

3. The highly unbalanced survivor gives an unconditional obstruction to the most natural localization. If one isolates `b=2` and then squares over `a`, the moment is
   \[
   (\log2)^2\sum_a\mu^2(N-2a)\gg N
   \]
   on a central interval `a\asymp N`, whereas (1) would require `o(N/\log^2N)`. Therefore **localize-`b` then positive-square-`a` is structurally too lossy**, independent of any missing theorem.

Similarly, a positive second moment over selector `q` cannot exploit the signed `q=1`/`q>R` coefficient cancellation: any `q`-energy strong enough to close the aggregate contains the positive term `|T_1|^2` and hence already proves the `q=1` fixed-target core separately.

Published large-sieve/BDH results audited below average the wrong family: all rational phases or all residue classes, typically for coefficients other than Möbius. They do not provide (1), its `b`-analogue, or a legal fixed-`N` selector energy.

Goldbach remains open.

---

## Averaging source

The exact parent obstruction after the certified square-root Möbius-BV collar is
\[
\mathcal R(N)=
\sum_{2\le b\le N^{1/2}L^{B_0}}(\log b)
\sum_{Q<a<(N-R)/b}\mu(a)\mu(N-ab),
\qquad
Q=N^{1/2}L^{-B_0},\quad L=\log N.
\tag{2}
\]
Route117 confirms that after a different one-sided Type-I transformation, highly unbalanced large-modulus/small-quotient slices still survive. Route121 identifies the selector `q=1` hard term with the same affine two-sign core.

I tested three naturally present averaging families.

### A. Average over the original high divisor `a`

Define
\[
U_a(N):=
\sum_{\substack{b\asymp B\\ab<N}}
\mu(N-ab)\log b,
\qquad
\mathcal M_A(N):=\sum_{a\asymp A}|U_a(N)|^2.
\tag{3}
\]
This genuinely preserves fixed `N`; it averages only over the parent divisor variable `a`.

Cauchy gives exactly
\[
|H_{A,B}(N)|^2
\le A\mathcal M_A(N).
\tag{4}
\]
Hence (1) is sufficient and is the exact threshold associated with this Cauchy step.

But
\[
\mathcal M_A(N)
=\sum_{b_1,b_2\asymp B}
(\log b_1)(\log b_2)
\sum_{a\asymp A}
\mu(N-ab_1)\mu(N-ab_2)
\,1_{ab_1,ab_2<N}.
\tag{5}
\]
The off-diagonal is not a classical BDH discrepancy; it is again a fixed-target pair of affine Möbius forms.

### B. Average over `b`

Put
\[
V_b(N):=\sum_{a\in I_b}\mu(a)\mu(N-ab),
\qquad
\mathcal C_B:=\sum_b(\log b)^2,
\qquad
\mathcal M_B:=\sum_b|V_b(N)|^2,
\tag{6}
\]
with `I_b` the exact surviving interval from (2). Then
\[
|\mathcal R(N)|^2\le \mathcal C_B\mathcal M_B.
\]
A sufficient theorem is
\[
\boxed{
\mathcal M_B=o\!\left(\frac{N^2}{L^2\mathcal C_B}\right).
}
\tag{7}
\]
On a dyadic block, `\mathcal C_B\asymp B(\log B)^2`.

Expansion gives
\[
\mathcal M_B
=\sum_{a_1,a_2}\mu(a_1)\mu(a_2)
\sum_b\mu(N-a_1b)\mu(N-a_2b)
\,1_{a_1,a_2\in I_b}.
\tag{8}
\]
Again the inner pair has common fixed intercept `N`.

Moreover `\mathcal M_B\ge |V_2(N)|^2`. Thus a positive `b`-second moment strong enough for (7) automatically includes a strong theorem for the fixed-slope diagnostic
\[
V_2(N)=
\sum_{Q<a<(N-R)/2}\mu(a)\mu(N-2a).
\tag{9}
\]
Writing `N=2M`, this is a parity-restricted fixed-target additive two-Möbius correlation after `N-2a=2(M-a)`. No audited BDH theorem controls it for every fixed `N` with the required saving.

### C. Average over selector `q`

Suppose the exact post-Type-I selector expansion is schematically
\[
T=\sum_qc_qT_q,
\qquad c_1=1,
\]
and set
\[
C_2=\sum_q|c_q|^2,
\qquad E_q=\sum_q|T_q|^2.
\]
Then
\[
|T|^2\le C_2E_q.
\tag{10}
\]
For (10) to prove `T=o(N/L)`, the natural sufficient energy is
\[
E_q=o\!\left(\frac{N^2}{L^2C_2}\right).
\tag{11}
\]
But
\[
E_q\ge |T_1|^2,
\]
so (11) itself implies
\[
|T_1|=o\!\left(\frac{N}{L\sqrt{C_2}}\right)=o(N/L).
\tag{12}
\]
Thus a **positive q-second moment cannot use cross-q signed cancellation to evade the q=1 atom**. It already solves that atom separately. Weighted positive energies give the same conclusion after normalizing the weight at `q=1`.

Route121 supplies the exact arithmetic reason: on every selector-retained share `s_R(y)\le R`, no nonzero `q>1` correction divides that same `y`. The `q>R` band is the exclusion projector on other shares, not a same-share BDH averaging family for the hard support.

---

## Fixed-N audit

The fixed target is never averaged away in any legal candidate above.

For the `a`-moment, `N` remains as the common intercept in (5). A standard AP rewrite for fixed `a` is
\[
n=N-ab\equiv N\pmod a,
\tag{13}
\]
so there is exactly **one prescribed residue class `N (mod a)` per modulus**. Classical large-sieve or BDH theorems average all phases/residue classes; restricting their positive energy to the one prescribed class does not create Möbius cancellation in that class.

For the `b`-moment, expansion (8) produces two affine Möbius forms with the same fixed intercept `N`; this is precisely the fixed-target geometry that the parent polynomial-uniformity audit identified as outside the common-shift published interface.

For the `q`-moment, positivity gives (12), so no amount of averaging over the correction band avoids the q=1 fixed-target theorem.

Averaging instead over the Goldbach target `N` would lead to a different, potentially accessible almost-all-target problem, but it is illegal for this task: the parent requires every fixed sufficiently large even `N`.

### Exact local obstruction at `b=2`

The failure of `a`-Cauchy in the highly unbalanced sector can be made unconditional.

Take even `N` and restrict to
\[
N/4\le a<3N/8,
\]
which lies inside the surviving large-`a` range for large `N`, with `b=2` and `N-2a\asymp N`. The singleton `b=2` second moment is
\[
\mathcal M_{a,2}(N)
=(\log2)^2\sum_{N/4\le a<3N/8}\mu^2(N-2a).
\tag{14}
\]
Put `N-2a=2m`. Then `N/8<m\le N/4`, and `\mu^2(2m)=1` exactly when `m` is odd squarefree. Elementary inclusion-exclusion gives
\[
\sum_{m\le X\atop m\text{ odd}}\mu^2(m)
=\frac4{\pi^2}X+O(\sqrt X).
\tag{15}
\]
Therefore
\[
\boxed{\mathcal M_{a,2}(N)\gg N.}
\tag{16}
\]
But here `A\asymp N`; (1) would demand
\[
\mathcal M_{a,2}(N)=o(N/L^2).
\tag{17}
\]
Equations (16)--(17) are incompatible. Hence **any theorem interface stable under isolating `b=2` cannot first discard the outer `\mu(a)` sign by Cauchy over `a`**. The sign is essential.

This is a no-go for that proof architecture, not a lower bound on the original fully signed sum (2).

---

## Quantitative ledger

Let `L=log N` and consider a dyadic block with `a\asymp A`, `b\asymp B`.

| Quantity | Scale / exact bound |
|---|---|
| number of `a` values | `O(A)` |
| number of `b` values per `a` | `O(B)` |
| coefficient size | `log b\asymp log B` on a power-scale block |
| product scale in the hardest central boxes | `AB\asymp N` |
| target for one hard block | `o(N/L)` (with spare logs if summing many blocks) |
| trivial weighted `a`-moment | `\ll A B^2(log(2B))^2` |
| sufficient weighted `a`-moment | `o(N^2/(A L^2))` |
| sufficient moment when `AB\asymp N` | `o(A B^2/L^2)` |
| saving vs trivial | `o((L\log(2B))^{-2})` |
| power-scale `B=N^{\beta+o(1)}` | about `o(L^{-4})` vs trivial |
| `b`-moment coefficient norm | `\mathcal C_B\asymp B(log B)^2` |
| sufficient `b`-moment | `o(N^2/(L^2\mathcal C_B))` |
| inherited Möbius-BV collar | `a\le N^{1/2}L^{-B(A)}` |
| unresolved geometry | includes near-root and highly unbalanced `A\asymp N`, `B=O(1)` cells |

The last line is decisive for a generic large-sieve approach. For arbitrary coefficients, classical large-sieve energy has no source of the required Möbius-specific logarithmic saving at the root boundary, and above the root the all-residue/phase family is much larger than the one prescribed progression `N mod a` that the parent actually needs.

The desired new theorem is therefore not “BDH with a slightly better constant.” It is a **fixed-residue, fixed-intercept Möbius second moment** with enough logarithmic saving, or a signed bilinear theorem that avoids the destructive Cauchy step entirely.

---

## Primary-source ledger

No external theorem is needed for the no-go statements (1), (7), (12), or (16); those follow from exact parent algebra, Cauchy--Schwarz/positivity, and the elementary identity `\mu^2(n)=\sum_{d^2\mid n}\mu(d)`. The following primary sources were audited as comparison benchmarks.

### 1. Murty--Vatwani, Proposition 3 — the inherited Möbius-BV collar

M. Ram Murty and Akshaa Vatwani, *A remark on a conjecture of Chowla*, Proposition 3, printed p.115 (the proposition cites Siebert--Wolke, Corollary 1): for every fixed `A>0` there exists `B=B(A)>0` such that
\[
\sum_{q\le x^{1/2}/(\log x)^B}
\max_{a\pmod q}\max_{y\le x}
\left|
\sum_{n\le y\atop n\equiv a\pmod q}\mu(n)
\right|
\ll_A \frac{x}{(\log x)^A}.
\tag{18}
\]

**Uniformity/interface:** all residue classes, including nonprimitive ones; maximal endpoint `y`; modulus average only to root minus logarithms; `B` depends on desired `A`; fixed prescribed residue such as `N mod q` is allowed because of the max. This is exactly the parent Type-I input. It does not estimate the surviving two-Möbius correlation beyond its modulus range.

### 2. Motohashi 1976, Theorem 1 — generalized BV architecture

Y. Motohashi, *An Induction Principle for the Generalization of Bombieri's Prime Number Theorem*, Proc. Japan Acad. **52** (1976), 273--275. On p.273 property `(C)` is an equidistribution estimate summed over
\[
q\le x^{1/2}(\log x)^{-B}
\]
with maxima in the endpoint and reduced residue class; Theorem 1 says multiplicative convolution preserves properties `(A),(B),(C)`.

**Uniformity/interface:** root-minus-logs modulus range; reduced residues in `(C)`; first-moment/maximal equidistribution, not a post-root fixed-intercept two-Möbius second moment.

### 3. Baier 2005, Theorem 1 — sparse-modulus large sieve

S. Baier, *The large sieve with sparse sets of moduli*, arXiv:math/0508417v1, Theorem 1, PDF p.4. For `0\le M\le Q` and a sparse set `\mathcal S\subset(M,M+Q]`, Baier defines short-progression concentration quantities `A_t(u,k,l)` and proves an explicit bound for
\[
\sum_{q\in\mathcal S}
\sum_{a=1\atop(a,q)=1}^{q}
\left|S(a/q)\right|^2,
\qquad
S(\alpha)=\sum_{n\le N_0}a_ne(n\alpha),
\quad
Z=\sum|a_n|^2.
\tag{19}
\]

**Uniformity/interface:** arbitrary complex coefficients; averages every reduced numerator for each modulus; sparse moduli allowed subject to the stated `A_t` distribution controls; no fixed Goldbach target or Möbius-specific cancellation. It is a phase-energy theorem, not (1).

### 4. Nguyen, Theorem 3 — explicit BDH-type model

D. T. Nguyen, *Generalized divisor functions in arithmetic progressions: I*, J. Number Theory **227** (2021), 30--93; arXiv:2308.06839v1, Theorem 3, PDF p.7, equation (1.11): for `k\ge4`,
\[
\sum_{d\le D}
\sum_{a=1\atop(a,d)=1}^{d}
\Delta(\tau_k;X,d,a)^2
\ll
\bigl(D+X^{1-1/(6(k+2))}\bigr)
X(\log X)^{k^2-1}.
\tag{20}
\]
Nguyen explicitly describes (20) as Barban--Davenport--Halberstam type.

**Uniformity/interface:** average over both modulus `d` and all reduced residues `a`; arithmetic coefficient `\tau_k`, not Möbius; the fixed target `N` of (2) is not an averaged variable. Therefore (20) cannot be specialized to the needed fixed-residue Möbius energy.

---

## Reusable statement

### Lemma G265-A — fixed-target dyadic second-moment criterion

For fixed even `N`, let
\[
H_{A,B}(N)=
\sum_{a\asymp A}\mu(a)
\sum_{b\asymp B,\,ab<N}
\mu(N-ab)\log b.
\]
If, uniformly for the relevant hard dyadic blocks,
\[
\sum_{a\asymp A}
\left|
\sum_{b\asymp B,\,ab<N}
\mu(N-ab)\log b
\right|^2
=o\!\left(\frac{N^2}{A\log^2N}\right),
\]
then `H_{A,B}(N)=o(N/log N)` by Cauchy. For `AB\asymp N` and power-scale `B`, this asks for approximately a four-log saving relative to the trivial weighted second moment.

The square expands to the fixed-intercept two-Möbius family (5), so any theorem proving this criterion must genuinely handle fixed `N`; an almost-all-target theorem is insufficient.

### Lemma G265-B — positive-q second moments cannot evade q=1

If an exact selector decomposition has `T=\sum_qc_qT_q` with `c_1=1`, then any unweighted positive `q`-second-moment bound strong enough through Cauchy to prove `T=o(N/log N)` also proves `T_1=o(N/log N)` (indeed a stronger bound if `\sum|c_q|^2>1`). Hence a BDH/large-sieve `q` square cannot exploit the signed correction band to avoid the singleton q=1 fixed-target obstruction.

### Lemma G265-C — singleton-b Cauchy obstruction

For even `N`, on `N/4\le a<3N/8`,
\[
\sum_a |(\log2)\mu(N-2a)|^2\gg N.
\]
Thus a theorem interface that isolates `b=2` and then applies Cauchy over `a` can never meet the `o(N/log^2N)` moment threshold required for an `o(N/log N)` bound in this `A\asymp N` slice. The outer `\mu(a)` sign cannot be discarded this way.

These three statements isolate the first exact obstruction: **the useful missing input must retain signed fixed-target two-Möbius cancellation, rather than replace it by a standard positive BDH/large-sieve energy.**

---

## Goldbach

**OPEN.** No estimate proved here closes the parent centered/selector residual, and no claim of a Goldbach proof is made.
