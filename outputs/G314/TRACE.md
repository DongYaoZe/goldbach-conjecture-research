# G314 TRACE — primary literature mining for fixed-target bivariate Möbius

## Scope and protocol

Task: search unconditional primary literature closest to
\[
\sum_{a,b}\mu(a)\mu(N-ab)w(a,b)
\]
with the Goldbach target `N` fixed adversarially. The task specifically requests binary/norm forms, polynomial orbits, bilinear Chowla, shifted convolution, and affine sieve, and forbids importing an averaged-target or merely logarithmically weighted theorem without a legal transfer.

Read independently:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G314.md`;
- current parent synthesis Routes116–126.

No sibling independent-duplicate `RESULT.md` or `TRACE.md` was read. No Lean/lake command was run. No push was performed. All project writes in this run are confined to `outputs/G314`.

## Parent guardrails extracted before the literature search

Routes116–126 show that the relevant surviving object is the fixed-target affine two-Möbius H1/H2 core, not a free averaged-shift problem. In particular:

1. Route117 deletes a transformed Type-I region but leaves both balanced and unbalanced fixed-target two-sign sectors.
2. Route118 compresses the selector and deletes the actual-modulus Type-I range, but leaves a selector-weighted two-sign residual.
3. Route121 and Route126 give the support-gap/localization no-go: ordinary q-localization exposes q=1, and ordinary slope localization exposes b=2.
4. Route122 already warns that polynomial-progression theorems retain a common shift average rather than a prescribed fixed target.
5. Routes124/125 provide genuine Bettin–Chandee/Wright positive regions, so a literature import has to improve the remaining core rather than merely reparametrize it.

Therefore I treated any result averaging `N`, an additive shift later identified with `N`, or the polynomial coefficients as a wrong-quantifier theorem unless it explicitly supplied uniform control for every member of that family.

## Exact algebraic reduction found

For `N-ab != 0`, set
\[
g=(a,N),\quad a=gu,\quad M=N/g,\quad v=M-ub.
\]
Then `N-ab=gv`. Since `(u,M)=1`,
\[
(u,v)=(u,M-ub)=(u,M)=1.
\]
Consequently
\[
\mu(a)\mu(N-ab)
=1_{\mu(g)\ne0}1_{(u,g)=1}1_{(v,g)=1}\mu(uv).
\]
On each gcd stratum the two signs therefore fold to one Möbius value of
\[
P_M(u,b)=u(M-ub)=Mu-u^2b,
\qquad M=N/g,
\]
with local coprimality selectors.

This looked initially promising because it puts the problem next to polynomial Chowla/binary-form parity theorems. The exact obstruction appears immediately on checking their hypotheses:

- `P_M` is degree three but nonhomogeneous;
- homogenization gives the ternary cubic `u(Mz^2-ub)`, while the actual sum is the z=1 slice;
- most importantly `M=N/g` grows with the fixed target, so a theorem whose constant depends on a fixed form does not apply uniformly.

### Finite algebra check

A first checker attempt used SymPy and failed only because SymPy is not installed in the Local Shell Python environment. I reran the same test with a self-contained Möbius implementation.

The final checker was restricted to the actual parent domain:

- every even `4 <= N <= 120`;
- every `1 <= a < N`;
- every `1 <= b <= 24`;
- only tuples with `N-ab>0`.

For each point it checked the sign identity and `(u,M)=(u,v)=1`. Output:

`all positive-complement gcd-fold checks passed: 12949 tuples; even N<=120, a<N, b<=24, N-ab>0`.

The finite test is corroboration, not the proof; the proof is elementary gcd/multiplicativity algebra and is written in RESULT.md.

## Primary-source audit

### Helfgott, reducible/irreducible cubic parity

Primary sources:

- H. A. Helfgott, *The parity problem for reducible cubic forms*, arXiv:math/0408142; later J. London Math. Soc. (2) 73 (2006), 415–435.
- H. A. Helfgott, *The parity problem for irreducible cubic forms*, arXiv:math/0501177.

Exact statements inspected:

- reducible paper Theorem 3.3, printed p.10: convex S subset [-X,X]^2, lattice coset L, fixed three integer linear forms; Liouville average bounded by `(log log X)/(log X)` times area/index plus arbitrary-log geometric error. The implied constant **depends on the coefficients** and alpha.
- reducible paper Theorem 4.2, printed p.14: fixed irreducible binary quadratic times fixed linear factor; same shape, coefficient-dependent constant.
- irreducible paper Main Theorem, printed p.10: fixed irreducible homogeneous cubic f; convex S of sufficiently large area, lattice coset of polylog index; alpha=lambda, mu, or (-1)^omega; relative saving approximately `(loglog X)^4 (logloglog X)^eps / log X`. The implied constant depends on f and the fixed parameters. Section 3.2 also makes fixed cubic field / fixed basis dependence explicit.

Decision: closest pointwise parity theorem, but rejected for G314. `P_M` is nonhomogeneous and has coefficient `M=N/g` growing with N. No coefficient-height uniformity is stated. Homogenization is ternary, not the two-variable theorem.

### Frantzikinakis–Host, norm forms / homogeneous polynomial Chowla

Primary source: N. Frantzikinakis and B. Host, *Higher order Fourier analysis of multiplicative functions and applications*, JAMS 30 (2017), 67–157, DOI 10.1090/jams/857.

Theorem 2.6 inspected: an aperiodic multiplicative function evaluated on a fixed positive-definite quadratic norm form (power r) and fixed integer linear forms has zero two-dimensional average under the stated linear-independence hypothesis. The paper explicitly frames the application as a homogeneous two-variable polynomial class and records further polynomial extensions as open directions.

Decision: rejected. Wrong polynomial class and no uniform growing-coefficient parameter M.

### Matomäki–Radziwiłł–Tao–Teräväinen–Ziegler 2023

Primary source: *Higher uniformity of bounded multiplicative functions in short intervals on average*, Annals of Mathematics 197 (2023), 739–857.

Theorem 1.10 inspected at printed p.10: for fixed multivariate polynomials P_i with pairwise nonconstant differences,
\[
E_{m in [X^eps]^r}|E_{n<=X} prod_i lambda(n+P_i(m))|=o(1).
\]
The polynomial parameter can be multivariate, but a macroscopic common additive variable n is averaged.

Decision: rejected. There is no legal specialization from an average in n to the one prescribed value n=N. Reparametrizations that set n=a or n=N-ab leave the common-shift architecture because the other expression acquires a coefficient depending on the averaging variable.

### Matthiesen–Teräväinen–Wang 2026

Primary source: *Quantitative asymptotics for polynomial patterns in the primes*, Mathematika 72 (2026), e70103, DOI 10.1112/mtk.70103.

Theorem 1.2 and Proposition 3.1 inspected. Theorem 1.2 supplies arbitrary-log quantitative Möbius cancellation along fixed polynomial progressions. Proposition 3.1 is the quantitative generalized von Neumann engine in the published one-parameter polynomial setup with coefficient-size hypotheses. The authors explicitly remark after Theorem 1.1 that Tao–Ziegler works qualitatively for multivariate polynomial parameters and that extending Proposition 3.1 to multivariate polynomials would likely be required for the corresponding quantitative extension.

Decision: quantitatively strong but wrong averaging architecture. It still averages the common translation and does not give a fixed-fiber every-N estimate for `(u,M-ub)`.

### Diao 2026 random binary forms

Primary source: Yijie Diao, *Liouville function, von Mangoldt function, and norm forms at random binary forms*, Glasgow Mathematical Journal (2026), DOI 10.1017/S0017089526101074.

Theorem 1.2, printed p.2, inspected exactly:

- degree d, arbitrary A, `0<c<5/(31d)`;
- coefficient combinatorial cube of side H and dimension at least 2;
- all but at most `#C/(log H)^A` homogeneous degree-d binary forms satisfy an arbitrary-log Liouville average bound;
- variable box scale x is restricted to `[H^c,2H^c]`.

For d=3, `c<5/93≈0.05376`. In the principal gcd stratum, coefficient height H~M~N while the Route126 root variables have exponent ~1/2. Thus there is a ~0.446 exponent gap even before the geometry mismatch. More fundamentally, the exceptional coefficient set can contain the sparse adversarial Goldbach-target family, so an almost-all coefficients theorem gives no every-N conclusion. `P_M` is also nonhomogeneous.

Decision: rejected, but this is the most informative recent varying-coefficient near-miss.

### Tao 2016 logarithmic two-point Chowla

Primary source: Terence Tao, *The logarithmically averaged Chowla and Elliott conjectures for two-point correlations*, Forum Math. Pi 4 (2016), e8, DOI 10.1017/fmp.2016.6.

The theorem gives cancellation for fixed affine two-point data under logarithmic/harmonic averaging. This is very close to the b=2 diagnostic, but G314 expressly forbids treating logarithmic weights as unweighted unless a transfer is proved.

No such transfer is available: Abel/partial summation from a harmonic average to an unweighted endpoint requires control of the unweighted partial sums one is trying to prove.

Decision: rejected under the task's weight-transfer rule.

### Lichtman 2022 shifted-prime Möbius

Primary source: Jared Duker Lichtman, *Averages of the Möbius Function on Shifted Primes*, Q. J. Math. 73 (2022), 729–757, DOI 10.1093/qmath/haab054.

Theorem 1.1 inspected exactly:
\[
\sum_{h<=H}|\sum_{p<=X}\mu(p+h)|=o(H\pi(X))
\]
when `log H/log_2 X -> infinity`; for `H=X^theta`, an explicit saving `(log X)^(-1/3+delta)` is obtained. The paper introduces this as an averaged result because cancellation at each fixed h is conjectural.

Decision: rejected. The averaging variable h cannot be identified with the adversarial fixed Goldbach target.

### Bourgain–Gamburd–Sarnak affine sieve

Primary source: J. Bourgain, A. Gamburd, P. Sarnak, *Affine linear sieve, expanders, and sum-product*, Invent. Math. 179 (2010), 559–644.

Theorem 6.2, article pp.636–637, inspected: in the specified Zariski-dense affine-orbit setting, an integral primitive nonconstant polynomial has finite saturation number. The examples produce Zariski-dense almost-prime values. The sieve starts with nonnegative sequence data.

Decision: rejected. It proves almost-primality/saturation, not signed Möbius cancellation; replacing the signed H1 core by this positive sieve would reintroduce the parity obstruction.

## Atom stress test

Freeze `b=2` in the principal `g=1` stratum. Then on the local primitive support
\[
\mu(a)\mu(N-2a)=\mu(a(N-2a)).
\]
This is an unweighted fixed-target two-point/reducible-quadratic Chowla diagnostic. Route126 says any ordinary b-localization-stable theorem for H1 contains this atom. Tao gives only its logarithmic analogue; the MRTTZ discussion explicitly notes that bounded short-shift averaging would amount to Chowla. Therefore none of the audited “uniform under ordinary localization” technologies can be imported as a hidden shortcut.

This is a theorem-interface statement, not a proof that cross-cell cancellation in one specially weighted nonlocal aggregate is impossible.

## Family-count and uniformity ledger

A usable pointwise polynomial theorem must survive:

- fixed adversarial target N;
- gcd strata g|N, count tau(N)=N^{o(1)};
- local selectors `(u,g)=(M-ub,g)=1`, whose divisor expansion is subpower but changes lattice/residue data;
- coefficient `M=N/g`, up to N;
- root boxes `u,b=N^{1/2+o(1)}` and anisotropic neighboring cells;
- smooth dyadic weights rather than a harmonic weight;
- preservation of the Möbius sign;
- endpoint `N=ab`/zero-factor restoration if one leaves the certified positive-complement parent interior;
- enough logarithmic saving to survive all subpower/polylog outer bookkeeping.

The first failure in the fixed-form cubic literature is already coefficient uniformity, before these outer losses need to be optimized.

## Conclusion

Verdict: negative literature certificate.

Reusable content:

1. exact gcd-fold lemma reducing the two-sign kernel to `mu(u(M-ub))` with local coprimality selectors;
2. explicit identification of the missing coefficient-uniform fixed-fiber theorem;
3. exact reason fixed homogeneous cubic results do not apply: nonhomogeneous geometry and a coefficient M growing with N;
4. exact reason random-form results do not apply: exceptional coefficients and, for Diao d=3, c<5/93 versus the root exponent 1/2;
5. exact wrong-quantifier rejection of common-shift and shifted-prime averages;
6. exact logarithmic-weight rejection at the b=2 atom;
7. affine-sieve parity/sign rejection.

Goldbach remains OPEN.

## Freeze ledger

- pre-write `outputs/G314`: absent;
- intended owned files: `RESULT.md`, `TRACE.md` only;
- RESULT SHA-256: `82b91286e4583491da1fdb72c2eae684e174580669a7f7d6f162ab25d5f86b06`, matched independently by PowerShell `Get-FileHash`, `certutil`, and Python `hashlib` over 20,847 exact bytes;
- RESULT frozen/read-only: `YES` (`ReadOnly, Archive`), with the same SHA-256 after freezing;
- `git diff --check`: `PASS` for `outputs/G314`;
- G314 Git-visible scope: `PASS`; exactly `outputs/G314/RESULT.md` and `outputs/G314/TRACE.md`, both created by this child from a pre-write absent directory;
- secret scan: `PASS`, zero findings under `outputs/G314/**`;
- durable child completion: final LWS transition is performed only after this trace is finalized, using `file:outputs/G314/RESULT.md#sha256=82b91286e4583491da1fdb72c2eae684e174580669a7f7d6f162ab25d5f86b06` as the completion reference.
