# G349 TRACE — coefficient audit for Route138 Maynard attachment

Date: 2026-08-30
Durable child: `goldbach-g349-260830`
Logical session: `s_03d26e62ef29396ed972cd17`
Session run: `r_1aa6570865d21d0c5e90f1d5`

## Constraints observed

- Read `tasks/G349.md` and `00_RESEARCH_PROTOCOL.md` first.
- Read current relevant parent synthesis independently: Routes138, 137, 136, 135, 125, 132, plus hostile-certified Route097 for the Maynard map.
- Did **not** read G347 or G348 RESULT/TRACE, as explicitly prohibited.
- Did not use Dong--Robles--Zeindler arXiv:2601.00292 v1; Route132 was read only as a withdrawn-source guardrail.
- Fixed Goldbach target was kept fixed throughout.
- No Cauchy-first or positive-norm shortcut.
- No Lean/lake.
- No push.
- All project writes confined to `outputs/G349`.

## Parent state reconstructed

Route135 has already hostile-certified the complete Route125 smooth box inside the strict Bettin--Chandee polygon, including zero mode. At `A~N^(1/2)` its first live transformed obstruction is the large-`M` / short-`f` exterior beginning at `M=N^(10/19+o(1))`.

Route138 proposes attaching Maynard's Zhang-type factorable-modulus theorem **before Poisson** to the exact log-lifted box

\[
-\sum_{ab+mf=N_0}\mu(a)\kappa(m)
\frac{\log b\log f}{\log(mf)}W,
\qquad \kappa=\mu*\mu,
\]

on the reduced squarefree factorable modulus anatomy `a=q1 q2`, `(a,N0)=1`. Its parent exponent map claims the Maynard region

\[
22\alpha+5\beta<14,
\qquad
12\alpha-5\beta<4,
\]

so at `alpha=1/2` one gets `2/5<beta<3/5`, overlapping the BC exterior `beta>10/19`.

G349's assignment is only the coefficient interface: can the f-side really be the Siegel--Walfisz coefficient and kappa(m) the other divisor-bounded coefficient after legal smooth/Mellin separation?

## Primary-source audit

Primary source checked independently:

James Maynard, *Primes in arithmetic progressions to large moduli III: Uniform residue classes*, arXiv:2006.08250v1, 15 June 2020.

Local source archive:

`literature/maynard_2006.08250_source.tar`

SHA-256:

`c7ad67993081a9901ae8c7a6c2d6641afab3b3e645bb1dbf2cdfcb73f0550af0`

The primary TeX contains the proposition label `prpstn:Zhang`. The arXiv PDF was independently inspected as required for exact printed numbering/pages.

### Maynard Definition 1, printed p.8

The exact Siegel--Walfisz definition is stronger than a bare AP equidistribution condition. For every `d>=1`, `q>=1`, `(a,q)=1`, every `A>1`, and `alpha_n` on one dyadic interval `n~N`,

\[
\left|
\sum_{\substack{n\sim N\\n\equiv a(q)\\(n,d)=1}}\alpha_n
-\frac1{\phi(q)}
\sum_{\substack{n\sim N\\(n,dq)=1}}\alpha_n
\right|
\ll_A \frac{N\tau(d)^{O(1)}}{(\log N)^A}.
\]

The source explicitly notes that `1`, `mu(n)`, and the prime indicator satisfy this definition.

### Maynard Proposition 5.3, printed p.9

The exact Zhang-style Type-II proposition assumes:

- complex sequences `alpha_n`, `beta_m` with fixed divisor-power bounds;
- `alpha_n` satisfies Definition 1;
- `Q1 Q2=x^(1/2+delta)`;
- `NM~x`;
- `Q1^7 Q2^12 < x^(4-10 epsilon)`;
- `x^(2 delta+epsilon) Q1 < N < x^(1-epsilon)/Q1`.

Conclusion:

\[
\sum_{q_1\sim Q_1}\sup_{(b,q_1)=1}
\sum_{q_2\sim Q_2}
\sup_{\substack{(a,q_1q_2)=1\\a\equiv b(q_1)}}
|\Delta(a;q_1q_2)|
\ll_A x(\log x)^{-A}.
\]

Thus the theorem itself already performs the complete `q1,q2` L1 aggregation. The application must not restore a polynomial modulus-factor family afterwards.

Maynard's notation section, printed p.7, fixes a single small `epsilon` globally and says `epsilon=10^-100` would probably suffice. Therefore every exponent inequality is a fixed-margin inequality.

The displayed Proposition 5.3 has a harmless notation typo in the pointwise bound on `beta_m` (the TeX writes `tau(n)^A` although the indexed coefficient is `beta_m`). Surrounding propositions and the theorem's meaning are the standard divisor-bounded beta condition.

## Raw coefficient mismatch and mandatory normalization

A direct feed of the raw f-coefficient `log f` into Maynard is illegal. For prime `f`, `tau(f)=2`, so for any fixed theorem exponent `A`,

\[
\log f\not\le \tau(f)^A=2^A
\]

for sufficiently large f.

This is the first literal coefficient mismatch if one skips the normalization promised by Route138.

Let `x=MF` be the product-share scale and `L=log x`. Exactly

\[
\frac{\log b\log f}{\log(mf)}
=L\left(\frac{\log b}{L}\right)
\left(\frac{\log f}{L}\right)
\left(\frac{L}{\log(mf)}\right).
\]

Hence one external factor `L` removes all logarithmic growth from the theorem-facing coefficients. In the central/macroscopic Route125 box all three normalized factors are bounded, and all logarithmic-coordinate derivatives are polylogarithmic.

## Smooth/Mellin separation

After imposing the fixed dyadic box and substituting

\[
b=(N_0-mf)/a,
\]

the normalized cutoffs and log factors form a smooth compactly supported function

\[
G_{N_0}(a/A,m/M,f/F).
\]

The Route135 macroscopic lower bounds on both additive shares ensure differentiation of `N0-mf` costs at most fixed powers of `log N0`; there is no endpoint singularity from `1/log(mf)` because `mf>1` and in this region `mf` is macroscopic.

Use Fourier inversion in logarithmic coordinates, equivalently a three-variable Mellin inversion:

\[
G(u,v,w)=\frac1{(2\pi)^3}
\iiint \widehat G(t_a,t_m,t_f)
 u^{it_a}v^{it_m}w^{it_f}\,dt_a dt_m dt_f.
\]

Choose a compact fixed-margin Maynard region. Its f-length exponent has a positive lower bound `gamma0`. Truncate each Mellin frequency at `x^theta`, with fixed `0<theta<gamma0/2`. Repeated integration by parts in logarithmic coordinates makes the tail `O(x^-C)` for any prescribed fixed C. This is enough even against a crude polynomial count of the underlying box.

Inside the truncated range the Mellin `L1` mass is only polylogarithmic after taking sufficiently many fixed derivatives. If a literally finite decomposition is desired, approximate this compact integral by a finite simple function; the integral formulation is stronger and makes the family-count bookkeeping transparent.

A mode has:

- modulus multiplier `(a/A)^(it_a)`, modulus one;
- m coefficient `kappa(m)(m/M)^(it_m)`;
- f coefficient `(f/F)^(it_f)`.

The fixed Goldbach target appears only in the Mellin transform of the smooth weight and in the chosen residue class, not as an arithmetic coefficient on m or f.

## Exact bounded-variation SW lemma

For a complex function g of bounded variation on `[F,2F]`, define

\[
S_r(d)=\sum_{\substack{F<f\le2F\\f\equiv r(q)\\(f,d)=1}}g(f),
\qquad (r,q)=1.
\]

The Maynard main term is the average of `S_r(d)` over all reduced residues r modulo q. So compare two reduced classes r,s.

Expand `(f,d)=1` by Möbius inclusion. Any divisor `e|d` with `(e,q)>1` contributes nothing because the residue is primitive. For `(e,q)=1`, CRT changes `f≡r(q), e|f` into one residue class modulo `eq`.

For two residue classes modulo the same step h=eq, choose representatives with shift `<h`. Pair the two arithmetic progressions. The intervals joining paired points are disjoint; the sum of pairwise value differences is at most `Var(g)`, and at most two unpaired endpoints cost `2||g||_infinity`. Therefore

\[
|S_r(d)-S_s(d)|
\le \tau(d)(\operatorname{Var}(g)+2\|g\|_\infty).
\]

Averaging in s gives the same bound against Maynard's main term. Crucially, there is no factor involving q.

For

\[
g(t)=(t/F)^{it_f},
\]

one has `||g||=1` and

\[
\operatorname{Var}(g)\le |t_f|\log2.
\]

On `|t_f|<=x^theta` and `F=x^(gamma+o(1))`, `gamma>=gamma0>theta`, this is

\[
\ll x^\theta\tau(d)
\ll_A F\tau(d)(\log F)^{-A}
\]

for every fixed A. Hence the Mellin f-modes satisfy Maynard Definition 1 uniformly in q,d and uniformly over every truncated frequency in the fixed compact region.

The same proof permits a normalized factor `log f/log F`, or a smooth f cutoff, inside alpha. Their derivatives contribute only polylogarithmic variation.

### Finite SW checker

As a sanity check, with `F=80`, `t=7`, all `q,d<=30` and all primitive residue classes were tested against

\[
\tau(d)(Var(g)+2||g||).
\]

There were zero failures. The largest observed ratio of discrepancy to this bound was about `0.1273`. This check is not the proof; the BV argument above is exact.

## kappa audit

`kappa=mu*mu` is multiplicative. Its prime-power factors follow from `(1-z)^2`:

\[
\kappa(p)=-2,
\qquad
\kappa(p^2)=1,
\qquad
\kappa(p^e)=0\quad(e\ge3).
\]

Thus

\[
|\kappa(m)|\le 2^{\omega(m)}\le\tau(m).
\]

Multiplying by a Mellin phase changes no absolute value. This is strictly within Proposition 5.3's divisor-bounded beta hypothesis.

### Finite kappa checker

An exact integer checker for `m<=1000` compared the convolution definition with the local prime-power formula and checked `|kappa(m)|<=tau(m)`. Zero failures.

An initial attempt used `sympy`, which is not installed in the local runtime; it failed before producing mathematical output. The check was immediately rerun using a self-contained factorization/Möbius implementation and passed.

## Exponent map rederived independently

Set

\[
A=x^\alpha,
\quad Q_1=x^\rho,
\quad Q_2=x^{\alpha-\rho},
\quad F=x^\gamma,
\quad M=x^{1-\gamma}.
\]

Maynard has `delta=alpha-1/2`. The first proposition inequality becomes

\[
7\rho+12(\alpha-\rho)<4-10\epsilon,
\]

i.e.

\[
12\alpha-5\rho<4-10\epsilon.
\]

The f-length condition is

\[
\rho+2\alpha-1+\epsilon<\gamma<1-\rho-\epsilon.
\]

Eliminating rho gives exactly

\[
22\alpha-5\gamma<9-15\epsilon,
\qquad
12\alpha+5\gamma<9-15\epsilon.
\]

Route138 has `gamma=1-beta+o(1)` because `F=N0^(1-beta)` and the macroscopic product scale `x=MF=N0^(1+o(1))`. Thus fixed margins give

\[
22\alpha+5\beta<14-15\epsilon,
\qquad
12\alpha-5\beta<4-15\epsilon.
\]

At `alpha=1/2`,

\[
2/5+3\epsilon<\beta<3/5-3\epsilon.
\]

Therefore the parent epsilon-free open polygon is correct shorthand, and the overlap `10/19<beta<3/5` is genuinely nonempty with fixed margin.

## Fixed-target / residue audit

On the reduced anatomy `(a,N0)=1`, for `a=q1q2` choose

\[
b\equiv N_0\pmod{q_1},
\qquad
r\equiv N_0\pmod{q_1q_2}.
\]

Then `r≡b mod q1`. Proposition 5.3 has suprema over exactly these primitive residues, so its estimate is uniform in the adversarial fixed target `N0`. There is no average over Goldbach targets.

If `(a,N0)>1`, the residue is nonprimitive and Proposition 5.3 does not apply literally. G349 therefore does not certify nonreduced layers.

## Principal term guardrail

Maynard estimates the centered product-progression discrepancy

\[
1_{mf\equiv N_0(a)}-\phi(a)^{-1}1_{(mf,a)=1}.
\]

The factorable anatomy's principal term remains present. Since Route135's zero/principal cancellation is a complete-box statement, it is illegal to delete the factorable principal contribution sectorwise. G349 certifies only the discrepancy interface.

## Family-count ledger

For a final desired `x/log^J x` error:

1. external normalization costs one `log x`;
2. Mellin transform L1 mass costs `log^{O(1)} x`;
3. dyadic `(a,b,m,f)` boxes cost `log^{O(1)} x`;
4. selected q1 factor-scale bins cost at most another logarithmic factor;
5. q1,q2 modulus pairs cost no restoration because Proposition 5.3 already sums their complete L1 family;
6. Mellin tail is `x^-C` for arbitrary fixed C and hence negligible under crude polynomial counting.

Invoke Maynard with a logarithmic-saving exponent larger than J by the fixed total polylog bookkeeping constant. No power exponent in the factorable polygon changes.

## Final mathematical status

The Route138 coefficient interface is certified on every fixed-margin reduced factorable box in the Maynard polygon. The parent statement should be sharpened to say:

- normalize the raw log factor first;
- perform the full coupled smooth weight separation, not merely `log f` partial summation;
- use the f Mellin mode as the SW coefficient and kappa(m) as the arbitrary divisor-bounded coefficient;
- retain the factorable principal term;
- do not claim nonreduced or nonfactorable completion.

No contradiction with Route125/135 was found. Goldbach remains open.

## Pre-freeze validation ledger

Before freezing RESULT:

- exact child-owned file set: `outputs/G349/RESULT.md`, `outputs/G349/TRACE.md` only;
- all required RESULT sections present;
- RESULT trailing-whitespace check passed;
- `git diff --check -- outputs/G349` passed;
- pre-freeze RESULT SHA-256: `5399072a6f6c2133e0e365eb5a26fdc675541b8c9d65c877f703c0eeafb0c3be`.

Final secret scan, read-only freeze, post-freeze hash verification, and durable-child completion are performed after this TRACE entry.
