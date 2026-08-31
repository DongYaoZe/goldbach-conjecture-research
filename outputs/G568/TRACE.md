# G568 TRACE — H4 good-arithmetic completed Möbius–prime branch

Date: 2026-08-31

## Durable-session setup

Started a fresh Local Shell logical session in Goal mode:

- session id: `s_2a1f6fc8fc6eebb5a3eb3536`.

The initially assumed child id `goldbach-g568-260830` was rejected by the LWS registry as unknown. I inspected `lws status --json`, found the actual queued dispatch `goldbach-g568-260831`, and bound the fresh session to that id. No other durable child was rebound or mutated.

## Mandatory inputs

Read before substantive analysis:

- `tasks/G568.md`;
- `00_RESEARCH_PROTOCOL.md`.

Task target:

\[
\sum_u\mu(u)\sum_n\mu(n)
\sum_{r\mid(Bu,C)}\mu(r)
\Lambda\left(C/r-(Bu/r)n\right)W,
\]

on the good arithmetic branch `q0/(q0,C)>Omega`, fixed adversarial target throughout, with `B,X=N^{o(1)}` and `BXY~C`.

## Project sources read

### G552 / completed projector and localization fence

Read `outputs/G552/RESULT.md`.

Extracted facts used by G568:

1. on heavy `d=1`, `kE+Bun=C` and
   \[
   (Bu,C-Bun)=(Bu,C);
   \]
2. complete coprime divisor reassembly is
   \[
   \mathcal P_{Bu}(C-Bun)
   =\sum_{r\mid(Bu,C)}\mu(r)
     \Lambda(C/r-(Bu/r)n)
   \]
   on the macroscopic bulk, with the endpoint atom separately identified and absent there;
3. one dyadic physical `(K,Q)` cell is not equal to the completed projector;
4. exact physical localization uses ratio-Mellin twists
   \[
   \mathcal P_q^{(\tau)}(m)
   =\sum_{kE=m,(k,q)=1}\mu(E)(\log k)(k/E)^{i\tau};
   \]
5. for `tau != 0`, even `q=1` has Dirichlet series
   \[
   -\zeta'(s-i\tau)/\zeta(s+i\tau),
   \]
   so prime support is lost;
6. on `rho_C=q0/(q0,C)>Omega`, every target divisor `C/d` stays good and the exceptional main vanishes.

### G539 / heavy d=1 theorem audit

Read `outputs/G539/RESULT.md` and `TRACE.md`.

Used its exact completed normalization and then independently reopened the primary sources below. G539 already warned that Titchmarsh, shifted-prime, circle and ordinary dispersion interfaces do not directly attach to the completed Möbius–prime form.

### Current parent summaries

Read:

- `synthesis/PARENT_ROUTE_232_H4_I30_wave20_frontier.md`;
- `synthesis/PARENT_ROUTE_239_wave21_direct_attack_frontier.md`.

These were used only to place G568 in the live H4 wave and did not replace source-level checking.

## Primary-source audit

### Klurman–Mangerel–Teräväinen

Primary source cache:

`outputs/G238/sources/kmt/`

especially `intro.tex` and `mainthms.tex` from

O. Klurman, A. P. Mangerel, J. Teräväinen, *Multiplicative functions in short arithmetic progressions*, arXiv:1909.12280 / Proc. LMS 127 (2023).

Relevant literal facts checked:

- the main progression/short-interval estimates are variance/Parseval statements for a multiplicative function;
- one most-correlated character is retained;
- in the Möbius specialization (`mainthms.tex`, proof of `cor_mobius`), Landau–Page and Siegel isolate a possible real conductor `q0`;
- if the modulus is not divisible by `q0`, all character sums are small;
- the source itself emphasizes zero-density/exceptional-modulus restrictions in the large-spectrum regime.

Nothing in the source inserts an additional fixed reflected prime selector `Lambda(c-an)` into the Möbius sum.

### Guo v3

Primary cached archive:

`outputs/G520/sources/guo_2608.23500v3.tar`

was extracted temporarily under `outputs/G568/_guo/` for inspection. Relevant file:

`sections/09_exceptional_modulus.tex`.

Checked directly:

- KMT Cor. 1.6 retains a possible real-character main;
- if no such conductor exists or `q0` does not divide the relevant modulus, the main is absorbed by the square-root variance error;
- `q0` is globalized to at most one Landau–Page conductor;
- the exceptional shift set is explicitly
  \[
  \{h:q_0/(q_0,h)\le\Omega\};
  \]
- the outer-uniform progression Fourier theorem is strong for all shifts outside that exceptional set.

This validates the arithmetic branch split, but the theorem remains a progression-Fourier / growing-shift result, not a fixed reflected Möbius–prime theorem.

### Assing–Blomer–Li

Primary source:

`literature/assing_blomer_li_2005.13915.tex`

for E. Assing, V. Blomer, J. Li, *Uniform Titchmarsh divisor problems*, arXiv:2005.13915.

Checked directly:

- the Titchmarsh applications expand `tau(n+f)` or a convolution `(chi_1*chi_2)(n+f)` and use prime distribution in AP;
- their Type-II proposition does allow arbitrary divisor-bounded coefficient sequences, but it is a transformed averaged discrepancy theorem after triangle/Cauchy/dispersion, not a black-box signed estimate for `mu(n)Lambda(c-an)`;
- nonprincipal prime-character sums are controlled in the small-conductor range, but this does not address the fixed additive two-sequence correlation.

### Lichtman

Primary source:

`outputs/G112/sources/lichtman/Lichtman_Mobius_shifted_QJM3.tex`

for J. D. Lichtman, *Averages of the Möbius Function on Shifted Primes*, arXiv:2009.08969v2 / QJM 73 (2022).

The primary theorem near lines 1129–1135 was checked directly. It proves

\[
\sum_{p\le X}\prod_j g_j(p+h_j)=o(\pi(X))
\]

for all except `O_K(H(log X)^-K)` values of the varying shift `h_1`, under a growing shift-window condition. Thus its cancellation resource is an additive-shift average.

G568 has one fixed reflected target `c`; varying `u` changes the slope `a=Bu/g`, not the additive translation. This theorem therefore cannot be specialized to the G568 fixed target.

### Carella current arXiv version

A current web search on 2026-08-31 surfaced N. A. Carella, arXiv:2206.12956, *Results for the Mobius Function and Liouville Function over the Shifted Primes*.

Primary arXiv HTML was opened directly. The current text (dated March 22, 2026 in the rendered manuscript) states Theorem 1.1 only under **Hypothesis 2.1**, a new shifted-prime progression-distribution hypothesis. Thus it is conditional and does not contradict Lichtman's description of the fixed-shift problem as open in the unconditional literature.

Relevant primary URL:

- https://arxiv.org/abs/2206.12956

Lichtman journal/primary pages checked through current search:

- https://arxiv.org/abs/2009.08969
- https://academic.oup.com/qjmath/article/73/2/729/6446139

## New algebraic reduction derived in G568

Put

\[
q=Bu,\qquad g=(q,C),\qquad m=C-qn.
\]

Then `g|m`. The completed coefficient is

\[
\sum_{r\mid g}\mu(r)\Lambda(m/r).
\]

For every `r|g`,

\[
\gcd(q/r,C/r)=g/r.
\]

If `r<g` and `Lambda(m/r)` is nonzero, write `m/r=p^j`. Since `g/r|m/r`, necessarily

\[
g/r=p^e.
\]

Hence all nonprimitive divisor terms lie on forced one-prime-power layers.

For fixed `(u,r)`, `p` is fixed by `g/r` and the equation

\[
C/r-(q/r)n=p^j
\]

has at most one `n` per exponent `j`, so there are only `O(log C)` points. Their total after all subpower outer/divisor restoration is `N^{o(1)}` and therefore fixed-power negligible against the macroscopic `XY` target.

The unique residual-gcd-one divisor is `r=g`; its coefficient is `mu(g)`, so a macroscopic primitive term exists only when `g` is squarefree.

After additionally discarding `Lambda` prime powers `p^j`, `j>=2`, at `C^{1/2+o(1)}` cost, the completed target reduces to actual primes in the primitive affine reflection.

## Finite algebra guardrail

Before writing the result, a Python check exhaustively enumerated

- `40 <= C <= 120`,
- `1 <= B <= 7`,
- `1 <= u <= 9`,
- all positive `n` with `C-Bun>0`.

It verified:

1. exact equivalence of `Lambda((C-Bun)/r)` and `Lambda(C/r-(Bu/r)n)` for every legal divisor;
2. `gcd(Bu/r,C/r)=g/r`;
3. `r=g` is exactly the residual-gcd-one divisor;
4. every nonzero nonprimitive term has `g/r` a prime power.

Output:

```text
G568 finite gcd/prime-power support checks: 29346 nonprimitive nonzero cells: 5378
PASS
```

The preserved `checker.py` repeats the same structural audit with an additional primitive-gcd counter.

## Analytic conclusions

### Good branch inheritance

For every `g|C`, `(q0,C/g)` divides `(q0,C)`, hence

\[
q_0/(q_0,C/g)\ge q_0/(q_0,C)>\Omega.
\]

Thus all surviving primitive targets remain outside the Guo/KMT exceptional set. No exceptional real-character main survives.

### Remaining primitive core

The dominant inner sum is

\[
S_{a,c}=\sum_{n\asymp Y}\mu(n)\Lambda(c-an)W(n),
\qquad (a,c)=1,\quad a=N^{o(1)},
\]

or, after changing variables to the prime `p=c-an`,

\[
\sum_{p\equiv c\,(a)}(\log p)
\mu((c-p)/a)\widetilde W(p).
\]

This is still one fixed adversarial reflected target.

### `N^{o(1)}` is not `log^{O(1)}`

This distinction is essential because G568 asks for arbitrary-log saving. A subpower slope can exceed every fixed power of `log N`, so pointwise Siegel–Walfisz uniformity cannot be invoked merely from `a=N^{o(1)}`. Conversely, the `u` family may be too short to furnish an averaging theorem. The result therefore keeps all subpower dependence explicit rather than silently absorbing it into a log-saving target.

### Zero-density

The good branch is not a global assertion that a Landau–Page conductor does not exist. It says that it cannot induce the main term in the specific Guo/KMT calls attached to the target. A new Vaughan/dispersion decomposition can introduce moduli unrelated to those calls.

More importantly, even under a hypothetical global no-exceptional-zero assumption, balanced Vaughan/Heath–Brown pieces retain a fixed additive relation

\[
de+an=c
\]

with the Möbius sign on `n`. This is not a one-variable zero-density estimate.

### Circle method

For fixed `(a,c)`, define a Möbius polynomial and a prime polynomial. Parseval gives separated `L2 x L2` control of order

\[
(YC)^{1/2}(\log C)^{O(1)}=Y N^{o(1)},
\]

not `Y log^{-A}N`. Davenport's uniform Fourier cancellation for Möbius combined with an `L1` prime norm is worse. The good arithmetic branch cleans major arcs but supplies no new coupled minor-arc theorem.

### Dispersion

The first Cauchy/positive moment creates a diagonal at natural scale. Treating that diagonal positively loses the sign needed for arbitrary-log cancellation. This is an architecture no-go, not a proof that the true signed correlation is large.

### Localization

No physical dyadic `(K,Q)` inference is made. G552's ratio-Mellin twist gate remains logically separate and unproved here.

## Write-scope discipline

All G568-created files are under `outputs/G568`. The temporary Guo extraction directory is removed before final scope validation. No Lean/lake command and no push is run.

## Finalization

- RESULT SHA-256: `f789be7bb4de02e5c17b65a472ced65550a43176a64a5507137bf12aef48cb90`
- RESULT frozen read-only and hash re-verified.
- RESULT.sha256 written under outputs/G568.
- Final restricted scope contains RESULT.md, TRACE.md, checker.py, RESULT.sha256 only.
- Durable completion reference: `sha256:f789be7bb4de02e5c17b65a472ced65550a43176a64a5507137bf12aef48cb90`

