# G724 TRACE — U1 anisotropic ternary-prime theorem construction with polynomial coefficients

Date: 2026-08-31 local (+08:00)
Durable child: `goldbach-g724-260831`
Logical session: `s_670b405113cc6fb10d620bd4`
Write scope: `outputs/G724/` only

## 0. Protocol / task fence

Task packet: `tasks/G724.md`, SHA-256
`5cc4e647669cc3978c8f59f01287a913a6c4c6942fcbed41a2d89f43e0c8a5a6`.

Research protocol: `00_RESEARCH_PROTOCOL.md`, SHA-256
`67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.

A fresh native Local Shell Goal session was started and successfully bound to
`goldbach-g724-260831` before substantive work.

Hard constraints maintained:

- fixed adversarial even Goldbach target `N` throughout;
- no target averaging;
- no physical Möbius/kappa/root-number sign is reused after a positive norm;
- no Lean/lake;
- no push;
- only `outputs/G724` is written;
- exact finite checks are diagnostic only.

The task is not strict blind. A check for adjacent G723/G725/G727 RESULTs found none at the time of the independent analysis, so no unfinished sibling conclusion was used.

## 1. Certified project starting point

### Route342 — exact arithmetic centering

Read `synthesis/PARENT_ROUTE_342_hostile_certified_U1_affine_arithmetic_centering.md`, SHA-256
`a7c16bce35d6d4105d7a165fc2a2b7a4a879748606b9ccce4d67625a2a6ea30d`.

For each legal nonzero-shift affine cell, Route342 hostile-certifies the exact decomposition

\[
\sum_\omega W_\omega(\mathcal I_\omega-\mathcal V_{E,\omega})
=\mathcal M_{arith}^E+\mathcal R_{SS}^E,
\]

where

\[
\mathcal R_{SS}^E
=\sum_\omega W_\omega
(\mathcal I_\omega-\mathfrak S_{E,\omega}\mathcal V_{E,\omega}).
\]

Thus G724 attacks only the singular-series-centered Stage-B remainder. The arithmetic main is not silently discarded or reused as cancellation.

### Route360 — hostile-certified anisotropic geometry

Read `synthesis/PARENT_ROUTE_360_hostile_certified_U1_stageB_anisotropic_geometry.md`, SHA-256
`bfef5a81559d19a3d0d48a944a3bd64afa909a1830b270e20d1d832fcf8f1f81`.

On a compact strict U1 equality cell,

\[
P=N^\beta,\qquad \frac9{16}<\beta<\frac7{12},
\]

with

\[
G=N^{3/2-2\beta},\qquad D:=P/G,
\]

the exact Stage-B incidence is

\[
\boxed{A p_1-Bp_2=c n},
\]

with

\[
p_1,p_2\asymp G,\quad n\asymp P,\quad
A,B\asymp D=P/G,\quad 0<|c|=O(1),
\]

and

\[
P^{1/3}<A,B<P^{3/7}
\]

at power scale. The normalized prime-pair solution parameter has

\[
T\asymp G^2/P<G^{1/2}.
\]

Route360 also records the important precision repair that the physical additive shifts are sparse/dilated, not one consecutive T-length interval.

### Frozen G704/G707/G674 inputs

Read frozen:

- `outputs/G704/RESULT.md`, SHA-256
  `4eb75997bc8e63e5bbe62c0a98db2a349d94bc8607601b99c02d73add3ecc417`;
- `outputs/G707/RESULT.md`, SHA-256
  `5b4610dd40d2212c42acdeef7484939498996f1ad74e983f6867c5ca8769b045`;
- `outputs/G674/RESULT.md`, SHA-256
  `7fdffcf545444de2b2aa31e52cf7c79c10e3550d294dcd2ee216926caaeecdcd`.

G707 gives three decisive predecessor facts:

1. for one frozen `(A,B,c)` packet the direct circle-Cauchy ledger is exactly critical,
   \[
   \sqrt P\,G\sqrt{G^2/P}=G^2;
   \]
2. factorwise transference pays a polynomial `D` or `D^{1/2}`;
3. because `D<G` by a fixed power,
   \[
   Ap=A'p',\quad A,A'\asymp D,\ p,p'\asymp G\text{ prime}
   \]
   forces `A=A'`, `p=p'`, so the first positive `(A,p)` L2 norm is exactly diagonal.

G674 gives the exact physical pair coefficient

\[
W_{12}=c_{h_1}\overline{c_{h_2}}\,
\mu(r_1)\mu(r_2)
 w_n(h_1,r_1,p_1)\overline{w_n(h_2,r_2,p_2)},
\]

with all one-count, smooth, gcd, target and reciprocity couplings inside `w_n`. Crucially, G674 explicitly does **not** certify that this joint weight tensorizes. This becomes the decisive G724 interface issue.

## 2. Primary literature checked directly

No external theorem is needed for the new algebraic/L2 lemmas below. Primary sources were nevertheless checked directly for the analytic attachment.

### Helfgott major/minor arcs

Direct primary arXiv sources checked:

- H. A. Helfgott, *Major arcs for Goldbach's problem*, arXiv:1305.2897;
- H. A. Helfgott, *Minor arcs for Goldbach's problem*, arXiv:1205.5252.

They supply a source-legal modern version of the standard fact used below: for smooth prime exponential sums at scale X, polylogarithmic-denominator major arcs admit explicit prime main terms with arbitrary fixed logarithmic precision after standard local conditioning, while outside a chosen polylogarithmic major-arc set the prime exponential sum has an arbitrary fixed logarithmic saving (indeed fixed power savings are available in much of the minor range).

G724 uses this only for **separated/tensorized theorem interfaces** whose long-prime coefficient remains in the usual smooth/local residue-class class. It is not used to pretend that the exact non-tensor `w_n` is a one-variable prime weight.

### Choi--Kumchev

Direct primary source checked:
S. K. K. Choi and A. V. Kumchev,
*Mean values of Dirichlet polynomials and applications to linear equations with prime variables*, arXiv:math/0412227, Acta Arith. 123 (2006).

Their Theorem 1.1 contains a strong hybrid mean-value input and their applications permit polynomially growing coefficients in linear equations with three prime variables. But their highlighted ternary application is a small-prime **existence** theorem, not a prescribed anisotropic `G,G,P` singular-series-centered asymptotic with fixed relative log error and the exact U1 joint weight. It is a genuine circle-method near-match, not a positive G724 attachment.

The frozen G704/G707 source audits already directly checked Perelli--Pintz, Bienvenu, MSTT/MTTW and Vaughan. G724 does not promote any of their no-match comparisons into positive inputs.

## 3. Exact exponent ledger

Write

\[
G=P^\theta,
\qquad D=P/G=P^{1-\theta}.
\]

From the hostile-certified strip,

\[
\boxed{\frac47<\theta<\frac23},
\qquad
\boxed{\frac13<1-\theta<\frac37}.
\]

Therefore

\[
\boxed{D^2/P=P^{1-2\theta}\le P^{-1/7+o(1)}}
\]

uniformly up to the excluded upper endpoint. This large gap is the arithmetic reason two independently scaled polylog major arcs cannot intersect away from one ordinary global major arc.

`CHECKER.py` exact-rationally verifies these endpoint identities.

## 4. New proved lemma: scaled-major intersection collapses to a global polylog major arc

Fix

\[
\mathcal Q=(\log P)^C
\]

for any fixed C. For one slope A define the short-prime scaled-major set by the existence of `(a,q)=1`, `q<=mathcal Q`, such that

\[
\left|A\alpha-\frac aq\right|\le \frac{\mathcal Q}{G}.
\]

In alpha coordinates this places alpha within

\[
\frac{\mathcal Q}{AG}\asymp\frac{\mathcal Q}{P}
\]

of the rational center `a/(Aq)`.

Suppose alpha lies simultaneously in the A-major and B-major sets, with centers

\[
\frac{a_1}{Aq_1},\qquad \frac{a_2}{Bq_2}.
\]

If these rationals are distinct, their separation is at least

\[
\frac1{ABq_1q_2}
\gg \frac1{D^2\mathcal Q^2}.
\]

But simultaneous membership gives separation at most

\[
\frac{2\mathcal Q}{P}.
\]

Since

\[
D^2\mathcal Q^3/P\le P^{-1/7+o(1)}\to0,
\]

this is impossible for large P. Hence the two rational centers are exactly equal.

Now use `(A,B)=1`. Write `g=(A,a_1)`, `A=gA'`, `a_1=ga_1'`. Equality

\[
\frac{a_1}{Aq_1}=\frac{a_2}{Bq_2}
\]

gives

\[
a_1'Bq_2=a_2A'q_1.
\]

Because `(A',a_1'B)=1`, one has `A'|q_2`. The reduced denominator of `a_1/(Aq_1)` is therefore

\[
A'q_1\le q_1q_2\le\mathcal Q^2.
\]

Thus

\[
\boxed{
\mathfrak M_A\cap\mathfrak M_B
\subseteq
\mathfrak M_{global}(\mathcal Q^2)
}
\]

(up to a harmless fixed enlargement of the archimedean width).

Interpretation: polynomial A,B do **not** create a new exotic major-arc set. If both short-prime factors simultaneously see small denominators, the original alpha itself is on an ordinary polylogarithmic major arc.

Classification: `proved_lemma`.

## 5. Major arcs: polynomial slope height is not the live obstruction

On a global major arc

\[
\alpha=a/q+\beta,\qquad q\le\mathcal Q^2,
\]

multiplication by A or B only changes the reduced denominator to a divisor of q. Moreover

\[
|A\beta|\ll \mathcal Q^{O(1)}/G,
\qquad
|B\beta|\ll \mathcal Q^{O(1)}/G,
\]

because `AG,BG~P`. Thus each short prime sum remains in its ordinary G-scale major-arc regime, despite `A,B` being polynomial in P.

Combined with the already hostile-certified Route342 local conditioning/singular-series normalization, standard prime major-arc technology therefore gives arbitrary fixed-log precision for every **frozen coefficient cell with separated smooth/local weights** throughout the entire physical slope range.

This is deliberately not promoted to the exact physical Stage-B theorem: the inherited `w_n` is a joint n-dependent coefficient and is not certified to tensorize. The positive statement is a theorem-interface component for separated/projective tensors.

Classification: `literature-dependent proved interface` under the stated separated smooth/local coefficient class; exact physical packet still open.

## 6. New proved theorem: simultaneous slope averaging removes the anisotropic D-loss for tensorized weights

This is the main G724 construction.

Let `A,B~D`, `p_1,p_2~G`, `n~P`, and consider one tensor component

\[
W(A,p_1;B,p_2;n)=u_{A,p_1}\,v_{B,p_2}\,t_n.
\]

Put

\[
F_u(\alpha)=\sum_{A\sim D}\sum_{p\sim G}
 u_{A,p}\Lambda(p)e(Ap\alpha),
\]

and define `F_v` similarly. Because `D<G` by a fixed power, the elementary product-rigidity argument gives

\[
Ap=A'p'\Longrightarrow (A,p)=(A',p')
\]

for sufficiently large N. Hence exactly

\[
\boxed{
\|F_u\|_2^2
=\sum_{A,p}|u_{A,p}|^2\Lambda(p)^2.
}
\]

No large-sieve loss in D occurs.

Assume the long-prime tensor factor is a standard source-legal smooth/local weight for which, on the global minor arcs,

\[
E_t(\alpha):=\sum_{n\sim P}t_n\Lambda(n)e(cn\alpha)
\]

satisfies for every fixed M

\[
\|E_t\|_{L^\infty(\mathfrak m)}
\ll P(\log P)^{-M}\,\mathcal T(t),
\]

where `mathcal T(t)` records only the fixed smooth/local seminorm budget.

Then by Cauchy only **after both slope families have been kept together**,

\[
\begin{aligned}
\left|
\int_{\mathfrak m}F_u(\alpha)F_v(-\alpha)E_t(-\alpha)d\alpha
\right|
&\le
\|E_t\|_\infty\|F_u\|_2\|F_v\|_2.
\end{aligned}
\]

For bounded/divisor-log controlled tensor coefficients the physical slope representation is genuinely one-count at the residual-prime scale: `R=H^2`, `D=HR=H^3`, so one `A\asymp D` cannot contain two distinct prime divisors `r,r'\asymp R` because `rr'\gg R^2=H^4\gg A`. Hence

\[
\|F_u\|_2^2,\ \|F_v\|_2^2\ll DG(\log P)^{O(1)}
=P(\log P)^{O(1)}.
\]

Therefore

\[
\boxed{
\mathcal E_{minor}^{tensor}
\ll P^2(\log P)^{-M+O(1)}.
}
\]

The natural Lambda-weighted aggregate main over the two slope families is

\[
D^2G^2=(DG)^2=P^2.
\]

Thus choosing M larger than the fixed restoration budget gives an arbitrary prescribed relative logarithmic saving.

This is the key contrast with G707: for one frozen A,B, factorwise transference loses D or sqrt(D); after **simultaneously summing A and B before positivity**, exact product injectivity makes the two L2 norms together cost only P, precisely matching the aggregate slope mass. The anisotropic polynomial coefficient height cancels rather than accumulates.

Classification: `proved_lemma/theorem` for the explicitly stated tensorized/projective coefficient class, using standard primary-source prime minor-arc input on the long factor.

## 7. Projective-tensor extension

The same proof applies termwise to

\[
W=\sum_\rho u_\rho(A,p_1)v_\rho(B,p_2)t_\rho(n)
\]

provided the projective restoration norm obeys

\[
\sum_\rho
\mathcal T(t_\rho)
\left(\sum|u_\rho|^2\Lambda^2\right)^{1/2}
\left(\sum|v_\rho|^2\Lambda^2\right)^{1/2}
\ll P(\log P)^C
\]

for some fixed C. Then, for arbitrary fixed M,

\[
\boxed{
\mathcal E_{minor}
\ll P^2(\log P)^{-M+C}.
\]

Together with the major-arc interface in Section 5, this gives a clean conditional closure criterion for Stage B:

> a fixed-polylog projective decomposition of the exact physical Stage-B coefficient would supply the required relative `L^{-delta}` ternary-prime asymptotic provided the long-prime factors satisfy the uniform minor-arc theorem and all three tensor factors lie uniformly in the separated smooth/local class needed for the standard major-arc expansions.

This criterion is materially weaker than coefficient-uniformity for each frozen `(A,B)`: it explicitly exploits the full physical slope family.

## 8. Why the exact physical packet is not yet closed

The physical coefficient is not currently known to satisfy the projective norm condition above. Its exact form contains

\[
w_n(h_1,r_1,p_1)\overline{w_n(h_2,r_2,p_2)}.
\]

For **fixed n** this has a rank-one Gram form across the two sides, but the vectors themselves vary with n. Freezing n therefore destroys the independent long-prime exponential factor which supplied the minor-arc saving in Section 6.

Equivalently, the tempting identity

\[
W_{12}(n)=U_n(A,p_1)\overline{U_n(B,p_2)}
\]

is not a tensor of the form `u(A,p_1)v(B,p_2)t(n)` with controlled projective norm. A generic expansion in n could have polynomial rank and would erase the logarithmic gain.

G674 explicitly instructs not to factor this coefficient artificially. G724 found no certified decomposition of `w_n` with only polylogarithmic projective cost.

Therefore the exact physical Stage-B theorem remains open. The missing theorem has now been sharpened from “coefficient-uniform ternary primes with polynomial coefficients” to either:

1. a polylog-projective decomposition theorem for the actual `w_n` coefficient; or
2. a vector-valued/joint minor-arc theorem that treats the n-dependent Gram vectors directly and reproduces the Section-6 `P^2 L^{-delta}` bound without factorization.

Classification: physical low-rank assertion `open`; no fake tensorization is used.

## 9. Fixed-coefficient and one-sided routes remain critical

The new averaged theorem does not contradict G707.

- Freeze A,B first: the direct circle Cauchy returns exactly the `T=G^2/P` critical energy.
- Put one prime factor into a positive norm first: restoration pays `D` or `sqrt(D)`.
- On a global minor arc the scaled-major lemma guarantees at least one short factor is minor, but the classical one-short-factor `G^(4/5)` saving remains too weak after the anisotropic restoration.
- Positive `(A,p)` dispersion alone is exactly diagonal and contains no off-diagonal cancellation; the gain arises only because **both** slope families are retained and compared against the aggregate `D^2` main scale before the long-prime minor-arc estimate is inserted.

Thus G724 identifies a genuinely different architecture rather than rebranding the already-refuted one-sided dispersion.

## 10. Choi--Kumchev / higher-uniformity comparison

Choi--Kumchev demonstrates that polynomial coefficient growth is not intrinsically fatal to circle methods for ternary prime equations. However their application is not a prescribed-box, singular-series-centered local distribution theorem and does not contain the exact U1 coefficient.

Likewise the fixed-polynomial/fixed-coefficient higher-uniformity theorems audited in G704/G707 do not directly imply the projective decomposition or vector-valued estimate of Section 8.

Hence no existing source is promoted as closing the physical packet.

## 11. Diagnostic checker

`outputs/G724/CHECKER.py` reports:

```text
beta_strip theta=(4/7,2/3), D_exp=(1/3,3/7): PASS
D^2/P <= P^(-1/7+o): PASS
scaled-major rational intersection -> global denominator <= Q^2: PASS
aggregate D*G=P and D^2 G^2=P^2: PASS
Ap product injectivity in D<G aspect: PASS
checks=PASS
```

The finite checks are diagnostic only.

## 12. Claim classification

- Route342 arithmetic centering: **hostile-certified imported input**.
- Route360 anisotropic geometry: **hostile-certified imported input**.
- scaled-major intersection lemma: **proved_lemma**.
- global major arcs remain ordinary polylog majors despite polynomial slopes: **proved interface + primary literature input** for separated smooth/local tensors.
- exact product L2 identity in `(A,p)`: **proved_lemma** (independently rederived; consistent with G707).
- simultaneous-A,B tensorized minor-arc `P^2 L^{-M+O(1)}` theorem: **proved_lemma/literature-dependent theorem** under explicit tensor coefficient hypotheses.
- polylog projective-tensor extension: **proved theorem under stated norm plus source-legal tensor-factor hypotheses**.
- exact physical `w_n` has such a polylog projective decomposition: **OPEN / not assumed**.
- vector-valued n-dependent Gram minor-arc theorem: **OPEN successor theorem**.
- exact physical Stage-B relative `L^{-delta}` asymptotic: **OPEN**.
- U1 equality: **OPEN**.
- binary Goldbach conjecture: **OPEN**.

## 13. Freeze / validation

Final `RESULT.md` was hostile-reread before freeze, then made read-only.

Frozen RESULT SHA-256:
`60a4365c6053b3e00e0acfcfecb803a2e1da6f929a7214a7024fc228c189e728`.

Post-freeze validation:

- `RESULT.sha256` matches frozen RESULT;
- RESULT attributes: `ReadOnly, Archive`;
- task-owned files are exactly `CHECKER.py`, `RESULT.md`, `RESULT.sha256`, `TRACE.md`;
- `git diff --check -- outputs/G724`: clean;
- scoped Git status: only untracked `outputs/G724/`;
- diagnostic checker: PASS;
- no Lean/lake;
- no push.

Secret scan is run immediately before durable completion and recorded by the native tool audit.

Durable completion succeeded:

`goldbach-g724-260831` -> `completed`

completion ref:
`outputs/G724/RESULT.md#sha256=60a4365c6053b3e00e0acfcfecb803a2e1da6f929a7214a7024fc228c189e728`.

Goldbach remains OPEN.
