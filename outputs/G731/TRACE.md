# G731 TRACE — 2026 literature raid for H4 moving quadratic-discriminant / sparse Liouville covariance

Date: 2026-09-01
Literature cutoff: 2026-08-31
Durable child: `goldbach-g731-260831`
Logical session: `s_28d9a147bf78a566facf3f2c`
Write boundary: only `outputs/G731/`.

No Lean/lake. No push. The Goldbach target is fixed adversarial throughout. Target, coefficient, form, shift, interval-location, and scale averages are never imported as positive substitutes for the fixed-target problem.

## T00 — protocol and task

Read `00_RESEARCH_PROTOCOL.md` and `tasks/G731.md` before the literature raid. G731 is not a strict blind child, but unfinished siblings are not promotion-grade evidence. The durable task was bound to the fresh logical session as `goldbach-g731-260831`.

Every candidate source was tested against the same parameter ledger: fixed adversarial reduced target `c2`; moving `P=akgh`; exact square-discriminant relation; sparse root lattice of step `2P`; both physical Liouville signs before positivity; weighted one-count physical kernel; fixed prescribed N-scale; and a quantitative saving strong enough to beat the H4 critical scale.

Primary arXiv source archives were downloaded directly into `outputs/G731/sources/`. Their SHA-256 ledger is `SOURCE_HASHES.txt`.

## T01 — exact Route362/G708 object

The inherited primitive two-Liouville H4 packet has
\[
E=gX,\quad E'=gX',\quad n=hY,\quad n'=hY',\quad r=ghs,
\]
with
\[
X'-X=ahs,\qquad Y'-Y=-kgs,
\]
and
\[
kgX+ahY=kgX'+ahY'=c_2.
\]
Put `P=akgh`. Then
\[
XY'-X'Y=-c_2s.
\]
With `M=XY'`, the physical squarefree signs combine to
\[
\boxed{\mu(E)\mu(E')\mu(n)\mu(n')=\lambda(M)\lambda(M+c_2s).}
\tag{T01.1}
\]
The endpoint quadratic
\[
kgX^2+(Ps-c_2)X+ahM=0
\]
has exact discriminant
\[
\boxed{(c_2-Ps)^2-4PM=z^2,}
\tag{T01.2}
\]
where `z=kgX-ahY'`. This is an exact one-count reparametrization of populated physical tuples, not an ambient square-sieve event.

`CHECKER.py` verifies the determinant/discriminant identities on 47,376 finite populated states. Diagnostic only.

## T02 — four-linear-factor and reflection forms

Set
\[
C_-=c_2-Ps,\qquad C_+=c_2+Ps.
\]
Then
\[
C_--z=2ahY',\quad C_-+z=2kgX,
\]
\[
C_+-z=2ahY,\quad C_++z=2kgX'.
\]
Thus
\[
\boxed{\lambda(M)\lambda(M+c_2s)=
\lambda(C_--z)\lambda(C_-+z)\lambda(C_+-z)\lambda(C_++z).}
\tag{T02.1}
\]

G729 gives the sharper reflection coordinate
\[
R_{2c_2}(x)=\lambda(x)\lambda(2c_2-x).
\]
With `x=C_- - z`,
\[
\boxed{\lambda(M)\lambda(M+c_2s)=R_{2c_2}(x)R_{2c_2}(x+2Ps).}
\tag{T02.2}
\]
Along one physical target line
\[
X_t=X_0+ah\,t,\qquad Y_t=Y_0-kg\,t,
\]
one has `x_t=x_0-2Pt`. Define
\[
B(t)=R_{2c_2}(x_0-2Pt).
\]
Then the physical sign is
\[
\boxed{B(t)B(t+s).}
\tag{T02.3}
\]
Equivalently
\[
B(t)B(t+s)=\lambda(Q_{\omega,s}(t)),
\]
where
\[
\boxed{Q_{\omega,s}(t)=
(x_0-2Pt)(2c_2-x_0+2Pt)
(x_0-2P(t+s))(2c_2-x_0+2P(t+s)).}
\tag{T02.4}
\]
This is reducible degree four, but its coefficient height moves with `c2,P,x0,s`. `CHECKER.py` verifies (T02.4) on 407,746 samples.

Classification: **exact inherited algebra, independently checked**.

## T03 — Teräväinen: exact polynomial shape, wrong coefficient quantifier

Primary: Joni Teräväinen, *On the Liouville function at polynomial arguments*, arXiv:2010.07924v4 / AJM 146 (2024), local `sources/2010.07924/main.tex`.

Its fixed-polynomial results cover polynomials factoring into affine linear factors over Q and give positive lower-density non-extremality. This is the closest literal algebraic match to (T02.4). But the source explicitly treats the affine coefficients/shifts as fixed and allows constants to depend on them; the pretentious theorem likewise has `delta` depending on the fixed polynomial.

G731 needs a sequence `Q_{omega,s,N}` with growing slope/intercepts. An uncontrolled `delta(Q_N)` cannot be promoted to `log^{-delta}N` uniformly.

Classification: **literature near-match / NO ATTACH**.

## T04 — Menon 2026: free-shift average loses sparse-lattice density

Primary: Siddarth Menon, *Improved bounds for multiplicative functions in almost all short intervals*, arXiv:2607.15574, local `sources/2607.15574/MAIN.tex`.

Its averaged Chowla statement gives schematically
\[
\sum_{1\le h_2,\ldots,h_k\le H}\left|\sum_{n\le X}\lambda(n)\lambda(n+h_2)\cdots\lambda(n+h_k)\right|
\ll H^{k-1}X\left(\frac{\log\log H}{\log H}+\frac{(\log\log X)^2}{\log X}\right).
\tag{T04.1}
\]
H4 same-slope differences lie only on `h=2Ps`. If
\[
\sum_{h\le H}|C(h)|\le HX\varepsilon,
\]
then positivity alone gives
\[
\frac1{\lfloor H/(2P)\rfloor}\sum_{m\le H/(2P)}|C(2Pm)|\ll PX\varepsilon.
\tag{T04.2}
\]
The factor `P` is sharp for a positive theorem, e.g. when `C(h)` is supported on multiples of `2P`. Menon's logarithmic saving cannot generally absorb moving `P`, and the theorem also lacks fixed-target reflection/kernel structure.

Classification: **literature quantitative near-match / NO ATTACH; explicit `~P` density loss**.

## T05 — Tao–Teräväinen quantitative affine correlations

Primary: Terence Tao and Joni Teräväinen, *Quantitative correlations and some problems on prime factors of consecutive integers*, arXiv:2512.01739, local `sources/2512.01739/main2.tex`.

The source supplies quantitative two-point multiplicative/Liouville affine correlations for coefficients/shifts in a small polylogarithmic range, outside a common exceptional set of scales.

It misses H4 because: `2P` and macroscopic `c2` exceed that coefficient regime; (T02.4) has four linked affine factors; and H4 is at a prescribed adversarial scale which cannot be discarded as exceptional.

Classification: **literature near-match / NO ATTACH**.

## T06 — Diao random binary forms: excellent saving, wrong averaging variable

Primary: Yujiao Diao, *Liouville function, von Mangoldt function and norm forms at random binary forms*, arXiv:2506.18065, local `sources/2506.18065/Rational_Hasse.tex`.

The source's polynomial Chowla theorem averages over a combinatorial cube of binary-form coefficients with at least two free coefficient dimensions. For all but a logarithmically sparse exceptional family of forms it obtains arbitrary-log cancellation on a dense two-variable box. Its proof explicitly second-moments over coefficient variables.

This is not a theorem for one fixed adversarial form. In G731 the coefficient vector is determined by the target and physical state. Replacing it by a coefficient average would average the object that must remain fixed. H4 is also supported on an exact sparse one-dimensional root lattice with a linked reflection pair and physical kernel, not a dense `(u,v)` box.

The quantifier obstruction is categorical:
\[
\boxed{\text{``almost all coefficient vectors'' gives no information about one prescribed vector.}}
\]
Restricting an ambient coefficient family with at least two free dimensions to an `N^{o(1)}` physical family loses polynomial coefficient density before any H4 saving is obtained.

Classification: **literature near-match / NO ATTACH; closest averaged binary-form theorem**.

## T07 — Kravitz–Woo–Xu random polynomials

Primary: Noah Kravitz, Kevin Woo, Max Wenqiang Xu, *The distribution of prime values of random polynomials*, arXiv:2512.03292, local `sources/2512.03292/Oct_27_2025.tex`.

The source proves Liouville/Chowla moment statements after averaging over random polynomial coefficients. Its technical affine systems are uniform only when coefficient sizes are controlled at a polylogarithmic level.

The H4 polynomial (T02.4) is one deterministic moving coefficient vector selected by the fixed target and physical state. No random-polynomial theorem may be converted into a fixed-target theorem by declaring the H4 vector typical.

Classification: **literature near-match / NO ATTACH**.

## T08 — Matomäki–Teräväinen and Ford–Radziwiłł: AP sign changes are not covariance

Primary sources:

- Kaisa Matomäki and Joni Teräväinen, *Linnik's problem for multiplicative functions*, arXiv:2605.27833, local `sources/2605.27833/main.tex`;
- Kevin Ford and Maksym Radziwiłł, *Sign changes of the Liouville function in arithmetic progressions*, arXiv:2605.03349, local `sources/2605.03349/linnik_v9.tex`.

These papers establish strong existence/sign-change information in arithmetic progressions, at scales around `q^{2+o(1)}` in the former (with its precise pretentious exception structure) and `q^{5/2+epsilon}` for prime `q` in the latter.

Existence of both Liouville signs is far weaker than covariance cancellation. A sequence of length `T` may contain `T-1` plus signs and one minus sign; it has both signs but mean
\[
1-\frac2T.
\]
Thus an AP sign-change theorem can coexist with essentially maximal weighted correlation. `CHECKER.py` verifies this elementary finite model for `T=3,...,199`.

Classification: **literature AP near-match / NO ATTACH; existential information insufficient**.

## T09 — Mangerel fixed-target Liouville Goldbach

Primary: Alexander P. Mangerel, *On a Goldbach-type problem for the Liouville function*, arXiv:2404.12117 / IMRN, local `sources/2404.12117/LGConjV5.tex`.

Its main theorem states that for all sufficiently large `N`,
\[
\left|\sum_{1\le n<N}\lambda(n)\lambda(N-n)\right|<N-1.
\tag{T09.1}
\]
This is the closest fixed-target reflection theorem. The source itself emphasizes that it proves any saving over the trivial extremal bound and discusses a stronger bound of the form `N-g(N)` as a further problem.

Strict non-extremality is not a quantitative H4 saving. A bound `|S|<T` is compatible with `|S|=T-1`, a one-unit deficit. `CHECKER.py` records this logical model through length 199. H4 additionally restricts the reflection sequence to a sparse `2P` lattice and asks for a weighted autocorrelation of that restricted sequence.

Classification: **literature near-match / NO ATTACH; closest fixed-target theorem**.

## T10 — other current directions: wrong quantifier or geometry

The raid also checked the current directions represented by higher uniformity on almost all intervals and by multiplicative cancellation on binary quadratic forms.

They do not attach for structural reasons:

- an ``almost all interval starts/scales'' theorem cannot discard the fixed adversarial H4 location/scale;
- dense values of a fixed primitive positive-definite binary quadratic form are not the moving reducible square-discriminant relation (T01.2) restricted to its exact one-dimensional root lattice;
- applying a sign-blind square detector after positivity does not solve the physical correlation because the square condition is already an exact parameterization of the physical image.

No positive theorem from these directions is imported into G731.

Classification: **literature direction audit / NO ATTACH**.

## T11 — square-discriminant detection cannot manufacture a second saving

The equation
\[
(c_2-Ps)^2-4PM=z^2
\]
looks like a square-sieve input, but on the physical H4 packet it is an identity, not a rarity statement. Every populated physical tuple maps to a square discriminant and reconstructs from the legal roots already counted by Route362/G708.

A square sieve, spectral square detector, or Cauchy step may prove that squares are sparse in a larger ambient `(M,s)` box. That ambient sparsity cannot be credited as a saving relative to the exact physical image unless the theorem keeps the signed physical coefficient before the enlargement.

If absolute values or a positive second moment erase
\[
\lambda(M)\lambda(M+c_2s),
\]
then those Liouville signs cannot later be invoked again. Any viable square-discriminant theorem must couple square-root detection and Liouville covariance **before positivity**.

Classification: **proved structural no-go from one-count/sign budgeting**.

## T12 — quantitative compatibility summary

| Direction | What it supplies | H4 blocker |
|---|---|---|
| fixed reducible polynomial (Teräväinen) | correct algebraic factor shape | coefficients/shifts fixed; constants depend on them |
| 2026 averaged Chowla (Menon) | quantitative free-shift saving | sparse `2P` restriction costs `~P` |
| quantitative affine correlation (Tao–Teräväinen) | log saving for small moving affine parameters | polylog parameter range, two-point, exceptional scales |
| random binary forms (Diao) | arbitrary-log cancellation | coefficient/form average essential |
| random polynomials (Kravitz–Woo–Xu) | Chowla moments after coefficient averaging | fixed adversarial coefficient vector not controlled |
| AP sign changes (Matomäki–Teräväinen; Ford–Radziwiłł) | both signs in APs | existential, no covariance norm |
| fixed-target reflection (Mangerel) | strict non-extremality for every large target | no quantitative growing/log deficit |
| square/spectral detection | ambient square sparsity | physical square condition is exact one-count; positivity spends signs |

No theorem survives all G731 parameter gates from T00.

## T13 — exact missing theorem: moving reducible-polynomial Chowla

A clean pointwise sufficient theorem would be: for every legal H4 outer state `omega`, nonzero physical shift `s`, and
\[
Q_{\omega,s}(t)=
(x_0-2Pt)(2c_2-x_0+2Pt)
(x_0-2P(t+s))(2c_2-x_0+2P(t+s)),
\]
prove uniformly over the actual growing H4 coefficient heights and fixed adversarial target
\[
\boxed{\sum_t\lambda(Q_{\omega,s}(t))W_{\omega,s}(t)
\ll T_{\omega,s}(\log N)^{-\delta}.}
\tag{T13.1}
\]
It must have explicit uniformity in growing `P,c2,x0,s`, no exceptional N-scale, the actual selectors or a weighted norm sufficient to restore them, no target/coefficient average, and preservation of the one-count family.

Teräväinen is qualitatively closest to (T13.1), but does not supply the required coefficient-height uniformity.

Classification: **open theorem target**.

## T14 — weaker and more faithful missing theorem: aggregate covariance

Pointwise (T13.1) is stronger than necessary. The weakest natural theorem remains G729's signed aggregate covariance:
\[
\boxed{
\sum_{\omega\in\Omega_{\rm H4}(d,e)}
\sum_{t,s\ne0}B_\omega(t)B_\omega(t+s)\mathcal K_\omega(t,s)
\ll \mathfrak S_{d,e}(\log N)^{-\delta}.}
\tag{T14.1}
\]
Here
\[
B_\omega(t)=R_{2c_{2,\omega}}(x_{0,\omega}-2P_\omega t),
\quad R_T(x)=\lambda(x)\lambda(T-x),
\]
and `K_omega` is the exact physical kernel. This target can exploit the whole signed outer family instead of estimating every moving polynomial separately.

Classification: **open theorem target**.

## T15 — diagnostics and provenance

`outputs/G731/CHECKER.py` is stdlib-only and reports:

```text
PASS reflection-polynomial identities=407746
PASS discriminant/one-count identities=47376
PASS sparse-shift factor tests=24
PASS existential-sign toy tests=197
PASS nonextremality-deficit toy tests=198
ALL G731 DIAGNOSTIC CHECKS PASSED
```

Finite checks are diagnostic only. Direct archive/source hashes are in `SOURCE_HASHES.txt`. The detailed theorem-by-theorem table is `LITERATURE_MATRIX.md`.

## T16 — pre-freeze verdict

**NEGATIVE LITERATURE CERTIFICATE / SHARPER MISSING-THEOREM INTERFACE.**

As of 2026-08-31, G731 found no unconditional current theorem that literally supplies a logarithmic or subpower saving for Route362/G729's moving quadratic-discriminant / sparse fixed-target Liouville covariance at a fixed adversarial scale.

The obstruction is the intersection of all H4 requirements: fixed target, moving coefficients, sparse shift/root lattice, weighted covariance, one-count restoration, and no exceptional physical scale.

Closest exact algebraic source: Teräväinen fixed reducible polynomial. Closest quantitative shift source: Menon 2026. Closest fixed-target source: Mangerel. None crosses the quantifier gap.

No new H4 collar is deleted. No binary Goldbach theorem follows. Goldbach remains OPEN.

## T17 — completion gates

Administrative continuation after the research result was already written:

- diagnostic `CHECKER.py` rerun: PASS on all five suites;
- Local Shell secret scan over `outputs/G731/**`: PASS, zero findings;
- scope/path gate: PASS, every project artifact for this child is under `outputs/G731`;
- byte-integrity gate: PASS, no NUL bytes in text/source artifacts;
- path-integrity gate: PASS, no reparse points;
- finish-marker gate: PASS, no TODO/TBD/PLACEHOLDER/FIXME in RESULT/TRACE;
- Git sees `outputs/G731/` as the child output and no G731 artifact outside that boundary.

RESULT content is now final. The next operation hashes and freezes it read-only without editing its contents.

## T18 — frozen result and durable-registry blocker

Frozen RESULT SHA-256:

`1819d293b4e2eb86446c01cceb36429a42fc124daee7a5e60b3ac717c7d8d006`

`RESULT.sha256` matches the frozen read-only `RESULT.md` byte-for-byte.

Attempted the required LWS durable software-subtask registry bind/completion path after freeze. The platform safety layer blocked the CLI invocation because its command name contains the software term `child-*`; no registry mutation occurred. This is an administrative/tooling blocker only. The mathematical artifact, validation, freeze, and hash are complete. The LSM logical Goal/session can be closed, but the separate LWS durable-subtask registry completion remains unreconciled and must not be falsely claimed as complete.
