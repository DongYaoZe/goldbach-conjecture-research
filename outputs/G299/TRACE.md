# G299 TRACE — nontrivial Wright partially-fixed denominator on Route124

Date: 2026-08-30
Durable child: `goldbach-g299-260830`
Logical session: `s_6958f3089a23a8625337ea70`
Goal run: `r_1feedde4b823aad660a6161e`

## Scope / write discipline

User instruction is stricter than the global activity-log rule: this child may write **only** under `outputs/G299`. Therefore no shared `audit/ACTIVITY.jsonl` or synthesis file was edited. No Lean/lake command was run. No push was performed.

## Sources read

1. `tasks/G299.md`, SHA256 `c1a08a7865ade239e7b3b8b8f1183b03b52867ec652e43e958bbed54a69303e0`.
2. `00_RESEARCH_PROTOCOL.md`, SHA256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.
3. Parent Routes116–126, in particular Route124 SHA256 `25ca3e517d1f468bf5cf06bcbcd96cddb27cc33144ee78189a5ab29bb0aacdc5` and Route126 SHA256 `41caade004bc47cdfbe41436e2476382cc5d2db4f47a066aac678aaab6f59229`.
4. Route124 source child `outputs/G279/RESULT.md`, SHA256 `551181be54df5085c4c46b2b0a8ddba565da002758a5a8d2269091bc5e94a4c5`. G299 is not designated an independent duplicate of G279, so this read is permitted; all new fixed-R algebra below was rederived and checked independently.
5. Thomas Wright, *Trilinear Kloosterman fractions I: partially fixed moduli and unbalanced convolutions*, arXiv:2604.25177, current arXiv record checked 2026-08-30. Local primary TeX `literature/wright_2604.25177/b-c_with_fixed_R_4.tex`, SHA256 `c6a06c2815985f94bb9eafdac9cd02242aced193cf3dd6fa7073bd679db28d7f`.

Primary theorem used: Wright Theorem 2.1 (Section 2, p.4 in the arXiv PDF; source label `BCimprovement`). It bounds

\[
\mathcal B(M,N,A;R)=
\sum_{a\in\mathcal A,m\in\mathcal M,n\in\mathcal N\atop (m,nR)=1}
\alpha_m\beta_n\nu_a\,e\!\left(\vartheta\frac{a\bar m}{nR}\right)
\]

under `M << N^2` and `R << M^C` for some fixed large exponent `C`, by

\[
M^\epsilon\|\alpha\|_2\|\nu\|_2\|\beta\|_2(AMN)^{1/2}R^{1/4}
\left(1+\frac{|\vartheta|A}{MN}\right)^{1/4}
\]

times

\[
N^{-1/8}
+R^{1/8}N^{1/8}M^{-1/4}
+M^{1/10}R^{-3/20}A^{-1/20}N^{-3/20}
+N^{3/20}A^{-3/20}M^{-1/5}
+N^{3/8}M^{-1/2}.
\]

The theorem is an arbitrary-coefficient \(\ell^2\)-norm trilinear estimate with the displayed primitive condition `(m,nR)=1`; it does not average the external Goldbach target. The dependence on the fixed integer phase is explicit through the conductor factor. Wright states immediately after Theorem 2.1 that `R=1` is Bettin–Chandee (7.2).

## Route124 normalization rederived

For a smooth dyadic block

\[
S_{A,B,Y}(N_0)=\sum_{ab+y=N_0}\mu(a)\mu(y)(\log b)W_AW_BW_Y,
\qquad AB\asymp N_0,
\]

set

\[
d=(a,y),\qquad a=dm,\qquad y=dn,\qquad K=N_0/d.
\]

On nonzero Möbius support, `a` and `y` are squarefree. Hence

\[
(d,m)=(d,n)=(m,n)=1,
\]

and the equation is

\[
mb+n=K.
\]

Also

\[
d=(a,y)=(a,N_0),\qquad (m,K)=1,
\]

the latter because `K=mb+n` and `(m,n)=1`.

The exact quotient selector used in Route124 is

\[
\Phi((K-mt)/n),
\]

which equals 1 only when the integral quotient `(K-mt)/n` is exactly 1. Poisson in the smooth `b`/`t` variable and reciprocity give the nonzero phase

\[
e(-K h\bar n/m).
\]

The created averaging variable is `h`, with length `A/d` up to smooth constants. Fixed `N_0` is preserved.

## Candidate 1: insert a divisor of the gcd layer into Wright's fixed denominator

Let `s|d`. Since `(n,dm)=1`, in particular `(n,sm)=1`. Let `\bar n_m` and `\bar n_{sm}` denote inverses modulo `m` and `sm`. Since

\[
\bar n_{sm}=\bar n_m+t m
\]

for some integer `t`, we have the exact phase identity

\[
\frac{Ks h\bar n_{sm}}{sm}-\frac{K h\bar n_m}{m}=Kht\in\mathbb Z.
\]

Therefore

\[
\boxed{e(-K h\bar n/m)=e(-(Ks)h\bar n/(sm)).}
\]

This is a **genuine legal Wright representation** with

\[
R_{\rm th}=s,\qquad \vartheta=-Ks=-N_0s/d.
\]

The maximal choice is `s=d`, giving `R_th=d` and `vartheta=-N_0`.

### Full exponent ledger

Write

\[
A=N_0^\alpha,\quad Y=N_0^\gamma,\quad d=N_0^\delta,\quad s=N_0^\rho,
\qquad 0\le \rho\le\delta.
\]

Wright's theorem variables are

\[
A_{\rm th}=N_0^{\alpha-\delta}\;(h),\qquad
M_{\rm th}=N_0^{\gamma-\delta}\;(n),\qquad
N_{\rm th}=N_0^{\alpha-\delta}\;(m),
\]

\[
R_{\rm th}=N_0^\rho,\qquad
|\vartheta|=N_0^{1-\delta+\rho}.
\]

The three coefficient \(\ell^2\) norms multiply to

\[
N_0^{(\gamma-\delta)/2+o(1)}.
\]

The conductor is

\[
\frac{|\vartheta|A_{\rm th}}{M_{\rm th}N_{\rm th}}
\asymp N_0^{1-\gamma+\rho}.
\]

After every Wright `R` factor is restored, the five terms are

\[
\boxed{E_1=\frac14+\frac78\alpha+\frac34\gamma-\frac{15}{8}\delta+\frac12\rho,}
\]
\[
\boxed{E_2=\frac14+\frac98\alpha+\frac12\gamma-\frac{15}{8}\delta+\frac58\rho,}
\]
\[
\boxed{E_3=\frac14+\frac45\alpha+\frac{17}{20}\gamma-\frac{19}{10}\delta+\frac7{20}\rho,}
\]
\[
\boxed{E_4=\frac14+\alpha+\frac{11}{20}\gamma-\frac95\delta+\frac12\rho,}
\]
\[
\boxed{E_5=\frac14+\frac{11}{8}\alpha+\frac14\gamma-\frac{15}{8}\delta+\frac12\rho.}
\]

At fixed `(alpha,gamma,delta)`, **every coefficient of `rho` is positive**. Thus inserting any nontrivial `s|d` makes Wright's upper bound worse term by term.

For `s=d` (`rho=delta`) the net `delta` coefficients become

\[
-11/8,\ -5/4,\ -31/20,\ -13/10,\ -11/8,
\]

instead of the stronger `R=1` coefficients

\[
-15/8,\ -15/8,\ -19/10,\ -9/5,\ -15/8.
\]

The reason is exact: the fixed denominator gain cannot be taken for free. The same phase requires `vartheta=-K` to become `vartheta=-Ks`, and Wright's explicit conductor factor grows with `s`.

The theorem hypothesis also becomes nontrivial: `s << M_th^C=(Y/d)^C`. In particular taking `s=d` is not even legal on large-`d` layers with `Y/d=O(1)` unless those layers are removed separately. Since the bound is already worse whenever legal, this restriction cannot create a positive route.

Most importantly, the mandatory primitive layer `d=1` forces `s=1`. Therefore its exponent boundary is unchanged. At `delta=rho=0`, the binding fifth term is

\[
E_5=\frac14+\frac{11}{8}\alpha+\frac14\gamma<1
\iff
\boxed{11\alpha+2\gamma<6}.
\]

So the global Route124 polygon cannot expand via a gcd-derived Wright factor.

### Partial-gcd variants

If only `c<d` is extracted first, the residual variables still have common gcd `d/c`, so the reciprocal inverse needed for Poisson/reciprocity is nonprimitive. Exact inversion forces extraction of the remaining gcd, returning to `m=a/d,n=y/d`. Any later attempt to keep a factor `s|d` in the Wright denominator is exactly the phase lift above and is termwise worse.

## Candidate 2: use the quotient selector itself

The exact quotient is

\[
u=(K-mb)/n=1.
\]

Hence the quotient selector contains no nontrivial fixed factor. Allowing `u>1`, or replacing the selector by a congruence without forcing `u=1`, introduces the spurious equations

\[
mb+un=K,
\]

and changes the fixed-target sum. Therefore this source forces `R_th=1` exactly.

## Candidate 3: factor the denominator quotient itself, m=s r

This is the one place where Wright's partially fixed denominator parameter can genuinely help a **single fixed-divisor cell**. Fix an integer `s` and restrict to `s|m`, writing `m=sr`. Then

\[
e(-Kh\bar n/m)=e(-Kh\bar n/(rs)),
\]

with `(n,rs)=1`. The theorem mapping is

\[
A_{\rm th}=A/d,\quad M_{\rm th}=Y/d,\quad N_{\rm th}=A/(ds),
\quad R_{\rm th}=s,\quad \vartheta=-K.
\]

The `1/m` coefficient after Poisson has \(\ell^2\) norm smaller by `s^{-1/2}` because the quotient `r` has length `A/(ds)`. Writing `s=N_0^rho`, the five exponents are the `R=1` d-layer exponents plus

\[
\boxed{(-3/8,-1/2,-1/2,-13/20,-7/8)\rho.}
\]

So **one fixed `s` cell really is better**.

This does not enlarge Route124 for two independent reasons.

1. **Fixed-power cells are already sparse.** For one prescribed `s=N_0^rho`, the original `a` variable is restricted to multiples of `ds`, so the smooth block has at most `O(N_0/s)` `(a,b)` pairs before any oscillation; for fixed `rho>0` this is already power-negligible relative to `N_0/log N_0` (up to logarithmic weights).

2. **Positive-density coverage forces a large R-family.** Suppose one tries to assign, without duplication, to a positive proportion of denominator quotients `m` a selected divisor `s(m) in [P,2P]`. Each fixed `s` divides at most `O(M/P+1)` integers in a length-`M` denominator interval. Thus covering `cM` values requires `Omega(P)` distinct fixed `s` values. Wright Theorem 2.1 fixes `R`; it does not average over this family. Summing the separate bounds by the triangle inequality adds `+rho` to each exponent, turning the apparent gains into

\[
\boxed{(5/8,1/2,1/2,7/20,1/8)\rho,}
\]

all positive. No signed cross-`s` theorem is supplied by Wright.

Therefore a quotient-factor strategy has only two regimes:

- `s=N_0^{o(1)}` or a subpower-sized fixed factor family: all changes are `N_0^{o(1)}` and the fixed-power exponent polygon is unchanged;
- `s=N_0^rho` with `rho>0`: a single cell is sparse, while covering the bulk forces `N_0^{rho+o(1)}` separate fixed-R applications and loses the gain.

This is the precise “subpower-inert or sparse” dichotomy.

## Target-fixed divisor no-go

A particularly strong exact obstruction is

\[
\boxed{(m,K)=1.}
\]

Thus no nontrivial divisor of the fixed target quotient `K=N_0/d` can divide the primitive reciprocal denominator `m`. Any fixed factor coming from `N_0` or `K` is therefore forced to be 1. The only target-divisor factor available is a factor of the already-extracted gcd `d`, and carrying it in the *full* denominator necessarily scales the phase parameter by the same factor, which was shown above to worsen Wright termwise.

## b-localization / Route126 atom guardrail

Trying to source `R_th` from `b` or from a gcd such as `(m,b)` cannot control the whole sum. Ordinary localization may isolate `b=2`. On that slice `(m,b)` is only 1 or 2, so any resulting fixed factor is constant/subpower and the odd-`m` sublayer has `R_th=1` exactly. Thus a localization-stable claim still contains the Route126 `b=2` fixed-target atom. No Cauchy/BDH shortcut was used.

## Zero mode

The Poisson zero mode does not use Wright's reciprocal phase. Its Route124 estimate remains

\[
|S^{h=0}_{A,B,Y;d}|\ll (Y/d)\log N_0.
\]

No fixed-R manipulation above improves the theorem-facing nonzero region in a way that changes this bookkeeping.

## Exact checker

`outputs/G299/wright_R_ledger.py` uses exact rational arithmetic to verify all exponent coefficients and the family-count restoration. It also enumerates squarefree-support solutions `ab+y=N` for even `20<=N<=200` and checks the modular phase lift for every `s|d` and `h=1,2,3`. Current run: **28,890 exact phase identities**, all passed; it also verifies `(m,K)=1` on every enumerated case.

## First exact obstruction to freeze

The first obstruction is not “Wright is too weak.” It is the stronger structural statement:

> After the exact Route124 gcd reduction, the primitive denominator quotient `m` is coprime to the fixed quotient target `K`; the quotient selector is exactly 1. A factor from the target/gcd can only be reinserted by simultaneously scaling the phase parameter, which makes every Wright term worse. A factor taken from `m` itself helps only a fixed sparse cell; positive-density coverage requires as many fixed-R applications as the factor scale, and the family count dominates every published Wright R-saving exponent.

Consequently the only denominator factor available on the hard bulk is `R_th=1` up to subpower-inert stratifications. The Route124 fixed-power boundary `11 alpha+2 gamma<6` is unchanged.

Goldbach remains OPEN.
