# G394 TRACE — blind hostile audit of nonprimitive direct-FS descent

Date: 2026-08-30
Durable child: `goldbach-g394-260830`
Logical session: `s_4036a06f9721134ee0276dca`

## 0. Protocol / blindness fence

Task: independently reconstruct nonprimitive phase descent for Route153; do not read G383/G388/G389 RESULT/TRACE before freezing a provisional derivation.

Before the fence was lifted I read:

- `tasks/G394.md`;
- `00_RESEARCH_PROTOCOL.md`;
- `synthesis/PARENT_ROUTE_125_log_lift_BC_central_offzero_candidate.md`;
- `synthesis/PARENT_ROUTE_153_certified_direct_FS_Lemma24_signed_residual.md`;
- primary Fouvry--Shparlinski 2011 PDF, SHA-256 `dff49b00d5e506a73ecfeab2fd4ab3ccfdc8ed6f5774c939538ebfedae707cff`, especially Lemmas 2.3--2.4 and Corollaries 2.5--2.6.

I wrote `PROVISIONAL.md`, then froze it read-only with SHA-256

`23688e5d85276e0c32b4183ff3222e86785cad02683026ed4f26e41db27bf81e`

before opening any G383/G388/G389 RESULT/TRACE.

Goldbach is OPEN throughout.

## 1. Exact phase descent

At the Route153 primitive-squarefree root,

\[
Q=N^{1/2},\qquad PR=M=N^\beta,\qquad P=N^\tau,\qquad R=N^{\beta-\tau}.
\]

The Route125 nonzero reciprocal phase is

\[
e_q(Nj\overline{pr}),\qquad (pr,q)=1.
\]

Set

\[
d=(Nj,q),\qquad q'=q/d,\qquad a'=Nj/d.
\]

Then `(a',q')=1`. If `x=pr`, an inverse modulo `q` reduces to an inverse modulo `q'`, hence exactly

\[
\boxed{e_q(Nj\bar x_q)=e_{q'}(a'\bar x_{q'}).}
\]

The exact checker finite-verified 429,242 such phase descents for composite and prime moduli in a bounded range.

At the squarefree root modulus, `(d,q')=1`; the original support `(pr,q)=1` becomes `(pr,q')=1` together with `(pr,d)=1`. For fixed `d`, the inner factor `1_{(r,d)=1}` may be absorbed into the arbitrary FS residual coefficient, while the outer prime restriction `(p,d)=1` can be enlarged away after the inner absolute value is formed.

## 2. Divisor-family reorganization and fixed target

For each fixed material nonzero frequency `j`, exact gcd sectors are indexed by divisors `d|Nj`. Writing `q=dq'` maps a fixed exact-`d` subset injectively into `q'~Q/d`, with primitive numerator `(Nj/d,q')=1`. Enlarging this restricted modulus set to the full dyadic `q'` family is legal after the source absolute value.

There is no average over `N`: the target remains fixed and adversarial. Since `j` is polynomially bounded by the material Poisson range,

\[
\tau(Nj)=N^{o(1)}
\]

uniformly. Thus exact gcd-sector restoration has only divisor/subpower multiplicity.

## 3. Primary FS interface

Fouvry--Shparlinski Lemma 2.4 treats

\[
S(a,q,\gamma,L,M,(M_\ell))
=\sum_{\ell\le L,(\ell,q)=1}
\left|\sum_{m\le M_\ell,(m,q)=1}
\gamma_m e_q(a\overline{\ell m})\right|,
\]

with primitive numerator, arbitrary finite complex inner sequence `gamma_m`, variable cutoffs `M_ell`, and hard length conditions

\[
L,M\le q.
\]

Lemma 2.3 gives

\[
\sum_{q\sim X}J_K(q)\ll(K^2X+K^4)K^\varepsilon.
\]

Using the third and second branches of Lemma 2.4 and summing over `q'~X` gives, respectively,

\[
B_3(X)=X^{5/4}P^{1/2}R^{3/4}+XPR^{3/4},
\]

\[
B_2(X)=X^{5/4}P^{3/4}R^{1/2}+XP^{3/4}R,
\]

up to `N^{o(1)}`.

## 4. Good descent sectors: exact divisor summation

For fixed `j,d`, provided

\[
P,R\le Q/d,
\]

apply the source at `X=Q/d`. Then

\[
B_3(Q/d)
=d^{-5/4}Q^{5/4}P^{1/2}R^{3/4}
+d^{-1}QPR^{3/4},
\]

and likewise for `B_2`.

The Route125 Poisson prefactor and material frequency length are

\[
\frac{N}{QM}=N^{1/2-\beta},
\qquad H\asymp\frac{QM}{N}=N^{\beta-1/2},
\]

so their product cancels at power scale. Consequently

\[
\frac1H\sum_{j\ll H(\log N)^C}
\sum_{d|Nj}d^{-5/4}=N^{o(1)},
\]

and similarly for `d^{-1}`. There is no restoring factor `d` and no surviving factor `H`.

Equivalently, on a dyadic descent scale `d=N^\lambda`, the four source exponents are

\[
E_{3,1}=\frac58-\frac54\lambda+\frac34\beta-\frac14\tau,
\]
\[
E_{3,2}=\frac12-\lambda+\frac34\beta+\frac14\tau,
\]
\[
E_{2,1}=\frac58-\frac54\lambda+\frac12\beta+\frac14\tau,
\]
\[
E_{2,2}=\frac12-\lambda+\beta-\frac14\tau.
\]

All decrease as the descent grows. Thus descent never worsens a legal direct-FS power inequality.

## 5. Exact source-length split and large-d closure

Define

\[
D_*:=\frac{Q}{\max(P,R)}.
\]

For `d` below `D_*` with harmless fixed dyadic slack, both physical lengths satisfy the source condition `P,R<=q'`; the good-family argument above applies.

For `d>D_*`, do **not** periodize. Isolate the exact gcd sector first and bound it absolutely. For fixed `j,d`, the descended modulus family has `O(Q/d+1)` members and the `p,r` family costs

\[
PR\,N^{o(1)}=M N^{o(1)}.
\]

After summing `d|Nj`, material frequencies, and the Poisson prefactor,

\[
T_{\rm bad}
\ll N^{o(1)}\left(\frac{QM}{D_*}+M\right)
\ll N^{o(1)}M\max(P,R).
\]

Hence the bad-family exponent is

\[
\boxed{E_{\rm bad}=\beta+\max(\tau,\beta-\tau).}
\]

It is `<1` exactly when

\[
\boxed{2\beta-1<\tau<1-\beta.}
\]

Every fixed-margin Route153 component lies strictly inside this range:

- first FS interval: `3beta-3/2<tau<2-3beta`;
- second FS interval: `4beta-2<tau<3/2-2beta`.

Indeed their lower endpoints exceed `2beta-1` and their upper endpoints lie below `1-beta` for every `beta>1/2`.

Therefore **all source-length failures are already power-saving by trivial exact-gcd-sector summation.** No new nonprimitive exponent collar is created.

## 6. Why periodized pointwise FS is not needed — and when it would be legal

The nominal long-residual transition is

\[
R>q',\qquad P<q'.
\]

In terms of `d=N^lambda`, its entrance is

\[
\lambda_R=\frac12-(\beta-\tau).
\]

This is precisely one possible side of the `d>D_*` family, depending on whether `R=max(P,R)`. Section 5 already closes the entire family by the bound `M max(P,R)`.

So the G394 answer is: **periodization is analytically unnecessary.**

Nevertheless the primary-source audit confirms the fallback is legal if ever desired. On one fixed modulus `q'` and one residual period `r=bq'+m`, the coefficient

\[
\gamma_m^{(q',b)}=\kappa(bq'+m)\times(\text{separated bounded weights})
\]

may depend on that fixed `q'` and period `b`, because pointwise Lemma 2.4 / Corollary 2.5 accepts an arbitrary coefficient sequence afresh for each invocation. It must remain independent of the outer variable `ell=p`; outer-dependent truncation belongs in the permitted `M_ell` cutoffs. One must **not** insert a `q'`-dependent sequence into Corollary 2.6 verbatim as though a single coefficient sequence were fixed across the whole modulus average. The safe periodized route is pointwise Corollary 2.5 for each `(q',b)`, followed by absolute restoration.

This source-interface observation agrees with the later G389 comparison but is not needed for the G394 closure.

## 7. Benchmark beta=10/19, tau=1/4

Take

\[
\beta=\frac{10}{19},\qquad \tau=\frac14,
\qquad R=N^{21/76}.
\]

Then

\[
H=N^{1/38},\qquad N/(QM)=N^{-1/38}.
\]

The primitive direct-FS exponents are

\[
E_{3,1}(0)=E_{3,2}(0)=\frac{291}{304},
\]

\[
E_{2,1}(0)=\frac{289}{304},\qquad
E_{2,2}(0)=\frac{293}{304}.
\]

The source lengths first fail in the residual variable at

\[
D_*=Q/R=N^{17/76},
\]

because `R>P`; the prime length itself first reaches `q'` at

\[
\lambda_P=\frac14=\frac{19}{76}.
\]

Thus the nominal long-residual strip is

\[
\frac{17}{76}<\lambda<\frac14,
\]

of width `1/38`.

But the complete bad exact-gcd family from `d>D_*` satisfies

\[
T_{\rm bad}\ll N^{\beta+(\beta-\tau)+o(1)}
=N^{\boxed{61/76}+o(1)},
\]

so that entire nominal strip — and all still larger `d` — is already power-saving absolutely.

For comparison, a finer dyadic observation is that `Q'M` itself becomes `<N` as soon as `lambda>beta-1/2=1/38`; the exact `D_*` family split is preferable because it gives a uniform aggregate bound and cleanly overlaps the source-valid family.

At `lambda=1/38`, where this finer trivial onset occurs,

\[
q'=N^{9/19}=N^{36/76},
\]

leaving enormous source-length margins `15/76` for `R` and `17/76` for `P`. Thus there is no hidden transition near the analytic/trivial handoff.

## 8. Post-freeze sibling comparison

Only after `PROVISIONAL.md` was frozen did I read the available hostile siblings:

- G383 RESULT SHA-256 `bd1c2e30a440971ff12af193320bda47aa9499823d7c7c9b25178bc31ad4d6a5`;
- G388 TRACE SHA-256 `1f9a648538a5f94fb5ba6b548f9ee6cf3c108bedb302c49258cbb6a43a1e2e34` (no RESULT existed at inspection time);
- G389 RESULT SHA-256 `09e392040c78c7256eff73d7968acb10401f92be0d1ed3968c1c730809e54b75`.

G383 independently proves the same exact `D_*` split and `M max(P,R)` bad-family bound. G388 independently identifies the stronger dyadic trivial onset `lambda>beta-1/2` and the same benchmark. G389 proves that, if one insists on treating `R>q',P<q'` by periodization, pointwise FS Corollary 2.5 legally closes it; it later also observes that the coarser exact-gcd trivial bound already suffices.

These comparisons **confirm rather than alter** the blind provisional verdict.

## 9. Guardrail computation

`outputs/G394/checker.py` verifies with exact rational arithmetic:

- benchmark `h=1/38`, `R` exponent `21/76`;
- nominal length-failure thresholds `17/76` and `1/4`;
- all four descended direct-FS exponents;
- general Route153 source-length implications on rational grids;
- exact `D_*` benchmark exponent `61/76`;
- 429,242 finite exact phase descents.

It ends with `GENERAL_GRID_ASSERTIONS=PASS`.

## 10. Classification

- exact inverse descent identity: **proved_lemma**;
- fixed-target divisor-family restoration: **proved_lemma**;
- material-frequency/prefactor cancellation after descent: **proved_lemma from Route125 normalization**;
- direct-FS good-family transfer: **literature-dependent proved component attachment**, using primary FS Lemmas 2.3--2.4 and the already-certified Route153 weight interface;
- large-d/source-overlength closure by `M max(P,R)`: **proved_lemma**;
- periodized pointwise FS: **source-legal optional fallback, unnecessary for closure**;
- whole kappa anatomy / H5 strip / Goldbach: **OPEN**.

**Goldbach remains OPEN.**
