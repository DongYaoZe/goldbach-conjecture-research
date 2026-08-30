# G320 TRACE — adversarial strength audit of post-wave lemmas

Date: 2026-08-30
Durable child: `goldbach-g320-260830`
Logical session: `s_a61a077f99f3f3ef04fa22cf`
Session run: `r_749fa0fc28c2cf6ae3199d32`
Role: research / adversarial theorem-interface audit

## 0. Scope and discipline

Task packet: `tasks/G320.md`.

Write scope: only `outputs/G320/`.

Constraints observed:
- fixed even target `N` is preserved throughout;
- no Lean/lake command;
- no push;
- signs are preserved in the reductions below;
- no ordinary q/b localization is used as a proof of a positive estimate; localization is used only adversarially to test whether a proposed *uniform theorem interface* secretly contains the known hard atom;
- no positive Cauchy/BDH shortcut is used;
- Goldbach remains OPEN.

The project protocol normally asks for shared `audit/ACTIVITY.jsonl` writes, but the child-specific instruction is stricter: only `outputs/G320` may be written. This TRACE is therefore the child activity record.

## 1. Durable setup

Fresh Goal-mode Local Shell logical session:
- session id `s_a61a077f99f3f3ef04fa22cf`;
- active run `r_749fa0fc28c2cf6ae3199d32`.

Bound by

```powershell
$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g320-260830 --session-id s_a61a077f99f3f3ef04fa22cf
```

which exited 0.

## 2. Sources read independently

Project protocol/task:
- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- `tasks/G320.md`, SHA-256 `33c7bad5bd9af85a09fc56b9c02e77d5f5f8fa63d94280f1b7c660ef54469461`.

Current parent synthesis read directly:
- Route116 `b0715d4554c9390c11117c47ca9dffd92c1b09c20881475ea467eb0667e0a952`;
- Route117 `0327a2ba1c239a9c366b7a7ac6196fef4e1876c20faaa404df8a2d26930dd3ba`;
- Route118 `39d2753d51674a508fdf45cc87417fda1809d127184a74589e9663020730401f`;
- Route119 `d20b7d6c0dfafcbcbbeb285f734bd74c3c602e5f18084d1fae110e4fdaf24a0b`;
- Route120 `4e124cda8b9f536865a03ce3a7473cde5c3a21186038a15dda09d4158110d9df`;
- Route121 `821b316fb705ba603c24aab7bad33fd54ee7635d54fbe5ac47df1e783866e871`;
- Route122 `1370455d5a8841fde8fab1c2cb4c6e11b13185162fd34378752960187f20c801`;
- Route123 `886205a38774b78ec871b44ec6845b7a1b0bdcac74ce241198131638ce5d2bd1`;
- Route124 `25ca3e517d1f468bf5cf06bcbcd96cddb27cc33144ee78189a5ab29bb0aacdc5`;
- Route125 `253e672a8b5a6ae0e1438fc463d95e5b33b93ecb5b01f29f864a10111de717bb`;
- Route126 `41caade004bc47cdfbe41436e2476382cc5d2db4f47a066aac678aaab6f59229`.

Primary project results read directly:
- G252 / Route123 primary: SHA-256 `a6f1f2af90f14b892e21adeeda7cf2adf66180cf2464b7ed697369a13c6651ab`;
- G279 / Route124 primary: SHA-256 `551181be54df5085c4c46b2b0a8ddba565da002758a5a8d2269091bc5e94a4c5`;
- G273 / Route125 primary: SHA-256 `6e47c34a14127c43a3f0d023108880eb133b7a29092229742ca9f9821a011e61`.

External primary sources independently inspected where the current positive-region theorem interface matters:

1. Bettin--Chandee, *Trilinear forms with Kloosterman fractions*, arXiv:1502.00769, cached primary source `literature/bettin_chandee_1502.00769_source`.
   - Theorem 1 (`thm:boundTri`, printed pp.2--3): arbitrary complex coefficients on dyadic `a,m,n`, condition `(m,n)=1`, nonzero phase `vartheta`, and the stated two-term trilinear Kloosterman-fraction bound.
   - Remark 1: controlled smooth phase perturbations retain the same bound with the explicit conductor modification.
   - No target average is part of the theorem.

2. Thomas Wright, arXiv:2604.25177v2, cached primary TeX `literature/wright_2604.25177/b-c_with_fixed_R_4.tex`, SHA-256 `c6a06c2815985f94bb9eafdac9cd02242aced193cf3dd6fa7073bd679db28d7f`.
   - Theorem 2.1 / label `BCimprovement`: arbitrary dyadic coefficient sequences, `(m,nR)=1`, `M << N^2`, polynomially bounded fixed denominator factor `R`, nonzero phase, and the five-term asymmetric estimate.
   - The source explicitly states that `R=1` is Bettin--Chandee equation (7.2).
   - Again, there is no Goldbach-target averaging variable.

No external theorem is used to prove the new G320 implication/no-go lemmas; the two primary sources above are audited to verify that Routes124--125 are genuinely fixed-target positive regions and to pin down their current range. Thus there is no hidden primitive/nonprimitive AP-residue or target-averaging hypothesis in the G320 reductions.

## 3. The common hard objects

Write `L=log N`. Route118 has selector support

\[
q=1\quad\text{or}\quad R<q\le Q_A,
\qquad Q_A=\exp(O_A((\log\log N)^4))=N^{o(1)},
\]
with `c_R(q)=0` for `2<=q<=R`.

Its post-Type-I q-kernel is

\[
K_q(N):=
\sum_{dk+qm=N\atop d/(d,q)>\sqrt{N/q}/(\log(N/q))^B}
\mu(d)\mu(m)\log k.
\]

The exact H3 candidate is the *one fixed signed vector*

\[
\mathcal H_3(N)=\sum_q c_R(q)K_q(N).
\]

The q=1 hard atom is

\[
K_1(N)=
\sum_{dk+m=N\atop d>N^{1/2}L^{-B}}
\mu(d)\mu(m)\log k.
\]

The Route111/H1 block model is

\[
\mathcal C_{A,B,Y}(N)
=\sum_{ab+y=N}\mu(a)\mu(y)(\log b)W_A(a)W_B(b)W_Y(y).
\]

The full unlocalized H1 sum recombines exactly by `Lambda=mu*log`:

\[
\boxed{
\sum_{ab+y=N}\mu(a)\mu(y)\log b
=\sum_{x+y=N}\Lambda(x)\mu(y).
}
\tag{G320.1}
\]

This is the fixed-target prime--Möbius face.

## 4. Adversarial atom-span criterion

### Lemma G320-A — localization-span criterion

Let an exact coefficient vector `a(q)` be supported on `{1} union E`, and let a proposed theorem bound

\[
\sum_q a(q)W(q)K_q
\]

uniformly for all multipliers `W` in some class `mathcal W`. If the linear span of the restricted vectors `a(q)W(q)` contains `delta_{q=1}`, then the proposed theorem already bounds `K_1` at the same theorem scale (up to the corresponding finite linear-combination constant).

Proof: take the same linear combination of the asserted estimates. No analysis is involved.

For `a=c_R`, Route121's support gap makes the condition extremely cheap: any one ordinary smooth multiplicative cutoff with

\[
W(1)=1,\qquad W(q)=0\quad(q>R)
\]
selects only q=1 on the actual support, because `c_R(q)=0` for `2<=q<=R`.

Therefore:

> H3 is genuinely weaker only while it remains a theorem for the one exact signed `c_R` vector (or an equally non-localization-stable one-dimensional family). Ordinary q-localizer uniformity upgrades it to the hard q=1 theorem immediately.

No q-family count is paid in this reduction: one cutoff suffices. The correction family has cardinality at most `Q_A=N^{o(1)}`, but the adversarial reduction does not sum absolute values over it.

## 5. q=1 plus k=2 gives the fixed-target two-Möbius diagnostic

If the q=1 theorem is additionally stable under an ordinary k-localizer selecting the single integer `k=2`, then for even `N=2M` the hard slice is

\[
(\log2)
\sum_{N^{1/2}L^{-B}<d<M}
\mu(d)\mu(2M-2d).
\]

Since for every integer `r`,

\[
\mu(2r)=-\mu(r)1_{r\text{ odd}},
\]
this is exactly

\[
\boxed{
-(\log2)
\sum_{N^{1/2}L^{-B}<d<M}
\mu(d)\mu(M-d)1_{M-d\text{ odd}}.
}
\tag{G320.2}
\]

This is the parity-restricted fixed-target additive two-Möbius / Chowla-type atom repeatedly identified by Route121/126. It has length `Theta(N)`; closure requires an `o(N/L)` bound, i.e. genuine logarithmic cancellation, not a family-count artifact.

Thus a theorem class simultaneously stable under ordinary q and k localization is unambiguously hard.

## 6. Route123 audit: derivative-only targets are genuinely weaker

Route123/G252 defines

\[
D_R(y)=\sum_{q\mid y}c_R(q)\mu(y/q)\log q
\]
and proves

\[
s_R(y)\le R\implies D_R(y)=0,
\qquad
D_R(y)\ne0\implies R<s_R(y)\le R^2.
\]

The theorem-facing derivative correlation is

\[
\mathcal B_1(N)=\sum_{dk<N}\mu(d)\log k\,D_R(N-dk)
=\sum_{x+y=N}\Lambda(x)D_R(y).
\tag{G320.3}
\]

The proposed missing estimate is `B_1(N)=o(N)`, because it would appear with an extra `1/L` in a legitimate first-order deformation.

### Lemma G320-B — positive log moments cannot synthesize q=1

For every integer `j>=1`, define the q-coefficient

\[
a_j(q)=c_R(q)(\log q)^j.
\]
Then

\[
a_j(1)=0.
\]
Hence every linear combination of positive log-moment vectors also has q=1 coefficient zero. It cannot equal, or uniformly approximate at q=1, the zeroth vector `c_R`, for which `c_R(1)=1`.

Consequences:

1. The exact Route123 target `B_1=o(N)` does **not** contain the q=1 atom under ordinary multiplicative q-localization; multiplying a zero q=1 coefficient by any localizer still gives zero.
2. Even a finite hierarchy `B_j`, `j>=1`, cannot algebraically reconstruct H3's zeroth-order coefficient. Any derivative-only closure argument must obtain the q=1 mass from a zeroth-order anchor/remainder or another genuinely nonlocal step.
3. If a proposed smoothing theorem is enlarged to a multiplier class that also contains the zeroth vector `c_R` and is ordinary-q-localization stable, Lemma G320-A applies and the hard q=1 theorem reappears.

Thus Route123's exact boundary lemma and the isolated target `B_1=o(N)` are **genuinely weaker** than a localization-uniform H3 theorem. They are still fixed-target boundary correlations, but no exact reduction from them to (G320.2) was found.

A theorem uniform under arbitrary *fiber* weights on the boundary could of course become much stronger, but that extra uniformity is neither present nor needed in Route123.

## 7. Route124 audit: the current polygon is safe; boxwise closure hits b=2

Route124 proves a complete dyadic deletion for

\[
A=N^\alpha,\quad Y=N^\gamma,\quad\alpha\ge1/2,
\qquad 11\alpha+2\gamma<6
\]
with fixed margin. The binding current term is

\[
N^{1/4}A^{11/8}Y^{1/4}N^{o(1)}.
\]

The b=2 atom has `B=O(1)` and `AB asy N`, hence

\[
\alpha=1+o(1).
\]
On a central interval of `a`, the reflected variable `y=N-2a` is also macroscopic, so `gamma=1+o(1)`. Therefore the Route124 inequality is not merely narrowly missed:

\[
11\alpha+2\gamma=13+o(1),
\]
while the theorem boundary is 6. Even taking a tiny reflected endpoint `gamma=0` leaves `11>6`.

So the **proved Route124 polygon is safely separated by a fixed power gap from b=2**.

However, suppose one strengthens Route124 to a smooth/dyadic *boxwise* theorem covering every remaining H1 box at `o(N/L)` while retaining ordinary b-localization. A smooth cutoff supported in `(3/2,5/2)` selects exactly the integer `b=2`. The claimed box theorem then yields (G320.2) (with the corresponding a/y smooth weights). Thus:

\[
\boxed{
\text{localization-stable Route124 closure of all H1 boxes}
\Longrightarrow
\text{fixed-target two-Möbius atom bound}.}
\tag{G320.4}
\]

Summing all H1 boxes without b-localization would instead reassemble (G320.1), the fixed-target prime--Möbius face. Therefore a nonlocal global extension could be weaker than the boxwise version, but the natural "same theorem for every box" upgrade is Chowla/prime--Möbius strength.

## 8. Route125 audit: off-zero central progress is safe; full localized completion is hard

Route125 log-lifts exactly (for `y>1`)

\[
\mu(y)=-\frac1{\log y}
\sum_{mf=y}(\mu*\mu)(m)\log f.
\]
After dyadic partition, gcd extraction and Poisson in f, G273 proves only the nonzero-frequency part in the BC region. With

\[
A=N^\alpha,\qquad M=N^\beta,
\]
its exponents are

\[
E_1=\frac7{10}(\alpha+\beta)
+\frac14\max(\alpha,\beta)+\frac3{20},
\]

\[
E_2=\frac78(\alpha+\beta)
+\frac18\max(\alpha,\beta).
\]

At the central root `alpha=beta=1/2`, the off-zero bound is `N^{39/40+o(1)}`. At `alpha=1/2`, the first failure is `beta=10/19`.

For the b=2 atom, however, `A asy N`, so `alpha=1`. If the reflected share is macroscopic, `MF asy N` and `beta>=0`. Then

\[
E_1=\frac{11}{10}+\frac7{10}\beta>1,
\]
while

\[
E_2=1+\frac78\beta\ge1.
\]

Thus **the present Route125 off-zero theorem is again separated from b=2 by a fixed exponent obstruction**. It does not secretly estimate the hard atom.

The log-lift identity is exact, though. Therefore if a future theorem controls:
- all Poisson modes, including h=0;
- all M/F dyadic boxes needed to reassemble y;
- all remaining A/B H1 boxes;

then summing the lifted decomposition returns H1 exactly, hence (G320.1). If this strengthened theorem is also stable under ordinary b-localization, the b=2 specialization gives (G320.2).

So:

\[
\boxed{
\text{full localization-stable Route125 completion}
\Longrightarrow
\text{prime--Möbius and b=2 two-Möbius hard estimates}.}
\tag{G320.5}
\]

By contrast, a theorem only for the current h!=0 projection, or only for the missing h=0 mode in the already-central `alpha~1/2` region, does not by itself imply the atom.

## 9. H3 audit: exact one-vector theorem versus forbidden uniformities

The exact nonlocal target

\[
\mathcal H_3(N)=\sum_q c_R(q)K_q(N)=o(N/L)
\tag{G320.6}
\]
with **no multiplier uniformity** is a genuinely weaker theorem interface in the precise linear-algebra sense: one estimate for one signed vector does not give an estimate for an individual coordinate. Route121 also shows the correction band lives on different selector-excluded additive shares, so cross-share cancellation is not algebraically impossible.

What destroys this weakness:

1. ordinary q-localizer uniformity: one support-gap cutoff gives q=1;
2. positive q-L2/BDH energy: positivity contains `|K_1|^2` and thus controls q=1 separately;
3. a multiplier class whose linear span contains the q=1 atom;
4. after any of the above, ordinary k-localizer stability: k=2 gives (G320.2).

The safe H3 theorem should therefore be stated almost maximally narrowly: the one exact signed `c_R` aggregate (or another explicitly fixed nonlocal coefficient vector), with fixed N and no promise of stability under q-cell extraction.

The same logic applies in Route111 slope coordinates. A theorem for the one exact sum over b can be weaker; a theorem uniform under ordinary b cutoffs includes b=2.

## 10. Binary Goldbach asymptotic audit

The minimal coefficient-specific lemmas above do **not** directly imply the weighted binary Goldbach asymptotic

\[
\sum_{x+y=N}\Lambda(x)\Lambda(y)
\]
by any specialization found here.

What they do imply when over-strengthened is the fixed-target prime--Möbius convolution (G320.1), and under additional b/k localization the fixed-target two-Möbius atom (G320.2).

A still more generic theorem that were uniform under replacing the reflected Möbius coefficient by an arbitrary arithmetic sequence including `Lambda` could of course contain the binary Goldbach convolution as a coefficient specialization. But that coefficient-uniform strengthening is **not required** by Routes123--125 or H3 and should not be bundled into a minimal future theorem statement.

This distinction is important: "Goldbach-strength" in the project-reduction sense does not justify claiming a formal implication to the full binary Goldbach asymptotic unless the coefficient class actually contains the prime weight.

## 11. Quantitative/family-count ledger

- Route118/H3 q support: one atom q=1 plus `R<q<=Q_A`, with `Q_A=N^{o(1)}`; ordinary q localization isolates q=1 with one cutoff, so no q-family count is lost in the adversarial reduction.
- q=1 hard d-length after BV collar: `d>N^{1/2}L^{-B}` and for k=2 `d<N/2`, hence a macroscopic `Theta(N)` interval. Required bound is `o(N/L)`.
- Route123 derivative target: `B_1=o(N)` because the legal first-order deformation has prefactor `1/L`; support lies only on `R<s_R(y)<=R^2`. Positive log-moment coefficient at q=1 is exactly zero.
- Route124 current bound: dominant exponent `1/4+11alpha/8+gamma/4`; success iff `11alpha+2gamma<6` with margin. b=2 has `alpha=1+o(1)` and is outside even when `gamma=0`.
- Route125 current nonzero exponents: E1/E2 above. b=2 has alpha=1 and gives E1>1, E2>=1 for every beta>=0; current theorem cannot reach it.
- H1 full recombination has no hidden dyadic-family power loss: only polylogarithmically many standard boxes, while any power saving sums safely. The hard b=2 specialization is a single cell, so no family count can hide its difficulty.

## 12. Finite exact checker

Created and ran `outputs/G320/strength_audit_check.py`; output is in `strength_audit_check.txt`.

Finite checks performed:
- for `R=5,7,10,12,30`, verified `c_R(q)=0` for every `2<=q<=R` and that a below-gap localizer sees only q=1;
- verified `c_R(1)log1=0`;
- for `y<4000`, verified the direct divisor definition of `D_R(y)` vanishes on `s_R(y)<=R` and no nonzero value occurs with `s_R(y)>R^2`;
- for even `N<80`, verified exact H1 recombination (G320.1);
- for even `N<100`, verified the b=2 parity identity (G320.2).

The checker is evidence only; the proofs above are exact algebraic arguments.

## 13. Working verdict

The post-wave proposals split into two qualitatively different classes.

**Genuinely weaker as stated:**
- Route123's exact derivative boundary target `B_1=o(N)`;
- H3's one exact nonlocal signed `c_R` aggregate with no localization promise;
- Route124's current strict endpoint polygon;
- Route125's current central h!=0 region.

**Secretly hard if upgraded in the natural localization-stable way to full closure:**
- H3 plus ordinary q localization -> q=1 prime--Möbius / affine two-sign core;
- H3 plus q and k localization -> parity-restricted fixed-target two-Möbius atom;
- Route124 boxwise extension covering all H1 -> b=2 atom;
- Route125 full-mode/full-box extension with b localization -> b=2 atom, while full unlocalized reassembly gives prime--Möbius;
- any Route123 derivative family enlarged to include zeroth q mass and ordinary q localization -> same H3 atom criterion.

The most reusable new guardrail is the q=1 coefficient test: positive log derivatives all vanish at q=1, while the zeroth selector coefficient equals one. Derivative-only boundary lemmas cannot linearly absorb the hard atom; any claimed closure must identify where that zeroth mass went.

Goldbach remains OPEN.

## 14. Final freeze and scope audit

Finalization evidence after the substantive RESULT readback:

- `RESULT.md` was frozen read-only and was not edited after freezing.
- Frozen RESULT SHA-256: `59e5038ae9ac3add708894e7e30a30835ebaf36f326725dc217075cc23c0d55e`.
- `RESULT.sha256` stores the same digest.
- Pre-freeze `git diff --check -- outputs/G320` passed.
- Final child-owned file set is exactly: `RESULT.md`, `RESULT.sha256`, `TRACE.md`, `strength_audit_check.py`, `strength_audit_check.txt`.
- The finite checker passed all four advertised exact tests; its readable output is preserved in `strength_audit_check.txt`.
- Secret scan over `outputs/G320` returned no findings.
- Pre-write workspace status already contained many unrelated concurrent project changes and `outputs/G320` did not exist. Local Shell mutation calls attributable to this logical session in the Goldbach workspace created or updated only paths under `outputs/G320`; required LWS bind/completion bookkeeping occurs in the separate LWS repository/durable registry by explicit user instruction.
- No Lean/lake command and no push were used.

The frozen RESULT is ready for durable completion reference `sha256:59e5038ae9ac3add708894e7e30a30835ebaf36f326725dc217075cc23c0d55e`.
