# G519 TRACE — H4 fixed-target outer convolution logarithmic cancellation attack

Date: 2026-08-31  
Durable child: `goldbach-g519-260830`  
Logical session: `s_9034cc6b3b21a17dba5599b8`  
Run: `r_68bbb4467b17ab6aa60beafb`

Durable-state note: during this run, parent `PARENT_ROUTE_221_project_closeout.md` terminally completed `goldbach-g519-260830` as `DEFERRED FUTURE RESEARCH`, with completion ref `deferred-future-research:file:synthesis/PARENT_ROUTE_221_project_closeout.md#sha256=9feb87d503c62c500db5146015694fea6337332ffcf47fab7ef99193fe331a3a`. A later child-complete attempt using this RESULT hash was correctly rejected because terminal completion refs are immutable. This trace therefore records post-closeout future research rather than a replacement of the parent closeout state.

## Scope and protocol

Task: attack Route219's exact whole-family object

\[
\sum_{Br+m=C}A_X(r)G_{K,Q}(m)
\]

with localized `A_X≈μ*μ`, localized `G≈μ*log`, actual H4 `X,B=N^{o(1)}`, and fixed adversarial target `C`. Seek arbitrary-logarithmic or subpower cancellation while preserving localization. A logarithmic saving is enough.

No sibling-independent-duplicate restriction was present in G519.

Constraints respected:

- fixed adversarial target throughout;
- no target average;
- exact signs/localizations retained;
- no Lean/lake;
- no push;
- writes only under `outputs/G519`.

The task packet contained a stray NUL before `0_RESEARCH_PROTOCOL.md`; it was decoded only for reading and not propagated to child outputs.

## Sources read

Project/result sources:

1. `00_RESEARCH_PROTOCOL.md`.
2. `tasks/G519.md`.
3. `synthesis/PARENT_ROUTE_219_H4_critical_outer_convolution_map.md`.
4. `outputs/G499/RESULT.md`.
5. `outputs/G500/RESULT.md`.
6. `outputs/G479/RESULT.md`.
7. `outputs/G214/RESULT.md`.
8. `outputs/G51/RESULT.md`.
9. `synthesis/PARENT_ROUTE_208_exact_H4_Route195_integration.md`.
10. `outputs/G480/RESULT.md` and relevant `TRACE.md` lines for actual subpower ancestry.

Primary literature independently inspected:

- Assing–Blomer–Li, *Uniform Titchmarsh divisor problems*, local `literature/assing_blomer_li_2005.13915.tex`, SHA-256 `5805686cb7bf581ff50dc8ba02893f41d91de3876df944aa01827421c3b53a7f`.
  - inspected `thm-a`;
  - `PrimeAp`;
  - `thm-dr`;
  - Type-II proposition and surrounding proof interface.

Classical Davenport Möbius Fourier cancellation had already been primary/literature audited elsewhere in the project. G519 also located local modern source statements explicitly recording the theorem before using it as a standard input.

## Exact starting structure

Route219 gives

\[
\mathcal S(C)=\sum_{Br+m=C}A_X(r)G_{K,Q}(m),
\]

where

\[
A_X(r)=\sum_{un=r}\mu(u)\mu(n)w_1(u)w_2(n),
\]

\[
G_{K,Q}(m)=\sum_{kE=m}\mu(E)(\log k)w_3(k)w_4(E).
\]

Scales:

\[
u\asymp X,\quad n\asymp Y,\quad k\asymp K,\quad E\asymp Q,
\]

with

\[
KQ/B\asymp XY,
\]

and literal H4 `X,B=N^{o(1)}`.

Route219 already had the critical divisor bound

\[
\mathcal S(C)\ll XYN^{o(1)}.
\]

G519's target was any genuine saving over this.

## Attack 1: complete the localized `μ*log` factor to `Λ`

Define cumulative

\[
T_R(m)=\sum_{E|m,E\le R}\mu(E)\log(m/E),
\]

and tail

\[
\mathcal E_R(m)=\sum_{E|m,E>R}\mu(E)\log(m/E).
\]

Exact `μ*log=Λ` gives

\[
T_R(m)=\Lambda(m)-\mathcal E_R(m).
\]

For a shell `U<E\le V`,

\[
T_V-T_U=\mathcal E_U-\mathcal E_V.
\]

The `Λ` terms cancel exactly. This reproduces, in the exact Route219 context, the same shell-vs-cumulative phenomenon seen in G214.

On `m≈KQ`, `R≈Q`, the complementary divisor length is `m/R≈K`. Therefore completion returns a tail on the original `k` scale. It is not a small endpoint.

Smooth compact shells behave the same: by Stieltjes/partial summation, the constant `Λ(m)` multiplies total shell jump zero.

Conclusion: no direct Titchmarsh theorem may be attached by replacing localized `G_{K,Q}` with `Λ`.

## Attack 2: exploit Davenport uniformly before Cauchy

Fourier factors:

\[
\widehat A_B(\alpha)=
\sum_{u\asymp X}\mu(u)w_1(u)
\sum_{n\asymp Y}\mu(n)w_2(n)e(Bun\alpha),
\]

\[
\widehat G(\alpha)=
\sum_{k\asymp K}(\log k)w_3(k)
\sum_{E\asymp Q}\mu(E)w_4(E)e(kE\alpha).
\]

On macroscopic `Y,Q` cells, Davenport plus smooth partial summation gives for all fixed `A`

\[
\|\widehat A_B\|_\infty\ll_A XYL^{-A},
\]

\[
\|\widehat G\|_\infty\ll_A KQL^{-A}.
\]

This is a positive structural fact: both localized factors separately have arbitrary-log Fourier pseudorandomness.

But coefficient energy is

\[
\|\widehat A_B\|_2^2\ll XYN^{o(1)},
\]

\[
\|\widehat G\|_2^2\ll KQN^{o(1)}.
\]

Hence Cauchy gives

\[
|\mathcal S(C)|\ll (XY\,KQ)^{1/2}N^{o(1)}
=XY\sqrt{B}\,N^{o(1)}
=XYN^{o(1)}.
\]

Using Davenport on one side and `L^1≤L^2` on the other introduces an extra factor `(KQ)^{1/2}` or `(XY)^{1/2}`. On macroscopic cells this is a fixed power, so any fixed logarithmic gain loses.

Therefore separate one-dimensional Davenport cancellation does not lower the full critical energy.

## Attack 3: gcd-localized family count

The fixed-gcd parametrization gives two natural family dimensions whose product is

\[
\left(\frac{XK}{d}\right)
\left(\frac{Qd}{BX}\right)
=\frac{KQ}{B}=XY.
\]

Thus changing the gcd sector does not alter the power-scale barrier. This was added to the checker.

## Attack 4: Assing–Blomer–Li uniform Titchmarsh

ABL `thm-a` handles

\[
\sum\Lambda(n)\tau(\sigma n+f)
\]

with arbitrary-log error and complete uniformity in the shift, including the reflected/dual case. Therefore the large fixed target itself is not the mismatch.

The actual Route219 coefficients fail the theorem interface:

1. localized `G` has no surviving `Λ` term after exact shell subtraction;
2. localized `A_X` is not `τ` nor the fixed character convolutions in ABL's Titchmarsh theorem;
3. completion tails are original-scale, not negligible;
4. ABL `PrimeAp` has prescribed modulus/congruence structure and does not supply an arbitrary signed moving scaling family generated by globally decomposing `κ`.

Hence ABL is close algebraically but not directly applicable.

## Attack 5: de-localize `A` using exact Dirichlet identities

Let

\[
\kappa=\mu*\mu.
\]

Since Dirichlet series satisfy

\[
D(\kappa)=\zeta^{-2},
\quad D(\tau)=\zeta^2,
\quad D(\mu^{*4})=\zeta^{-4},
\]

one has

\[
\kappa=\tau*\mu^{*4}.
\]

This identity was checked coefficientwise.

If localization is ignored, a reflected `κ`–`Λ` packet becomes schematically

\[
\sum_d\mu^{*4}(d)
\sum_t\tau(t)\Lambda(C-Bdt).
\]

This is not ABL `thm-a`: the prime runs in a moving step/progression `Bd`, and the outer signed `d` family is long. Moreover the actual Route219 tensor is localized, so the previous completion defect remains.

Conclusion: exact Dirichlet identities clarify the missing theorem but do not close it.

## Attack 6: circle major/minor arcs and zero-free regions

The exact circle representation is

\[
\mathcal S(C)=\int_0^1
\widehat A_B(\alpha)\widehat G(\alpha)e(-C\alpha)d\alpha.
\]

Major arcs are favorable to Möbius because zero-free-region/Davenport cancellation is strong.

However a standard minor-arc argument using pointwise control on one factor and Parseval/large-sieve energy on the other reproduces the same critical positive diagonal. The uniform logarithmic sup bounds are not square-root scale and hence do not beat the `L^2×L^2` mass.

A successful circle argument would therefore need a genuinely joint large-values/bilinear restriction/decorrelation estimate, not merely separate classical exponential-sum bounds.

## Checker

Created `outputs/G519/CHECKER.py`.

It verifies finite exact instances of:

- `μ*log=Λ`;
- shell cancellation `T_V-T_U=E_U-E_V`;
- `κ=τ*μ^{*4}`;
- critical family identities including `KQ/B=XY` and the fixed-gcd product identity.

Run:

`python outputs\G519\CHECKER.py`

Output:

`OK: G519 exact convolution, shell-cancellation, kappa factorization, and critical-family identities verified`

## Final conclusion

No arbitrary-log or subpower whole-family deletion was proved.

The new reusable content is:

1. exact localized-`Λ` cancellation barrier;
2. positive arbitrary-log Fourier decay for each localized factor separately;
3. exact proof that coefficient-blind Fourier/energy pairing remains critical;
4. precise ABL mismatch after both local and global convolution reorganizations.

Weak successor target:

\[
\sum_{Br+m=C}A_X(r)G_{K,Q}(m)
\ll XY/\Psi(N),\qquad \Psi(N)\to\infty,
\]

uniformly on the exact fixed-target H4 tensor family.

Goldbach remains OPEN.
