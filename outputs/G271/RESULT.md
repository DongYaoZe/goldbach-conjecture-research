# G271 — Pretentious / Matomäki--Radziwiłł attack A

Date: 2026-08-30
Status: **THEOREM NEAR-MISS / NEGATIVE CERTIFICATE, with a reusable shift-average no-go.**

## Verdict

The currently published Matomäki--Radziwiłł (MR), Matomäki--Radziwiłł--Tao (MRT), and Tao entropy-decrement / logarithmically averaged Elliott theorems do **not** control the fixed-even-target affine Möbius core left by Routes111/117/121,
\[
\mathcal R(N)
=
\sum_{2\le b\le N^{1/2}L^{B_0}}(\log b)
\sum_{Q<a<(N-R)/b}\mu(a)\mu(N-ba),
\qquad
Q=N^{1/2}L^{-B_0},\quad L=\log N.
\tag{271.1}
\]
The first exact obstruction is not pretentiousness of \(\mu\); it is the **wrong averaging geometry**.

* MR short-interval results average the **starting point of an interval** and permit an exceptional set.  The sequence \(a\mapsto\mu(a)\mu(N-ba)\) is not multiplicative, and cancellation of \(\mu\) alone on most short intervals gives no cancellation against the correlated bounded weight \(\mu(N-ba)\).
* MRT averages **additive shifts** \(h_j\) of fixed-slope affine forms.  In (271.1), the natural outer variable \(b\) changes the **slope** of \(N-ba\), not an additive shift.  For a fixed \(b\), the desired correlation is one designated shift (equivalently \(h=0\)); the MRT average is allowed to have that designated shift exceptional.
* Tao's entropy-decrement theorem gives **logarithmically averaged, fixed-form** two-point Elliott cancellation.  Its published uniformity is for fixed affine coefficients (or, in the nonasymptotic form, with a threshold depending on them), and its averaging variable is the common parameter \(n\).  It does not provide a uniform every-\(N\) estimate for the reflected pair \((a,N-ba)\).

There is also an independent quantitative obstruction: the explicit MR/MRT gain \(\log\log H/\log H\) is already larger than the required relative scale \(o(1/L)\), even if one pretends the geometric mismatch has disappeared.  Thus this route does not merely miss by a cutoff constant.

No averaging over the Goldbach target \(N\) was used.

## Averaging source

### 1. MR short intervals: interval start \(x\)

MR Theorem 1 compares
\[
\frac1h\sum_{x\le n\le x+h}f(n)
\quad\text{with}\quad
\frac1X\sum_{X\le n\le2X}f(n)
\tag{271.2}
\]
for a multiplicative \(f\), for all but an explicitly bounded exceptional set of starts \(x\in[X,2X]\).

The free averaging variable is therefore the **interval start \(x\)**.  It is not a parameter of (271.1).  Partitioning the \(a\)-range into short intervals does not help: the desired summand is \(\mu(a)G_{N,b}(a)\), where
\[
G_{N,b}(a):=\mu(N-ba),\qquad |G_{N,b}(a)|\le1,
\tag{271.3}
\]
and MR Theorem 1 has no arbitrary bounded test \(G_{N,b}\).  Small unweighted means of \(\mu\) on a block do not imply a small correlation with an arbitrary sign pattern on that block.

MR Theorem 2 is bilinear and holds in every square-root-length product interval, but its summand is \(f(n_1)f(n_2)\) under a **multiplicative product constraint** \(n_1n_2\in[x,x+h\sqrt x]\).  In (271.1) the second Möbius value is at the **additive complement** \(N-ab\), not at the second factor \(b\).  The theorem therefore has the wrong algebraic object.

### 2. MRT averaged Chowla/Elliott: additive shifts \(h_j\)

MRT Theorem 1.1 proves a Cesàro estimate averaged over additive shifts:
\[
\sum_{1\le h_1,\ldots,h_k\le H}
\left|\sum_{n\le X}\prod_{j=1}^k\lambda(n+h_j)\right|
\ll_k
\left(\frac{\log\log H}{\log H}+\frac1{\log^{1/3000}X}\right)H^kX.
\tag{271.4}
\]
Their Theorem 1.6 gives the analogous Elliott estimate for affine forms and only requires one of the bounded functions to be multiplicative.  This permits a useful diagnostic: for fixed \(N,b\), absorb the reflection into the arbitrary bounded function \(G_{N,b}\) of (271.3).  Up to an irrelevant unit translation of the index, Theorem 1.6 controls a family such as
\[
\sum_{1\le h\le H}
\left|
\sum_{a\le X}\mu(a)G_{N,b}(a+h)
\right|.
\tag{271.5}
\]
The target correlation is one designated member of this family, \(h=0\) (or \(h=1\) after redefining \(G\)).  The theorem gives no reason that this member is nonexceptional.

Extracting one member by positivity is quantitatively useless.  Even granting the pretentious-distance term for free, Theorem 1.6 gives schematically
\[
|C_{N,b}(h_0)|
\le
H X\left(\frac{\log\log H}{\log H}+\frac1{\log^{1/3000}X}\right).
\tag{271.6}
\]
For fixed \(H\ge10\), the first factor is a positive constant; as \(H\to\infty\),
\(H\log\log H/\log H\to\infty\).  Hence this extraction does not even give \(o(X)\), much less \(o(X/L)\).

Trying instead to identify the outer variable \(b\) with an MRT averaging parameter also fails exactly: varying \(b\) changes
\[
N-ba\longmapsto N-(b+\Delta)a
\]
(i.e. a coefficient/slope change proportional to the live variable \(a\)), whereas MRT averages additive constants \(h_j\).  No fixed function and fixed linear coefficient turn the whole \(b\)-family into the theorem's additive-shift family.

A second attempted interface is to put \(b\) directly into an affine coefficient.  Theorem 1.6 assumes \(a_j\le A\) and pays an explicit prefactor \(A^2\).  In the residual range \(b\) can be \(N^{1/2}L^{B_0}\), so such a mapping would require \(A\gtrsim b\) and can lose order \(N\) before any cancellation.  In addition, the reflected pair has opposite slopes \((1,-b)\), while the published theorem is stated with natural (positive) \(a_j\).

### 3. Tao entropy decrement: common \(n\), logarithmic average

Tao Theorem 1.2 gives, for **fixed** affine forms with nonzero determinant,
\[
\sum_{x/\omega(x)<n\le x}
\frac{\lambda(a_1n+b_1)\lambda(a_2n+b_2)}n
=o(\log\omega(x)).
\tag{271.7}
\]
Theorem 1.3 is the nonasymptotic Elliott version for general bounded multiplicative functions under a nonpretentiousness condition.  The averaging source is the common variable \(n\) with harmonic weight \(1/n\); the entropy decrement chooses an auxiliary scale \(H\), but it does not turn a fixed target into an averaged target.

For \((a,N-ba)\), every affine reparameterization preserves the fact that the two arguments move in opposite directions.  The published theorem is stated for positive slopes.  More decisively, putting the growing Goldbach target \(N\) into an intercept violates the fixed-coefficient asymptotic interface: the theorem's constants/threshold may depend on \(a_i,b_i\).  Fixing a numerical \(N\) and then sending \(x\to\infty\) is also useless, because the admissible positive range \(N-ba>0\) has length only \(O(N/b)\).  This is a diagonal-uniformity gap, not a change of variables.

## Fixed-N audit

The fixed target survives every legal rewriting used here.

For each fixed \(b\), write
\[
C_b(N;I):=\sum_{a\in I}\mu(a)\mu(N-ba).
\tag{271.8}
\]
The MR/MRT theorems can average a starting point or additive perturbations of a fixed form, but (271.8) requires the single reflected hyperplane
\[
y+ba=N.
\tag{271.9}
\]
Averaging \(N\) would convert this into a family of additive shifts and would make several known theorems relevant, but that operation is forbidden by the task and would not prove every even target.

There is an exact localization witness already inside the residual.  Set \(N=2M\) and localize \(b=2\).  Then
\[
\mu(N-2a)=\mu(2(M-a))=-1_{M-a\ \mathrm{odd}}\mu(M-a),
\tag{271.10}
\]
so
\[
\boxed{
\sum_a\mu(a)\mu(N-2a)
=-\sum_a\mu(a)\mu(M-a)1_{M-a\ \mathrm{odd}}.
}
\tag{271.11}
\]
This is a parity-restricted **fixed-sum additive two-Möbius correlation**.  It is not the usual translated Chowla correlation \(\sum_n\mu(n)\mu(n+h)\), and none of the audited MR/MRT/Tao theorems supplies the every-\(M\) bound \(o(M/\log M)\) needed to make this localized slice harmless.

Equation (271.11) must be interpreted carefully.  It proves a no-go for any theorem claimed to be stable under localization in \(b\) (or in the corresponding \(k=2\) slice).  It does **not** prove that the full signed sum (271.1) cannot cancel across different \(b\).  A genuinely aggregate theorem using signed cross-\(b\) cancellation remains logically possible.

## Quantitative ledger

Inherited parameters are
\[
R=\exp((\log\log(3N))^3),\qquad
Q=N^{1/2}L^{-B_0},\qquad
2\le b\le B_N:=N^{1/2}L^{B_0}.
\tag{271.12}
\]
For fixed \(b\), the live \(a\)-length is at most
\[
X_b\asymp N/b
\tag{271.13}
\]
away from endpoints, and the coefficient norms are
\[
|\mu(a)|,|\mu(N-ba)|\le1,\qquad \log b\le O(L).
\tag{271.14}
\]
The parent needs the complete residual at scale
\[
\boxed{\mathcal R(N)=o(N/L).}
\tag{271.15}
\]

Quantitative comparisons:

1. **MR Theorem 1.**  Its pointwise short-vs-long discrepancy contains the unavoidable displayed term
   \[
   C'\frac{\log\log h}{\log h}.
   \tag{271.16}
   \]
   Even at the largest possible \(h\asymp N\), this is \(\asymp(\log\log N)/L\), larger than the required relative \(o(1/L)\), and the theorem is only outside an exceptional set of starts.

2. **MRT Theorem 1.1 / 1.6.**  The explicit shift-average error contains
   \[
   E(H,X)\ge \frac{\log\log H}{\log H}+\frac1{\log^{1/3000}X}.
   \tag{271.17}
   \]
   At \(H\le N\), the first term cannot furnish \(o(1/L)\); the second is vastly larger than \(1/L\).  The authors explicitly note immediately after Theorem 1.2 that their methods cannot produce a gain much larger than \(1/\log H\), and that a gain exceeding \(1/\log X\) would be beyond their methods.

3. **Cost of termwise absolute values over \(b\).**  This is only a diagnostic, not a proposed proof.  If a hypothetical theorem gave a uniform relative error \(E\) for every \(b\) and one then discarded all signed cross-\(b\) cancellation, the loss would be
   \[
   \sum_{b\le B_N}(\log b)\,E\frac Nb
   \asymp E N(\log B_N)^2.
   \tag{271.18}
   \]
   Since \(\log B_N\asymp L\), reaching (271.15) by that route would require
   \[
   E=o(L^{-3}).
   \tag{271.19}
   \]
   The MR/MRT scale \(E\sim\log\log N/L\) misses this termwise route by about \(L^2\log\log N\).  Therefore early absolute values over \(b\) are decisively forbidden here.

4. **Tao logarithmic Elliott.**  The asymptotic conclusion is \(o(\log\omega)\), with fixed affine coefficients.  No published rate or coefficient-uniform diagonal statement in the cited theorem yields the \(o(1/L)\) relative saving at \(x\asymp N\) with a growing intercept \(N\).  The nonasymptotic threshold \(A\) depends on \(\varepsilon,a_1,a_2,b_1,b_2\), so it cannot simply be diagonalized with \(b_2=N\).

## Primary-source ledger

1. **Kaisa Matomäki and Maksym Radziwiłł, “Multiplicative functions in short intervals,” arXiv:1501.04585v4 (15 Oct 2017), Annals of Mathematics.**
   - Theorem 1, arXiv PDF pp. 1--2: short mean versus long mean for multiplicative \(f:\mathbb N\to[-1,1]\), uniform in \(2\le h\le X\), \(\delta>0\), with an explicit exceptional set of interval starts \(x\in[X,2X]\).  The displayed discrepancy is \(\delta+C'\log\log h/\log h\); the exceptional-set bound is
     \[
     CX\left((\log h)^{1/3}/(\delta^2h^{\delta/25})+1/(\delta^2(\log X)^{1/50})\right).
     \]
   - Theorem 2, p. 2: bilinear product-interval theorem, uniform in \(h\) and \(f\); its geometry is \(n_1n_2\) in a short product interval, not an additive reflection.
   - Primary source checked from arXiv TeX and PDF: https://arxiv.org/abs/1501.04585 .

2. **Kaisa Matomäki, Maksym Radziwiłł, and Terence Tao, “An averaged form of Chowla's conjecture,” Algebra & Number Theory 9 (2015), 2167--2196; arXiv:1503.05121v3.**
   - Theorem 1.1, arXiv PDF p. 2: Cesàro correlation averaged over \(h_1,\dots,h_k\le H\), with error \(\log\log H/\log H+\log^{-1/3000}X\).
   - Theorem 1.2, p. 2: all but a small exceptional set of shifts have a nontrivial two-point correlation bound; it does not designate a prescribed shift.
   - Theorem 1.6, pp. 5--6: averaged Elliott theorem for affine forms; \(a_j\le A\), \(b_j\le AX\), explicit prefactor \(A^2\), and only one of the bounded functions needs to be multiplicative.  This is the source for diagnostic (271.5)--(271.6).
   - The discussion after Theorem 1.2 explicitly records the \(1/\log H\) methodological ceiling relevant to (271.15).
   - Primary source checked from arXiv TeX and PDF: https://arxiv.org/abs/1503.05121 .

3. **Terence Tao, “The logarithmically averaged Chowla and Elliott conjectures for two-point correlations,” Forum of Mathematics, Pi; arXiv:1509.05422v4 (29 Jul 2016).**
   - Theorem 1.2, arXiv PDF pp. 2--3: logarithmically averaged two-point Chowla for fixed affine forms, with common harmonic averaging variable \(n\).
   - pp. 3--4: the entropy-decrement mechanism is described; it selects an auxiliary scale while retaining the averaging in \(n\).
   - Theorem 1.3, p. 5: nonasymptotic logarithmically averaged Elliott theorem; its threshold \(A\) depends on \(\varepsilon,a_1,a_2,b_1,b_2\).  Remark 1.4 states effectiveness in principle but gives no usable uniform diagonal dependence for growing coefficients.
   - Primary source checked from the arXiv PDF: https://arxiv.org/abs/1509.05422 .

No sibling G272 RESULT/TRACE was read.

## Reusable statement

### Proposition 271.A — MR/MRT fixed-reflection interface no-go

Let \(N\) be a fixed even target and let
\[
C_b(N;I)=\sum_{a\in I}\mu(a)\mu(N-ba)
\]
for an interval \(I\subset(0,N/b)\).  Using only the three audited black-box interfaces above, none of the following operations proves a uniform bound \(C_b(N;I)=o(|I|/\log N)\) for every admissible fixed \(N,b\):

1. applying MR short-interval cancellation to \(\mu(a)\), because the correlated multiplier \(\mu(N-ba)\) is an uncontrolled bounded test and the theorem is only almost-all in interval start;
2. absorbing \(\mu(N-ba)\) into an arbitrary bounded function and applying MRT Theorem 1.6, because the desired correlation is one prescribed additive shift and extracting it from the shift average loses a factor \(H\), yielding no \(o(|I|)\) bound;
3. identifying the live parameter \(b\) with an MRT shift, because changing \(b\) changes a slope rather than an additive constant;
4. applying Tao's logarithmic Elliott theorem, because the reflected pair has the wrong fixed-form geometry and, independently, the published fixed-coefficient/logarithmic uniformity does not diagonalize to coefficients/intercepts growing with the same fixed target \(N\).

Moreover, any proposed theorem that is stable under ordinary localization in \(b\) must in particular control the exact \(b=2\) witness (271.11), a parity-restricted fixed-target additive two-Möbius correlation.  Thus a successful pretentious route requires a genuinely new ingredient of one of the following kinds:

- a **fixed-target reflected-affine** multiplicative correlation theorem for \((a,N-ba)\), quantitative beyond \(1/\log N\); or
- a **signed aggregate theorem in the slope variable \(b\)** for (271.1), with no localization-uniformity promise and with enough cross-\(b\) cancellation to avoid the \(L^2\) loss in (271.18).

This proposition is a theorem-interface/no-go statement, not a lower bound for \(\mathcal R(N)\), and it does not rule out a new aggregate pretentious argument exploiting the existing \(b\)-average before absolute values.

## Goldbach

**OPEN.**  G271 supplies no proof of Goldbach and no closure of the Route111/117/121 affine two-Möbius residual.