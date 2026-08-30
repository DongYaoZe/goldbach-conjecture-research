# G287 TRACE — localization/no-free-lunch duplicate

Date: 2026-08-30
Durable child: `goldbach-g287-260830`
Logical session: `s_01da52aef7e1b159bf9348eb`
Session run: `r_25fb41fa8ced0addf725d5cf`
Role: adversarial independent duplicate of G286. **G286 RESULT/TRACE was not read.**

## 0. Scope and sources read

Read directly:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G287.md`;
- `tasks/BATCH_1_G259_G290_MANIFEST.md` (confirmed G286/G287 are independent duplicates);
- `synthesis/PARENT_ROUTE_111_centered_Mobius_BV_square_root_collar.md`;
- `synthesis/PARENT_ROUTE_116_centered_nonboundary_prime_selector_candidate.md`;
- `synthesis/PARENT_ROUTE_117_affine_two_Mobius_TypeII_core.md`;
- `synthesis/PARENT_ROUTE_118_selector_compression_and_two_sign_TypeII_target.md`;
- `synthesis/PARENT_ROUTE_120_selector_zero_moment_but_first_log_moment_revives.md`;
- `synthesis/PARENT_ROUTE_121_q1_selector_projection_and_centered_core_unification.md`;
- `synthesis/PARENT_ROUTE_122_quantitative_polynomial_uniformity_near_miss.md`;
- older `outputs/G116`, `G117`, `G118`, `G120`, `G121`, `G122` RESULTS while locating the canonical synthesis notes.

No external theorem is needed for the G287 no-go statements below. They are algebraic consequences of the cited exact project identities. Therefore no external primary theorem is imported or re-certified here.

No Lean/lake command was run. No push was performed.

## 1. Exact selector support and the atom

Use the Route118 coefficient

\[
c_R(q)=1_{P^+(q)\le R}\sum_{s\mid q,\ s\le R}\mu(s),
\qquad
R=\exp((\log\log(3N))^3).
\]

For `2<=q<=R`, every divisor `s|q` satisfies `s<=R`, and `P^+(q)<=R`, so

\[
c_R(q)=\sum_{s\mid q}\mu(s)=0.
\]

Also `c_R(1)=1`. Hence the actual support has the exact gap

\[
\boxed{\operatorname{supp}(c_R)\subset \{1\}\cup(R,\infty).}
\tag{T1}
\]

After the high-q tail truncation of Route118 one may replace the upper half-line by `(R,Q_A]`, where

\[
Q_A=R\exp(C_A\log(2R)\log\log N)
=\exp(O_A((\log\log N)^4))=N^{o(1)}.
\tag{T2}
\]

This gap is the source of the strongest no-free-lunch statement.

## 2. A one-function support-gap atomizer

Choose a fixed `C^\infty` function `psi:[0,\infty)->[0,1]` such that

\[
\psi(t)=1\ (0\le t\le 1/2),\qquad
\psi(t)=0\ (t\ge1).
\]

Set

\[
w_R(q)=\psi(q/R).
\]

For sufficiently large `R`, `w_R(1)=1`; for `q>R`, `w_R(q)=0`. Values on `2<=q<=R` are irrelevant because `c_R(q)=0`. Therefore for **every** family of complex numbers `T_q`, exactly

\[
\boxed{
\sum_q c_R(q)w_R(q)T_q=T_1.
}
\tag{T3}
\]

The same can be done in multiplicative/Mellin coordinates: choose fixed smooth `Psi` with `Psi(0)=1` and `Psi(t)=0` for `t>=1`, and put

\[
\widetilde w_R(q)=\Psi(\log q/\log R).
\]

Again the localized sum equals `T_1` exactly on `supp(c_R)`.

Thus any theorem uniform under a standard smooth `q`-localizer class containing either scaled cutoff is automatically a theorem for the singleton atom `q=1`. There is **no** `R`, `log R`, dyadic-count, Mellin-transform, or coefficient-norm loss in this extraction.

## 3. General multiplier-span lemma

Let `S={1}\cup S_+` with `S_+\subset(R,\infty)`, let `c_1=1`, and let `W` be a multiplier class on `S`. Suppose there are `w_1,...,w_J in W` and scalars `alpha_j` such that

\[
\sum_{j=1}^J\alpha_jw_j(q)=1_{q=1}\quad(q\in S),
\]
with

\[
\sum_j|\alpha_j|\le C.
\]

If a theorem asserts, uniformly for all `w in W`,

\[
\left|\sum_{q\in S}c_qw(q)T_q\right|\le E(N),
\]
then by linearity

\[
\boxed{|T_1|\le C E(N).}
\tag{T4}
\]

For the support-gap atomizer above, `J=1,C=1`. This is the reusable algebraic no-free-lunch interface.

## 4. Apply the atomizer to Route118/121

Before Type-I deletion,

\[
S_q(N)=\sum_{m<N/q}\mu(m)\Lambda(N-qm),
\]
so a per-modulus or localization-stable theorem at target `o(N/log N)` includes

\[
\boxed{S_1(N)=\sum_{m<N}\mu(m)\Lambda(N-m)=o(N/\log N).}
\tag{T5}
\]

This is already a fixed-target reflected prime/Möbius correlation. No averaging over `N` is present.

After expanding `Lambda=mu*log` and deleting the actual-modulus Type-I range, the `q=1` hard atom is, up to the already-negligible endpoint collar,

\[
\boxed{
T_1^{>}(N)=
\sum_{\substack{dk+y=N\\y>R\\d>Q}}
\mu(d)\mu(y)\log k,
\qquad
Q=N^{1/2}(\log N)^{-B}.
}
\tag{T6}
\]

Thus any smooth/dyadic/Mellin `q` theorem which is genuinely stable under ordinary localization and supplies `o(N/log N)` for the Route118 survivor also supplies that same bound for (T6).

A theorem only for the **single fixed signed aggregate** with multiplier exactly `w(q)=1`, or exactly the selector coefficient `c_R(q)`, is not covered by this no-go. Cross-share cancellation between `q=1` and `q>R` may still occur globally.

## 5. Same-share selector projection: rough retained shares have no q>1 partner

Let

\[
y=N-dk>0.
\]
If `c_R(q)\ne0` and `q>1`, then

\[
P^+(q)\le R,\qquad \operatorname{rad}(q)>R.
\]
If `q|y`, then `rad(q)|s_R(y)`. Consequently

\[
\boxed{
s_R(y)\le R\Longrightarrow
c_R(q)=0\ \text{for every }q>1\text{ dividing }y.
}
\tag{T7}
\]

Hence on every selector-retained additive share,

\[
\sum_{q|y}c_R(q)\mu(y/q)=\mu(y).
\tag{T8}
\]

In particular every `R`-rough share `P^-(y)>R` has `s_R(y)=1` and is retained. The correction band cannot cancel its `q=1` coefficient at the same share. Any cancellation of the whole signed aggregate must therefore be **cross-share**, pairing retained q=1 mass with q>R contributions supported on selector-excluded shares.

This does not prove that such global cross-share cancellation is impossible. It only forbids treating the q>R band as a same-share cancellation reservoir for the hard retained support.

## 6. Fixed k=2 countertest after q=1 localization

Suppose, in addition to q-localization, a theorem is stable under a sufficiently fine `k` multiplier class that contains the singleton `k=2` (or linearly spans it with bounded coefficient norm). The `k=2` slice of (T6) is exactly

\[
K_2(N)
=(\log2)
\sum_{\substack{Q<d<(N-R)/2}}
\mu(d)\mu(N-2d).
\tag{T9}
\]

For even `N`, put `M=N/2` and `r=M-d`. The exact identity

\[
\mu(2r)=-\mu(r)1_{r\text{ odd}}
\]
turns (T9) into

\[
\boxed{
K_2(N)=-(\log2)
\sum_{\substack{Q<d<M-R/2}}
\mu(d)\mu(M-d)1_{M-d\text{ odd}}.
}
\tag{T10}
\]

This is a pointwise fixed-even-target additive two-Möbius correlation. The required theorem scale is

\[
\boxed{K_2(N)=o(N/\log N)\quad\text{for every sufficiently large even }N.}
\tag{T11}
\]

There is no target averaging variable. The only average is the internal `d` sum, with the second sign evaluated at the reflected point `M-d`.

Taking absolute values gives

\[
|K_2(N)|\le (\log2)\,(N/2)=O(N),
\]
and raw Cauchy gives the same `O(N)` scale. Both miss the target by a factor comparable to `log N`. Therefore termwise absolute values/Cauchy are quantitatively insufficient for this slice.

Caveat: a **coarse** dyadic partition in `k` alone need not isolate `k=2` (for example `[2,4)` contains 2 and 3). The no-go applies when the theorem promises short/smooth/cumulative localization rich enough to span the `k=2` atom. The q atom is stronger because the support gap isolates it using an ordinary macroscopic smooth cutoff.

## 7. Fixed m=2 countertest in the transformed Route117 coordinate

Route117's certified transformed survivor is

\[
-\!\!\sum_{\substack{b\ge2,d\ge1,m\ge2\\dm>Q_0,\ bd>Q_*\\bdm<N-R}}
(\log b)\mu(d)\mu(N-bdm)
+O_A(N\log^{-A-1}N),
\tag{T12}
\]
where

\[
Q_0=N^{1/2}(\log N)^{-B_0},
\qquad
Q_*=N^{1/2}(\log N)^{-B_*(A)}.
\]

The exact `m=2` slice is

\[
\boxed{
U_2(N)=
-\!\!\sum_{\substack{b\ge2,d\ge1\\2d>Q_0,\ bd>Q_*\\2bd<N-R}}
(\log b)\mu(d)\mu(N-2bd).
}
\tag{T13}
\]

This is compatible with `bd` of order `N`; it is maximally unbalanced in the `(bd,m)` variables. Therefore a theorem covering only balanced Type-II boxes does not cover the full certified residual.

Regroup `x=bd`. Since the `b=1` term has `log1=0`, define

\[
F_{Q_0/2}(x):=
\sum_{\substack{d|x\\d>Q_0/2}}
\mu(d)\log(x/d).
\]
Then (T13) becomes exactly

\[
\boxed{
U_2(N)=
-\sum_{\substack{Q_*<x<(N-R)/2}}
F_{Q_0/2}(x)\mu(N-2x).
}
\tag{T14}
\]

Without the high-divisor truncation the divisor sum would reassemble to `Lambda(x)`. Thus the fixed-m slice is a reflected Möbius correlation against a truncated prime-detector coefficient, not a negligible endpoint artifact.

Any theorem for (T12) that is stable under localization in `m` down to a singleton must therefore prove `U_2(N)=o(N/log N)` (or the corresponding arbitrary-log bound) for every fixed even target `N`.

## 8. L1/L2/per-modulus no-free-lunch ledger

Let

\[
A_q:=c_R(q)T_q,
\qquad c_R(1)=1.
\]
Then:

1. **Per-modulus/supremum:** `sup_q |A_q|<=E` implies `|T_1|<=E`.
2. **Unnormalized L1:** `sum_q |A_q|<=E` implies `|T_1|<=E`.
3. **Unnormalized L2:** `(sum_q|A_q|^2)^{1/2}<=E` implies `|T_1|<=E`.
4. **Dyadic q theorem valid at Q=1:** the integer block `1<=q<2` is the atom, so it implies the q=1 bound directly.
5. **Smooth or Mellin localization stable under the support-gap cutoff:** (T3) gives q=1 with no loss.

A normalized Lp average over `M` supported moduli behaves differently:

\[
\left(\frac1M\sum_q|A_q|^p\right)^{1/p}\le E
\quad\Longrightarrow\quad
|T_1|\le M^{1/p}E.
\tag{T15}
\]

Using only the Route118 truncation gives the crude cardinality bound

\[
M\le Q_A=\exp(O_A((\log\log N)^4)).
\]

Thus the crude atom-extraction loss can be as large as `Q_A^{1/p}=N^{o(1)}`; the project currently has no polylogarithmic support-cardinality bound that would make a fixed logarithmic saving automatically sufficient. So a normalized full-band L2 theorem can be genuinely weaker **if it is not also localization-stable**. If localization to the support-gap atom is promised, one takes `M=1` and the loss disappears.

This distinction is important: G287 does not claim every averaged norm theorem is circular. It certifies exactly which stability promises make it circular/hardness-preserving.

## 9. Mellin-specific countertest

Route120 proves a small global reciprocal zero moment, but its first log moment is large. Independently of those moment asymptotics, the support gap already gives a cleaner interface test:

- a theorem only for the single unlocalized Mellin coefficient or single signed selector aggregate may exploit global q-cancellation and is **not** ruled out;
- a theorem uniform after multiplication by arbitrary fixed smooth functions of `log q/log R` contains the atomizer `Psi(log q/log R)` and hence must estimate q=1;
- a theorem uniform in Mellin frequencies strongly enough that compact smooth multipliers can be reconstructed with bounded transform norm likewise contains the atom after Fourier/Mellin superposition.

Therefore “Mellin-uniform” is dangerous precisely when it includes ordinary multiplier localization, not merely because Mellin transforms appear.

## 10. Finite exact corroboration

A pure-Python checker (run in the Local Shell temporary execution area; no project file written) verified for several small `R,N`:

1. `c_R(q)=0` for all `2<=q<=R`;
2. `sum_{q|y} c_R(q)mu(y/q)=mu(y)1_{s_R(y)<=R}`;
3. on retained shares every `q>1` divisor has zero coefficient;
4. the `k=2` parity transform (T9)->(T10);
5. the transformed `m=2` direct sum (T13) equals the regrouped form (T14).

The first checker attempt used SymPy and failed because SymPy is not installed in the Local Shell Python runtime; it was immediately rerun using elementary pure-Python factorization and all assertions passed. These computations are corroboration only; all statements above are algebraic proofs.

## 11. First exact obstruction and theorem-interface conclusion

The first obstruction is not a numerical cutoff. It is the support-gap atom:

\[
\boxed{\operatorname{supp}(c_R)=\{1\}\cup\{q>R:\cdots\}.}
\]

Therefore any q-theorem stable under ordinary localization contains the naked q=1 fixed-target correlation. Any additionally fine k-localized version contains the fixed `k=2` correlation (T10). Any transformed theorem stable under m-localization contains the unbalanced `m=2` correlation (T14).

The only theorem interface that avoids this no-free-lunch certificate is one which is genuinely tied to the **single fixed signed aggregate**, or otherwise uses a coupling that is destroyed by atomization/localization. Such a theorem must exploit global cross-share/cross-q structure and cannot advertise arbitrary per-modulus, L1/L2, dyadic-to-the-atom, or smooth-localizer stability for free.

Goldbach remains OPEN.


