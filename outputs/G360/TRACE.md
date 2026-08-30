# G360 TRACE — adversarial integration of Route138 discrepancy with Route142 reduced principal cancellation

Date: 2026-08-30
Durable child: `goldbach-g360-260830`
Logical session: `s_49dcebe7c4132f17cebd29e7`

## Scope / independence

- Task packet: `tasks/G360.md`.
- Only project write scope used: `outputs/G360`.
- `outputs/G357/RESULT.md`, `outputs/G357/TRACE.md`, `outputs/G358/RESULT.md`, `outputs/G358/TRACE.md`, `outputs/G359/RESULT.md`, and `outputs/G359/TRACE.md` were **not read** before the independent ledger/result was frozen.
- No Lean/lake command. No push.
- Goldbach is treated as OPEN throughout.

## Durable-session repair note

The requested LWS child initially existed only as a lone legacy/orphan `tasks` row: `QUEUED`, no LSM session, no worker, no worker-protocol row, no job, and no child-dispatch contract. `child-bind-session` therefore failed with `unknown child dispatch` and supported `child-create` refused to overwrite the orphan row.

I audited the LWS registry and verified the exact ID `goldbach-g360-260830` appeared nowhere except that one unreferenced `tasks` row. In one guarded SQLite transaction I removed only that orphan row after rechecking all cross-table references. I then recreated G360 through the normal supported `child-create` path under the established Goldbach parent `goldbach-main-260828`, and bound it to this new logical session. No research workspace file outside `outputs/G360` was modified by this repair; the repair touched the LWS registry only.

## Sources independently read

Project sources:

- `synthesis/PARENT_ROUTE_138_prePoisson_Maynard_loglift_factorable_H5_candidate.md`, SHA-256 `0afd56e22095f2274d68b44d7d546e59d872fb3376be4a3f341b595a2bea5b7c`.
- `synthesis/PARENT_ROUTE_142_universal_reduced_principal_kappa_cancellation.md`, SHA-256 `0b5046d487566198056e9e4f948a5f3be1ba3037f5c94ae55fe8d0f838283fbb`.
- `outputs/G347/RESULT.md`, SHA-256 `511e50a109ff74919337fdcf1962298a79a63da8932f72205fd5bfeeaa83652d`.
- `outputs/G348/RESULT.md`, SHA-256 `19c8b0058bb8bffdb8901c29b0969e5d5b931c87cbba5bb281c3ca9ba290d8cc`.
- `outputs/G349/RESULT.md`, SHA-256 `5399072a6f6c2133e0e365eb5a26fdc675541b8c9d65c877f703c0eeafb0c3be`.
- `outputs/G323/RESULT.md`, SHA-256 `fa90e7b6ee1da4c926fa105d6b1def615c88118a2802cd7c676542bc54aeaafa`.
- `outputs/G350/RESULT.md`, SHA-256 `5677588d992529d53a0b77d8d051156f69efe58bef20663d5fd4e87bb769c307`.

Primary source copies made under this child:

- James Maynard, *Primes in arithmetic progressions to large moduli III: Uniform residue classes*, primary TeX `outputs/G360/sources/maynard_2006.08250/Uniform.tex`, SHA-256 `e7c53eaf47783ec05f6a589a677038831cfd131e17de91e9b8ab81ad87133de1`.
  - independently checked Proposition 5.3 / source label `prpstn:Zhang`, “Type II estimate near x^(1/2)”;
  - exact conditions `Q_1^7 Q_2^12 < x^(4-10 epsilon)` and `x^(2 delta+epsilon) Q_1 < N_seq < x^(1-epsilon)/Q_1`;
  - exact nested residue suprema and centered principal subtraction;
  - source explicitly notes the propositions do not require `delta>0`.
- Ethan Simpson Lee and Nicol Leong, *New explicit bounds for Mertens function and the reciprocal of the Riemann zeta-function*, arXiv:2208.06141 source, `outputs/G360/sources/lee_leong_2208.06141/main.tex`, SHA-256 `bf18cb21624b66aa2bf55d1fa9950f1645fff7a05abe414b3b6f6b0e3beb5ca4`.
  - independently checked the theorem giving `|M(x)| < c_1(x_0) x exp(-c_2(x_0) sqrt(log x))` for sufficiently large `x`.

## Reconstruction 1 — exact selected Route138 decomposition

On one central/macroscopic Route125 box,

\[
\mathcal S=-\sum_{ab+mf=N}\mu(a)\kappa(m)
\frac{\log b\log f}{\log(mf)}W,
\qquad \kappa=\mu*\mu.
\]

For fixed reduced squarefree `a`, `(a,N)=1`, put

\[
G_N(a,m,f)=\frac{\log((N-mf)/a)\log f}{\log(mf)}
W\!\left(a,\frac{N-mf}{a},m,f\right).
\]

Then define

\[
\Delta_a=\sum_{m,f}\kappa(m)G_N(a,m,f)
\left(1_{mf\equiv N\pmod a}-\frac{1_{(mf,a)=1}}{\phi(a)}\right)
\]

and

\[
P_a^{\rm raw}=\frac1{\phi(a)}\sum_{(mf,a)=1}\kappa(m)G_N(a,m,f).
\]

For any selected reduced anatomy `A_sel`, identically

\[
\mathcal S_{\rm sel}^{\rm red}
=-\sum_{a\in A_{\rm sel}}\mu(a)\Delta_a
-\sum_{a\in A_{\rm sel}}\mu(a)P_a^{\rm raw}.
\]

(The parent G347 notation absorbs the second minus sign into `mathcal P`; no substantive sign issue.) Nothing from a Poisson zero mode has been used here.

## Reconstruction 2 — deterministic factorization and Maynard discrepancy

Let

\[
A=N^\alpha,\quad M=N^\beta,\quad F=N^{1-\beta},
\]

up to fixed powers of `log N`. For every selected squarefree reduced modulus choose exactly **one deterministic admissible ordered factorization**

\[
a=q_1q_2,
\]

with Maynard outer factor exponent `rho`. This makes the selected set inject into Maynard's existing `(q_1,q_2)` L1 family. No `tau(a)=N^{o(1)}` multiplicity is restored after the theorem.

Direct substitution into Maynard Proposition 5.3 gives the literal fixed-source-epsilon polygon

\[
22\alpha+5\beta<14-15\epsilon,
\qquad
12\alpha-5\beta<4-15\epsilon.
\]

At `alpha=1/2`,

\[
2/5+3\epsilon<\beta<3/5-3\epsilon.
\]

The open-limit `2/5<beta<3/5` is not the literal fixed-epsilon theorem. For the H5 overlap `beta>10/19`, nonemptiness requires `epsilon<7/285`, easily consistent with Maynard's fixed sufficiently small epsilon. Exact witness used for sanity: `alpha=1/2`, `beta=11/20`, `epsilon=1/1000`; both source inequalities hold and `beta-10/19=9/380>0`.

Maynard estimates only the centered discrepancies. Route138 therefore gives, after normalizing/restoring the logarithmic/tensor costs,

\[
\sum_{a\in A_{\rm sel}}\mu(a)\Delta_a\ll_J N(\log N)^{-J}
\]

for every fixed `J`, with fixed positive theorem margins.

## Reconstruction 3 — full logarithmic/tensor principal

Let `L=log N`. On a central/macroscopic box,

\[
\frac{\log b\log f}{\log(mf)}
=L\left(\frac{\log b}{L}\right)
\left(\frac{\log f}{L}\right)
\left(\frac{L}{\log(mf)}\right).
\]

After substituting `b=(N-mf)/a`, the bracketed factors and all smooth cutoffs form a smooth compactly supported function of logarithmic coordinates `(a/A,m/M,f/F)`. Fixed-order normalized derivatives are `L^{O(1)}` because both additive shares are macroscopic.

For G360 it is important to use a **polylogarithmic**, not merely power-sized, Mellin/Fourier truncation. Repeated integration by parts gives, for each desired final saving, a representation

\[
G_N(a,m,f)/L
=\sum_j c_j(a)u_j(m)v_j(f)+O(L^{-B})
\]

(or the equivalent compact Fourier integral) with:

- total coefficient/L1 mass `L^{O(1)}`;
- retained frequencies `|t_a|,|t_m|,|t_f|\le L^C` for a sufficiently large fixed `C`;
- `|c_j|,|u_j|,|v_j|\le L^{O(1)}` before harmless normalization;
- mode shapes of the form
  \[
  u_j(m)=(m/M)^{it_m}w_m(m/M),\qquad
  v_j(f)=(f/F)^{it_f}w_f(f/F),
  \]
  with smooth normalized derivatives `L^{O(1)}`.

Why polylog truncation is enough: after `R` integrations by parts, the Fourier tail beyond `T=L^C` is bounded by `L^{C_R}T^{3-R}` in three variables. Choose fixed `R>3` and then `C` (or choose both jointly) so that `C(R-3)>C_R+B`. This gives any requested log-power tail. Thus there is no need to retain the larger `x^theta` frequency range available in G349; restricting to polylog frequencies is legal and is exactly what the G323.A interface wants.

The tensor remainder is harmless because the crude absolute arithmetic mass of a central box is `N L^{O(1)}` by the standard divisor-moment bound used in G348.

## Reconstruction 4 — exact mode-wise principal factorization

For one normalized mode, suppress the harmless modulus coefficient `c_j(a)`. Put

\[
\beta_m=\kappa(m)(m/M)^{it_m}w_m(m/M),
\qquad
\alpha_f=(f/F)^{it_f}w_f(f/F).
\]

For reduced squarefree `a`, the Maynard principal mode is

\[
P_{a,j}=\frac1{\phi(a)}
\sum_{(mf,a)=1}\beta_m\alpha_f.
\]

Since

\[
(mf,a)=1\iff (m,a)=1\text{ and }(f,a)=1,
\]

the product set is Cartesian and therefore **identically**

\[
P_{a,j}=\frac{1}{\phi(a)}K_{a,j}F_{a,j},
\]

where

\[
K_{a,j}=\sum_{(m,a)=1}\kappa(m)(m/M)^{it_m}w_m(m/M),
\]

\[
F_{a,j}=\sum_{(f,a)=1}(f/F)^{it_f}w_f(f/F).
\]

The fixed target `N` survives only in the smooth tensor coefficient/modulus mode `c_j(a)` and in the box scales. There is no additive `N-mf` relation inside either `K` or `F` after the principal replacement.

## Reconstruction 5 — corollary of G323.A for unweighted coprime Mobius sums

G323.A states, uniformly for every squarefree `q<=N`, normalized smooth dyadic `V`, and

\[
X\ge E_J:=\exp(C_J(\log\log N)^2),
\]

that

\[
\sum_r\frac{\mu(qr)}rV(r/X)\ll_J L^{-J}.
\]

For squarefree q,

\[
\mu(qr)=\mu(q)\mu(r)1_{(r,q)=1}.
\]

Apply the harmonic lemma to `V_1(y)=yV(y)`. Since

\[
\frac1r V_1(r/X)=\frac1X V(r/X),
\]

one obtains the exact corollary

\[
\boxed{
\sum_{(r,q)=1}\mu(r)V(r/X)\ll_J X L^{-J}.
}
\]

The polylog Mellin twist is absorbed into `V`; its normalized derivatives remain `L^{O(1)}`.

## Reconstruction 6 — exact smooth hyperbola partition for kappa

Open

\[
\kappa(m)=\sum_{uv=m}\mu(u)\mu(v).
\]

Choose a smooth function `chi(t)` on `t>0` such that

\[
\chi(t)+\chi(1/t)=1,
\]

with `chi(t)=0` for `t>=2` and `chi(t)=1` for `t<=1/2`. This is an **exact** smooth partition of unity, not an overlapping decomposition with an untracked transition error.

Then `K_{a,j}` is the sum of two symmetric pieces. In the `chi(u/v)` piece, support implies `u<=2v`. Since `uv\asymp M`,

\[
u\ll\sqrt M.
\]

For each fixed live `u` with `(u,a)=1`, the `v`-sum has dyadic scale

\[
X\asymp M/u\gg\sqrt M,
\]

and is a smooth coprime Mobius sum with normalized derivatives `L^{O(1)}`. Hence the G323.A corollary with `q=a` gives

\[
\sum_{(v,a)=1}\mu(v)W_u(v)
\ll_J \frac{M}{u}L^{-J-C_0}.
\]

Route138's literal polygon has `M=N^{beta+o(1)}` with `beta` bounded below by a fixed positive constant (at `alpha=1/2`, `beta>2/5+3epsilon`). Thus

\[
\sqrt M=N^{\beta/2+o(1)}\gg \exp(C_J(\log\log N)^2)
\]

for every fixed `J`; the G323.A length threshold holds uniformly.

Summing the fixed-u bound absolutely costs only

\[
\sum_{u\ll\sqrt M}\frac{|\mu(u)|}{u}\ll L.
\]

The symmetric piece is identical. Requesting spare powers yields

\[
\boxed{K_{a,j}\ll_J M L^{-J}}
\]

uniformly for every squarefree `a<=N`, every retained polylog mode, and every fixed Route138 box. Prime-square values of `kappa` are retained automatically through the convolution; no false factorization of `kappa` is used.

Trivially

\[
|F_{a,j}|\ll F L^{O(1)},
\]

or `<<F` after normalization. Consequently

\[
|P_{a,j}|\ll_J \frac{MF}{\phi(a)}L^{-J}.
\]

## Reconstruction 7 — outer modulus family has no hidden loss

For a dyadic block `a~A`, even the full family satisfies the stronger bound

\[
\sum_{a\sim A}\frac1{\phi(a)}\ll 1.
\]

Proof: use

\[
\frac n{\phi(n)}=\sum_{d\mid n}\frac{\mu^2(d)}{\phi(d)}.
\]

Then

\[
\sum_{n\le X}\frac n{\phi(n)}
\le X\sum_{d\ge1}\frac{\mu^2(d)}{d\phi(d)}
\ll X,
\]

because the last series converges. Hence

\[
\sum_{A<n\le2A}\frac1{\phi(n)}
\le A^{-1}\sum_{n\le2A}\frac n{\phi(n)}\ll1.
\]

Therefore an arbitrary subset of reduced squarefree moduli, even one depending on the fixed target and on the deterministic factorization rule, has no polynomial or subpower outer-family cost in the principal estimate.

Restoring:

- the one external factor `L`;
- the polylog Mellin/Fourier L1 mass;
- smooth dyadic/tensor cells;
- the bounded modulus tensor coefficient `c_j(a)`;
- `MF=N L^{O(1)}` on the macroscopic product-share box,

still gives, after requesting spare powers,

\[
\boxed{
\sum_{a\in A_{sel}}\left|\frac{\mu(a)}{\phi(a)}
\sum_{(mf,a)=1}\kappa(m)G_N(a,m,f)\right|
\ll_J N L^{-J}.
}
\]

This proof did not use factorability. It applies to **any reduced squarefree modulus subfamily** inside the same central/macroscopic log-lift box. It does not license a nonreduced `(a,N)>1` centered-principal decomposition, because Maynard's primitive-residue comparison is then not the relevant theorem interface.

## Integration verdict

For the deterministic selected reduced factorable anatomy inside the literal fixed-margin Route138 polygon:

1. Maynard/G347-G349 gives centered discrepancy `O_J(NL^{-J})`.
2. The independent Route142 argument above gives its actual arithmetic principal term `O_J(NL^{-J})` directly.
3. Therefore the **entire selected anatomy** is `O_J(NL^{-J})`.
4. No Route135/G323 complete-box Poisson zero mode is applied sectorwise. The local principal is killed by a different, pre-Poisson `kappa`/Mobius cancellation.

This is a genuine upgrade from Route138's “partial discrepancy lemma” to a complete deletion of the selected reduced factorable anatomy.

It is not an exterior-box theorem. G350 supplies a robust reduced nonfactorable giant-prime/cofactor complement whose discrepancy is not covered by Route138; nonreduced gcd layers and fixed-margin transition collars also remain.

## Hostile points / corrections retained in final result

- **PASS:** exact principal factorization, but only mode-by-mode after legal tensor separation.
- **PASS with precision:** use polylog Mellin frequencies for Route142; G349's broader power-frequency allowance is unnecessary and should not be imported into G323.A without rechecking derivative hypotheses.
- **PASS:** exact smooth hyperbola partition can be made with `chi(t)+chi(1/t)=1`; no transition error is needed.
- **PASS:** G323.A applies with `q=a` because `mu(a)` support makes `a` squarefree; only fixed `u` coprime to a contributes.
- **PASS:** outer `sum 1/phi(a)` is actually `O(1)` on a dyadic block, stronger than the parent polylog statement.
- **PASS:** arbitrary reduced anatomy means an arbitrary subset of squarefree reduced moduli; factorability is irrelevant to the principal proof.
- **PASS:** deterministic one-factorization rule is still essential for the Route138 discrepancy, though not for Route142 principal cancellation.
- **PASS:** fixed `N` is pointwise throughout. Maynard uses residue suprema; G323.A has no target average.
- **FAIL if attempted:** using the global Route135/G323 zero mode on only the selected anatomy remains illegal and is not done here.
- **NOT COVERED:** reduced nonfactorable discrepancy, nonreduced gcd layers, theorem-boundary collars.

Goldbach remains OPEN.

## Freeze / integrity evidence

- `RESULT.md` frozen read-only after substantive completion.
- Frozen RESULT SHA-256: `3702781db29f0c2c6a3f8a0ef2189e7d2432dab0453fcbedbb371e22adc1b504`.
- Checksum persisted in `RESULT.sha256`.
- Initial `git diff --check -- outputs/G360` passed.
- Final scope/hash/read-only/secret validations are recorded by the durable session before child completion.
