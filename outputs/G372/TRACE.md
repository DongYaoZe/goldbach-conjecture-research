# G372 TRACE — adversarial Route141 theorem-interface audit

Date: 2026-08-30
Task: hostile audit of the proposed dual Siegel–Walfisz orientation in Route141.
Goldbach status throughout: OPEN.

## 1. Durable-session and scope setup

- Started a new Local Shell logical session `s_2fc81ada0526ecd9ae64c6b7` with active run `r_763c6f0fd47d41b213a5d0a8` and a six-step Goal plan.
- Initial `child-bind-session goldbach-g372-260830` failed because the durable child dispatch had not been created, although an ordinary queued task with that ID existed.
- Read-only inspection showed that ordinary task was inert: `QUEUED`, no LSM session, no worker, no browser/network state, no recovery attempt. Registry search found only the task row and one read-only workspace observation referencing G372; no child dispatch, worker protocol, spawn, action, replacement, or job lineage existed.
- Per the same repair pattern already used by nearby wave-5 children, removed exactly that inert orphan task row (the observation cascaded), recreated G372 as child dispatch `dispatch_4d3a1f2a76124d50` under `goldbach-main-260828`, with metadata recording the repair, and bound it to the fresh logical session. No browser send/replay occurred.
- Write scope remains strictly `outputs/G372`.

## 2. Task and project sources read independently

Read:

1. `00_RESEARCH_PROTOCOL.md`.
2. `tasks/G372.md` and `tasks/G372_PROMPT.txt`.
3. `tasks/BATCH_5_G361_G376_MANIFEST.md` only to identify the intended independent role of G372; no sibling RESULT/TRACE was read.
4. `synthesis/PARENT_ROUTE_141_dual_SW_Maynard_loglift_candidate.md`.
5. `synthesis/PARENT_ROUTE_138_prePoisson_Maynard_loglift_factorable_H5_candidate.md`.
6. `synthesis/PARENT_ROUTE_135_complete_log_lift_BC_smooth_box_theorem.md`.
7. `synthesis/PARENT_ROUTE_125_log_lift_BC_central_offzero_candidate.md`.
8. `synthesis/PARENT_ROUTE_097_Maynard_factorable_modulus_corridor_candidate.md`.

The parent object under audit is the pre-Poisson lifted box

\[
\mathcal S=-\sum_{ab+mf=N}\mu(a)\kappa(m)
\frac{\log b\log f}{\log(mf)}W,
\qquad \kappa=\mu*\mu,
\]

restricted, for the Maynard attachment, to a reduced factorable modulus anatomy. Route138 uses the smooth `f` side as Maynard's Siegel–Walfisz sequence. Route141 proposes instead putting `kappa(m)` on that SW side.

## 3. Primary-source audit: Maynard

Primary source read directly:

James Maynard, *Primes in arithmetic progressions to large moduli III: Uniform residue classes*, arXiv:2006.08250 (2020 preprint; later Memoirs AMS 306 (2025), no. 1544, DOI 10.1090/memo/1544), local source `outputs/G127/sources/maynard_III/Uniform.tex`.

### 3.1 Exact SW definition

Definition 1 / equation `eq:SiegelWalfisz` (arXiv PDF physical p. 8) says that `alpha_n` is SW if for every `d,q>=1`, every `(a,q)=1`, and every `A>1`,

\[
\left|
\sum_{\substack{n\sim X\\n\equiv a\ (q)\\(n,d)=1}}\alpha_n
-\frac1{\phi(q)}
\sum_{\substack{n\sim X\\(n,dq)=1}}\alpha_n
\right|
\ll_A \frac{X\tau(d)^{O(1)}}{(\log X)^A}.
\]

Immediately after the definition Maynard explicitly states that `mu(n)` satisfies this condition.

Important hostile point: the auxiliary coprimality parameter `d` is part of the definition for arbitrary `d`, and no assumption `(d,q)=1` is made. Any transfer `mu -> mu*mu` must preserve this exact form, not merely ordinary AP Siegel–Walfisz.

### 3.2 Exact Zhang-type proposition

Proposition `prpstn:Zhang` (Proposition 5.3, arXiv PDF physical p. 9) takes divisor-bounded complex sequences `alpha_n,beta_m`, with SW required only of `alpha_n`. With

\[
Q_1Q_2=x^{1/2+\delta},\qquad NM\asymp x,
\]

its size hypotheses are

\[
Q_1^7Q_2^{12}<x^{4-10\epsilon},
\]

and

\[
x^{2\delta+\epsilon}Q_1<N<\frac{x^{1-\epsilon}}{Q_1}.
\]

It then gives an `L^1` sum over `q_1~Q_1,q_2~Q_2`, with suprema over compatible reduced residue classes, of the centered product discrepancy

\[
\sum_{n\sim N}\alpha_n\sum_{m\sim M}\beta_m
\left(
1_{nm\equiv a\ (q_1q_2)}-rac{1_{(nm,q_1q_2)=1}}{\phi(q_1q_2)}
\right),
\]

bounded by `x (log x)^(-A)` for arbitrary fixed `A`.

The TeX statement contains an obvious typographical `tau(n)^A` in the displayed beta bound; context says both sequences are divisor-bounded, and the proof confirms beta is only an arbitrary divisor-bounded sequence.

### 3.3 Proof asymmetry audit

Read Section 13, `Proof of Proposition prpstn:Zhang`, including the Zhang conclusion lemma. The proof inserts absolute-value-removing coefficients only at the outer discrepancy family, then applies Cauchy–Schwarz in variables including the theorem's `m` variable and eliminates the `beta_m` coefficients. The SW input remains attached to `alpha_n`; no hidden SW condition on beta is used.

Therefore the proposition is genuinely asymmetric only in *which coefficient is declared alpha/SW*. Its product congruence is symmetric in the two sequence variables. If the application can prove the exact SW condition for kappa, the original `m` variable can be renamed theorem-`n`, while the original smooth `f` variable is theorem-`m`.

This survives fixed Goldbach target `N`: Maynard averages modulus factors, not the target. The fixed target only determines the residue class; the theorem has a supremum over legal reduced residue classes.

## 4. Hostile proof of twisted kappa Siegel–Walfisz

The main possible fatal point is whether

\[
\kappa(n)(n/X)^{it},\qquad \kappa=\mu*\mu,
\]

satisfies Maynard's *exact* SW definition uniformly for the polylogarithmic Mellin frequencies used by the log-lift.

Set

\[
g_t(n)=\mu(n)n^{it}.
\]

Then exactly

\[
(g_t*g_t)(n)=n^{it}(\mu*\mu)(n)=n^{it}\kappa(n).
\]

The harmless normalization `X^{-it}` has modulus one.

### 4.1 Twisted mu discrepancy from Maynard's stated mu-SW

Maynard gives the dyadic SW property for mu. A prefix discrepancy up to `V` can be decomposed into dyadic shells down to a power-size cutoff; the remaining initial interval is treated trivially. For all scales `V>=x^{1/2}` relevant below, this gives, with an arbitrarily large requested logarithmic exponent `B`,

\[
D_\mu(V;a,q,d)
\ll_B
V\tau(d)^{O(1)}(\log x)^{-B}+V^{1/2+o(1)}.
\]

Partial summation with `v^{it}` costs `O(1+|t|)` because

\[
\left|\frac d{dv}v^{it}\right|=\frac{|t|}{v}.
\]

Hence for `|t|<=(log x)^C`,

\[
D_{\mu,t}(V;a,q,d)
\ll_{B,C}(1+|t|)
\left(
V\tau(d)^{O(1)}(\log x)^{-B}+V^{1/2+o(1)}
\right).
\]

No modulus averaging and no target averaging was inserted here.

### 4.2 Dirichlet hyperbola with the exact auxiliary coprimality

Consider the cumulative kappa-twist discrepancy up to `x`. In the progression term, `uv≡a (mod q)` with `(a,q)=1` forces `(u,q)=(v,q)=1`; moreover

\[
(uv,d)=1\iff (u,d)=1\text{ and }(v,d)=1.
\]

Thus for `y=sqrt(x)` the exact hyperbola identity on the progression side is

\[
2\sum_{\substack{u\le y\\(u,dq)=1}}g_t(u)
 \sum_{\substack{v\le x/u\\v\equiv a\bar u\ (q)\\(v,d)=1}}g_t(v)
-
\sum_{\substack{u\le y\\(u,dq)=1}}g_t(u)
 \sum_{\substack{v\le y\\v\equiv a\bar u\ (q)\\(v,d)=1}}g_t(v).
\]

The principal term `phi(q)^(-1)` times the `(uv,dq)=1` sum has the identical hyperbola decomposition with each inner progression sum replaced by

\[
\frac1{\phi(q)}\sum_{\substack{v\le V\\(v,dq)=1}}g_t(v).
\]

Subtracting therefore leaves *exactly* the twisted-mu SW discrepancy in every inner bracket, with the same arbitrary auxiliary `d` required by Maynard.

### 4.3 Short-side audit

This is where a naive convolution closure could fail, but it does not here. On the long hyperbola piece, `u<=sqrt(x)` implies

\[
V=x/u\ge\sqrt{x}.
\]

The rectangle correction also has inner length `sqrt(x)`. Hence no inner SW application occurs on a genuinely short scale.

Summing the main SW errors gives

\[
\ll (1+|t|)x\tau(d)^{O(1)}(\log x)^{1-B},
\]

because `sum_{u<=sqrt x} 1/u << log x`. The power remainders satisfy

\[
x^{1/2}\sum_{u\le\sqrt x}u^{-1/2}=x^{3/4+o(1)},
\]

and the rectangle has the same `x^{3/4+o(1)}` size. Therefore

\[
D_{\kappa,t}(x;a,q,d)
\ll_{B,C}
(1+|t|)
\left(
x\tau(d)^{O(1)}(\log x)^{1-B}+x^{3/4+o(1)}
\right).
\]

Passing from cumulative intervals to a dyadic interval by subtraction and choosing `B>A+C+3` yields, uniformly for `|t|<=(log X)^C`,

\[
\boxed{
D_{\kappa,t}(X;a,q,d)
\ll_{A,C}
X\tau(d)^{O(1)}(\log X)^{-A}.
}
\]

Also `|kappa(n)|<=tau(n)`. Thus the twisted kappa sequence satisfies Maynard's exact SW condition.

This proof does take triangle inequalities over the hyperbola outer variable, but only after preserving the inner signed mu discrepancy and obtaining arbitrary-log SW saving. It is a proof of a coefficient-class property, not a termwise absolute-value attack on the Goldbach bilinear sum.

Verdict on this possible fatal point: PASS.

## 5. Smooth/log separation and sequence-dependence audit

Route125/138 supplies a smooth Mellin/tensor separation of `1/log(mf)` and the fixed-share logarithmic/smooth factors. For the dual orientation:

- the original `m` sequence becomes `kappa(m)(m/M)^{it}` on the SW side;
- the original smooth `f` sequence, including its Mellin twist, is the arbitrary divisor-bounded side after normalization;
- `log a` pieces are outer modulus scalars of polylog size and can be restored after the theorem's modulus-level absolute discrepancy;
- smooth dependence on `mf` is separated into product modes independent of the modulus;
- a polylog frequency cutoff has arbitrary-log tail by repeated integration by parts;
- restoring all retained Mellin modes and logarithmic amplitudes costs only a fixed power of `log x`, absorbed because Proposition 5.3 has arbitrary-log saving.

No modulus-dependent `alpha_n` or `beta_m` sequence is introduced by this separation. Maynard already sums the complete selected dyadic `q_1,q_2` family, so there is no polynomial factor-family loss after theorem use.

Verdict: PASS, within the already-certified Route138 reduced factorable discrepancy anatomy.

## 6. Independent exponent elimination

Use `X` for the global size to avoid confusing Maynard's theorem variable `N` with the fixed Goldbach target. Write

\[
A=X^\alpha=Q_1Q_2,
\qquad Q_1=X^\rho,
\qquad Q_2=X^{\alpha-\rho},
\]

and let the SW-side length be `X^gamma`. Since `Q_1Q_2=X^{1/2+delta}`,

\[
\delta=\alpha-\frac12.
\]

Maynard Proposition 5.3 gives exactly

\[
7\rho+12(\alpha-\rho)=12\alpha-5\rho<4-10\epsilon,
\]

and

\[
\rho+2\alpha-1+\epsilon<\gamma<1-\rho-\epsilon.
\]

Thus a legal dyadic factor exponent rho must lie in

\[
\boxed{
\frac{12\alpha-4+10\epsilon}{5}
<\rho<
\min\bigl(\gamma-2\alpha+1-\epsilon,\ 1-\gamma-\epsilon\bigr).
}
\]

Eliminating rho gives precisely

\[
\boxed{
22\alpha-5\gamma<9-15\epsilon,
\qquad
12\alpha+5\gamma<9-15\epsilon.
}
\]

In the target range `1/2<=alpha<9/17`, the elementary `0<rho<alpha` requirements introduce no stronger boundary once a fixed positive margin is retained.

### Orientation F: smooth f is SW

Here `gamma=1-beta`, so

\[
\boxed{
\frac{12\alpha-4}{5}+3\epsilon<\beta<
\frac{14-22\alpha}{5}-3\epsilon.
}
\]

Equivalently

\[
22\alpha+5\beta<14-15\epsilon,
\qquad
12\alpha-5\beta<4-15\epsilon.
\]

### Orientation M: kappa(m) is SW

Here `gamma=beta`, so

\[
\boxed{
\frac{22\alpha-9}{5}+3\epsilon<\beta<
\frac{9-12\alpha}{5}-3\epsilon.
}
\]

Equivalently

\[
22\alpha-5\beta<9-15\epsilon,
\qquad
12\alpha+5\beta<9-15\epsilon.
\]

Each polygon is nonempty only for

\[
\alpha<\frac9{17}-\frac{15}{17}\epsilon.
\]

At `alpha=1/2` the two are identical:

\[
2/5+3\epsilon<\beta<3/5-3\epsilon.
\]

Hence duality gives no extension at the first square-root wall.

## 7. Union and genuinely new cells

For epsilon-free open-limit notation define

\[
L_F=\frac{12\alpha-4}{5},\quad
U_F=\frac{14-22\alpha}{5},\quad
L_M=\frac{22\alpha-9}{5},\quad
U_M=\frac{9-12\alpha}{5}.
\]

For `alpha>1/2`, one has `L_F<L_M` and `U_F<U_M`: the M orientation is shifted upward in beta.

The two intervals overlap iff

\[
L_M<U_F\iff \alpha<\frac{23}{44}
\]

in open-limit notation; with fixed source epsilon the overlap threshold is

\[
\alpha<\frac{23}{44}-\frac{15}{22}\epsilon.
\]

Therefore the epsilon-free union is:

1. `alpha=1/2`: the common interval `(2/5,3/5)`.
2. `1/2<alpha<23/44`: a single continuous interval
   \[
   (L_F,U_M).
   \]
3. `alpha=23/44`: the limiting intervals meet at `beta=1/2`, but the source inequalities are strict; for every fixed epsilon there is a genuine gap around `1/2`.
4. `23/44<alpha<9/17`: two disjoint wings
   \[
   (L_F,U_F)\cup(L_M,U_M).
   \]

As `alpha->9/17` from below, F collapses toward `(alpha,beta)=(9/17,8/17)` and M toward `(9/17,9/17)`; the endpoint itself is not in the theorem.

Relative to Route138/F alone, the genuinely new dual cells are exactly `M\F`:

- for `1/2<alpha<23/44`, the new upper strip is
  \[
  U_F<\beta<U_M;
  \]
- for `23/44<=alpha<9/17`, the entire M wing
  \[
  L_M<\beta<U_M
  \]
  is new relative to F (with the fixed-epsilon gaps/margins restored in any actual theorem invocation).

This is the intended new high-M coverage, but only for factorable centered discrepancy.

## 8. Comparison with Route135 complete BC coverage

To distinguish theorem-interface novelty from already-complete smooth-box coverage, the Route135 BC upper beta boundary for `alpha>=1/2` is

\[
B_{BC}(\alpha)=
\begin{cases}
(17-14\alpha)/19,&1/2\le\alpha\le17/33,\\
(17-19\alpha)/14,&\alpha\ge17/33,
\end{cases}
\]

from the binding E1 inequality.

Within the dual-only upper wing:

- `U_F=B_BC` at `alpha=37/71`;
- `L_M=B_BC` at `alpha=211/403`.

Thus cells that are both new relative to F and outside the already-complete BC region can be written, in epsilon-free shorthand, as

\[
\frac12<\alpha<\frac{23}{44}:
\quad
\max(U_F,B_{BC})<\beta<U_M,
\]

and

\[
\frac{23}{44}\le\alpha<\frac9{17}:
\quad
\max(L_M,B_{BC})<\beta<U_M.
\]

This comparison is only strategic. BC is a complete smooth-box theorem; Maynard here controls a factorable centered discrepancy only. They are not interchangeable theorem types.

## 9. Scope / no-overclaim audit

The dual orientation does NOT establish any of the following:

- a whole Route135/Route125 exterior box estimate;
- deletion of the factorable anatomy's principal term by itself;
- control of nonfactorable moduli;
- automatic coverage of every modulus merely because `(alpha,beta)` lies in a polygon;
- a target-averaged substitute for fixed Goldbach N.

The required factorization exponent rho can differ between F and M orientations. Hence the displayed union is a union of theorem-admissible parameter cells for selected factorable anatomies, not a statement that one fixed factorization covers the entire union.

No use was made of withdrawn DRZ arXiv:2601.00292 v1.

## 10. Final research decision before freezing

No fatal theorem-interface flaw was found. The strongest defensible promotion is:

- `proved_lemma`: `kappa(n)(n/X)^{it}` satisfies Maynard's exact SW condition uniformly for every fixed polylogarithmic twist range `|t|<=(log X)^C`.
- `literature-dependent`: Maynard Proposition 5.3 may legally be applied with this kappa sequence on its SW `n` side and the separated smooth f coefficient on its arbitrary `m` side.
- `proved_lemma`: the fixed-margin M-orientation polygon and union formulas above follow from direct elimination of Maynard's primary-source inequalities.
- `open`: principal recombination and nonfactorable modulus anatomy remain outside this lemma; Goldbach remains OPEN.

## 11. Finalization boundary

- RESULT frozen SHA-256: da51c1fbe1411e21b2ea3c65450c326bdda3286bece7ca5bf1da4be3c7027c02.
- Final owned workspace directory contains exactly RESULT.md and TRACE.md.
- git status --short --untracked-files=all -- outputs/G372 shows only those two files.
- git diff --check -- outputs/G372 reported no tracked-diff whitespace errors.
- RESULT.md is not edited after this hash boundary.
