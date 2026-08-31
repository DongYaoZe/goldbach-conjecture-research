# G690 — Direct averaged sparse-progression two-Liouville theorem for the cleaned H4 core

Status: **STRUCTURAL PROGRESS / SHARPENED OPEN THEOREM INTERFACE. No fixed negative power of log was proved for the full cleaned H4 packet. Whole H4 and binary Goldbach remain OPEN.**

## 1. Exact cleaned packet

Work on one Route329 surviving target-gcd state and one Route331 hard primitive-determinant cell. Thus the outer state already satisfies

\[
de<Y^{\eta_g},\qquad \frac d e<\frac{E_0^2}{Y}\ell_{d,e}^{2B},
\]

with all target-sieve, squarefree, one-count, localizer and physical sign selectors retained, while the off-diagonal endpoints satisfy

\[
E'=E+ar,\qquad n'=n-kr,
\]

and

\[
En'-E'n=-c_2r.
\]

Route331 additionally permits the hard core to assume polylogarithmic same-side gcds and a macroscopic primitive determinant after writing

\[
g=(E,E'),\qquad h=(n,n'),\qquad r=ghs,
\]

with \((g,h)=1\) and \(|s|\) outside the logarithmically thin deleted band.

The natural aggregate mean-square scale inherited from the exact tau-Plancherel packet is

\[
\boxed{\mathfrak S_{d,e}\asymp \frac{Y^2}{d^2eK}.}
\]

Any bound

\[
\mathcal M_{d,e}\ll \mathfrak S_{d,e}(\log N)^{-\delta}
\]

for one fixed \(\delta>0\), with fixed spare logarithms for restoration of the true kernel and outer states, would suffice at this interface.

## 2. Independently verified cross-Liouville compression

The G690 reduction does not inherit a candidate identity without verification. On the exact nonzero squarefree support,

\[
\mu(E)\mu(E')\mu(n)\mu(n')
=\lambda(E)\lambda(E')\lambda(n)\lambda(n').
\]

Define

\[
M:=En'.
\]

Since

\[
E'n-M=E'n-En'=c_2r,
\]

complete multiplicativity of \(\lambda\) gives the exact identity

\[
\boxed{
\mu(E)\mu(E')\mu(n)\mu(n')
=\lambda(M)\lambda(M+c_2r).
}
\tag{690.1}
\]

This preserves all four physical endpoint signs up to an exact multiplicative repackaging; no positive norm has been used in deriving (690.1).

Using the standard unique-residue parameterization

\[
k=\kappa+aj,
\qquad
q_E=\frac{c_2-\kappa E}{a},
\qquad
q_{E'}=\frac{c_2-\kappa E'}{a},
\]

one has

\[
n=q_E-Ej,\qquad n'=q_{E'}-E'j,
\]

and therefore

\[
\boxed{M=Eq_{E'}-EE'j.}
\tag{690.2}
\]

Thus the physical inner variable really runs on a sparse progression whose step is the macroscopic modulus \(EE'\). This is not an artifact of a loose reparameterization.

## 3. New exact CRT/divisor-pair reformulation

Let

\[
g=(E,E').
\]

For every physical tuple contributing to (690.2),

\[
E\mid M,
\qquad
E'\mid M+c_2r.
\]

Moreover, because \(E'=E+ar\), the quotient satisfies

\[
\boxed{
a\frac{M}{E}\equiv c_2\pmod g.
}
\tag{690.3}
\]

Conversely, for fixed physical \((E,E',r)\), the simultaneous conditions

\[
E\mid M,\qquad E'\mid M+c_2r,\qquad a(M/E)\equiv c_2\pmod g
\]

select exactly the same residue class modulo \(EE'\) as (690.2).

Hence the large physical progression selector may be rewritten as **two correlated large divisibility conditions plus one small modulus-\(g\) quotient condition**. Route331 already makes \(g\) polylogarithmic on the hard core, so the remaining macroscopic obstruction is genuinely the correlated pair \(E\mid M\), \(E'\mid M+c_2r\); it does not collapse to a hidden small conductor.

This is a proved algebraic reformulation, not a cancellation estimate.

## 4. Equivalent fixed-target reflection coordinate

There is a second exact coordinate which explains why the apparent shift average is deceptive. Fix one physical endpoint \((E,n,k)\) and vary \(r\). Put

\[
m:=a(n-kr)=an-akr.
\]

Because the descended affine equation is

\[
kE+an=c_2,
\]

we have

\[
c_2-m=k(E+ar)=kE'.
\]

Therefore

\[
\boxed{
\lambda(E')\lambda(n')
=\lambda(ak)\lambda(m)\lambda(c_2-m).
}
\tag{690.4}
\]

The factor \(\lambda(ak)\) is constant in \(r\). Thus the same family which in the cross-product coordinate looks like

\[
\lambda(M)\lambda(M+c_2r)
\]

becomes, in the direct-\(r\) coordinate, a **fixed adversarial target reflection convolution**

\[
\lambda(m)\lambda(c_2-m)
\]

sampled only on the sparse progression \(m\equiv an\pmod{ak}\).

This exact equivalence is the main structural warning from G690: averaging in the determinant parameter \(r\) is not a free ordinary Chowla shift average. It retains the original fixed-target additive parity coupling.

## 5. Primary-source audit: why current averaged Chowla theorems do not attach

### 5.1 Menon, arXiv:2607.15574v1

Theorem 1.5 in the primary TeX proves, for \(X\ge H\ge10\),

\[
\frac1H\sum_{1\le h\le H}
\left|\frac1X\sum_{n\le X}\lambda(n)\lambda(n+h)\right|
\ll
\frac{\log\log H}{\log H}
+\frac{(\log\log X)^2}{\log X}.
\tag{690.5}
\]

For a polynomial-size shift window this is roughly an \(L^{-1+o(1)}\) relative saving, much stronger than G690 needs numerically.

However its Fourier deduction uses a **single common truncated sequence** \(f(n)\) and averages the complete family of shifts \(|h|\le H\). The G690 packet has neither feature:

1. physical shifts are only \(h=c_2r\), one arithmetic subfamily of the ambient interval;
2. the inner sequence is additionally selected by an \((E,r)\)-dependent progression/divisor-pair condition, so it is not one fixed \(f(M)\) whose ordinary autocorrelations are being averaged.

Embedding the sparse family \(h=c_2r\) into all \(1\le h\le c_2T\) by positivity alone costs a factor \(c_2\). No hostile-certified H4 input makes \(c_2\) polylogarithmic. That cost can overwhelm every logarithmic saving in (690.5).

Likewise, embedding one progression class of step \(EE'\) into a full \(M\)-interval by a coefficient-blind argument loses the class density, i.e. a factor of order \(EE'\). Since \(EE'\) is macroscopic, (690.5) does not survive this insertion.

**Classification:** strong literature near-match; no legal specialization to the exact G690 packet.

### 5.2 Tao–Teräväinen, arXiv:2512.01739v2

The audited quantitative correlation theorem permits natural two-point correlations in a progression only with modulus and additive shifts bounded by a small power of its logarithmic parameter, and only outside a common small exceptional set of scales. Its displayed affine Liouville consequence likewise has coefficients/intercepts bounded by a small power of \(\log N\).

The physical G690 coefficients \(E,E'\), progression step \(EE'\), and fixed adversarial target determinant are of genuine H4 size. A prescribed Goldbach target also cannot be assumed to avoid an exceptional scale set.

**Classification:** literature mismatch, not a positive input.

### 5.3 Klurman–Mangerel–Teräväinen, arXiv:1909.12280

The primary source contains strong variance and hybrid theorems for multiplicative functions in arithmetic progressions. They average over residues/endpoints and control one multiplicative sequence in a short progression. They do not supply a theorem for the simultaneous moving two-point packet

\[
\lambda(M)\lambda(M+c_2r)
\]

with both the shift dilation and the progression/divisor-pair selector varying with the physical \((E,r)\) family. Applying Cauchy to fit a one-sequence variance theorem spends the sign structure and returns the critical positive mean-square scale.

**Classification:** useful comparison; no closure.

### 5.4 Guo, arXiv:2608.23500v3

The audited progression-of-starts Fourier and polynomial-shift machinery gives strong averaged Liouville control when the progression parameters fall in its stated local/small-coefficient ranges. The H4 selector has a macroscopic physical modulus \(EE'\) and the fixed-target reflection form (690.4). No literal theorem statement in the audited source covers that pair of features.

**Classification:** literature near-match; no positive attachment.

### 5.5 Mangerel, arXiv:2404.12117

The primary source proves that for sufficiently large \(N\),

\[
\left|\sum_{m<N}\lambda(m)\lambda(N-m)\right|<N-1.
\]

This is a genuine unconditional fixed-target Liouville-Goldbach result, and (690.4) shows it is conceptually close to the G690 reflection coordinate. But the theorem is a strict non-extremality statement only: it provides no fixed negative power of \(\log N\) relative to the trivial scale, and it does not restrict the inner sum to one macroscopic progression of step \(ak\).

The paper itself explicitly notes that obtaining a quantitatively growing saving in the fixed-target reflection convolution is a substantially stronger problem.

**Classification:** fixed-target qualitative near-match; quantitatively and geometrically insufficient.

## 6. Two exact no-go losses

Two elementary counting identities isolate what a source theorem must avoid.

### Sparse shift loss

If a theorem controls the full family \(1\le h\le c_2T\), while H4 uses only \(h=c_2r\) with \(1\le r\le T\), positivity alone converts the full average to the sparse average with a factor

\[
\boxed{c_2.}
\tag{690.6}
\]

Thus an ordinary full-shift logarithmic saving cannot simply be restricted to the determinant family unless the theorem is stable under arbitrary shift dilation or supplies extra cancellation in the outer \(r\)-average.

### Single progression loss

If an interval of span \(X\asymp qJ\) is replaced by one residue class modulo \(q\) containing \(J\) points, a coefficient-blind full-interval correlation bound incurs the density loss

\[
\boxed{q.}
\tag{690.7}
\]

For G690, \(q=EE'\) in (690.2). Fourier detection of the class does not remove the issue unless one has uniform twisted correlation estimates for all relevant frequencies/moduli.

Equations (690.6)–(690.7) are not impossibility theorems; they certify that the naive embeddings of current full-shift/full-interval results are quantitatively invalid.

## 7. Minimal sufficient theorem left by G690

A useful successor theorem can now be stated more sharply than “new Chowla”. It is enough to prove one fixed \(\delta>0\) such that, uniformly over the Route329/331 hard states and with the exact smooth/localizer kernel and all physical selectors retained,

\[
\boxed{
\sum_{E,r}\Bigg|
\sum_{M\equiv M_0(E,r)\, (EE')}
\lambda(M)\lambda(M+c_2r)
\,W_{E,r}(M)
\Bigg|
\ll
\mathfrak S_{d,e}(\log N)^{-\delta}.
}
\tag{690.8}
\]

Equivalent formulations may replace the congruence in (690.8) by the exact divisor-pair plus small-\(g\) condition from (690.3), or by the fixed-target reflection family (690.4) sampled in its physical \(ak\)-progressions.

The genuinely new requirement is therefore a theorem stable under the **coupled moving lattice / fixed-target geometry**, not more raw logarithmic strength in ordinary averaged Chowla.

A promising future attack would need at least one of:

- a dispersion theorem averaging the correlated divisibility pair \(E\mid M\), \(E'\mid M+c_2r\) before absolute values;
- a large-sieve/pretentious theorem whose conductor may grow with the physical \(EE'\) family without paying the full modulus density;
- an averaged Chowla theorem uniform on dilated shift subfamilies \(h=c_2r\) and simultaneously stable under the moving progression selector;
- a fixed-target reflection theorem with a genuine log-power saving on macroscopic arithmetic progressions.

No such theorem was located in the audited primary sources.

## 8. Exact finite diagnostics

`outputs/G690/checker.py` independently verifies:

- 25,857 populated squarefree toy tuples satisfying the cross-Liouville identity (690.1);
- the reverse-\(j\) progression formula (690.2) with one step exactly \(EE'\);
- 102,311 CRT/divisor-pair converse hits for (690.3);
- the fixed-target reflection identity (690.4);
- the exact factor-\(c_2\) sparse-shift embedding loss;
- the exact factor-\(q\) single-residue full-interval embedding loss.

The checker is diagnostic only; every displayed identity above also has a direct algebraic proof.

## 9. Claim classification

**Exact/proved in G690**

- cross-Liouville compression (690.1);
- physical progression formula (690.2), independently replayed;
- divisor-pair plus small-gcd CRT reformulation (690.3);
- fixed-target reflection coordinate (690.4);
- naive sparse-family density losses (690.6)–(690.7).

**Published/current literature inputs directly audited**

- Menon arXiv:2607.15574v1, averaged Chowla theorem and its Fourier deduction;
- Klurman–Mangerel–Teräväinen arXiv:1909.12280, progression variance/hybrid results;
- Tao–Teräväinen arXiv:2512.01739v2, quantitative two-point correlation theorem;
- Guo arXiv:2608.23500v3, progression-of-starts and polynomial-shift machinery;
- Mangerel arXiv:2404.12117, fixed-target Liouville-Goldbach non-extremality.

**Candidate theorem target**

- the moving-lattice fixed-target log-saving estimate (690.8), or an equivalent divisor-pair/reflection version.

**Open**

- no fixed \((\log N)^{-\delta}\) saving is proved for the full cleaned H4 core;
- H4 remains OPEN;
- binary Goldbach remains OPEN.

## 10. Provenance

Project inputs:

- `00_RESEARCH_PROTOCOL.md` SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.
- `tasks/G690.md` SHA-256 `71db812eeb608d0a833744bfbf626577e80baf0ef9f012ed9e376416cd48cf01`.
- `synthesis/PARENT_ROUTE_329_hostile_certified_integrated_H4_ratio_survivor.md` SHA-256 `54c6534daf940c849172adc3a42b3b5d4203b1711e49b7832a56282bc640e37c`.
- `synthesis/PARENT_ROUTE_331_hostile_certified_H4_primitive_determinant_cleanup.md` SHA-256 `32e90abbd4508c430e4cb5ca6de556ed30f26d4e4e7fc44362c8bc4b5549e3ae`.

Primary-source archives/files retained under `outputs/G690/sources`:

- Menon arXiv:2607.15574v1 archive SHA-256 `16713f4079b2b7a56282c9fd5b4cc4c2e49040280611ff85099d4f1034f2ba19`; extracted `MAIN.tex` SHA-256 `8ad390a70b1c2a64a9363e46517538bfef56d4a95e179d4fa39a02c87ae6ae4b`.
- KMT arXiv:1909.12280 archive SHA-256 `fd7f866a7a9feb16a2341fbb62b66e1272cae6401a3b8aad963cfecc026cc7b6`; extracted `intro.tex` SHA-256 `b6372366f0822df876f3e749f6ee9990763873f2901977187b6b5945a0ddb5ce`.
- Tao–Teräväinen arXiv:2512.01739v2 `main.tex` SHA-256 `66eb00d6506974a42db872c26f6e4673eed0a4d5ab68b552c86a38d2f1bc3292`.
- Guo arXiv:2608.23500v3 progression-Fourier section SHA-256 `f60c71c31635ec954921b32c535076bf0ad96a35fc2ef6a9a4475d18d3df43fa`; polynomial-average section SHA-256 `c07a6219904cacbd59d55efb6034a73b980fa5e5721a1c2b6704693e2658aaee`.
- Mangerel arXiv:2404.12117 archive SHA-256 `0b04a2e4252b46c5332eecafede8a7b0e9111af2002c8b99241a351fd69fe667`; extracted TeX SHA-256 `08663fe3ad83b624608c6dd49485baa17db67356114e3024ea5e9d9f242a5ef5`.

## Bottom line

G690 does **not** prove the requested logarithmic saving. It does sharpen the hard interface substantially:

\[
\boxed{
\text{cleaned H4} \;\Longrightarrow\;
\text{two-Liouville on a moving macroscopic lattice}
\;\Longleftrightarrow\;
\text{fixed-target Liouville reflection on a sparse progression}.
}
\]

Existing averaged Chowla estimates already have enough numerical logarithmic strength; what they lack is stability under this exact coupled moving-lattice/fixed-target geometry. That is the remaining theorem target.

\[
\boxed{\textbf{H4 remains OPEN. Binary Goldbach remains OPEN.}}
\]
