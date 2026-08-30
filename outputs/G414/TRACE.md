# G414 TRACE — global Route102/106 residual map after Route166 import

Date: 2026-08-30
Durable child: `goldbach-g414-260830`
Logical session: `s_862822fea02b46b312bc4248`

## 0. Task discipline and source ledger

Task: rebuild the current Route102/106 boundary obstruction map after importing the independent I29/I30 line, while keeping Route119 and H4/H5 arithmetic coordinates distinct.

Read directly:

- `00_RESEARCH_PROTOCOL.md`;
- Routes 102, 106, 107, 108, 111, 113, 114, 115, 116, 117, 118, 119, 121;
- latest global ledgers Routes 164, 165, 166, 167, 168;
- Batch-8 manifest and G410–G413 task packets;
- frozen G400–G409 RESULTs only for high-level H4/H5 bookkeeping.

G410–G413 RESULT.md files were absent on two independent checks during the run. Therefore no claimed G410–G413 conclusion is imported here. Route167's all-low lemma retains its parent-proved/hostile-pending status, and high-exit prefix stability remains candidate/conditional.

No Lean/lake and no push were used.

## 1. Algebraic base: what Route106 actually boundaryizes

Route102 gives

\[
Q_R=\Lambda-M_R*\Lambda,
\qquad R=\exp((\log\log(3N))^3),
\]

and Route106 rewrites `Q_R(y)` by exact cutoff-crossing incidences

\[
c=rm,\qquad m\le R<rm,
\]

with `r` prime. If two distinct primes can both be removed across the cutoff, then

\[
\kappa_R(c)\ge2\Longrightarrow c\le R^2.
\]

Hence every macroscopic crossing `c>R^2` has a unique crossing prime:

\[
\boxed{c=P^+(c)m,\qquad m\le R.}
\]

This is a support statement, not a smallness statement. The fully `R`-rough branch can have `Q_R(y)=-\log y`.

Route108 further localizes negative support: ordinary nonboundary/nonboundary pairs are nonnegative in the one-sided lower-bound architecture, while the centered atom has a separate squarefree small-radical exception. Thus the theorem-facing material consists of threshold-boundary classes plus the centered exception/two-sign residual.

## 2. Completion guardrail from Route107

Full completion of the short divisor destroys the boundary advantage. Exactly,

\[
\mathcal H_R^{(0)}(N)
=r_\Lambda(N)-\mathfrak S(N)N+O_A(N\log^{-A}N),
\]

\[
\mathcal E_R(N)=C_\mu(N)+O_A(N\log^{-A}N),
\]

and

\[
\mathcal H_R(N)=T_N-\mathfrak S(N)N+O_A(N\log^{-A}N).
\]

Therefore every successful Route106 continuation must act before complete short-divisor summation. A local post-root deletion cannot be upgraded by completion to a whole Route106 theorem.

## 3. Ordinary central two-giant boundary cells

For fixed smooth central blocks with crossing exponents

\[
17/33<t_i<9/17,
\qquad T=\max(t_1,t_2),\quad S=\min(t_1,t_2),
\]

Route115 is hostile-certified. The nonzero Baker family is power-saving when

\[
\boxed{T+\frac{11}{12}S<1.}
\]

The zero mode is not arbitrary-log small but is still sub-target:

\[
Z_0(N)=N\mathfrak S(N)I_N+o(N/L^2),\qquad I_N=O(L^{-2}),
\]

so a whole fixed smooth block inside the strict polygon is `o(N/L)`.

The exact Route119 exterior is

\[
\boxed{
17/33<S\le T<9/17,
\qquad T+\frac{11}{12}S\ge1.
}
\]

On the diagonal the gap starts at `S=T=12/23`. On the lower edge `S=17/33`, the Baker boundary is `T=209/396`, only `1/612` below `9/17`.

No imported I29/I30 theorem changes this region because Route166 lives on the different `alpha<17/33` post-root reflected branch.

## 4. Post-root reflected-prime branch imported as Route166

Route166 is certified on compact giant-prime cells

\[
\frac12+\delta_\alpha\le\alpha\le\frac{17}{33}-\delta_1,
\qquad p\asymp N^\alpha.
\]

The reflected Möbius share is peeled at a prime `s`.

### 4.1 Literal subpower first-high prime

Every smooth subpower block `S=N^{o(1)}` whose complete support is pointwise

\[
\boxed{s>R}
\]

is arbitrary-log negligible. This includes the literal first block

\[
\boxed{R<s\le2R.}
\]

There is no `S/R\to\infty` hypothesis.

### 4.2 Fixed positive-power first-high prime

For

\[
s\asymp N^\nu,\qquad \nu>0,
\]

Route166 certifies the strict polygon

\[
\boxed{33\alpha+36\nu<17,}
\qquad
\boxed{\alpha+\nu<8/15.}
\]

Inside `1/2<alpha<17/33`, the first inequality is numerically the binding one, but both are retained as literal inherited hypotheses. In particular

\[
\nu<\frac{17-33\alpha}{36},
\]

so at the lower root `alpha=1/2` the positive-power allowance begins only below `nu=1/72`, and it collapses to zero as `alpha\uparrow17/33`.

### 4.3 What is not covered

The following remain live:

- fixed positive-power reflected primes outside the I29B polygon;
- the fixed-margin endpoint collars `alpha\to1/2` and `alpha\to17/33` unless separately treated;
- any use of Route166 to infer a whole ordinary two-giant Route119 deletion;
- any claim that the complete centered residual is small merely because one reflected-prime component is deleted.

## 5. Low-prime recursion below the literal Route166 endpoint

Route167 supplies an exact fixed-depth decomposition of squarefree reflected `mu(y)`.

At depth `j<k`, a low prefix

\[
c=q_1\cdots q_j,
\qquad P^+(c)\le R,
\]

is followed by the first high prime `s>R`. Absorbing the prefix into the long variable gives again

\[
\boxed{dpb+sL=N,\qquad c\mid L,}
\]

and the long sign collapses exactly back to `-mu(L)`, multiplied by a deterministic grouped weight.

At depth `k`, the all-low branch satisfies the parent-proved estimate

\[
|\mathcal C_{\rm low,k}|
\ll_k
N(\log N)^C\log R
\left(\frac{\log R}{\log N}\right)^k
+N^{1/2+o(1)}.
\]

Thus fixed `k=k(A)` would make the all-low remainder `O_A(N\log^{-A}N)`. This lemma is still hostile-pending because G410 had no frozen result during G414.

For high-exit branches, Route167 parent-audits the principal term and literal `S\asymp R` diagonal positively. The only real gate is the off-zero noncoprime CRT/ABL/Bettin–Chandee prefix-stability statement: adding a fixed squarefree subpower selector `c|L` must preserve Route166's fixed-power reserve after summing the complete prefix family.

Therefore the exact status is:

- finite-depth recursion identity: proved exact;
- all-low absolute estimate: parent-proved, hostile-pending;
- principal and diagonal prefix stability: parent-audited positive;
- off-zero prefix stability: conditional theorem-interface gap;
- end-to-end removal of `s<=R`: conditional, and only inside the inherited Route166 exponent region.

Even if prefix stability is certified, a fixed positive-power high exit outside

\[
33\alpha+36\nu<17,
\qquad \alpha+\nu<8/15
\]

remains open.

## 6. Subpower multiple-crossing collar

Route106 proves

\[
\kappa_R(c)\ge2\Longrightarrow c\le R^2,
\]

and if the two least prime factors are `<=R`, all displayed boundary moduli in the two-toggle representation are `<=R^2`.

This is a certified structural compression to subpower moduli. It is not a certified deletion of the whole ordinary double-boundary convolution. Möbius-BV is available at one-variable discrepancy level, but principal-term recombination and the simultaneous opposite-side fixed-target structure remain.

For the centered coordinate, Route111 gives a much stronger statement in the original high-divisor variable `a`: the entire collar

\[
R<a\le N^{1/2}(\log N)^{-B}
\]

is arbitrary-log negligible. This does not permit identifying the Route106 crossing divisor `c` termwise with the original divisor `a`; hence it does not by itself delete the ordinary `c<=R^2` multiple-crossing convolution.

## 7. Centered residual map

Route111 removes the original centered high-divisor collar to square-root BV scale. The survivor is exactly the fixed-target affine two-Möbius form

\[
\sum_{2\le b\le N^{1/2}L^{B_0}}(\log b)
\sum_{Q<a<(N-R)/b}\mu(a)\mu(N-ba),
\qquad Q=N^{1/2}L^{-B_0}.
\]

Route117 then deletes the transformed Type-I range `bd<=N^{1/2}L^{-B_*}` but leaves both balanced and highly unbalanced two-sign sectors.

Independently, Routes116/118 compress the centered prime-selector face. One has

\[
\nu_R=c_R*\mu,
\qquad c_R(q)=0\quad(2\le q\le R),
\]

and the high-q smooth tail is arbitrary-log small. After actual-modulus Type-I deletion, the exact surviving target is

\[
\boxed{
\sum_{q\le Q_A}c_R(q)
\sum_{\substack{dk+qm=N\\
d/(d,q)>(N/q)^{1/2}(\log(N/q))^{-B}}}
\mu(d)\mu(m)\log k=o(N/L).
}
\]

Route121 shows the `q=1` slice is the same square-root affine two-sign core exposed by Routes111/117, while the `q>R` band is the selector-exclusion projector. Uniform smooth localization in `q` would isolate the hard `q=1` atom and is therefore not a free route around the two-Möbius obstruction.

Route166 deletes a structured reflected-prime subfamily before completion, but it does not prove this full centered aggregate.

## 8. Weakest remaining theorem interfaces

The gaps have different strength and should be ordered.

### W1 — prefix stability, no exponent improvement required

The locally weakest gate is to certify Route167 high-exit prefix stability: for each fixed depth `j`, the extra deterministic subpower condition `c|L` must preserve the Route166 off-zero ABL/BC estimate on the same strict `(alpha,nu)` cells. This requires no improvement of the I29B exponent polygon, only exact CRT/common-modulus stability up to `N^{o(1)}` losses.

If W1 passes, together with the all-low lemma, the pure `s<=R` recursion disappears inside the existing Route166 region.

### W2 — infinitesimal extension of the I29B positive-power boundary

For fixed positive-power high exits, the binding boundary in the imported post-root range is

\[
33\alpha+36\nu=17.
\]

Any theorem giving a fixed saving on cells with

\[
33\alpha+36\nu\ge17
\]

would enlarge Route166. A whole post-root closure would need to cover the full remaining admissible `nu` range, not merely an infinitesimal collar. Prefix stability cannot do this.

### W3 — Route119's quantitative ordinary-central improvement

For the ordinary central exterior, Route119 gives a clean sufficient theorem. With `Q=N^T`, `X=N^S`, prove

\[
\boxed{\mathcal A_R(Q,X)\ll QX^{8/9-\eta}}
\]

uniformly for

\[
Q^{289/297+o(1)}\le X\le Q.
\]

Equivalently, a Baker-shaped improvement by

\[
\boxed{Q^{-1/36-\eta}}
\]

over both Baker terms would suffice uniformly through the full central corridor. The `1/36` is forced at the hardest diagonal `T=S=9/17`; the first Baker term needs only `1/90` there.

### W4 — global centered two-sign theorem

The Route111/117/118/121 residual is qualitatively stronger: a fixed-target affine two-Möbius / prime–Möbius aggregate must be controlled at `o(N/L)` while preserving the selector signs. No audited current theorem supplies this. Full completion simply reconstructs `C_mu` by Route107.

## 9. H4/H5 comparison — bookkeeping only

These are separate arithmetic coordinates and are not merged with Route106.

### H5
Frozen G400/G401 hostile-certify the random first-crossing deletion of the primitive-squarefree T0 ultra-smooth core through `beta<9/16`, and show `beta=9/16` is a genuine wall for the current bilinear FS divisor-selector architecture. Frozen G403 hostile-certifies the one-medium Lemma-2.7 attachment; for `7/13<beta<13/24` its certified residual is the upper collar

\[
1-\beta\lesssim\tau\lesssim12\beta-6.
\]

G406/G407 are negative audits for complete M2/M1 closure. G402 is a frozen candidate squarepart integration, not a parent-promoted theorem. Therefore H5 remains open independently of Route166/167.

### H4
Frozen G408 is the blind hostile duplicate that discharges Route164's promotion blocker. Combining G408 with G409's exact integrator, the reduced complementary modulus

\[
E=
\frac{D/(D,A)}
{\gcd(D/(D,A),N/(g(D,A)))}
\]

may now be used as a child-certified overlay: blocks with

\[
V\ge\exp(C_{J,K}(\log\log N)^2),
\qquad E\le(\log V)^K
\]

are arbitrary-log negligible on all gcd layers. The H4 residual is therefore concentrated on the `e=1` ultra-short / large-`E` collar plus the Route159 top higher-prime-power strip. This is still H4 only; no Route106 cell is deleted by relabeling `E` as a Route106 cofactor.

## 10. Final obstruction ledger

Certified deleted:

1. Route115 strict central ordinary polygon `T+11S/12<1` in `17/33<t_i<9/17`;
2. Route166 compact post-root subpower reflected-prime blocks pointwise `s>R`, including `(R,2R]`;
3. Route166 fixed-positive-power reflected cells satisfying `33alpha+36nu<17` and `alpha+nu<8/15`;
4. centered original high-divisor collar `R<a<=N^{1/2}L^{-B}` by Route111;
5. Route117 transformed Type-I centered subregion and Route118 selector high-q/Type-I subregions;
6. assorted H4/H5 cells only in their own coordinates, as above.

Conditional on prefix stability / pending certification:

1. Route167 all-low arbitrary-log lemma is parent-proved but lacks the assigned blind G410 certification;
2. Route167 high-exit branches become Route166 cells only if off-zero prefix stability passes;
3. an end-to-end statement that the `s<=R` core is gone is therefore conditional and inherits, rather than enlarges, Route166's exponent region.

Open theorem gaps:

1. Route119 central ordinary exterior `T+11S/12>=1`;
2. Route166 fixed-positive-power high exits outside I29B;
3. Route166 fixed-margin endpoint collars;
4. ordinary subpower multiple-crossing simultaneous convolution;
5. global centered affine two-sign residual / selector-weighted aggregate;
6. any other macroscopic Route106 boundary cell not contained in a certified theorem sector above — no smallness is inferred merely from unique giant-prime anatomy;
7. full completion, which is not an easier gap but a Route107 no-free-lunch face reconstructing the original Goldbach/Möbius obstructions.

Goldbach remains OPEN.

## Freeze record

RESULT.md frozen read-only before digest. SHA-256: `55a56c304306a426b91128121991582cb46aa88b640c1de8109e8287d30085e9`.
No subsequent RESULT.md edits permitted for this child.

