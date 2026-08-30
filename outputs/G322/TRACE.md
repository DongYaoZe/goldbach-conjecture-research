# G322 TRACE — adversarial theorem-mining integrator

Date: 2026-08-30
Durable child: `goldbach-g322-260830`
Logical session: `s_681e98cdfc9c2c1830b3c176`
Session run: `r_3750a3c60c9db457f51452c3`

## Discipline

- Read `00_RESEARCH_PROTOCOL.md` and `tasks/G322.md` first.
- Read current parent Routes116–126, with special attention to the H1–H5 interfaces in Route126.
- G322 names no independent-duplicate sibling prohibition. For theorem-facing normalization I also read the primary child results behind Routes124/125 (`G279`, `G273`).
- No Lean/lake command. No push. No shared synthesis/audit file was edited. All G322 writes are under `outputs/G322/`.
- Fixed even target `N` was retained in every proposed mapping. Ordinary q/b localization and Cauchy-first attacks were rejected unless they attacked the already-isolated atom after a legal new transform.

## Parent interfaces extracted

H1: fixed-target affine two-Möbius master core
`sum_{a~A,b~B} mu(a)mu(N-ab)w(a,b)`, `AB~N`.

H2: reflected prime-selector / prime–Möbius face
`(Lambda⊕nu_R)(N)` or `sum_m mu(m)Lambda(N-qm)` for selector-supported q.

H3: one exact non-localization-stable signed q/slope aggregate; cross-share cancellation before positive norms remains logically open.

H4: Route123 one-toggle derivative boundary
`B_1(N)=sum_{dk<N} mu(d) log k D_R(N-dk)`, with `D_R` supported on `R<s_R(y)<=R^2`.

H5: reciprocal-fraction continuation. Route124 completely deletes `11 alpha+2 gamma<6`; Route125 deletes a wider central *off-zero* region but leaves its zero mode and, at `alpha=1/2`, loses BC power saving at `beta=10/19`.

## Fresh source search

### 1. Incomplete Kloosterman fractions — positive discovery

Primary source: Anji Dong, Nicolas Robles, Dirk Zeindler, *Bilinear forms with Kloosterman fractions and applications*, arXiv:2601.00292v1 (2026).

Local primary archive:
`literature/dong_robles_zeindler_2601.00292v1_source`
SHA-256: `614cfbc06261ce6ee27d40aa3090ec8ad9b03e4a36438e83c1d7af98795843a8`.

Read `arxiv_v1.tex` directly from the gzip tar without extracting project files.

Definition (source lines 135–146):
`B_{a,b}(M,N)=sum_{m~M,n~N,(m,n)=1} alpha_m beta_n e(a \bar m/(b n))`, arbitrary complex coefficients; no assumption `(a,b)=1`.

Main results (source theorem counter is section-numbered):
- Theorem 1.4, pp.3–4: asymmetric bound with `N^(1/3)M^(-1/12)`.
- Theorem 1.5, p.4: swapped asymmetric bound.
- **Theorem 1.6, p.4**: combined bound
  `||alpha||_2||beta||_2 (a+bMN)^(1/4)(M+N)^(1/6) min(M,N)^(1/3) max(M,N)^(-1/12)(MN)^eps`.
It is stated for all positive integers `a,b,M,N` and arbitrary complex coefficient sequences.

This theorem was not used in Routes124/125, which used Bettin–Chandee/Wright trilinear estimates. It can instead be applied *for each generated Poisson frequency h*, then the h-family is summed with its exact count. This is legal because h is a new transform variable at fixed N, not the forbidden original q/b localization.

### 2. Complete Kloosterman bilinear forms — screened, no H1–H5 improvement

Valentin Blomer–Alexandru Pascadi, arXiv:2607.24311, cached primary TeX `literature/blomer_pascadi_2607.24311/main.tex`.
General theorem is in §5 (third theorem there; label `thm:bilinear-forms-general`): fixed modulus `c`, arbitrary coefficients on intervals `M,N<=c`, fixed unit multiplier `a mod c`, complete sums `S(am,n;c)`, with explicit saving factor `H(M,N,c)`.

Milićević–Qin–Wu, arXiv:2511.07550, Theorem 1.1: complete normalized Kloosterman form modulo one fixed q, arbitrary coefficients, with the stated M,N,q range and root-scale saving.

Both fail at the same first H5 attachment point: converting the Route125 incomplete phase `e((N/g)h \bar m_0/a_0)` to complete Kloosterman sums creates a full dual interval and a coefficient array depending on the modulus `a_0`. At the square-root scale completion plus positive L2 already returns N-size. The newer complete-sum savings do not restore the lost incomplete reciprocal average. The Blomer–Pascadi fixed multiplier is additionally required to be a unit modulo c, while `(N/g)h` need not be a unit modulo `a_0`.

### 3. Exceptional-spectrum / spectral-dispersion technology — screened

Alexandru Pascadi, *Large sieve inequalities for exceptional Maass forms and the greatest prime factor of n^2+1*, Forum Math. Pi 14 (2026), e8. Theorem 5.2 and Corollary 5.5 exploit horizontal modulus averaging and coefficient sequences with controlled/sparse Fourier transforms.

The H5 completion produces a different discrete Fourier array for each modulus. No theorem hypothesis in this source identifies the localized Möbius or `mu*mu` completed arrays as one of its sparse-transform classes uniformly in the modulus. Thus the first exact obstruction precedes the spectral saving: the theorem-facing coefficient family is absent. No use was made of this source in the positive lemma.

### 4. Polynomial/Gowers uniformity — screened

Matthiesen–Teräväinen–Wang, *Quantitative asymptotics for polynomial patterns in the primes*, Mathematika 72 (2026), Theorems 1.1–1.3 / Proposition 3.1: arbitrary-log quantitative polynomial-progression estimates, but the published quantitative generalized von Neumann architecture retains a common macroscopic additive variable and the paper itself notes the missing multivariate quantitative extension.

Kravitz–Kuca–Leng, *Quantitative concatenation for polynomial box norms*, Adv. Math. 489 (2026), gives multidimensional box-norm control with polynomial losses, but not an arithmetic theorem supplying Möbius uniformity for the fixed fiber `(a,N-ab)`.

Hence H1 still has the Route122 first obstruction: setting the common shift variable equal to the prescribed `N` destroys the theorem's averaging quantifier; averaging N is not legal for binary Goldbach.

### 5. Short intervals / Möbius correlations / shifted primes — screened

Siddarth Menon, arXiv:2607.15574 (July 2026), improves multiplicative-function estimates in *almost all* short intervals and the averaged Chowla application. The averaging source is the interval location / shift family, so it cannot be specialized to every fixed affine complement `N-ab`.

Matomäki–Radziwiłł–Shao–Tao–Teräväinen, Invent. Math. 244 (2026), *Higher uniformity of arithmetic functions in short intervals II. Almost all intervals*, likewise explicitly works for almost all interval locations.

Fresh shifted-prime searches did not reveal a 2025–2026 theorem replacing Lichtman's shift average by an every-fixed-shift theorem. Thus H2 retains the wrong-quantifier obstruction.

## New attachment A — Route124 + DRZ Theorem 1.6

Inherited exact Route124 transform for fixed `d|N`:
`a=dm`, `y=dn`, `K=N/d`, `(m,n)=1`, `mb+n=K`, nonzero phase
`e(-K h \bar n/m)`.
The generated frequency has `1<=|h|<<A/d`. The Poisson/Jacobian coefficient on m is `1/m`.

Fix a dyadic frequency block `|h|~U`. Apply DRZ with
- theorem first variable = `n`, length `Y/d`;
- theorem second variable = `m`, length `A/d`;
- theorem `a=K|h|=(N/d)|h|`, `b=1`;
- coefficient norm product `||(mu(dn))||_2 ||mu(dm)/m||_2 << sqrt(Y/A)` up to logs.

In the prospective positive region `A>=Y` and `AY<=N^(9/10-delta)`, the conductor term is dominated by `N U/d`, since `NU/d >> AY/d^2`. Summing the U frequencies only after applying the theorem gives worst U=A/d:

`T_{d}^{!=0} << N^eps N^(1/4) (A Y)^(5/6) d^(-23/12)`.

Thus for `A=N^alpha`, `Y=N^gamma`,
`E124_DRZ = 1/4 + (5/6)(alpha+gamma)`.
Power saving holds with fixed margin exactly when
`alpha+gamma<9/10`.
At alpha=1/2 this reaches gamma<2/5, versus Route124's gamma<1/4. At gamma=0 it reaches alpha<9/10, versus the old BC alpha<6/11.

The Route124 zero mode was already bounded by `(Y/d)log N`; throughout alpha+gamma<9/10 with alpha>=1/2 one has gamma<2/5, so the zero mode remains far below N/log N. Divisor aggregation is harmless because the displayed power of d is `-23/12` (plus `d^{o(1)}`).

## New attachment B — Route125 log-lift + DRZ Theorem 1.6

Inherited exact log-lift for fixed `g|N`:
`a=ga0`, `m=gm0`, `a0 b+m0 f=N/g`, `(a0,m0)=1`, and after Poisson in smooth f the nonzero phase is
`e((N/g) h \bar m0/a0)`.
Frequency length `H~AM/(gN)` and Poisson prefactor `gF/A`, with `MF~N` on the macroscopic block.

For fixed h apply DRZ with first variable `m0` (length M/g), second variable `a0` (length A/g), theorem `a=(N/g)|h|`, `b=1`. For `|h|<=H`, `a<=AM/g^2`, so the theorem conductor is `O(AM/g^2)`.

Sum h absolutely only *after* the bilinear theorem. The exact product
`(gF/A)*H = 1` (up to the dyadic macroscopic normalization `MF~N`), so the h-family count cancels the Poisson prefactor. The resulting bound is

`C^{!=0}_{A,M;g}(N) << N^eps (AM)^(3/4) min(A,M)^(1/3) max(A,M)^(1/12) g^(-23/12)`
(up to divisor/log factors).

If `A=N^alpha`, `M=N^beta`, `u=min(alpha,beta)`, `v=max(alpha,beta)`, then
`E125_DRZ = (13/12)u + (5/6)v`.
Hence the new off-zero power-saving polygon is
`13 min(alpha,beta)+10 max(alpha,beta)<12`.

At the central root `(1/2,1/2)`, this gives `N^(23/24+o(1))`, improving Route125's BC `N^(39/40+o(1))`.
At alpha=1/2 on the large-M side, it reaches
`beta<11/20=0.55`, improving `beta<10/19≈0.526315...`.

This does not estimate the Route125 h=0 mode. Thus H5 is enlarged but not closed.

## Exact exponent checker

`outputs/G322/exponent_check.py` uses rational arithmetic and verifies:
- Route124 A,Y exponents are both 5/6 and d exponent is -23/12;
- new Route124 boundary alpha+gamma=9/10;
- Route125 exponents are 13/12 on the shorter scale and 5/6 on the longer scale;
- root exponent 23/24 < 39/40;
- alpha=1/2 critical beta=11/20 > 10/19;
- gcd exponent is -23/12.

The script passed.

## Current conclusion

Fresh theorem mining produces a real H5 improvement from DRZ Theorem 1.6. No screened source closes H1–H4, H3's special signed aggregate, or the Route125 zero mode. Goldbach remains OPEN.

## Freeze / validation record

- Final `RESULT.md` SHA-256: `6ac3fcc649a4c009ae86897e5398c185ef4b97964293e7f12ff182b85c07f8a8`.
- The same digest is persisted in `RESULT.sha256`.
- Post-freeze re-hash matched exactly.
- Exact exponent checker passed after the final polygon-containment update.
- UTF-8/control-character audit of `RESULT.md` and `TRACE.md` passed; two transient JSON-escape artifacts were repaired before freezing.
- Secret scan over `outputs/G322` returned no findings.
- Scoped Git status showed exactly four G322-created files: `RESULT.md`, `RESULT.sha256`, `TRACE.md`, `exponent_check.py`.
- No Lean/lake command was run. No push was performed.
