# G330 TRACE — primary literature mining for the matched prime-pair + selector-pair shift

Date: 2026-08-30
Durable child: `goldbach-g330-260830`
Logical session: `s_eb69f00d20931500cc80bad3`
Owned write scope: `outputs/G330` only.

## 0. Protocol and independence discipline

Read before substantive work:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G330.md`;
- `synthesis/PARENT_ROUTE_126_wave1_live_obstruction_map.md`;
- `synthesis/PARENT_ROUTE_131_matched_moving_shift_H3_target.md`;
- relevant parent source maps Routes 050, 087, 094, 096, 118, 122.

No sibling `outputs/G*/RESULT.md` or `TRACE.md` was opened. Parent synthesis citations to earlier children were used only as pointers to theorem families, and primary sources were checked independently. No Lean/lake command was run. No push/reset/clean operation was run.

The object prescribed by Route131 is

\[
C_h(N):=\sum_y
\nu_R(y)\nu_R(y+h)
\Lambda(N-y)\Lambda(N-y-h),
\tag{T.1}
\]

with fixed adversarial even `N`, and one seeks, for `H` polylogarithmic or perhaps a small power,

\[
\sum_{1\le h<H}|C_h(N)|
\ll \frac{NH}{(\log N)^{2+2\delta}}
\tag{T.2}
\]

for some fixed `delta>0` in the Route131 van-der-Corput application.

The central search criterion was therefore not merely “is there an averaged-shift theorem?” It was:

1. the same `h` must move both pairs;
2. `N` must remain fixed;
3. the selector signs must survive until a theorem legally uses them;
4. the theorem must control an `L^1` average in `h`, or equivalently arbitrary bounded `h` coefficients;
5. all outer family/range losses must fit (T.2).

## 1. Exact structural lemma: what the h-average really asks for

For any finite real family `C_h`,

\[
\boxed{
\sum_{1\le h<H}|C_h|
=
\max_{\varepsilon_h\in\{-1,1\}}
\sum_{1\le h<H}\varepsilon_h C_h
=
\sup_{|\xi_h|\le1}
\left|\sum_{1\le h<H}\xi_h C_h\right|.
}
\tag{T.3}
\]

The first equality is obtained by `epsilon_h=sgn(C_h)`; the second follows because the unit ball of `ell^infinity` has those signs as extremal points (for real `C_h`; complex coefficients use `xi_h=conj(C_h)/|C_h|`).

Consequences for source mining:

- a theorem for the one fixed signed sum `sum_h C_h` is insufficient;
- a Fejér/triangular weighted sum is insufficient;
- an almost-all-`h` theorem can be sufficient only if its exceptional-set size and the trivial bound on the exceptional fibers quantitatively meet (T.2);
- an estimate uniform for all `|xi_h|<=1` is exactly the right linearized interface.

`outputs/G330/CHECKER.py` exhaustively checks the finite sign identity for all 5-tuples with entries in `{-2,-1,0,1,2}`.

## 2. Exact structural lemma: fixed reflection creates proportional directions

The four arguments in (T.1), viewed as affine forms in `(y,h)`, are

\[
L_1=y,\qquad L_2=y+h,\qquad L_3=N-y,\qquad L_4=N-y-h.
\tag{T.4}
\]

Their nonconstant direction vectors are

\[
(1,0),\qquad(1,1),\qquad(-1,0),\qquad(-1,-1).
\tag{T.5}
\]

Hence

\[
\boxed{
\dot L_3=-\dot L_1,\qquad
\dot L_4=-\dot L_2.
}
\tag{T.6}
\]

There are two pairs of proportional nonconstant parts. In particular, every linear-forms theorem requiring pairwise rational linear independence / finite-complexity nondegeneracy fails this hypothesis literally.

This defect cannot be repaired by an invertible affine reparameterization. Under `(y,h)=A(u,v)+b`, directions transform by `A^T`, and proportional vectors remain proportional. The checker verifies this for every invertible integer 2x2 matrix with entries from `[-2,2]`; the general statement is immediate from linearity.

The same issue appears after the natural substitution `n=N-y-h`:

\[
C_h(N)=\sum_n
\Lambda(n)\Lambda(n+h)
\nu_R(N-n)\nu_R(N-n-h).
\tag{T.7}
\]

The prime pair has common `+n` direction and the selector pair common `-n` direction. Thus common-base polynomial-progression theorems of the form `n+P_i(h)` cannot simultaneously encode all four factors while holding `N` fixed.

## 3. Selector is not itself a multiplicative-function input

Recall

\[
\nu_R(n)=\mu(n)1_{s_R(n)\le R}.
\tag{T.8}
\]

The cutoff destroys multiplicativity. For example, at `R=10`,

\[
\nu_{10}(5)=\nu_{10}(7)=-1,
\qquad
\nu_{10}(35)=0,
\]

although `(5,7)=1`. More generally, for large `R` one can choose a prime `q` in `(R/2,R]`, so `nu_R(2)nu_R(q)=1` while `s_R(2q)=2q>R` and `nu_R(2q)=0`.

Therefore literature stated for arbitrary nonpretentious multiplicative functions does not directly accept `nu_R`. Route109/118 convolution expansions can expose ordinary Möbius signs, but that introduces divisor/smooth families and does not remove the fixed-reflection matched-shift geometry.

## 4. Closest polylog-H mixed theorem: Lichtman–Teräväinen 2022

Primary source independently checked:

Jared Duker Lichtman and Joni Teräväinen,
*On the Hardy–Littlewood–Chowla conjecture on average*,
Forum of Mathematics, Sigma 10 (2022), e57,
DOI 10.1017/fms.2022.54, arXiv:2111.08912v3.

### Theorem 1.2, article/PDF p.2

For fixed `epsilon>0`, fixed integers `k,l>=1`, and fixed distinct positive integers

\[
h_2,\ldots,h_k,a_1,\ldots,a_l,
\]

the theorem averages **only `h_1`**. In the range

\[
(\log X)^{l+\varepsilon}\le H
\le \exp((\log X)^a)
\tag{T.9}
\]

for a sufficiently small fixed `a=a(epsilon,l)>0`, it gives the quantitative `L^1` estimate

\[
\sum_{h_1\le H}
\left|
\sum_{n\le X}
\mu(n+h_1)\mu(n+h_2)\cdots\mu(n+h_k)
\prod_{j=1}^{l}\Lambda(n+a_j)
\right|
\ll
HX\frac{\log\log H}{\log H}.
\tag{T.10}
\]

The paper also gives a polylogarithmic almost-all version (Theorem 1.2(ii)): for fixed `C>=1`,

\[
(\log X)^{l+\varepsilon}\le H\le(\log X)^C,
\]

and an admissible `delta` satisfying the theorem's explicit lower bound proportional to `l epsilon^{-1} loglog H/log H`, the inner correlation is at most `delta X` outside an exceptional set of size

\[
\ll H^{1-c\delta\varepsilon/l}.
\tag{T.11}
\]

### Exact G330 mismatch

This is the strongest audited **polylog-H mixed Möbius/prime result** found, but it misses G330 in three independent ways.

1. **Matched motion:** only the one Möbius shift `h_1` moves. The other Möbius shifts and every prime shift `a_j` are fixed. Setting a prime shift `a_j=h_1` is outside the theorem. The proof's grouping also treats the non-moving product as a fixed coefficient function while `f_1(n+h)` is shifted.
2. **Selector:** `nu_R` is not one of the allowed multiplicative inputs without a new expansion/family argument.
3. **Scale:** if `H=(log N)^K`, then the relative gain in (T.10) is only
   \[
   \frac{\log\log H}{\log H}
   \asymp
   \frac{\log\log\log N}{\log\log N},
   \]
   whereas Route131 asks for a fixed power of `1/log N` after the two-prime normalization. Even a hypothetical matched-motion extension with the same rate would not meet (T.2).

The theorem is therefore a genuine near-hit, not a closure theorem.

## 5. Earlier Lichtman shifted-prime theorem

Primary source:

Jared Duker Lichtman,
*Averages of the Möbius function on shifted primes*,
Quarterly Journal of Mathematics 73 (2022), 729–757,
arXiv:2009.08969v2, DOI 10.1093/qmath/haab054.

Theorem 1.3 (PDF p.2) averages several Möbius shifts `h_1,...,h_m<=H` against a tuple of **fixed** prime shifts `a_i`. In the paper's quantitative regime, beginning with `H>(log X)^300`, the resulting `L^1` family obtains logarithmic cancellation (the exact denominator is the minimum of a power of the growth parameter `psi(X)` and `(log X)^{m/3-delta}`).

It is further from G330 than Theorem 1.2 of the joint 2022 paper: prime shifts remain fixed and the matched diagonal `h` is absent.

## 6. Pure Chowla averaged shifts: Matomäki–Radziwiłł–Tao 2015

Primary source:

Kaisa Matomäki, Maksym Radziwiłł, Terence Tao,
*An averaged form of Chowla's conjecture*,
Algebra & Number Theory 9 (2015), 2167–2196,
arXiv:1503.05121v3.

Theorem 1.1 (PDF p.2) gives, for fixed `k` and `10<=H<=X`,

\[
\sum_{h_1,\ldots,h_k\le H}
\left|
\sum_{n\le X}
\lambda(n+h_1)\cdots\lambda(n+h_k)
\right|
\ll_k
\left(
\frac{\log\log H}{\log H}
+\frac1{\log^{1/3000}X}
\right)H^kX.
\tag{T.12}
\]

For the two-point case, qualitative averaged Chowla can tolerate `H` tending to infinity much more slowly.

Mismatch: (T.12) has no prime pair and does not accept the structured multiplier

\[
\Lambda(N-y)\Lambda(N-y-h)
\]

for free. Bounding the selector pair and prime pair separately and multiplying the estimates is not a valid correlation estimate; using a positive Cauchy/BDH step loses the exact selector signs and returns the Route126 quadraticization obstruction.

## 7. Pure prime-pair averaged shifts: Matomäki–Radziwiłł–Tao 2019

Primary source:

Kaisa Matomäki, Maksym Radziwiłł, Terence Tao,
*Correlations of the von Mangoldt and higher divisor functions I. Long shift ranges*,
Proc. London Math. Soc. 118 (2019), 284–350,
arXiv:1707.01315v3, DOI 10.1112/plms.12181.

Theorem 1.3 (PDF p.8, pair case) gives the Hardy–Littlewood prime-pair asymptotic for all but a logarithmically small exceptional set of shifts in a long-shift range beginning at

\[
H\ge X^{8/33+\varepsilon}.
\tag{T.13}
\]

Schematically, outside `O_{A,epsilon}(H log^{-A}X)` shifts,

\[
\sum_{X<n\le2X}\Lambda(n)\Lambda(n+h)
=\mathfrak S(h)X+O_{A,\varepsilon}(X\log^{-A}X).
\tag{T.14}
\]

The paper's Goldbach analogue is likewise an almost-all target statement in a short target interval, not a uniform every-fixed-`N` theorem.

Mismatch: the lower range (T.13) is not polylogarithmic; the prime pair has a main term rather than cancellation; no selector signs are present; and an almost-all Goldbach target cannot be specialized to an adversarial fixed `N`.

## 8. A genuine same-h mixed result, but wrong h norm: MRT 2020

Primary source:

Kaisa Matomäki, Maksym Radziwiłł, Terence Tao,
*Fourier uniformity of bounded multiplicative functions in short intervals on average*,
Inventiones Mathematicae 220 (2020),
arXiv:1812.01224.

Corollary 1.3 (PDF p.4) derives cancellation in the three-factor family

\[
\sum_{|h|\le H}
\left(1-\frac{|h|}{H}\right)
\sum_{n\le X}\lambda(n)\Lambda(n+h)\Lambda(n+2h)
=o(HX),
\tag{T.15}
\]

for `H=X^theta` with fixed arbitrarily small `theta>0`, in the range supplied by the paper's short-interval Fourier theorem.

This is important because the **same `h` genuinely moves the prime forms** inside one mixed theorem. But it still fails G330:

- there is one Liouville sign, not a selector pair;
- the `h` coefficient is the one fixed Fejér weight, not arbitrary `|xi_h|<=1` and not `sum_h |...|`;
- the geometry is the common-base progression `n,n+h,n+2h`, not a fixed reflection;
- `H` is a fixed power, not polylogarithmic.

By (T.3), (T.15) cannot be upgraded to the Route131 `L^1_h` target by a formal manipulation.

## 9. Strongest qualitative same-parameter Gowers near-hit: MRTTZ 2023

Primary source independently checked:

Kaisa Matomäki, Maksym Radziwiłł, Terence Tao, Joni Teräväinen, Tamar Ziegler,
*Higher uniformity of bounded multiplicative functions in short intervals on average*,
Annals of Mathematics (2) 197 (2023), 739–857,
DOI 10.4007/annals.2023.197.2.3, arXiv:2007.15644v3.

### Theorem 1.10, PDF p.10

For fixed integer polynomials `P_i(m_1,...,m_r)` of bounded degree with every difference `P_i-P_j` nonconstant, and fixed `epsilon` below the degree-dependent threshold,

\[
\mathbb E_{\mathbf m\in[X^\varepsilon]^r}
\left|
\mathbb E_{n\le X}
\prod_i\lambda(n+P_i(\mathbf m))
\right|=o(1).
\tag{T.16}
\]

Corollary 1.11 includes the same short parameter in many linear shifts `n+a_i h`.

### Theorem 1.12, PDF p.11

The mixed Hardy–Littlewood–Chowla application gives

\[
\mathbb E_{\mathbf m\in[X^\varepsilon]^r}
\left|
\mathbb E_{n\le X}
\lambda(n+P_1(\mathbf m))
\prod_{i=2}^k\Lambda(n+P_i(\mathbf m))
\right|=o(1),
\tag{T.17}
\]

under the same nondegeneracy of the polynomial differences. The proof linearizes the parameter absolute value with a bounded/unimodular coefficient in `m`, so (T.17) has the **correct L1-in-parameter architecture** rather than merely one fixed signed parameter weight.

Exact mismatch:

1. (T.17) has one Liouville twist, not two selector signs.
2. Every factor has the same long-base coefficient `+1` in `n+P_i(m)`. The fixed-reflection system (T.4)/(T.7) has both `+1` and `-1` long-base directions. No invertible affine reparameterization changes the proportional-pair defect (T.6).
3. The short parameter is a fixed power `X^epsilon`, not polylogarithmic.
4. The conclusion is qualitative `o(1)`, not the fixed logarithmic power required by (T.2).

Thus MRTTZ 2023 is the closest source found to the **correct h-norm** with simultaneous parameter motion, but it still does not couple the fixed reflected selector pair to the prime pair.

## 10. Quantitative 2026 polynomial/Gowers progress does not fix the geometry

Primary source:

Lilian Matthiesen, Joni Teräväinen, Mengdi Wang,
*Quantitative asymptotics for polynomial patterns in the primes*,
Mathematika 72 (2026), e70103, first published 12 May 2026,
DOI 10.1112/mtk.70103.

This work supplies arbitrary logarithmic quantitative control for polynomial-pattern architectures based on common-base forms `n+P_i(m)`. Its quantitative generalized von Neumann input is formulated for the published polynomial-parameter geometry; the authors explicitly distinguish the multivariate extension issue.

For G330 this is a useful negative data point: the missing ingredient is not merely “replace qualitative `o(1)` by `log^{-A}`.” Even with arbitrary log saving, the reflected forms (T.4) remain outside the common-base / nondegenerate system.

A second current source checked was:

Kaisa Matomäki, Maksym Radziwiłł, Xuancheng Shao, Terence Tao, Joni Teräväinen,
*Higher uniformity of arithmetic functions in short intervals II. Almost all intervals*,
Inventiones Mathematicae 244 (2026), 967–1091,
published 26 Jan 2026, DOI 10.1007/s00222-026-01408-6.

Theorem 1.5 (journal p.977) gives prime-tuple asymptotics for a proportion `1-o(1)` of shifts `h` in

\[
X^{1/3+\varepsilon}\le H\le X^{1-\varepsilon},
\tag{T.18}
\]

for patterns such as `Lambda(n) Lambda(n+h) ... Lambda(n+(l-1)h)` (and fixed distinct coefficient variants). It remains a pure prime-tuple, almost-all-`h`, fixed-power-range result; it does not carry the selector pair.

## 11. Linear correlations of multiplicative functions: exact nondegeneracy failure

Primary source:

Lilian Matthiesen,
*Linear correlations of multiplicative functions*,
Proc. London Math. Soc. (2020), DOI 10.1112/plms.12309.

The linear-forms setup, including Theorem 2.4, assumes the nonconstant parts of the affine-linear forms are pairwise linearly independent over `Q` (the standard finite-complexity nondegeneracy in that paper).

The target directions (T.5) fail this hypothesis twice, exactly as (T.6) records. Moreover, the theorem is for multiplicative-function coefficients: `Lambda` is not such a bounded multiplicative input and `nu_R` is not multiplicative. This source therefore cannot be used even before exponent accounting.

## 12. Dispersion: Fouvry–Radziwiłł averages the wrong variable

Primary source independently checked from the cached TeX:

Étienne Fouvry and Maksym Radziwiłł,
*Level of distribution of unbalanced convolutions*,
Ann. Sci. Éc. Norm. Supér. 55 (2022), 537–568,
DOI 10.24033/asens.2501, arXiv:1811.08672.

Corollary 1.1 (intro, PDF/journal early pages) takes divisor-bounded sequences `alpha_m`, `beta_n`, with `beta` Siegel–Walfisz, and proves

\[
\sum_{Q\le q\le2Q,(q,a)=1}
\left|
\sum_{x<mn\le2x\atop mn\equiv a\ (q)}\alpha_m\beta_n
-rac1{\varphi(q)}
\sum_{x<mn\le2x\atop(mn,q)=1}\alpha_m\beta_n
\right|
\ll_A x(\log x)^{-A}.
\tag{T.19}
\]

The exact published sufficient ranges are:

1. `exp((log x)^epsilon) <= N <= Q^{-11/12} x^{17/36-epsilon}` and `1<=|a|<=x/12`;
2. `exp((log x)^epsilon) <= N <= x^{7/90-epsilon}`, `Q<=x^{53/105-epsilon}`, `1<=|a|<=x/12`;
3. `exp((log x)^epsilon) <= N <= x^{101/630-epsilon}`, `Q<=x^{53/105-epsilon}`, `1<=|a|<=(x/4)^{epsilon/1000}`.

The averaging parameter in (T.19) is a **multiplicative modulus `q`**. The additive residue `a` is fixed. G330 instead needs an additive displacement `h` simultaneously inserted in four reflected forms. Turning `h` into `q` changes the equation rather than supplying a new average. Thus this dispersion theorem is not a matched-moving-shift estimate.

## 13. Why “prime pair theorem × Chowla theorem” is not a coupling theorem

Define

\[
A_h(y)=\Lambda(N-y)\Lambda(N-y-h),
\qquad
B_h(y)=\nu_R(y)\nu_R(y+h).
\]

The target is `sum_y A_h(y)B_h(y)`. Separate information on

\[
\sum_y A_h(y)
\quad\text{and}\quad
\sum_y B_h(y)
\]

does not control their covariance. Even asymptotics for both marginals permit complete alignment of their fluctuations.

A positive Cauchy bound would introduce second/fourth moments of one side and discard the `nu_R(y)nu_R(y+h)` sign before any theorem has exploited it. Route126 already records that such coefficient-blind positive quadraticization recreates diagonal/off-diagonal losses or hard atoms. Therefore the two literature streams cannot be legally “multiplied together.”

## 14. Sharp literature frontier produced by G330

No audited primary theorem was found that supplies either

\[
\sum_{h\le H}|C_h(N)|
\ll NH(\log N)^{-2-\eta}
\tag{T.20}
\]

or the exactly equivalent linearized form

\[
\boxed{
\sup_{|\xi_h|\le1}
\left|
\sum_{h\le H}\xi_h
\sum_y
\nu_R(y)\nu_R(y+h)
\Lambda(N-y)\Lambda(N-y-h)
\right|
\ll NH(\log N)^{-2-\eta},
}
\tag{T.21}
\]

uniformly for every sufficiently large fixed even `N`, with `H` polylogarithmic or in a useful small-power range.

The strongest exact near-hits fail at different interfaces:

- **Lichtman–Teräväinen 2022:** correct polylog scale and mixed product, but only one Möbius shift moves; prime shifts are fixed; rate too weak.
- **MRTTZ 2023:** correct parameter-L1 architecture and simultaneous motion in common-base polynomial forms, but only one sign, fixed-power parameter, qualitative strength, and wrong reflected geometry.
- **MRT 2020:** a real same-`h` mixed prime/Liouville pattern, but only one fixed Fejér `h` weight, one sign, common-base geometry.
- **pure prime-pair / pure Chowla:** no joint coupling.
- **Fouvry–Radziwiłł dispersion:** averages moduli, not the additive matched shift.
- **2026 quantitative/Gowers progress:** improves rates/ranges inside nonreflected architectures but leaves the proportional-direction fixed-reflection obstruction intact.

Therefore the first sharp literature obstruction is **jointly geometric and arithmetic**, not just an exponent deficit:

> one needs an every-fixed-`N`, `L^1_h` (equivalently arbitrary bounded `h` coefficient) theorem for a degenerate fixed-reflection four-form system carrying two selector signs and two von-Mangoldt factors, or a legal transformation that produces a different genuine average without localizing away the H3 cancellation.

This is exactly a Route126/H3-style nonlocal signed aggregate. Existing literature does not prove it, but the source audit does not prove it impossible either.

Goldbach remains OPEN.
## 15. Freeze record

- RESULT frozen read-only at: 2026-08-30T14:18:22+08:00
- RESULT SHA-256: `0d1c1e45705e60eef0d1806aa1ef1064baf367b151890b926d433fb63b0055f2`
- Persistent structural checker rerun before freeze: PASS.
