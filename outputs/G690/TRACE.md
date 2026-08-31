# G690 TRACE 鈥?cleaned H4 sparse-progression two-Liouville audit

Durable child: `goldbach-g690-260831`
Logical session: `s_7c32ea37ba29266cfb2cb17f`

## 0. Scope and protocol

Task: `tasks/G690.md`, SHA-256 `71db812eeb608d0a833744bfbf626577e80baf0ef9f012ed9e376416cd48cf01`.

Protocol: `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.

Hard constraints followed:

- fixed adversarial Goldbach target throughout;
- no target averaging promoted as a positive result;
- no Lean/lake;
- no push;
- only writes under `outputs/G690`;
- all four endpoint M枚bius signs retained until exact multiplicative repackaging;
- finite checks treated as diagnostics only;
- source theorems read from primary TeX/source archives for every positive/near-positive comparison.

## 1. Parent states read

### Route329

`PARENT_ROUTE_329_hostile_certified_integrated_H4_ratio_survivor.md`
SHA-256 `54c6534daf940c849172adc3a42b3b5d4203b1711e49b7832a56282bc640e37c`.

Certified survivor:

\[
de<Y^{\eta_g},\qquad
\frac d e<\frac{E_0^2}{Y}\ell_{d,e}^{2B},
\qquad x_{d,e}=Y/(de).
\]

All squarefree/gcd/target-sieve/one-count/smooth/localizer/physical-sign selectors remain.

### Route331

`PARENT_ROUTE_331_hostile_certified_H4_primitive_determinant_cleanup.md`
SHA-256 `32e90abbd4508c430e4cb5ca6de556ed30f26d4e4e7fc44362c8bc4b5549e3ae`.

Off-diagonal geometry:

\[
E'=E+ar,\qquad n'=n-kr,\qquad En'-E'n=-c_2r.
\]

With

\[
g=(E,E'),\quad h=(n,n'),\quad r=ghs,
\]

one has \((g,h)=1\), and large same-side gcds plus logarithmically thin primitive determinant \(|s|\) are deleted before any M枚bius sign is spent.

## 2. Independent cross-Liouville reconstruction

Starting only from the exact endpoint equations and squarefree support:

\[
\mu(E)\mu(E')\mu(n)\mu(n')
=\lambda(E)\lambda(E')\lambda(n)\lambda(n').
\]

Set \(M=En'\). The determinant identity gives

\[
E'n-M=E'n-En'=c_2r,
\]

hence

\[
\mu(E)\mu(E')\mu(n)\mu(n')
=\lambda(M)\lambda(M+c_2r).
\]

This was derived before reading/using any later candidate conclusion as an input.

For the reverse unique-residue coordinate, with

\[
k=\kappa+aj,
\]

\[
q_E=(c_2-\kappa E)/a,
\qquad
q_{E'}=(c_2-\kappa E')/a,
\]

one gets

\[
n=q_E-Ej,\qquad n'=q_{E'}-E'j,
\]

and therefore

\[
M=Eq_{E'}-EE'j.
\]

The progression step is exactly \(EE'\).

## 3. New CRT/divisor-pair reformulation

For a physical point,

\[
E\mid M,\qquad E'\mid M+c_2r.
\]

Let \(g=(E,E')\). From \(E'=E+ar\) and the descended target equation,

\[
a(M/E)\equiv c_2\pmod g.
\]

Direct finite reverse checks confirm that, for fixed physical \((E,E',r)\), the three conditions

\[
E\mid M,\quad E'\mid M+c_2r,\quad a(M/E)\equiv c_2\pmod g
\]

select exactly the same class modulo \(EE'\) as the reverse-\(j\) progression.

Interpretation: Route331 makes \(g\) small/polylogarithmic, but the two divisibility moduli \(E,E'\) remain macroscopic. Thus no hidden small-conductor reduction was found.

## 4. Alternative direct-r reflection identity

Fix \((E,n,k)\), vary \(r\), and define

\[
m=a(n-kr).
\]

Since \(kE+an=c_2\),

\[
c_2-m=k(E+ar).
\]

By complete multiplicativity,

\[
\lambda(E+ar)\lambda(n-kr)
=\lambda(ak)\lambda(m)\lambda(c_2-m).
\]

This shows that the determinant average is equivalently a fixed-target reflection correlation sampled in an \(ak\)-progression. This was useful for rejecting the idea that the \(r\)-average is automatically an ordinary averaged-Chowla shift average.

## 5. Primary-source audit

### 5.1 Menon, arXiv:2607.15574v1

Archive retained as `sources/menon_2607.15574v1.tar`, SHA-256
`16713f4079b2b7a56282c9fd5b4cc4c2e49040280611ff85099d4f1034f2ba19`.

Extracted `sources/menon_src/MAIN.tex`, SHA-256
`8ad390a70b1c2a64a9363e46517538bfef56d4a95e179d4fa39a02c87ae6ae4b`.

Relevant primary lines:

- lines 157鈥?65: improved exponential-sum theorem and averaged Chowla theorem;
- lines 162鈥?64: for \(X\ge H\ge10\),
  \[
  H^{-1}\sum_{h\le H}\left|X^{-1}\sum_{n\le X}\lambda(n)\lambda(n+h)\right|
  \ll \frac{\log\log H}{\log H}+\frac{(\log\log X)^2}{\log X};
  \]
- lines 1757鈥?784: Fourier deduction. It uses one common finitely supported sequence \(f\), the identity summing all \(|h|\le H\), and then the complete shift family.

Attachment test:

- H4 physical shifts form only \(h=c_2r\), so coefficient-blind restriction from all shifts loses factor \(c_2\);
- H4 inner sequence has an \((E,r)\)-dependent macroscopic progression/divisor-pair selector, so there is no single common \(f(M)\) to which the printed theorem applies.

Conclusion: numerical saving is ample, theorem quantifiers are wrong for G690.

### 5.2 Tao鈥揟er盲v盲inen, arXiv:2512.01739v2

Retained file `sources/tao_teravainen_2512.01739v2_main.tex`, SHA-256
`66eb00d6506974a42db872c26f6e4673eed0a4d5ab68b552c86a38d2f1bc3292`.

Relevant primary lines 772鈥?03: quantitative correlation theorem. It allows progression modulus \(W\) and shifts bounded by a small power of the logarithmic parameter, and only outside an exceptional set of scales. Lines 814鈥?18 record the affine Liouville consequence with coefficients/intercepts bounded by a small power of \(\log N\).

H4 has macroscopic \(E,E',EE'\) and a prescribed adversarial target. No legal specialization found.

### 5.3 Klurman鈥揗angerel鈥揟er盲v盲inen, arXiv:1909.12280

Archive retained as `sources/kmt_1909.12280.tar`, SHA-256
`fd7f866a7a9feb16a2341fbb62b66e1272cae6401a3b8aad963cfecc026cc7b6`.

Extracted `sources/kmt_src/intro.tex`, SHA-256
`b6372366f0822df876f3e749f6ee9990763873f2901977187b6b5945a0ddb5ce`.

Relevant primary material:

- intro lines 42鈥?9: prime-modulus residue variance;
- lines 96鈥?01: smooth-modulus variance;
- lines 112鈥?20: general typical-modulus variance;
- lines 141鈥?50: hybrid short-interval/progression theorem;
- lines 172鈥?80: clean M枚bius specialization.

These are one-sequence progression/variance estimates. They do not control the exact moving two-point selector \(\lambda(M)\lambda(M+c_2r)\) with simultaneous averaging in physical \((E,r)\). Positive Cauchy/variance reductions erase sign information and return the critical scale.

### 5.4 Guo, arXiv:2608.23500v3

Retained sections:

- `sources/guo_2608.23500v3_progression_fourier.tex`, SHA-256
  `f60c71c31635ec954921b32c535076bf0ad96a35fc2ef6a9a4475d18d3df43fa`;
- `sources/guo_2608.23500v3_polynomial_average.tex`, SHA-256
  `c07a6219904cacbd59d55efb6034a73b980fa5e5721a1c2b6704693e2658aaee`.

Audited points:

- progression-of-starts Fourier uniformity and endpoint-residue decoupling;
- polynomial/growing shift averages;
- use of Menon averaged two-point estimate for long blocks.

The printed interfaces do not cover the simultaneous macroscopic moving modulus \(EE'\) plus fixed-target reflection geometry.

### 5.5 Mangerel, arXiv:2404.12117

Archive retained as `sources/mangerel_2404.12117.tar`, SHA-256
`0b04a2e4252b46c5332eecafede8a7b0e9111af2002c8b99241a351fd69fe667`.

Extracted TeX `sources/mangerel_src/LGConjV5.tex`, SHA-256
`08663fe3ad83b624608c6dd49485baa17db67356114e3024ea5e9d9f242a5ef5`.

Relevant primary lines 104鈥?18 define the Liouville Goldbach-type convolution and prove strict non-extremality for sufficiently large fixed target \(N\). Lines 165鈥?80 explicitly discuss the stronger problem of obtaining a growing quantitative saving \(g(N)\) from the trivial bound.

This is conceptually aligned with the reflection coordinate, but it gives neither a fixed log-power relative saving nor the required sparse progression restriction.

## 6. Exact loss diagnostics

Two no-go accounting identities were isolated.

### Full shifts to dilated shifts

Physical set size: \(T\).
Ambient ordinary-shift interval size: \(c_2T\).

A coefficient-blind positive embedding therefore loses exactly factor \(c_2\).

### Full interval to one progression

For a span \(X=qJ\) containing \(J\) points of one class mod \(q\), coefficient-blind restriction of a full-interval estimate loses factor \(q\). In G690 the relevant \(q\) is \(EE'\).

These are diagnostic barriers to naive theorem insertion, not impossibility theorems.

## 7. Checker

`outputs/G690/checker.py` was written independently and currently prints:

```text
cross-Liouville exact cases 25857
reverse progression cases 25857
CRT/divisor-pair converse hits 102311
sparse-shift embedding loss identity PASS
single-residue full-interval embedding loss identity PASS
CHECK=PASS
```

It checks:

1. squarefree support and endpoint equations;
2. determinant identity;
3. cross-Liouville compression;
4. reverse \(k=\kappa+aj\) formulas;
5. one \(j\)-step equals \(-EE'\);
6. CRT/divisor-pair converse;
7. fixed-target reflection identity;
8. the two exact density-loss accounting identities.

Finite checks are diagnostic only.

## 8. Final mathematical classification

Proved exact structural statements:

- cross-Liouville reduction;
- moving progression formula;
- CRT/divisor-pair reformulation;
- fixed-target reflection equivalence;
- exact density losses of naive embeddings.

Literature result:

- ordinary averaged Chowla already has sufficient logarithmic strength numerically, but not the required moving-lattice/fixed-target stability.

Unproved theorem target:

\[
\sum_{E,r}\left|
\sum_{M\equiv M_0(E,r)\ (EE')}
\lambda(M)\lambda(M+c_2r)W_{E,r}(M)
\right|
\ll
\mathfrak S_{d,e}(\log N)^{-\delta}
\]

for some fixed \(\delta>0\), uniformly on all Route329/331 hard states with the exact physical kernel/selectors.

No such estimate was proved or found in the audited primary sources.

**H4 remains OPEN. Binary Goldbach remains OPEN.**

## 9. Completion checklist

Final completion gate: **PASS**.

- checker rerun after final writes: PASS;
- `git diff --check -- outputs/G690`: PASS;
- scoped secret scan: PASS, no findings;
- UTF-8 / U+FFFD / NUL / trailing-whitespace checks: PASS;
- scoped git status: only `?? outputs/G690/`; other untracked sibling output directories were inspected but not modified by G690;
- `RESULT.md` frozen Windows read-only: PASS;
- final RESULT SHA-256: `56132a67301e6f586ceece83b4a0de26ae44a3b2c9b621f2b4a7c574e8f69464`;
- `RESULT.sha256` matches frozen result exactly: PASS;
- durable completion command accepted for `goldbach-g690-260831` with completion ref `sha256:56132a67301e6f586ceece83b4a0de26ae44a3b2c9b621f2b4a7c574e8f69464`;
- LWS returned `durable_task_status: completed` and `legacy_task_state: COMPLETED`.

No change was made to `RESULT.md` after freeze.
