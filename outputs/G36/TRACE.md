# G36 TRACE — Huang–Li wedge / Lemma 2 / Cantarini audit

Date: 2026-08-28
Durable session: `s_edca88370037dec2484ccd7d`
LWS child: `goldbach-g36-260828`

## Scope and constraints

- Read `00_RESEARCH_PROTOCOL.md`, `tasks/G36.md`, and `synthesis/PARENT_ROUTE_005_huang_li_eq18_repair.md`.
- Write only under `outputs/G36/`.
- No local Lean compilation. No push.
- Finite numerics, if used, are sanity checks only.
- All proof-status judgments distinguish internally derived facts, literature-dependent imports, heuristics, and unresolved points.

## Initial extraction from Sections 5–8

The candidate repair reduces the missing wedge to

\[
W_\alpha(N)=\sum_{d\le \alpha}\mu(d)\log(1/d)\sum_{k<K}\mu^2(dk)\Lambda(N-dk),\qquad K=(N-1)/\alpha,
\]
then squarefree-expands it into prime counts in short intervals/progressions. The audit targets are:

1. the main term
\[
M_W=K\sum_{d\le\alpha}\mu(d)\log(1/d)d\sum_{b\le B,(bd,N)=1}\frac{\mu(b)}{\varphi([b^2,d])};
\]
2. extension of `b<=B` to `b<infinity` despite the extra factor `dK`;
3. the Euler-product coefficient `\mathcal A(N)g_N(d)`;
4. the weighted consequence of Huang–Li Lemma 2 via Abel summation;
5. whether the full ordinary-EH hypothesis controls both interval endpoints and makes `M_W=O_A(N/log^A N)`;
6. whether Cantarini Theorem 7's endpoint-only diagonal hypothesis controls the missing lower endpoints by any alternative identity.

Initial adversarial concern: the synthesis itself already flags the lower endpoint `N-dK` as unavailable from endpoint-only diagonal control. Independent verification is required; no conclusion adopted yet.

## Tool/session setup

- Started a NEW Local Shell durable logical session and Goal plan.
- Bound it to LWS via
  `$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g36-260828 --session-id s_edca88370037dec2484ccd7d`.
- Binding command exited 0.

## Primary-source lookup log

### Huang–Li

Primary source checked: Jing-Jing Huang and Huixi Li, *On the connection between the Goldbach conjecture and the Elliott-Halberstam conjecture*, arXiv:2005.03811. The current arXiv abstract says v2, last revised 2022-08-28; the comments say title changed and typos corrected. The exact v2 TeX source already cached under `outputs/G35/hl_v2_src/Huang-Li_CANT_2019_updated.tex` was read as a source artifact, not modified.

Relevant source facts independently checked:

- Ordinary `EH(N^theta (log N)^C)` contains both `max_{y<=N}` and the residue-class maximum. Their Theorem 1.1 assumes, for a requested error exponent `A`, ordinary EH through `N^theta (log N)^(2A+8)`.
- Lemma 2 states, for even `N` and `R` with `log N << log R`,
  \[
  \mathcal A(N)\sum_{d\le R,(d,N)=1}\frac{\mu(d)\log(1/d)g_N(d)}{\phi(d)}
  =\mathfrak S(N)+O(e^{-c_2\sqrt{\log R}}).
  \]
  Its proof explicitly obtains `|a_N(d)| << (log d)^2/d` and bounds the `N`-dependent Euler factor by `exp((log N)^(1/4))` before using `log N << log R`.
- Huang–Li's Lemma 3 gives, for squarefree `b,d`,
  \[
  \phi([b^2,d])=\frac{b\phi(b)\phi(d)}{\phi((b,d))},
  \]
  extends the `b`-sum, and computes the product `\mathcal A(N)g_N(d)`.
- In their high-divisor manipulation leading to displayed equation (18), the penultimate expression has the exact triangular bound `k<(N-n)/alpha`; the following displayed rectangular expression uses only `k<(N-1)/alpha` and `n<N`. Thus the missing triangular cutoff is present in current v2.

Targeted current searches for a Huang–Li correction/erratum found none. Absence of a search hit is not a theorem; the positive version fact is that arXiv still exposes v2 (2022-08-28) as current on 2026-08-28.

### Cantarini

Primary source checked: Marco Cantarini, *Averages of diagonal Elliott-Halberstam problem twisted by Möbius function with Sobolev and Hölder-Zygmund weights*, arXiv:2607.09110. Current PDF header is `arXiv:2607.09110v1 [math.NT] 10 Jul 2026`. PDF pages 7–8 were visually inspected in addition to text extraction.

Relevant exact facts:

- Conjecture 6 (`dEH_{mu,log}`) is endpoint diagonal: it sums over `q<=N^theta`, fixes `n<N, n≡N mod q`, and has no `max_y`; it requires both `g=mu` and `g=mu log`.
- Theorem 7 begins: `Let 0<theta<1 and C>0 be fixed.` Its classical assumption (2.1) is also endpoint diagonal, through `q<=N^theta log^C N`, with discrepancy at the single endpoint `N`.
- In the proof, Cantarini sets `B=log(N)^(A+4)`, estimates `E1`, and then writes `Continuing to follow [13], we split S2(alpha)` followed by the same rectangular `S3-S4` formula. No lower-endpoint correction appears before the subsequent Conjecture-6 estimates of `E3,E4`.
- The paper itself remarks earlier that the `max_y` in the earlier twisted conjecture cannot simply be discarded without a different robust replacement. That remark concerns the logarithmically weighted twisted argument, but is relevant methodological evidence that endpoint removal is nontrivial.

Targeted searches on 2026-08-28 for `2607.09110` plus `v2`, `correction`, and `erratum` found no newer version/correction. Search indexes also still label it v1. Again, this records the search outcome, not an exhaustive proof that no private correction exists.

### Lookup/tool failure recorded

A `file_grep` attempt over the locally cached Huang–Li TeX returned Windows `FileNotFoundError`; no inference was based on that failed call because the same source file had already been read successfully in full.

## Derivation 1 — exact squarefree-expanded wedge and interval main term

Start from the exact wedge formula supplied by the finite algebra stage,
\[
W_\alpha(N)=\sum_{d\le\alpha}\mu(d)\log(1/d)\sum_{k<K}\mu^2(dk)\Lambda(N-dk),
\qquad K=\frac{N-1}{\alpha}.
\]
Using the exact identity
\[
\mu^2(dk)=\sum_{b^2\mid dk}\mu(b)
\]
and putting `n=N-dk`, one has
\[
k<K\iff N-dK<n<N,
\]
while `b^2|dk` and `d|N-n` are equivalent to
\[
n\equiv N\pmod{[b^2,d]}.
\]
Conversely every `n` satisfying this congruence and interval yields the integer `k=(N-n)/d<K`. Nonempty terms have `b^2<=dk<N`, hence `b<sqrt N`. Therefore
\[
W_\alpha(N)=\sum_{d\le\alpha}\mu(d)\log(1/d)
\sum_{b<\sqrt N}\mu(b)
\sum_{N-dK<n<N\atop n\equiv N\ ([b^2,d])}\Lambda(n)
\]
is exact up to only the choice of a convenient integer representation of the strict real endpoints.

For a precise floor convention, set `q=[b^2,d]` and `Y_d=floor(N-dK)`. Then, ignoring at most the possible equality issue when `N-dK` is integral (which changes one `Lambda` term),
\[
\sum_{N-dK<n<N\atop n\equiv N(q)}\Lambda(n)
=\frac{(N-1)-Y_d}{\phi(q)}+E(N-1;q,N)-E(Y_d;q,N),
\]
where
\[
E(y;q,N)=\sum_{n\le y\atop n\equiv N(q)}\Lambda(n)-\frac{y}{\phi(q)}.
\]
Since `(N-1)-Y_d=dK+O(1)`, the interval main term is
\[
\frac{dK}{\phi(q)}
\]
plus a one-unit endpoint correction. Summing such endpoint corrections over `d<=alpha`, `b<=B` with the outer logarithm costs only `N^theta polylog(N)`, hence is `O_{A,theta}(N/log^A N)` for fixed `theta<1`.

Thus the claimed wedge main term
\[
M_W=K\sum_{d\le\alpha}\mu(d)\log(1/d)d
\sum_{b\le B,(bd,N)=1}\frac{\mu(b)}{\phi([b^2,d])}
\]
is correct.

Status: **proved_lemma**, conditional only on the already-established exact wedge identity W1.

## Derivation 2 — ordinary full EH controls the interval error

For `b<=B`, `d<=alpha=N^theta`,
\[
q=[b^2,d]\le \alpha B^2.
\]
If `(bd,N)=1`, then `(q,N)=1`, so the residue `N mod q` is reduced. The interval discrepancy is a difference of two endpoint discrepancies,
\[
E(N-1;q,N)-E(Y_d;q,N).
\]
The important point is that the second endpoint depends on `d` even when several `(b,d)` pairs produce the same `q`.

Grouping pairs by `q=[b^2,d]`, the number of possible squarefree pairs is bounded by a divisor-function multiplicity such as `tau_3(q)`. Hence after absolute values the lower endpoints are bounded by
\[
\tau_3(q)\max_{y\le N}|E(y;q,N)|,
\]
and similarly for the upper endpoint. Huang–Li's ordinary EH has exactly this `max_y`; their Cauchy–Schwarz argument for `E1(alpha)` therefore applies with at most a harmless factor two. With `B=(log N)^(A+4)`,
\[
\alpha B^2=N^\theta(\log N)^{2A+8},
\]
which is the range in their Theorem 1.1 for the corresponding requested logarithmic saving.

Conclusion:
\[
E_W(\alpha)=O_{A,\theta}(N/\log^A N)
\]
under Huang–Li's full ordinary-EH hypothesis.

Status: **literature-dependent proved reduction**. The reduction to their stated EH is rigorous; the EH itself is assumed.

## Derivation 3 — `b>B` extension with the extra factor `dK`

After the squarefree totient identity and absolute values, the main-term extension error is bounded by `K log N` times
\[
T(B,\alpha):=
\sum_{d\le\alpha}\frac d{\phi(d)}
\sum_{b>B}\frac{(b,d)}{b\phi(b)}.
\]
Dropping squarefree and coprimality restrictions only enlarges this nonnegative majorant. Expand
\[
(b,d)=\sum_{r\mid(b,d)}\phi(r),
\]
write `d=rd_1`, `b=rb_1`, and use the elementary inequality `phi(rs)>=phi(r)phi(s)`. Termwise this yields
\[
T(B,\alpha)
\ll\sum_{r\le\alpha}\frac1{\phi(r)}
\left(\sum_{d_1\le\alpha/r}\frac{d_1}{\phi(d_1)}\right)
\left(\sum_{b_1>B/r}\frac1{b_1\phi(b_1)}\right).
\]
Use the standard estimates
\[
\sum_{m\le X}\frac m{\phi(m)}\ll X,
\qquad
U(Y):=\sum_{m>Y}\frac1{m\phi(m)}\ll \min(1,Y^{-1}).
\]
(The second follows by partial summation from the first; for `Y<1`, the full convergent series is `O(1)`.) Thus
\[
T(B,\alpha)
\ll \alpha\sum_{r\le\alpha}\frac1{r\phi(r)}\min(1,r/B).
\]
A simple uniformly valid weakening `min(1,r/B)<=r/B` gives
\[
T(B,\alpha)\ll \frac{\alpha}{B}\sum_{r\le\alpha}\frac1{\phi(r)}
\ll \frac{\alpha\log(2\alpha)}B.
\]
Therefore the actual error is
\[
K\log N\,T(B,\alpha)
\ll \frac{K\alpha\log N\log(2\alpha)}B
\ll \frac{N(\log N)^2}{B}.
\]
For `B=(log N)^(A+4)` this is `O_A(N/log^(A+2) N)`, more than enough.

This explicitly tracks the extra wedge factor `dK`. It does **not** force a larger power of `B` or a stronger EH level than Huang–Li already use.

Status: **proved_lemma**.

## Derivation 4 — Euler-product coefficient

After extending `b` to infinity and restricting `(d,N)=1`, the inner product is
\[
\prod_{p\nmid N}\left(1-\frac{\phi((p,d))}{p(p-1)}\right).
\]
For `p∤d`, the local factor is
\[
1-\frac1{p(p-1)},
\]
which is the local factor of `\mathcal A(N)`. For `p|d` (and therefore `p∤N`), the factor is
\[
1-\frac{p-1}{p(p-1)}=1-\frac1p=\frac{p-1}{p}.
\]
Dividing by the baseline factor gives
\[
\frac{(p-1)/p}{1-1/[p(p-1)]}
=\frac{(p-1)^2}{p^2-p-1}=g_N(p).
\]
Multiplicativity over squarefree `d` gives exactly
\[
\prod_{p\nmid N}\left(1-\frac{\phi((p,d))}{p(p-1)}\right)
=\mathcal A(N)g_N(d).
\]
Thus the coefficient in W9 is correct.

Status: **proved_lemma**.

## Derivation 5 — Huang–Li Lemma 2 plus Abel summation

Define
\[
a_N(d)=1_{(d,N)=1}\frac{\mu(d)\log(1/d)g_N(d)}{\phi(d)},
\qquad A_N(x)=\sum_{d\le x}a_N(d).
\]
Let `R=alpha=N^theta` with fixed `theta>0`, and take `R_0=R^(1/2)`. For every `t in [R_0,R]`,
\[
\log N\le \frac2\theta\log t.
\]
Hence the hypothesis `log N << log t` of Huang–Li Lemma 2 holds uniformly on this interval, with the comparison constant depending only on fixed `theta`.

Reading the proof rather than only the lemma statement matters. Its potentially dangerous `N`-dependent factor is at worst `exp((log N)^(1/4))`; under the above relation this is `exp(O_theta((log t)^(1/4)))`, which is absorbed by the zero-free-region term `exp(-c sqrt(log t))`. Thus, after an asymptotic threshold depending on `theta`, there are constants `c_theta>0` such that uniformly for `R_0<=t<=R`,
\[
\mathcal A(N)A_N(t)=\mathfrak S(N)+O_\theta(e^{-c_\theta\sqrt{\log t}}).
\]
This is uniform in `N` for each fixed `theta`; it is **not** claimed uniform as `theta->0`.

Abel summation gives
\[
\sum_{d\le R}d a_N(d)=R A_N(R)-\int_1^R A_N(t)\,dt.
\]
Multiply by `\mathcal A(N)` and split the integral at `R_0`. The constant `\mathfrak S(N)` cancels on `[R_0,R]` except for the retained boundary term `\mathfrak S(N)R_0`.

For the small range, Huang–Li's pointwise proof gives
\[
|a_N(d)|\ll \frac{(\log d)^2}{d},
\]
so
\[
|A_N(t)|\ll (\log(2t))^3,
\qquad
\int_1^{R_0}|A_N(t)|dt\ll R_0(\log R)^3.
\]
This is one logarithm larger than the `R_0(log R)^2` sentence in the first version of synthesis Section 6. The later self-audit Section 10.2 already corrected it to a cubic logarithm. The difference is harmless.

Uniformly,
\[
0<c_*\le\mathcal A(N)\le1,
\qquad \mathfrak S(N)\ll\log\log(3N),
\]
where `c_*` is the full convergent positive Euler product over `p>2`. Hence the boundary contributes only `O(R_0 log log(3N))`.

The exponential error on `[R_0,R]` satisfies, after possibly reducing `c_theta`,
\[
R e^{-c_\theta\sqrt{\log R}}
+\int_{R_0}^R e^{-c_\theta\sqrt{\log t}}dt
\ll R e^{-c'_\theta\sqrt{\log R}}.
\]
Consequently
\[
\mathcal A(N)\sum_{d\le R}d a_N(d)
\ll_\theta R e^{-c'_\theta\sqrt{\log R}}
+R^{1/2}(\log R)^3+R^{1/2}\log\log(3N).
\]
Multiplying by `K< N/R` gives
\[
K\mathcal A(N)\sum_{d\le R}d a_N(d)
\ll_\theta N e^{-c''_\theta\sqrt{\log N}}
+N R^{-1/2}\operatorname{polylog}(N)
=O_{A,\theta}(N/\log^A N)
\]
for every fixed `A` and fixed `theta>0`.

Therefore W10–W11 are valid after retaining the harmless boundary term and using `log^3` rather than `log^2` in the small range.

Status: **proved_lemma using Huang–Li Lemma 2 as literature input**.

## Side audit — noncoprime and large-`b` tails

These terms are dependencies of W12 even though the requested focus is Sections 5–8.

- `b>B`: the wedge interval is a subset of the corresponding full `n<N` progression range used in Huang–Li's `S1` tail. Their absolute-value majorant therefore remains valid or improves. No new issue found.
- `(bd,N)>1`: Huang–Li state a bound of shape `alpha B (log N)^2`. A deliberately crude independent prime-power count can lose one or more extra powers of `log N` once the outer `|log d|` is restored. I did not need to optimize this because for fixed `theta<1`, `alpha B polylog(N)=N^theta polylog(N)=o_A(N/log^A N)` for every fixed `A`. Thus even a conservative extra logarithmic loss does not threaten W12. This is at most bookkeeping, not a repair obstruction.

## Derivation 6 — Cantarini endpoint-only input does not supply the missing wedge for general theta

After the above exact interval decomposition, the lower-endpoint error contains
\[
E(Y_d;[b^2,d],N),\qquad Y_d\approx N-dK,
\]
with both `d` and the modulus varying. Cantarini (2.1) controls only
\[
E(N^-;q,N)
\]
averaged over `q` at the single target `N`.

Three possible escapes were tested:

1. **Apply (2.1) at a different target for each lower endpoint.** This fails as a deduction from the stated hypothesis: an average over all `q` at one target does not yield a simultaneous average when the target changes with `(b,d)`. Summing separately obtained single-target bounds would introduce polynomially many target choices, which arbitrary logarithmic saving does not absorb.
2. **Switch back to the twisted complementary-divisor form.** For squarefree `m=N-n=dk`, `mu(d)=mu(m)mu(k)`, so the wedge can be written as a short terminal piece of the two twisted sums with weights `mu(N-n)` and `mu(N-n)log(N-n)`. Cantarini Conjecture 6 controls the corresponding **full endpoint** sums, but subtracting the earlier part again requires the same moving lower endpoint. Thus `dEH_{mu,log}` does not eliminate the wedge.
3. **Exploit that the lower progression contains a structured number of last terms.** For squarefree `b,d`, if `r=(b,d)`, then `[b^2,d]=b^2d/r` and `dK/[b^2,d]=Kr/b^2`. This describes the terminal segment very explicitly, but endpoint-only information about the whole progression still does not determine that terminal segment. No identity producing it from the full endpoint total was found.

There is a range-specific observation: if fixed `theta<1/2`, then `alpha B^2=N^theta polylog(N)` lies inside the unconditional Bombieri–Vinogradov range for sufficiently large `N` after using the polynomial slack `N^(1/2-theta)`. The standard max-`y` Bombieri–Vinogradov theorem can then control the wedge without Cantarini's endpoint-only hypothesis. This repairs the wedge in the subrange `theta<1/2`, but it is **not** a deduction from endpoint-only diagonal control and does not repair Theorem 7 for general `0<theta<1` (especially `theta>=1/2`).

Accordingly, for Theorem 7 as stated over general fixed `theta`, no alternative identity or stated hypothesis was found that controls the missing wedge.

Status: **open mathematical implication / proof gap**. This is not a counterexample to Theorem 7's conclusion.

## Additional Cantarini issue found: fixed `C` versus arbitrary error exponent `A`

This is independent of the missing wedge. Theorem 7 states `C>0` fixed in (2.1), whose modulus range is `N^theta log^C N`. But its proof chooses
\[
B=(\log N)^{A+4},\qquad \alpha B^2=N^\theta(\log N)^{2A+8},
\]
and then invokes (2.1) with a stronger decay exponent to estimate `E1`. For a requested arbitrarily large final `A`, the displayed proof therefore needs at least
\[
C\ge 2A+8
\]
(up to harmless changes of constants), exactly as Huang–Li state explicitly in their Theorem 1.1. With one fixed finite `C`, that proof does not support `O_A(N/log^A N)` simultaneously for all `A`.

This quantifier/range mismatch does not create the wedge gap, and fixing it (e.g. letting the available logarithmic modulus slack depend on the requested error exponent) still leaves the moving lower endpoint unresolved for `theta>=1/2`.

## Weaker sufficient wedge hypotheses

Full `max_{y<=N}` ordinary EH is much stronger than logically necessary. Two exact replacements suffice once Cantarini's upper endpoint input, the main-term analysis above, and the harmless tails are retained.

### Tailored signed moving-endpoint hypothesis (minimal-form repair)

Fix `alpha=N^theta`, `K=(N-1)/alpha`, `B=(log N)^(A+4)`, `q_{b,d}=[b^2,d]`, and `Y_d=floor(N-dK)` with the strict-endpoint convention adjusted by at most one term. Define
\[
\mathcal D_{\rm low}(N):=
\sum_{d\le\alpha\atop(d,N)=1}\mu(d)\log(1/d)
\sum_{b\le B\atop(bd,N)=1}\mu(b)
E(Y_d;q_{b,d},N).
\]
A sufficient additional hypothesis is: for every requested `A>0` (and fixed `theta`),
\[
|\mathcal D_{\rm low}(N)|\ll_{A,\theta}N/\log^A N.
\tag{SW-signed}
\]
This is essentially the one scalar discrepancy that the exact wedge proof actually lacks. It has no maximum over `y`, no residue-class maximum, and samples only the special moving endpoints forced by the wedge. Together with endpoint diagonal control of the upper term it suffices.

### Robust pair-absolute moving-endpoint hypothesis

A less cancellation-dependent but still substantially more targeted condition is
\[
\sum_{d\le\alpha\atop(d,N)=1}\log(2d)
\sum_{b\le B\atop(bd,N)=1}
|E(Y_d;[b^2,d],N)|
\ll_{A,\theta}N/\log^A N.
\tag{SW-abs}
\]
This directly controls the lower-endpoint error before signed cancellation. It still asks only for the special residue `N mod [b^2,d]` and one special endpoint per `d`, rather than a maximum over every `y<=N` and every reduced residue class.

Either `(SW-signed)` or `(SW-abs)` is sufficient; `(SW-signed)` is closer to a logically minimal repair, while `(SW-abs)` is a cleaner standalone distribution hypothesis.

## Interim verdict before writing RESULT.md

- The wedge main term, extra-`dK` `b`-tail, Euler product, and weighted Lemma-2/Abel argument survive independent audit for each fixed `theta in (0,1)`. The original Section 6 small-range `log^2` should be `log^3`, but this is harmless and is already corrected in the synthesis continuation.
- Under Huang–Li's **full ordinary EH with max-y**, the missing wedge is `O_{A,theta}(N/log^A N)`. Hence Sections 5–8 support the candidate repair.
- Cantarini Theorem 7's current v1 displayed proof does not justify the wedge from its endpoint-only diagonal assumptions for general `theta`; for `theta<1/2` unconditional Bombieri–Vinogradov can separately supply the needed max-y control.
- No current correction/new arXiv version was located.

## Completion checksum

After `RESULT.md` was finalized, PowerShell `Get-FileHash -Algorithm SHA256` returned

`8c89bdc078a5f6f1a124318a129b85f254db62e580bb54ad13f4600279891052`.

This checksum is the completion reference supplied to LWS.

